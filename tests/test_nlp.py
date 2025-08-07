import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.nlp import parse_trade_command

def test_parse_buy_market_order():
    command = "buy 10 AAPL"
    expected = {
        'side': 'buy',
        'qty': 10.0,
        'symbol': 'AAPL',
        'order_type': 'market',
        'limit_price': None,
        'stop_price': None
    }
    assert parse_trade_command(command) == expected

def test_parse_sell_market_order():
    command = "sell 5 GOOG"
    expected = {
        'side': 'sell',
        'qty': 5.0,
        'symbol': 'GOOG',
        'order_type': 'market',
        'limit_price': None,
        'stop_price': None
    }
    assert parse_trade_command(command) == expected

def test_parse_buy_limit_order():
    command = "buy 100 TSLA limit at 250.50"
    expected = {
        'side': 'buy',
        'qty': 100.0,
        'symbol': 'TSLA',
        'order_type': 'limit',
        'limit_price': 250.50,
        'stop_price': None
    }
    assert parse_trade_command(command) == expected

def test_parse_sell_limit_order_no_at():
    command = "sell 20 NVDA limit 500"
    expected = {
        'side': 'sell',
        'qty': 20.0,
        'symbol': 'NVDA',
        'order_type': 'limit',
        'limit_price': 500.0,
        'stop_price': None
    }
    assert parse_trade_command(command) == expected

def test_parse_buy_stop_loss_order():
    command = "buy 10 F stop at 12.50"
    expected = {
        'side': 'buy',
        'qty': 10.0,
        'symbol': 'F',
        'order_type': 'stop',
        'limit_price': None,
        'stop_price': 12.50
    }
    assert parse_trade_command(command) == expected

def test_parse_sell_stop_loss_order_no_at():
    command = "sell 50 C stop 45"
    expected = {
        'side': 'sell',
        'qty': 50.0,
        'symbol': 'C',
        'order_type': 'stop',
        'limit_price': None,
        'stop_price': 45.0
    }
    assert parse_trade_command(command) == expected

def test_invalid_command_no_action():
    with pytest.raises(ValueError, match="Could not determine action"):
        parse_trade_command("10 AAPL")

def test_invalid_command_no_quantity():
    with pytest.raises(ValueError, match="Could not find quantity"):
        parse_trade_command("buy AAPL")

def test_invalid_command_no_symbol():
    with pytest.raises(ValueError, match="Could not find ticker symbol"):
        parse_trade_command("buy 10")

def test_invalid_command_no_limit_price():
    with pytest.raises(ValueError, match="Could not find limit price"):
        parse_trade_command("buy 10 AAPL limit")

def test_invalid_command_no_stop_price():
    with pytest.raises(ValueError, match="Could not find stop price"):
        parse_trade_command("sell 5 GOOG stop")
