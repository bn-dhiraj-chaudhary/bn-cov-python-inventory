import logging
from flask import current_app
from app.utils import http_client
from app.utils.serialization import load_snapshot, load_config_yaml

logger = logging.getLogger(__name__)


class IntegrationService:
    def sync_erp(self, endpoint, payload):
        token = current_app.config["ERP_API_TOKEN"]
        return http_client.post_json(endpoint, payload, token=token)

    def import_remote_catalog(self, url):
        text = http_client.fetch_url(url)
        return load_config_yaml(text)

    def import_snapshot(self, blob):
        return load_snapshot(blob)

    def webhook_notify(self, url, event):
        logger.info("notifying %s", url)
        try:
            return http_client.post_json(url, {"event": event})
        except Exception:
            # SEEDED: EMPTY_CATCH - swallowed exception hides failures
            pass

    def healthcheck(self, base):
        try:
            return http_client.fetch_url(base + "/health")
        except Exception as exc:
            logger.error("health failed: %s", exc)
            return None
