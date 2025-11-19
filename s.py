from ingriedieants import MENU,resources

print('Write report to see the report or off to turn the matchine off')
print("\n"*2)

def is_resource_sufficient(order_ingredients):
    """Retuens True if order is made, returns False if ingredieants are insufficient"""
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Sorry There isn't enough {item}")
            return False
    return True


def prosses_coins():
    """"Returns The total calculated from coins inserted."""
    print("Please insert coins.")
    total = 0
    total += int(input("how many quarters?: ")) * 0.25
    total += int(input("how many dimes?: ")) * 0.1
    total += int(input("how many nickles?: ")) * 0.05
    total += int(input("how many pennies?: ")) * 0.01
    return total

def is_transaction_succefull(money_received, drink_cost):
    """Returns True when payment is accepted, returns False when payment is not accepted"""
    if money_received > drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f'Here is the ${change} change')
        print(f'Enjoy Your {choice}')
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry That's not enough money. Money refounded.")

profit = 0
is_on = True
while is_on:
    choice = input("What would You like? (espresso/latte/cappuccino):  ")

    if choice == "off":
        print("The matchine has been Turned off")
        is_on = False
    elif choice == 'report':
        for keys, values in resources.items():
            print(f'{keys}: {values}')
        print(f'profit: ${profit}')
    else:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
          payment = prosses_coins()
          is_transaction_succefull(payment, drink["cost"])
  
