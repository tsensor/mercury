import re

def parse_trade_command(command):
    """
    Parses a trade command to extract action, quantity, symbol, and order type.

    This is a very basic implementation and can be improved.
    """

    command_lower = command.lower()

    # Action
    if 'buy' in command_lower:
        side = 'buy'
    elif 'sell' in command_lower:
        side = 'sell'
    else:
        raise ValueError("Could not determine action (buy/sell).")

    # Quantity
    numbers = re.findall(r'\d+\.?\d*', command)
    if not numbers:
        raise ValueError("Could not find quantity.")
    qty = float(numbers[0])

    # Symbol
    symbols = re.findall(r'\b[A-Z]{1,5}\b', command)
    if not symbols:
        raise ValueError("Could not find ticker symbol.")
    potential_symbols = [s for s in symbols if len(s) > 1 or s in ['A', 'C', 'F', 'G', 'K', 'T', 'X']]
    if not potential_symbols:
        raise ValueError("Could not find a valid ticker symbol.")
    symbol = potential_symbols[0]

    # Order Type
    order_type = 'market'
    limit_price = None
    stop_price = None

    if 'limit' in command_lower:
        order_type = 'limit'
        # find the price after the word "limit"
        match = re.search(r'limit\s*at\s*\$?(\d+\.?\d*)', command_lower)
        if not match:
             match = re.search(r'limit\s*\$?(\d+\.?\d*)', command_lower)
        if match:
            limit_price = float(match.group(1))
        else:
            raise ValueError("Could not find limit price.")

    if 'stop' in command_lower:
        order_type = 'stop'
        # find the price after the word "stop"
        match = re.search(r'stop\s*at\s*\$?(\d+\.?\d*)', command_lower)
        if not match:
            match = re.search(r'stop\s*\$?(\d+\.?\d*)', command_lower)
        if match:
            stop_price = float(match.group(1))
        else:
            raise ValueError("Could not find stop price.")

    return {
        'side': side,
        'qty': qty,
        'symbol': symbol,
        'order_type': order_type,
        'limit_price': limit_price,
        'stop_price': stop_price
    }
