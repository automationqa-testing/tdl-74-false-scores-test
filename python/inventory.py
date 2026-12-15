import logging

logger = logging.getLogger(__name__)


def check_stock(item_id: str) -> int:
    logger.info("Checking stock for item %s", item_id)
    return 42


def update_stock(item_id: str, quantity: int) -> bool:
    logger.info("Updating stock for item %s to %d", item_id, quantity)
    return True
