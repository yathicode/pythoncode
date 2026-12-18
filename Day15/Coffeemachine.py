print("COFFEE MACHINE")

MACHINE = "on"
espresso = {"water": 50, "milk": 0, "coffee": 18, "cost": 1.5}
latte = {"water": 200, "milk": 150, "coffee": 24, "cost": 2.5}
cappuccino = {"water": 50, "milk": 0, "coffee": 18, "cost": 1.5}
resources = {"water": 300, "milk": 200, "coffee": 100, "cost": 0}

while MACHINE == "on":


    choice = input("Hey! What do you want to Drink ? Please choose a choice: espresso/latte/cappuccino   \n").strip().lower()
    if choice !="latte" and  choice !="cappuccino" and choice!="espresso" :
        print("please try again, thats not a valid choice")




    def transaction(choice, espresso, latte, cappuccino):
        coin_quarters = int(input("please enter number of quarters coins: "))
        coin_dimes = int(input("please enter number of dimes coins: "))
        coin_nickles = int(input("please enter number of nickles coins: "))
        coin_pennies = int(input("please enter number of pennies coins: "))
        before_resources = resources.copy()
        total_amount = coin_quarters*0.25 + coin_dimes*0.10 + coin_nickles*0.05 + coin_pennies*0.01
        print(total_amount)
        if choice == "espresso":
            if total_amount >= espresso["cost"]:
                transaction_status = "success"
                resources["cost"] += espresso["cost"]
                print("Please collect change of : ",total_amount-espresso["cost"])
                return transaction_status , before_resources, resources
            else :
                print("Sorry!! You don't have enough money")
                return "failed", before_resources, resources
        elif choice == "latte":
            if total_amount >= latte["cost"]:
                transaction_status = "success"
                resources["cost"] += latte["cost"]
                print("Please collect change of : ",  total_amount-latte["cost"] )
                return transaction_status , before_resources, resources
            else :
                print("Sorry!! You don't have enough money")
                return "failed", before_resources, resources
        elif choice == "cappuccino":
            if total_amount >= cappuccino["cost"]:
                transaction_status = "success"
                resources["cost"] += cappuccino["cost"]
                change = round(float(total_amount-cappuccino["cost"]),2)
                print("Please collect change of : ",  change )
                return transaction_status , before_resources, resources
            else:
                print("Sorry!! You don't have enough money,refunding the money inserted")
                return "failed", before_resources, resources




    def check_resources(choice, espresso, latte, cappuccino,resources):
        if choice == "espresso":
            if resources["water"] >= espresso["water"] and resources["milk"] >= espresso["milk"] and resources["coffee"] >= espresso["coffee"]:
                resource_status = "success"
                return resource_status
            else:
                return "failed"
        if choice == "latte":
            if resources["water"] >= latte["water"] and resources["milk"] >= latte["milk"] and resources["coffee"] >= latte["coffee"]:
                resource_status = "success"
                return resource_status
            else :
                return "failed"
        if choice == "cappuccino":
            if resources["water"] >= cappuccino["water"] and resources["milk"] >= cappuccino["milk"] and resources["coffee"] >= cappuccino["coffee"]:
                resource_status = "success"
                return resource_status
            else:
                return "failed"




    def issue_receipt(choice, espresso, latte, cappuccino, before_resources, resources):
        print("report before purchasing", choice)
        print(f"Water: " ,before_resources["water"])
        print(f"Milk: ", before_resources["milk"])
        print(f"Coffee: " ,before_resources["coffee"])
        print(f"Money: " ,before_resources["cost"])
        print("report after purchasing", choice)

        if choice == "espresso":
            print(f"Water: " ,before_resources ["water"] - espresso["water"])
            print(f"Milk: ",before_resources ["milk"] - espresso["milk"])
            print(f"Coffee: " ,before_resources ["coffee"] - espresso["coffee"])
            print(f"Money: " , resources ["cost"])
        if choice == "latte":
            print(f"Water: " ,before_resources["water"] - latte["water"])
            print(f"Milk: ",before_resources["milk"] - latte["milk"])
            print(f"Coffee: " ,before_resources["coffee"] - latte["coffee"])
            print(f"Money: " ,resources["cost"])
        if choice == "cappuccino":
            print(f"Water: " ,before_resources["water"] - cappuccino["water"])
            print(f"Milk: ",before_resources["milk"] - cappuccino["milk"])
            print(f"Coffee: " ,before_resources["coffee"] - cappuccino["coffee"])
            print(f"Money: " ,resources["cost"])



    def prepare_drink(choice, espresso, latte, cappuccino, resources):

        if choice == "espresso":
            resources ["water"] -= espresso["water"]
            resources ["milk"] -= espresso["milk"]
            resources ["coffee"] -= espresso["coffee"]
            return resources
        if choice == "latte":
            resources ["water"] -= latte["water"]
            resources ["milk"] -= latte["milk"]
            resources ["coffee"] -= latte["coffee"]
            return resources
        if choice == "cappuccino":
            resources["water"] -= cappuccino["water"]
            resources["milk"] -= cappuccino["milk"]
            resources["coffee"] -= cappuccino["coffee"]
            return resources


    resource_status = check_resources(choice, espresso, latte, cappuccino, resources)
    print("resource status is: ", resource_status)

    if(resource_status == "success"):
        transaction_status, before_resources, resources = transaction(choice, espresso, latte, cappuccino)
        print("Transaction Status: ", transaction_status)
        if transaction_status == "failed":
            break

        if (transaction_status == "success" ):
            print("Preparing Drink:" + choice + "  Please wait...................")
            print("________________LOADING__________________________________________")
            resources = prepare_drink(choice, espresso, latte, cappuccino, resources)
            print("You drink is READY!!")
            issue_receipt(choice, espresso, latte, cappuccino, before_resources, resources)

    else:
        print("Sorry!! Machine is out of resources , please try later")
        break