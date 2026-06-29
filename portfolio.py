import uuid
import datetime
from stocks import STOCK_DATA
from tabulate import tabulate
from utils import GREEN, RED, YELLOW, BLUE, RESET

class Portfolio:
    """Class to manage the user's stock portfolio."""

    def __init__(self, investor_name):
        self.portfolio_id = str(uuid.uuid4())[:8].upper()
        self.investor_name = investor_name
        self.holdings = {}  # Format: {"AAPL": quantity, "MSFT": quantity}
        self.transaction_history = []
        self.created_at = datetime.datetime.now()

    def search_stock(self, keyword):
        """Searches for a stock by symbol or name."""
        keyword = keyword.upper()
        results = []
        for symbol, data in STOCK_DATA.items():
            if keyword in symbol or keyword in data["name"].upper():
                results.append([symbol, data["name"], f"${data['price']}"])
        return results

    def buy_stock(self, symbol, quantity):
        """Adds a stock to the portfolio."""
        if symbol not in STOCK_DATA:
            return False, "Stock symbol not found."
        if quantity <= 0:
            return False, "Quantity must be greater than zero."

        self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
        self._record_transaction("BUY", symbol, quantity, STOCK_DATA[symbol]["price"])
        return True, f"Successfully bought {quantity} shares of {symbol}."

    def remove_stock(self, symbol, quantity):
        """Removes or reduces a stock holding."""
        if symbol not in self.holdings:
            return False, "You do not own this stock."
        if quantity <= 0 or quantity > self.holdings[symbol]:
            return False, "Invalid quantity to remove."

        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
            
        self._record_transaction("SELL", symbol, quantity, STOCK_DATA[symbol]["price"])
        return True, f"Successfully sold {quantity} shares of {symbol}."

    def _record_transaction(self, tx_type, symbol, quantity, price):
        """Internal method to record actions."""
        self.transaction_history.append({
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": tx_type,
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "total": quantity * price
        })

    def get_portfolio_summary(self):
        """Calculates and returns portfolio metrics."""
        total_value = 0
        investments = []
        detailed_holdings = []

        for symbol, qty in self.holdings.items():
            price = STOCK_DATA[symbol]["price"]
            name = STOCK_DATA[symbol]["name"]
            value = price * qty
            
            investments.append(value)
            total_value += value
            detailed_holdings.append([symbol, name, f"${price}", qty, f"${value:,.2f}"])

        num_stocks = len(self.holdings)
        avg_investment = (total_value / num_stocks) if num_stocks > 0 else 0
        max_investment = max(investments) if investments else 0
        min_investment = min(investments) if investments else 0

        summary_metrics = {
            "total_value": total_value,
            "num_stocks": num_stocks,
            "avg_investment": avg_investment,
            "max_investment": max_investment,
            "min_investment": min_investment,
        }

        return detailed_holdings, summary_metrics

    def display_portfolio(self):
        """Prints the portfolio to the console in a tabulated format."""
        holdings, metrics = self.get_portfolio_summary()
        
        print(f"\n{BLUE}--- PORTFOLIO SUMMARY ---{RESET}")
        print(f"{YELLOW}Investor:{RESET} {self.investor_name} | {YELLOW}ID:{RESET} {self.portfolio_id}")
        print(f"{YELLOW}Date:{RESET} {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        if not holdings:
            print(f"{RED}\nYour portfolio is currently empty.{RESET}")
            return False

        headers = ["Symbol", "Company Name", "Price", "Quantity", "Total Value"]
        print("\n" + tabulate(holdings, headers=headers, tablefmt="fancy_grid"))

        print(f"\n{GREEN}Total Portfolio Value:{RESET} ${metrics['total_value']:,.2f}")
        print(f"{BLUE}Unique Stocks Owned:{RESET} {metrics['num_stocks']}")
        print(f"{BLUE}Average Investment:{RESET} ${metrics['avg_investment']:,.2f}")
        print(f"{GREEN}Highest Investment:{RESET} ${metrics['max_investment']:,.2f}")
        print(f"{RED}Lowest Investment:{RESET} ${metrics['min_investment']:,.2f}\n")
        return True