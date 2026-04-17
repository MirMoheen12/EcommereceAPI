from flask import Flask
from flasgger import Swagger

def create_app():
    app = Flask(__name__)

    # Enable Swagger
    Swagger(app)

    from app.api.controllers.Accounts import accounts_bp
    app.register_blueprint(accounts_bp, url_prefix="/api")

    return app