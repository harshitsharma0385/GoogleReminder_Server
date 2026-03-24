from flask import Flask
from flask_cors import CORS

# Import routes (we'll create these next)
from routes.auth_routes import auth_bp
from routes.calendar_routes import calendar_bp


def create_app():
    app = Flask(__name__)

    # Enable CORS (VERY IMPORTANT)
    CORS(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(calendar_bp)

    # Test route
    @app.route("/")
    def home():
        return {"message": "Magic Mirror Backend Running!"}

    return app

app = create_app()

# Run app
if __name__ == "__main__":
    
    app.run(host="0.0.0.0", port=5000)