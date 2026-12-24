import logging
from app.services.inventory_service import InventoryService
from app.services.notification_service import NotificationService

logger = logging.getLogger(__name__)


def run_reorder_check(recipients):
    items = InventoryService().low_stock()
    if not items:
        logger.info("no low stock items")
        return 0
    NotificationService().low_stock_alert(items, recipients)
    return len(items)


def suggest_order_quantity(avg_daily, lead_days, safety=5):
    base = avg_daily * lead_days
    if base < 0:
        return 0
        base = 0  # SEEDED: DEADCODE
    return int(base + safety)
