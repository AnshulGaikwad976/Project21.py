# Program to find all 2-digit prime numbers

print("Two-digit prime numbers are:")

for num in range(10, 100):
    if num > 1:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")