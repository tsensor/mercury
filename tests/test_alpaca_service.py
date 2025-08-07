import pytest
from unittest.mock import MagicMock
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend import alpaca_service
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest, LimitOrderRequest, StopOrderRequest, GetOrdersRequest

@pytest.fixture
def mock_trading_client(mocker):
    """Fixture to mock the TradingClient."""
    mock_client = MagicMock(spec=TradingClient)
    mocker.patch('backend.alpaca_service.get_trading_client', return_value=mock_client)
    return mock_client

def test_get_account_info(mock_trading_client):
    alpaca_service.get_account_info()
    mock_trading_client.get_account.assert_called_once()

def test_submit_market_order(mock_trading_client):
    symbol = "AAPL"
    qty = 10
    side = "buy"
    alpaca_service.submit_market_order(symbol, qty, side)

    mock_trading_client.submit_order.assert_called_once()

    # Get the actual call arguments
    call_args = mock_trading_client.submit_order.call_args[1]

    # Check if the order_data argument is a MarketOrderRequest
    assert isinstance(call_args['order_data'], MarketOrderRequest)

    # Check the attributes of the MarketOrderRequest
    assert call_args['order_data'].symbol == symbol
    assert call_args['order_data'].qty == qty
    assert call_args['order_data'].side == side

def test_submit_limit_order(mock_trading_client):
    symbol = "GOOG"
    qty = 5
    side = "sell"
    limit_price = 1500.00
    alpaca_service.submit_limit_order(symbol, qty, side, limit_price)

    mock_trading_client.submit_order.assert_called_once()
    call_args = mock_trading_client.submit_order.call_args[1]

    assert isinstance(call_args['order_data'], LimitOrderRequest)
    assert call_args['order_data'].symbol == symbol
    assert call_args['order_data'].qty == qty
    assert call_args['order_data'].side == side
    assert call_args['order_data'].limit_price == limit_price

def test_submit_stop_loss_order(mock_trading_client):
    symbol = "TSLA"
    qty = 20
    side = "buy"
    stop_price = 200.00
    alpaca_service.submit_stop_loss_order(symbol, qty, side, stop_price)

    mock_trading_client.submit_order.assert_called_once()
    call_args = mock_trading_client.submit_order.call_args[1]

    assert isinstance(call_args['order_data'], StopOrderRequest)
    assert call_args['order_data'].symbol == symbol
    assert call_args['order_data'].qty == qty
    assert call_args['order_data'].side == side
    assert call_args['order_data'].stop_price == stop_price

def test_get_orders(mock_trading_client):
    alpaca_service.get_orders()
    mock_trading_client.get_orders.assert_called_once()
    call_args = mock_trading_client.get_orders.call_args[1]

    assert isinstance(call_args['filter'], GetOrdersRequest)
    assert call_args['filter'].status == 'all'
    assert call_args['filter'].limit == 20
    assert call_args['filter'].nested == True
