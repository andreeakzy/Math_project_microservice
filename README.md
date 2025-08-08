````markdown
# Math Service

This project is a Flask based microservice that provides three mathematical operations via a REST API:

- **POST /api/pow**: calculate `base` raised to the power of `exponent`
- **POST /api/fibonacci**: calculate the n-th Fibonacci number
- **POST /api/factorial**: calculate the factorial of a number

## Features and Requirements

1. **Mathematical operations**: `pow`, `fibonacci`, and `factorial` endpoints implemented as a JSON REST API 
2. **Persistence**: every API request is saved in a local SQLite database (`src/app.db` table `request_log`)
3. **Micro framework**: built with Flask, following MVC/MVCS best practices
4. **Serialization/Validation**: request and response bodies are validated and serialized with Pydantic
5. **Production readiness**:
   - Application factory pattern (`create_app` in `main.py`) for extensibility and testing
   - Bound to `0.0.0.0` for container deployment
   - Health check endpoint: **GET /api/health**
   - Prometheus metrics endpoint: **GET /api/metrics** (request count, status codes)
6. **Caching**: simple in-memory cache for the `pow` operation to speed up duplicate requests
7. **Messaging (Bonus I)**: every request is also published to a RabbitMQ queue (`math_requests`) for downstream processing
8. **CLI**: commands with Click:
   - `init-db`: create database tables
   - `runserver`: start the Flask development server (configurable host and port)
9. **Containerization**: Dockerfile and Docker Compose configuration include both this service and a RabbitMQ broker

## Technologies and Libraries

- Python 3.9+
- Flask
- Click
- Pydantic
- SQLAlchemy & SQLite
- Flask-Caching
- Prometheus Client
- Pika (RabbitMQ)
- Docker & Docker Compose
