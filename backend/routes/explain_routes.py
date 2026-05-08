from flask import Blueprint, request, jsonify, current_app
from services.explainability_service import ExplainabilityService

explain_bp = Blueprint("explain_bp", __name__)

service = ExplainabilityService()


@explain_bp.route("/", methods=["POST"])
def explain():
    payload = request.get_json(silent=True)
    if payload is None:
        current_app.logger.warning("explain: invalid JSON payload")
        return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400

    try:
        result = service.explain(payload)
        return jsonify({"status": "success", "result": result}), 200

    except ValueError as e:
        current_app.logger.info("explain: bad request - %s", e)
        return jsonify({"status": "error", "message": str(e)}), 400
    except Exception as e:
        current_app.logger.exception("explain: unexpected error")
        return jsonify({"status": "error", "message": "Explainability failed"}), 500
