from flask import Flask
from config import Config
from db import Base, engine
from controllers import bp
from cache import cache

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    cache.init_app(app)
    app.register_blueprint(bp)
    Base.metadata.create_all(bind=engine)
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
