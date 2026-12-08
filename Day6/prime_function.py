num = int(input("please enter a number: \n"))

def primenum(n):
    q= ''
    if n == 1:
        print("the number is prime")
    elif (n<0):
        print("please enter a positive integer")
    else:
        for i in range(2,num):
            if (n % i) == 0:
                print("the number is not prime")
                return
        print("the number is prime")



primenum(num)


