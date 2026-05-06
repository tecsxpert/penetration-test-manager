from flask import Flask, jsonify
from flask_cors import CORS
from flask_talisman import Talisman
from routes.describe import describe_bp
from routes.recommend import recommend_bp
from routes.report import report_bp

def create_app():
    app = Flask(__name__)
    
    # Security: Apply CORS and Security Headers
    CORS(app)
    Talisman(app, force_https=False)  # Allow HTTP for local dev, enforce in production

    # Register blueprints
    app.register_blueprint(describe_bp)
    app.register_blueprint(recommend_bp)
    app.register_blueprint(report_bp)

    @app.route('/health', methods=['GET'])
    def health():
        from services.cache_service import redis_client
        redis_status = "connected" if redis_client else "disconnected"
        return jsonify({"status": "healthy", "service": "penetration-test-manager-ai", "redis": redis_status}), 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
