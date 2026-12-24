
menu = {
    "Fast Food": {
        "Zinger Burger": 550,
        "Chicken Burger": 400,
        "Pizza": 1200,
        "Fries": 250
    },

    "Chinese": {
        "Chicken Chow Mein": 650,
        "Chicken Manchurian": 850,
        "Fried Rice": 500
    },

    "Desi Food": {
        "Chicken Biryani": 350,
        "Chicken Karahi": 1400,
        "Chicken Pulao": 400
    },

    "Starters": {
        "Chicken Nuggets": 450,
        "Chicken Wings": 600,
        "Spring Rolls": 300
    }
}


def show_menu():
    print("\n===== CRYSTAL RESTAURANT =====")

    for category, items in menu.items():
        print(f"\n--- {category} ---")

        for item, price in items.items():
            print(f"{item}: Rs. {price}")


if __name__ == "__main__":
    show_menu()
