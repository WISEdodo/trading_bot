# Marks bot as a Python package and exposes core components.
from .client import BinanceFuturesClient
from .orders import place_order
from .validators import ValidationError
from .logging_config import logger

__all__ = [
    "BinanceFuturesClient",
    "place_order",
    "ValidationError",
    "logger"
]