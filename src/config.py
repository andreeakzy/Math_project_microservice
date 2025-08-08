import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # persistenta in sqlite
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(basedir, 'app.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # caching 
    CACHE_TYPE = "SimpleCache"
    CACHE_DEFAULT_TIMEOUT = 300

    # monitoring prometheus
    METRICS_PATH = "/metrics"

