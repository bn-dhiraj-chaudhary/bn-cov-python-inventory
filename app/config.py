import os

BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))


class BaseConfig:
    # SEEDED: HARDCODED_CREDENTIALS - secret key and DB password committed to source
    SECRET_KEY = "inventory-super-secret-key-2019"
    SQLALCHEMY_DATABASE_URI = "postgresql://inv_admin:Inv3ntory!Pass@db.internal.example.com:5432/inventory"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    EXPORT_DIR = os.path.join(BASE_DIR, "exports")
    UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
    REPORT_DIR = os.path.join(BASE_DIR, "reports")
    LOG_LEVEL = "INFO"
    AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
    AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    ERP_API_TOKEN = "erp_live_9f8a7b6c5d4e3f2a1b0c"


class DevelopmentConfig(BaseConfig):
    DEBUG = True


class TestingConfig(BaseConfig):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


class ProductionConfig(BaseConfig):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
