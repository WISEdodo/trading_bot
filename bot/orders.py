#Handles trading operations.
from typing import Dict, Any, Optional
from .client import BinanceFuturesClient
from .validators import (
    validate_symbol, 
    validate_side, 
    validate_order_type, 
    validate_quantity, 
    validate_price,
    ValidationError
)
from .logging_config import logger

def place_order(
    client: BinanceFuturesClient, 
    symbol: str, 
    side: str, 
    order_type: str, 
    quantity: float, 
    price: Optional[float] = None,
    stop_price: Optional[float] = None
) -> Dict[str, Any]:
    """Places an order on the Binance Futures Testnet after validating inputs."""
    
    logger.info(f"Attempting to place {side} {order_type} order for {quantity} {symbol}")
    
    # 1. Run our inputs through the validators. 
    # If they fail, it immediately stops and throws an error!
    try:
        is_algo_order = False
        v_symbol = validate_symbol(symbol)
        v_side = validate_side(side)
        v_type = validate_order_type(order_type)
        v_qty = validate_quantity(quantity)
        
        # 2. Build the dictionary of parameters Binance expects
        params: Dict[str, Any] = {
            "symbol": v_symbol,
            "side": v_side,
            "type": v_type,
            "quantity": v_qty
        }
        
        # 3. Add parameters required specifically for LIMIT orders
        if v_type == "LIMIT":
            if price is None:
                raise ValidationError("Price is required for LIMIT orders.")
            params["price"] = validate_price(price)
            # Binance requires a Time-In-Force for Limit orders
            params["timeInForce"] = "GTC" # Good Till Cancelled
            
        # 4. Add parameters required specifically for STOP market orders
        elif v_type == "STOP":
            v_type = "STOP_MARKET"
            params["type"] = v_type
            if stop_price is None:
                raise ValidationError("Stop price is required for STOP orders.")
            params["stopPrice"] = validate_price(stop_price)
            params["timeInForce"] = "GTC"
            is_algo_order = True

        # 5. Connect to the Binance Client and send!
        endpoint = "/fapi/v1/algo/order" if is_algo_order else "/fapi/v1/order"
        response = client.send_signed_request("POST", endpoint, params)
        
        logger.info(f"Successfully placed order! Order ID: {response.get('orderId')}")
        return response
        
    except ValidationError as ve:
        logger.error(f"Validation Error: {ve}")
        raise ve
    except Exception as e:
        logger.error(f"Failed to place order: {e}")
        raise e
