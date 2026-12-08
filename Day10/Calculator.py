from art import logo
print(logo)

def add(n1, n2):
    return n1 + n2

def subt(n1, n2):
    return n1 - n2

def multi(n1, n2):
    return n1 * n2

def divi(n1, n2):
    return n1 / n2

def callmain():
    n1= int(input("whats the first number?"))
    n2= int(input("whats the second number?"))
    op = input("what is operator? + , - , *, /")


    if op == "+":
        return add(n1, n2)

    elif op == "-":
        return subt(n1,n2)

    elif op == "*":
        return multi(n1,n2)

    elif op == "/":
        return divi(n1,n2)

output = callmain()
print(output)


# while choice_input == "y":
#     choice_input = input(f"Do you want to continue with the current output",output ,"or do you want to start from fresh? y/n\n")



