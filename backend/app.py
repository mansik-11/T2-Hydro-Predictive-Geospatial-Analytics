from flask import Flask, jsonify
from routes.predict_routes import predict_bp
from routes.forecast_routes import forecast_bp
from routes.explain_routes import explain_bp
import logging
import os


def create_app():
    app = Flask(__name__)

    # Basic logging
    logging.basicConfig(level=logging.INFO)

    # Register blueprints
    app.register_blueprint(predict_bp, url_prefix="/predict")
    app.register_blueprint(forecast_bp, url_prefix="/forecast")
    app.register_blueprint(explain_bp, url_prefix="/explain")

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "service": "T2-HYDRO backend"}), 200

    @app.errorhandler(500)
    def internal_err(e):
        app.logger.exception("Server error: %s", e)
        return jsonify({"error": "internal_server_error"}), 500

    return app


if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
