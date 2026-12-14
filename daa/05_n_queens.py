def solve_n_queens(n, first_col=0):
    board = [["."] * n for _ in range(n)]
    board[0][first_col] = "Q"
    cols = {first_col}
    diag1 = {0 - first_col}
    diag2 = {0 + first_col}

    def place(row):
        if row == n:
            return True
        for col in range(n):
            if col not in cols and row - col not in diag1 and row + col not in diag2:
                board[row][col] = "Q"
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)
                if place(row + 1):
                    return True
                board[row][col] = "."
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)
        return False

    return board if place(1) else None


n = int(input("Enter N (usually 4 or greater): "))
first_col = int(input("Enter column for first queen (0 to N-1): "))
if n < 1 or not 0 <= first_col < n:
    print("Invalid input.")
else:
    answer = solve_n_queens(n, first_col)
    if answer:
        for row in answer:
            print(" ".join(row))
    else:
        print("No solution for this first-queen position.")
