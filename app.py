import os # Import OS module for environment variable access
from flask_cors import CORS # Import CORS to enable Cross-Origin Resource Sharing support
from flask_swagger_ui import get_swaggerui_blueprint # Import to add Swagger UI for API documentation
from flask import send_file # Import send_file to serve files in response to client requests
from application import create_app  # Import the application factory function to create the Flask app
from application.extensions import db  # Import the database instance for ORM and DB management
from application.error_handlers import register_error_handlers # Import function to register app error handlers

# Select config from FLASK_ENV environment variable or default to 'config.Config'
config_name = os.getenv('FLASK_ENV', 'config.Config')

# Create Flask app with the selected config
app = create_app(config_name)

# Enable CORS for cross-origin requests
CORS(app)

# Register global error handlers
register_error_handlers(app)

# Swagger UI configuration
SWAGGER_URL = '/docs'
API_URL = '/swagger.yaml'

# Create Swagger UI blueprint with the specified URL and API documentation, setting the app name
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={'app_name': "Auto Workshop API"}
)
# Register Swagger UI blueprint for API documentation
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

# Serve Swagger YAML file for API docs from static folder
@app.route('/swagger.yaml')
def swagger_yaml():
    swagger_path = os.path.join(os.path.dirname(__file__), 'static', 'swagger', 'swagger.yaml')
    return send_file(swagger_path, mimetype='text/yaml')

# Initialize DB tables within app context
with app.app_context():
    
    # Create all database tables according to models
    db.create_all()

# Run the app if this file is executed directly
if __name__ == '__main__':
    app.run(debug=True)