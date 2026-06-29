import os
import csv
import datetime
from tabulate import tabulate
from utils import GREEN, RED, YELLOW, BLUE, RESET

# Ensure reports directory exists
REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def save_report(portfolio, format_choice):
    """Saves portfolio report to TXT, CSV, or both."""
    holdings, metrics = portfolio.get_portfolio_summary()
    
    if not holdings:
        print(f"{RED}Cannot save report. Portfolio is empty.{RESET}")
        return

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    base_filename = os.path.join(REPORTS_DIR, f"portfolio_{portfolio.portfolio_id}_{timestamp}")

    if format_choice in ['1', '3']:  # TXT or Both
        _save_txt(portfolio, holdings, metrics, base_filename + ".txt")
    
    if format_choice in ['2', '3']:  # CSV or Both
        _save_csv(portfolio, holdings, metrics, base_filename + ".csv")

def _save_txt(portfolio, holdings, metrics, filepath):
    headers = ["Symbol", "Company Name", "Price", "Quantity", "Total Value"]
    
    with open(filepath, 'w') as f:
        f.write("="*50 + "\n")
        f.write("             STOCK PORTFOLIO REPORT\n")
        f.write("="*50 + "\n")
        f.write(f"Investor Name: {portfolio.investor_name}\n")
        f.write(f"Portfolio ID:  {portfolio.portfolio_id}\n")
        f.write(f"Date & Time:   {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write(tabulate(holdings, headers=headers, tablefmt="grid") + "\n\n")
        
        f.write(f"Total Portfolio Value: ${metrics['total_value']:,.2f}\n")
        f.write(f"Unique Stocks Owned:   {metrics['num_stocks']}\n")
        f.write(f"Average Investment:    ${metrics['avg_investment']:,.2f}\n")
        f.write(f"Highest Investment:    ${metrics['max_investment']:,.2f}\n")
        f.write(f"Lowest Investment:     ${metrics['min_investment']:,.2f}\n")
        f.write("="*50 + "\n")
        
    print(f"{GREEN}TXT report saved successfully: {filepath}{RESET}")

def _save_csv(portfolio, holdings, metrics, filepath):
    headers = ["Symbol", "Company Name", "Price", "Quantity", "Total Value"]
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Investor Name", portfolio.investor_name, "Portfolio ID", portfolio.portfolio_id])
        writer.writerow(["Date", datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
        writer.writerow([])
        writer.writerow(headers)
        writer.writerows(holdings)
        writer.writerow([])
        writer.writerow(["Total Portfolio Value", metrics['total_value']])
        writer.writerow(["Unique Stocks", metrics['num_stocks']])
        
    print(f"{GREEN}CSV report saved successfully: {filepath}{RESET}")