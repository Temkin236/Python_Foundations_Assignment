# level2_fibonacci.py
# Generate Fibonacci sequence

def fibonacci(n):
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

n_terms = int(input("Enter number of terms: "))
print(f"Fibonacci sequence ({n_terms} terms): {fibonacci(n_terms)}")