"""Order tracking client package."""

__version__ = "0.1.0"

from order_tracking.client import (
    ALLOWED_STATUSES,
    OrderNotFound,
    OrderTracking,
    Status,
    get_tracking,
)

__all__ = [
    "ALLOWED_STATUSES",
    "OrderNotFound",
    "OrderTracking",
    "Status",
    "get_tracking",
]
