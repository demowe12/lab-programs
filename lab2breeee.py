# Function to calculate factorial
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

# Input values
n = int(input("Enter value of N: "))
r = int(input("Enter value of R: "))

# Calculate binomial coefficient
bc = factorial(n) / (factorial(r) * factorial(n - r))

# Display results
print("\nFactorial of", n, "=", factorial(n))
print("Factorial of", r, "=", factorial(r))
print("Binomial Coefficient =", int(bc))