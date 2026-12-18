MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}
profit=0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def is_resource_sufficient(order_ingredients):
    """Return True when order can be made,return false otherwise"""
    for item in order_ingredients:
        if order_ingredients[item]>=resources[item]:
            print(f"Sorry there is not enough{item}")
            return False
    return True

def process_coin():
    """Return total calculated from the coins inserted"""
    print("Please enter coins")
    total=int(input("Enter the amount of quarts: "))*0.25
    total += int(input("Enter the amount of dimes: "))*0.1
    total += int(input("Enter the amount of nickels: "))*0.05
    total += int(input("Enter the amount of pennies: "))*0.01
    return total

def is_transition_successful(money_received,drink_cost):
    """Return True when payment is accepted, false otherwise"""
    if money_received>=drink_cost:
        change=round(money_received-drink_cost,2)
        print(f"Here is ${change} in change")
        global profit
        profit+=drink_cost
        return True
    else:
        print(f"Sorry there is not enough money , money refunded bby 💸")
        return False

def make_coffee(drink_name,order_ingredients):
    """Deduct the required ingredients form the resource"""
    for item in order_ingredients:
        resources[item]-=order_ingredients[item]
    print(f"Here is your {drink_name}☕Enjoy")


should_continue=True

while should_continue:
    choice=input("What would you like? (espresso/latte/cappuccino):")
    if choice=="off":
        should_continue=False
    elif choice=="report":
        print(f"water:{resources['water']}")
        print(f"coffee:{resources['coffee']}")
        print(f"milk:{resources['milk']}")
        print(f"Money:{profit}")
    else:
        drink=MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment=process_coin()
            if is_transition_successful(payment,drink["cost"]):
                make_coffee(choice,drink["ingredients"])








