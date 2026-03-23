from flask import Flask
from .models import init_db

def create_app():
    app = Flask(__name__)
    app.secret_key ='secret123'
    # Database initialize
    init_db()

    # Import routes
    from .routes.auth import auth

    # Register blueprint
    app.register_blueprint(auth)

    return app