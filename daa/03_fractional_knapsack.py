n = int(input("Enter number of items: "))
items = []
for i in range(n):
    value, weight = map(float, input(f"Enter value and weight of item {i + 1}: ").split())
    if weight <= 0:
        raise ValueError("Weight must be positive.")
    items.append((value / weight, value, weight))

capacity = float(input("Enter knapsack capacity: "))
items.sort(reverse=True)

total = 0.0
for ratio, value, weight in items:
    if capacity <= 0:
        break
    take = min(weight, capacity)
    total += take * ratio
    capacity -= take

print("Maximum value:", round(total, 2))
