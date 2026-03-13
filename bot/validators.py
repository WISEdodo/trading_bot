# Validates user inputs.

class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass

def validate_symbol(symbol: str) -> str:
    """Ensure symbol is alphanumeric and uppercase (e.g., 'BTCUSDT')."""
    if not symbol.isalnum():
        raise ValidationError(f"Invalid symbol: {symbol}. Must be alphanumeric.")
    return symbol.upper()

def validate_side(side: str) -> str:
    """Ensure side is exactly 'BUY' or 'SELL'."""
    valid_sides = {"BUY", "SELL"}
    side = side.upper()
    if side not in valid_sides:
        raise ValidationError(f"Invalid side: {side}. Must be one of {valid_sides}")
    return side

def validate_order_type(order_type: str) -> str:
    """Ensure order type is supported by our bot."""
    valid_types = {"MARKET", "LIMIT", "STOP"}
    order_type = order_type.upper()
    if order_type not in valid_types:
        raise ValidationError(f"Invalid order type: {order_type}. Must be one of {valid_types}")
    
    # Binance Futures uses 'STOP' for stop-limit orders or 'STOP_MARKET'
    # The demo-fapi endpoint seems to throw an error for STOP_MARKET indicating it needs the Algo endpoint
    # So we'll try standard 'STOP' which is a stop limit order.
    if order_type == "STOP":
        return "STOP"
        
    return order_type

def validate_quantity(quantity: float) -> float:
    """Ensure quantity is a positive number."""
    try:
        qty = float(quantity)
    except ValueError:
        raise ValidationError(f"Quantity must be a number, got {quantity}")
        
    if qty <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got {qty}")
    return qty

def validate_price(price: float) -> float:
    """Ensure price is a positive number."""
    try:
        p = float(price)
    except ValueError:
        raise ValidationError(f"Price must be a number, got {price}")
        
    if p <= 0:
        raise ValidationError(f"Price must be greater than 0, got {p}")
    return p

