from bot.validators import validate_order_inputs
from bot.client import BinanceClient
from bot.logging_config import logger

def place_new_order(symbol, side, order_type, quantity, price=None, mock=False, api_key=None, api_secret=None):
    """
    Validates input parameters and uses BinanceClient to place the order.
    Returns a tuple of (validated_inputs, api_response).
    """
    # 1. Validate inputs
    validated_inputs = validate_order_inputs(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )
    
    # Log the summary of request
    price_str = f" @ {validated_inputs['price']}" if validated_inputs['price'] else ""
    logger.info(
        f"Order Request: {validated_inputs['side']} {validated_inputs['quantity']} "
        f"{validated_inputs['symbol']} ({validated_inputs['type']}{price_str})"
    )
    
    # 2. Instantiate client and place order
    client = BinanceClient(api_key=api_key, api_secret=api_secret)
    response = client.place_order(
        symbol=validated_inputs["symbol"],
        side=validated_inputs["side"],
        order_type=validated_inputs["type"],
        quantity=validated_inputs["quantity"],
        price=validated_inputs["price"],
        mock=mock
    )
    
    return validated_inputs, response
