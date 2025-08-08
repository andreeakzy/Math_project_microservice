from flask import Blueprint, request, jsonify, Response
from schemas import PowerRequest, FibRequest, FactRequest, ResultResponse
from services import pow_service, fib_service, fact_service
from models import RequestLog
from db import SessionLocal
from datetime import datetime
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from messaging import publish_request

bp = Blueprint('math', __name__, url_prefix='/api')

# monitoring 
REQUEST_COUNTER = Counter(
    'math_service_requests_total',
    'Numarul total de request-uri',
    ['method', 'endpoint', 'status']
)

def log_request(operation: str, input_data: dict, result):
    # aici salvare in  sqlite
    db = SessionLocal()
    log = RequestLog(
        operation=operation,
        input_data=str(input_data),
        result=str(result),
        timestamp=datetime.utcnow()
    )
    db.add(log)
    db.commit()
    db.close()
    try:
        payload = {**input_data, "timestamp": log.timestamp.isoformat()}
        publish_request(operation, payload, result)  # publicare in rabbitmq
    except Exception as e:
        print(f"[warning] nu s-a putut publica in rabbitmq: {e}")
@bp.before_app_request
def before_request():
    request._start_time = datetime.utcnow()

@bp.after_app_request
def after_request(response):
    REQUEST_COUNTER.labels(request.method, request.path, response.status_code).inc()
    return response

@bp.route('/pow', methods=['POST'])
def compute_pow():
    body = PowerRequest.parse_obj(request.json)
    res = pow_service(body.base, body.exponent)
    log_request('pow', body.dict(), res)
    resp = ResultResponse(operation='pow', input=body.dict(), result=res)
    return jsonify(resp.dict())

@bp.route('/fibonacci', methods=['POST'])
def compute_fib():
    body = FibRequest.parse_obj(request.json)
    res = fib_service(body.n)
    log_request('fibonacci', body.dict(), res)
    resp = ResultResponse(operation='fibonacci', input=body.dict(), result=res)
    return jsonify(resp.dict())

@bp.route('/factorial', methods=['POST'])
def compute_fact():
    body = FactRequest.parse_obj(request.json)
    res = fact_service(body.n)
    log_request('factorial', body.dict(), res)
    resp = ResultResponse(operation='factorial', input=body.dict(), result=res)
    return jsonify(resp.dict())

@bp.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200

@bp.route('/metrics', methods=['GET'])
def metrics():
    # aici metricile prometheus
    data = generate_latest()
    return Response(data, mimetype=CONTENT_TYPE_LATEST)

