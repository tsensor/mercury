from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
from . import config

def get_trading_client():
    """Initializes and returns a TradingClient object."""
    return TradingClient(config.API_KEY, config.SECRET_KEY, paper=config.PAPER)

def get_account_info():
    """Fetches and returns account information."""
    trading_client = get_trading_client()
    return trading_client.get_account()

from alpaca.trading.requests import LimitOrderRequest, StopOrderRequest

def submit_market_order(symbol, qty, side):
    """Submits a market order."""
    trading_client = get_trading_client()
    market_order_data = MarketOrderRequest(
        symbol=symbol,
        qty=qty,
        side=side,
        time_in_force=TimeInForce.DAY
    )
    return trading_client.submit_order(order_data=market_order_data)

def submit_limit_order(symbol, qty, side, limit_price):
    """Submits a limit order."""
    trading_client = get_trading_client()
    limit_order_data = LimitOrderRequest(
        symbol=symbol,
        qty=qty,
        side=side,
        time_in_force=TimeInForce.DAY,
        limit_price=limit_price
    )
    return trading_client.submit_order(order_data=limit_order_data)

from alpaca.trading.requests import GetOrdersRequest

def submit_stop_loss_order(symbol, qty, side, stop_price):
    """Submits a stop-loss order."""
    trading_client = get_trading_client()
    stop_loss_order_data = StopOrderRequest(
        symbol=symbol,
        qty=qty,
        side=side,
        time_in_force=TimeInForce.DAY,
        stop_price=stop_price
    )
    return trading_client.submit_order(order_data=stop_loss_order_data)

def get_orders():
    """Fetches and returns a list of recent orders."""
    trading_client = get_trading_client()
    request_params = GetOrdersRequest(
        status='all',
        limit=20, # Get the last 20 orders
        nested=True  # show nested legs of bracket orders
    )
    return trading_client.get_orders(filter=request_params)
