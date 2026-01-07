"""
Flask application factory and initialization.
"""
from flask import Flask
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_app():
    """
    Create and configure Flask application instance.
    Initializes models and registers blueprints.
    """
    app = Flask(__name__)
    
    # Initialize models once
    from app.src.models import initialize_models
    initialize_models()
    
    # Register blueprints
    from app.src.routes import health, sentiment, summarize, analyze, test

    app.register_blueprint(health.bp)
    app.register_blueprint(sentiment.bp)
    app.register_blueprint(summarize.bp)
    app.register_blueprint(analyze.bp)
    app.register_blueprint(test.test_bp)
    
    logger.info("Flask application initialized successfully!")
    
    return app

