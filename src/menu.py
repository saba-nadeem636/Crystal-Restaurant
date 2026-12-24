
import json
from pathlib import Path

# Menu file ka path
MENU_FILE = Path(__file__).parent.parent / "data" / "menu.json"

def load_menu():
    with open(MENU_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def display_menu():
    menu = load_menu()

    print(f"\nWelcome to {menu['restaurant_name']}!")

    for category, items in menu["categories"].items():
        print(f"\n--- {category} ---")

        for item in items:
            print(f"{item['name']} - Rs. {item['price']}")

if __name__ == "__main__":
    display_menu()
