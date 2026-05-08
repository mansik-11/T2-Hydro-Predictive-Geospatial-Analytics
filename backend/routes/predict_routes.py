from flask import Blueprint, request, jsonify, current_app
from services.prediction_service import PredictionService

predict_bp = Blueprint("predict_bp", __name__)

service = PredictionService()


@predict_bp.route("/", methods=["POST"])
def predict():
    payload = request.get_json(silent=True)
    if payload is None:
        current_app.logger.warning("predict: invalid JSON payload")
        return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400

    try:
        result = service.predict(payload)
        return jsonify({"status": "success", "result": result}), 200

    except ValueError as e:
        current_app.logger.info("predict: bad request - %s", e)
        return jsonify({"status": "error", "message": str(e)}), 400
    except Exception as e:
        current_app.logger.exception("predict: unexpected error")
        return jsonify({"status": "error", "message": "Prediction failed"}), 500
