def is_prime(num):
    if num == 2:
        return True
    elif num == 1:
        return False
    for i in range (2,num):
            prime= num % i
            if prime == 0:
                return False
    return True

prime = is_prime(1)
print(prime)