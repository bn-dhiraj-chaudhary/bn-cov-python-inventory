import logging
from flask import Flask
from app.config import config_by_name
from app.extensions import db, migrate
from app.utils.errors import register_error_handlers

ROUTE_MODULES = [
    "product", "category", "warehouse", "supplier",
    "customer", "order", "shipment", "stock_movement",
]


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])
    logging.basicConfig(level=app.config.get("LOG_LEVEL", "INFO"))

    db.init_app(app)
    migrate.init_app(app, db)

    import importlib
    for name in ROUTE_MODULES:
        mod = importlib.import_module("app.routes.%s_routes" % name)
        app.register_blueprint(mod.bp)

    from app.routes.auth_routes import bp as auth_bp
    from app.routes.admin_routes import bp as admin_bp
    from app.routes.report_routes import bp as report_bp
    from app.routes.integration_routes import bp as integration_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(integration_bp)

    register_error_handlers(app)
    return app
