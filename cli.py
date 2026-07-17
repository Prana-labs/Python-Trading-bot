import argparse
import sys
from dotenv import load_dotenv
from bot.orders import place_new_order
from bot.validators import ValidationError
from bot.logging_config import logger

def main():
    # Load environment variables from .env file if present
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="Simplified Trading Bot for Binance Futures Testnet (USDT-M)"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side (BUY or SELL)")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "market", "limit"], help="Order type (MARKET or LIMIT)")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT orders)")
    parser.add_argument("--mock", action="store_true", help="Run in mock/dry-run mode without real API credentials")

    args = parser.parse_args()

    # Normalize inputs
    side = args.side.upper()
    order_type = args.type.upper()

    print("\n" + "=" * 50)
    print("           BINANCE FUTURES TRADING BOT")
    print("=" * 50)
    print("ORDER REQUEST SUMMARY:")
    print(f"  Symbol:    {args.symbol.upper()}")
    print(f"  Side:      {side}")
    print(f"  Type:      {order_type}")
    print(f"  Quantity:  {args.quantity}")
    if order_type == "LIMIT":
        print(f"  Price:     {args.price}")
    print(f"  Mode:      {'MOCK / DRY-RUN' if args.mock else 'LIVE TESTNET'}")
    print("-" * 50)

    try:
        validated_inputs, response = place_new_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price,
            mock=args.mock
        )

        print("\nORDER RESPONSE DETAILS:")
        print(f"  Order ID:     {response.get('orderId')}")
        print(f"  Status:       {response.get('status')}")
        print(f"  Executed Qty: {response.get('executedQty')}")
        
        # For Binance Futures, avgPrice is usually returned as avgPrice or price
        avg_price = response.get("avgPrice") or response.get("price")
        if avg_price and float(avg_price) > 0:
            print(f"  Avg Price:    {avg_price}")
        else:
            print(f"  Avg Price:    N/A")
            
        print("-" * 50)
        print(" STATUS: SUCCESS - Order placed successfully!")
        print("=" * 50 + "\n")

    except ValidationError as ve:
        print(f"\n ERROR: Input Validation Failed: {ve}", file=sys.stderr)
        print("=" * 50 + "\n", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n ERROR: Order execution failed: {e}", file=sys.stderr)
        print("=" * 50 + "\n", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
