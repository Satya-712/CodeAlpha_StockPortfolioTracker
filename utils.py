import os
import time
import sys
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Color variables for standardizing UI
GREEN = Fore.GREEN + Style.BRIGHT
RED = Fore.RED + Style.BRIGHT
YELLOW = Fore.YELLOW + Style.BRIGHT
BLUE = Fore.CYAN + Style.BRIGHT
RESET = Style.RESET_ALL

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_banner():
    """Displays a professional ASCII banner."""
    banner = f"""{BLUE}
============================================================
   ____  _             _      ____            _    __       
  / ___|| |_ ___   ___| | __ |  _ \ ___  _ __| |_ / _| ___  
  \___ \| __/ _ \ / __| |/ / | |_) / _ \| '__| __| |_ / _ \ 
   ___) | || (_) | (__|   <  |  __/ (_) | |  | |_|  _| (_) |
  |____/ \__\___/ \___|_|\_\ |_|   \___/|_|   \__|_|  \___/ 
                     TRACKER v1.0
============================================================
{RESET}"""
    print(banner)

def loading_animation(task_name="Loading"):
    """Displays a professional loading animation."""
    print(f"{YELLOW}{task_name} ", end="")
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="")
        sys.stdout.flush()
    print(f" Done!{RESET}\n")
    time.sleep(0.3)

def get_valid_integer(prompt):
    """Continuously prompts user until a valid positive integer is provided."""
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print(f"{RED}Error: Value cannot be negative. Try again.{RESET}")
                continue
            return value
        except ValueError:
            print(f"{RED}Error: Invalid input. Please enter a whole number.{RESET}")