#Aim: Place N queens on an N × N chessboard such that no two queens attack each other.

def print_board(board, n):
    for i in range(n):
        for j in range(n):
            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def is_safe(board, row, col):
    for i in range(row):
        # Check same column
        if board[i] == col:
            return False

        # Check diagonals
        if abs(board[i] - col) == abs(i - row):
            return False

    return True


def solve_nqueen(board, row, n):
    if row == n:
        print_board(board, n)
        return True

    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col

            if solve_nqueen(board, row + 1, n):
                return True

            board[row] = -1  # Backtracking

    return False


n = int(input("Enter number of queens: "))
board = [-1] * n

if not solve_nqueen(board, 0, n):
    print("No solution exists")
