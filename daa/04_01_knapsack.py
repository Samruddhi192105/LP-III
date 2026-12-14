n = int(input("Enter number of items: "))
values = list(map(int, input("Enter item values: ").split()))
weights = list(map(int, input("Enter item weights: ").split()))
capacity = int(input("Enter capacity: "))

if len(values) != n or len(weights) != n:
    raise ValueError("Enter exactly n values and n weights.")

dp = [[0] * (capacity + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(capacity + 1):
        dp[i][w] = dp[i - 1][w]
        if weights[i - 1] <= w:
            dp[i][w] = max(
                dp[i][w],
                values[i - 1] + dp[i - 1][w - weights[i - 1]]
            )

print("Maximum value:", dp[n][capacity])
