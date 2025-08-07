from flask import Flask, render_template, request, redirect, url_for
from . import alpaca_service

app = Flask(__name__, template_folder='../frontend/templates')

@app.route('/')
def index():
    try:
        account_info = alpaca_service.get_account_info()
        orders = alpaca_service.get_orders()
    except Exception as e:
        # Handle cases where API keys are not set or invalid
        account_info = {"error": str(e)}
        orders = []
    return render_template('index.html', account_info=account_info, orders=orders)

from . import nlp

@app.route('/trade', methods=['POST'])
def trade():
    trade_command = request.form.get('trade_command')

    try:
        trade_params = nlp.parse_trade_command(trade_command)

        if trade_params['order_type'] == 'market':
            alpaca_service.submit_market_order(
                trade_params['symbol'],
                trade_params['qty'],
                trade_params['side']
            )
        elif trade_params['order_type'] == 'limit':
            alpaca_service.submit_limit_order(
                trade_params['symbol'],
                trade_params['qty'],
                trade_params['side'],
                trade_params['limit_price']
            )
        elif trade_params['order_type'] == 'stop':
            alpaca_service.submit_stop_loss_order(
                trade_params['symbol'],
                trade_params['qty'],
                trade_params['side'],
                trade_params['stop_price']
            )

    except Exception as e:
        # You can flash a message to the user with the error
        # For now, we'll just print it to the console
        print(f"Error processing trade command: {e}")

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
