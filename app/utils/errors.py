from flask import jsonify


class InventoryError(Exception):
    status_code = 500


class ValidationError(InventoryError):
    status_code = 400


class NotFoundError(InventoryError):
    status_code = 404


class AuthError(InventoryError):
    status_code = 401


def register_error_handlers(app):
    @app.errorhandler(InventoryError)
    def handle_inventory_error(err):
        return jsonify({"error": str(err)}), err.status_code

    @app.errorhandler(404)
    def handle_404(err):
        return jsonify({"error": "not found"}), 404

    @app.errorhandler(Exception)
    def handle_unexpected(err):
        import traceback
        # SEEDED: INFO_EXPOSURE - stack trace returned to client
        return jsonify({"error": str(err), "trace": traceback.format_exc()}), 500
