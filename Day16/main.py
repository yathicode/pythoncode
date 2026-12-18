from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
cm= CoffeeMaker()
mm = MoneyMachine()
menu.get_items()
choice=input(f"input your choice:latte/espresso/cappuccino\n")
drink= menu.find_drink(choice)
cm.report()
resources= cm.is_resource_sufficient(drink)
payment = mm.make_payment(drink.cost)
if (resources==True and payment==True):
    cm.make_coffee(drink)
else:
    print("Sorry!")
