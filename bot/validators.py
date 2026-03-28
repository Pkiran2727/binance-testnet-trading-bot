def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValueError("Invalid symbol format. Use e.g. BTCUSDT")
    return symbol.upper()

def validate_side(side: str) -> str:
    valid_sides = ['BUY', 'SELL']
    side = side.upper()
    if side not in valid_sides:
        raise ValueError(f"Invalid side: {side}. Must be one of {valid_sides}")
    return side

def validate_order_type(order_type: str) -> str:
    valid_types = ['MARKET', 'LIMIT']
    order_type = order_type.upper()
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type: {order_type}. Must be one of {valid_types}")
    return order_type

def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError()
        return qty
    except ValueError:
        raise ValueError(f"Invalid quantity: {quantity}. Must be a positive number.")

def validate_price(price: str, order_type: str) -> float:
    if order_type.upper() == 'LIMIT':
        try:
            p = float(price)
            if p <= 0:
                raise ValueError()
            return p
        except ValueError:
            raise ValueError(f"Invalid price: {price}. Must be a positive number for LIMIT orders.")
    return None
