from flask import Blueprint, request, jsonify, current_app
from services.forecasting_service import ForecastingService

forecast_bp = Blueprint("forecast_bp", __name__)

service = ForecastingService()


@forecast_bp.route("/", methods=["POST"])
def forecast():
    payload = request.get_json(silent=True)
    if payload is None:
        current_app.logger.warning("forecast: invalid JSON payload")
        return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400

    try:
        result = service.forecast(payload)
        return jsonify({"status": "success", "result": result}), 200

    except ValueError as e:
        current_app.logger.info("forecast: bad request - %s", e)
        return jsonify({"status": "error", "message": str(e)}), 400
    except Exception as e:
        current_app.logger.exception("forecast: unexpected error")
        return jsonify({"status": "error", "message": "Forecasting failed"}), 500
