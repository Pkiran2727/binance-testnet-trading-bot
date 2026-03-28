import argparse
import sys
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g., BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", help="Order price (Required for LIMIT orders)")
    
    args = parser.parse_args()
    
    try:
        # Validate inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type) if args.price else None
        
        if order_type == "LIMIT" and price is None:
            raise ValueError("Price must be provided for LIMIT orders.")
            
    except ValueError as e:
        logger.error(f"Input validation error: {e}")
        print(f"\n[Error] Invalid Input: {e}", file=sys.stderr)
        sys.exit(1)
        
    try:
        print("\n--- Order Request Summary ---")
        print(f"Symbol  : {symbol}")
        print(f"Side    : {side}")
        print(f"Type    : {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price   : {price}")
        print("-----------------------------\n")

        client = BinanceFuturesClient()
        order_service = OrderService(client)
        
        order_response = order_service.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        print("\n=== Order Success! ===")
        print(f"Order ID      : {order_response.get('orderId')}")
        print(f"Status        : {order_response.get('status')}")
        print(f"Executed Qty  : {order_response.get('executedQty')}")
        print(f"Average Price : {order_response.get('avgPrice')}")
        print("======================\n")
        
    except Exception as e:
        print("\n=== Order Failed ===")
        print(f"Error: {e}")
        print("Check bot.log for full details.")
        print("====================\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
