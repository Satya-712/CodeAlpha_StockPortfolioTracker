"""
Main execution point for the CodeAlpha Stock Portfolio Tracker.
Follows clean architecture by utilizing separate modules.
"""

from utils import clear_screen, display_banner, loading_animation, get_valid_integer
from utils import GREEN, RED, YELLOW, BLUE, RESET
from portfolio import Portfolio
from stocks import STOCK_DATA
from tabulate import tabulate
from file_handler import save_report

def main_menu():
    clear_screen()
    display_banner()
    
    investor_name = input(f"{YELLOW}Enter Investor Name to initialize portfolio: {RESET}").strip()
    if not investor_name:
        investor_name = "Guest User"
        
    my_portfolio = Portfolio(investor_name)
    loading_animation("Initializing Secure Portfolio")

    while True:
        print(f"\n{BLUE}================================={RESET}")
        print(f"{GREEN}     STOCK PORTFOLIO TRACKER     {RESET}")
        print(f"{BLUE}================================={RESET}")
        print("1. View Available Stocks")
        print("2. Buy Stocks")
        print("3. Sell / Remove Stocks")
        print("4. View Portfolio & Metrics")
        print("5. View Transaction History")
        print("6. Save Report (TXT/CSV)")
        print("7. Exit")
        print(f"{BLUE}================================={RESET}")
        
        choice = input(f"{YELLOW}Select an option (1-7): {RESET}")

        if choice == '1':
            clear_screen()
            print(f"\n{BLUE}--- AVAILABLE STOCKS ---{RESET}")
            table_data = [[sym, data["name"], f"${data['price']}"] for sym, data in STOCK_DATA.items()]
            print(tabulate(table_data, headers=["Symbol", "Company Name", "Price"], tablefmt="simple"))
        
        elif choice == '2':
            symbol = input(f"\n{YELLOW}Enter Stock Symbol to Buy: {RESET}").strip().upper()
            qty = get_valid_integer(f"{YELLOW}Enter Quantity: {RESET}")
            success, msg = my_portfolio.buy_stock(symbol, qty)
            if success:
                print(f"{GREEN}{msg}{RESET}")
            else:
                print(f"{RED}{msg}{RESET}")
                
        elif choice == '3':
            symbol = input(f"\n{YELLOW}Enter Stock Symbol to Sell: {RESET}").strip().upper()
            qty = get_valid_integer(f"{YELLOW}Enter Quantity: {RESET}")
            success, msg = my_portfolio.remove_stock(symbol, qty)
            if success:
                print(f"{GREEN}{msg}{RESET}")
            else:
                print(f"{RED}{msg}{RESET}")

        elif choice == '4':
            clear_screen()
            my_portfolio.display_portfolio()
            
        elif choice == '5':
            clear_screen()
            print(f"\n{BLUE}--- TRANSACTION HISTORY ---{RESET}")
            if not my_portfolio.transaction_history:
                print(f"{RED}No transactions recorded yet.{RESET}")
            else:
                headers = ["Date", "Type", "Symbol", "Quantity", "Price", "Total Tx Value"]
                tx_data = [
                    [tx["date"], tx["type"], tx["symbol"], tx["quantity"], f"${tx['price']}", f"${tx['total']}"]
                    for tx in my_portfolio.transaction_history
                ]
                print(tabulate(tx_data, headers=headers, tablefmt="github"))

        elif choice == '6':
            print(f"\n{YELLOW}Select Format:{RESET}")
            print("1. TXT Document")
            print("2. CSV Spreadsheet")
            print("3. Both")
            fmt = input(f"{YELLOW}Choice (1/2/3): {RESET}")
            if fmt in ['1', '2', '3']:
                save_report(my_portfolio, fmt)
            else:
                print(f"{RED}Invalid choice.{RESET}")

        elif choice == '7':
            print(f"{GREEN}\nThank you for using the Stock Portfolio Tracker. Goodbye!{RESET}")
            break
            
        else:
            print(f"{RED}Invalid option. Please try again.{RESET}")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n{RED}Program terminated by user.{RESET}")
        