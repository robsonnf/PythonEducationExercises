# prime_numbers.py

def is_prime(num):
    """Check if a number is prime."""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

# Find all primes from 1 to 250
primes = [n for n in range(1, 251) if is_prime(n)]

# Display primes on the console
print("Prime numbers between 1 and 250:")
print(primes)

# Save results to results.txt
with open("results.txt", "w") as file:
    file.write("Prime numbers between 1 and 250:\n")
    file.write(", ".join(map(str, primes)))

print("\nResults saved to results.txt")
