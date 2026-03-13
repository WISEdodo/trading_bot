import argparse
import os
import sys
from dotenv import load_dotenv

# Optional: rich for pretty terminal output
try:
    from rich.console import Console
    from rich.table import Table
    console = Console()
except ImportError:
    console = None

from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import ValidationError
from bot.logging_config import logger

def display_response(response: dict, success: bool, message: str = ""):
    """Helper to print a nice summary to the terminal."""
    if console:
        if success:
            console.print(f"[bold green]Success![/bold green] {message}")
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("Order ID")
            table.add_column("Symbol")
            table.add_column("Side")
            table.add_column("Status")
            table.add_column("Executed Qty")
            
            table.add_row(
                str(response.get("orderId", "N/A")),
                response.get("symbol", "N/A"),
                response.get("side", "N/A"),
                response.get("status", "N/A"),
                str(response.get("executedQty", "0"))
            )
            console.print(table)
        else:
            console.print(f"[bold red]Failed![/bold red] {message}")
    else:
        # Fallback if `rich` is not installed
        status = "Success!" if success else "Failed!"
        print(f"{status} {message}")
        if success:
            print(f"Order ID: {response.get('orderId')}, Status: {response.get('status')}")


def main():
    # 1. Load environment variables from .env
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        logger.error("Missing API credentials. Please check your .env file.")
        if console:
            console.print("[bold red]Error:[/bold red] Missing BINANCE_API_KEY or BINANCE_API_SECRET in .env file.")
        sys.exit(1)

    # 2. Set up the argument parser
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("symbol", type=str, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("side", type=str, choices=["BUY", "SELL"], help="Order side (BUY or SELL)")
    parser.add_argument("type", type=str, choices=["MARKET", "LIMIT", "STOP"], help="Order type")
    parser.add_argument("quantity", type=float, help="Quantity to trade")
    
    # Optional arguments for LIMIT and STOP orders
    parser.add_argument("--price", type=float, help="Price (required for LIMIT or STOP orders)")
    
    args = parser.parse_args()

    # 3. Initialize the Client
    client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret, testnet=True)

    # 4. Attempt to place the order
    try:
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.price  # using the same --price argument for simplicity
        )
        display_response(response, True, "Order successfully accepted by Binance!")
        
    except ValidationError as ve:
        display_response({}, False, str(ve))
        sys.exit(1)
    except Exception as e:
        display_response({}, False, str(e))
        sys.exit(1)

if __name__ == "__main__":
    main()
