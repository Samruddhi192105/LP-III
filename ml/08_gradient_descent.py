# Minimize y = (x + 3)^2 using gradient descent.
x = 2.0
learning_rate = 0.1
iterations = 100

for i in range(iterations):
    gradient = 2 * (x + 3)
    x = x - learning_rate * gradient

print("Minimum x:", round(x, 6))
print("Minimum y:", round((x + 3) ** 2, 10))
