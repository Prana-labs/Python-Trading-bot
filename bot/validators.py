class ValidationError(ValueError):
    pass

def validate_order_inputs(symbol, side, order_type, quantity, price=None):
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string (e.g., BTCUSDT).")
    
    symbol_clean = symbol.strip().upper()
    if not symbol_clean:
        raise ValidationError("Symbol cannot be empty.")
        
    side_upper = str(side).upper()
    if side_upper not in ("BUY", "SELL"):
        raise ValidationError(f"Invalid side: '{side}'. Must be 'BUY' or 'SELL'.")
        
    type_upper = str(order_type).upper()
    if type_upper not in ("MARKET", "LIMIT"):
        raise ValidationError(f"Invalid order type: '{order_type}'. Must be 'MARKET' or 'LIMIT'.")
        
    try:
        qty_float = float(quantity)
        if qty_float <= 0:
            raise ValidationError(f"Quantity must be a positive number. Got: {quantity}")
    except ValueError:
        raise ValidationError(f"Quantity must be a numeric value. Got: {quantity}")
        
    price_float = None
    if type_upper == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        try:
            price_float = float(price)
            if price_float <= 0:
                raise ValidationError(f"Price must be a positive number. Got: {price}")
        except ValueError:
            raise ValidationError(f"Price must be a numeric value. Got: {price}")
            
    return {
        "symbol": symbol_clean,
        "side": side_upper,
        "type": type_upper,
        "quantity": qty_float,
        "price": price_float
    }
