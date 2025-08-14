from flask import Flask  # Import Flask class to create the Flask application
from .extensions import db, ma, cache, limiter, migrate # Import initialized extensions: database, Marshmallow, cache, rate limiter, and migration tool
from .blueprints.mechanic import mechanic_bp # Import mechanic blueprint for mechanic-related routes
from .blueprints.customer import customer_bp # Import customer blueprint for customer-related routes
from .blueprints.service_ticket import service_ticket_bp  # Import service ticket blueprint for service ticket routes
from .blueprints.inventory import inventory_bp # Import inventory blueprint for inventory management routes
from .models import *  # Import all ORM models representing database tables


# Function to create and configure the Flask application
def create_app(config_name='config.Config'):
    
    # Create Flask application instance
    app = Flask(__name__)

    # Load configuration settings from the given config class
    app.config.from_object(config_name)

    # Initialize extensions with the Flask app
    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)
    cache.init_app(app)
    limiter.init_app(app)

    # Register blueprints with URL prefixes
    app.register_blueprint(mechanic_bp, url_prefix='/api/mechanics')
    app.register_blueprint(customer_bp, url_prefix='/api/customers')
    app.register_blueprint(service_ticket_bp, url_prefix='/api/service-tickets')
    app.register_blueprint(inventory_bp, url_prefix='/api/inventory')

    # Return the configured Flask app instance
    return app