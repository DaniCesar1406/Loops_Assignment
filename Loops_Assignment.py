def print_menu():
    print("\nTaco Palace Menu")
    print("1. Taco")
    print("2. Burrito")
    print("3. Nachos")
    print("4. Soft Drink")
    print("5. Quit")


def get_price(selection):
    if selection == 1:
        return 4.95
    elif selection == 2:
        return 6.50
    elif selection == 3:
        return 5.25
    elif selection == 4:
        return 2.50


print("Welcome to Taco Palace, please view the menu below and enter the number that represents your selection.")

menu = ["Taco", "Burrito", "Nachos", "Soft Drink"]
order = []
total = 0
selection = 0

while selection != 5:
    print_menu()
    selection = int(input("Enter your selection: "))

    if selection >= 1 and selection <= 4:
        item = menu[selection - 1]
        print("You have selected", item)
        total = total + get_price(selection)
        order.append(item)

    elif selection != 5:
        print("Invalid selection. Please try again.")

print("\nYou ordered:")

for item in order:
    print(item)

print(f"Your total is ${total:.2f}")