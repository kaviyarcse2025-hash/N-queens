"""
=============================================================
             N-QUEENS PROBLEM USING BACKTRACKING
=============================================================

Objective:
    Place N queens on an N × N chessboard such that no two
    queens attack each other.

Technique:
    Backtracking

A queen can attack another queen if they are in:
    1. Same row
    2. Same column
    3. Same diagonal

Time Complexity:
    O(N!)

Space Complexity:
    O(N)

This program:
    ✓ Finds all possible solutions
    ✓ Displays all solutions for small N
    ✓ Counts solutions for larger N
    ✓ Counts backtracking operations
    ✓ Displays solutions as chessboards
=============================================================
"""


# ============================================================
# CHECK WHETHER A QUEEN CAN BE PLACED
# ============================================================

def is_safe(board, row, col):
    """
    Check whether placing a queen at (row, col) is safe.

    Parameters:
        board : Current board representation
        row   : Row where queen is to be placed
        col   : Column where queen is to be placed

    Returns:
        True  -> Queen can be safely placed
        False -> Queen cannot be placed
    """

    for previous_row in range(row):

        previous_col = board[previous_row]

        # Same column
        if previous_col == col:
            return False

        # Same diagonal
        if abs(previous_row - row) == abs(previous_col - col):
            return False

    return True


# ============================================================
# SOLVE N-QUEENS USING BACKTRACKING
# ============================================================

def solve_n_queens(n):
    """
    Find all solutions to the N-Queens problem.

    Parameters:
        n : Number of queens and board size

    Returns:
        solutions        : List of all valid solutions
        placement_count  : Number of queen placements attempted
        backtrack_count  : Number of backtracking operations
    """

    board = [-1] * n
    solutions = []

    placement_count = 0
    backtrack_count = 0

    def backtrack(row):

        nonlocal placement_count
        nonlocal backtrack_count

        # All queens successfully placed
        if row == n:
            solutions.append(board.copy())
            return

        # Try every column in the current row
        for col in range(n):

            if is_safe(board, row, col):

                # Place queen
                board[row] = col
                placement_count += 1

                # Move to next row
                backtrack(row + 1)

                # Remove queen (BACKTRACK)
                board[row] = -1
                backtrack_count += 1

    backtrack(0)

    return solutions, placement_count, backtrack_count


# ============================================================
# DISPLAY CHESS BOARD
# ============================================================

def display_board(solution, n):
    """
    Display a solution in chessboard format.
    """

    border = "    +" + "---+" * n

    print(border)

    for row in range(n):

        print("    |", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print(border)


# ============================================================
# DISPLAY SOLUTION
# ============================================================

def display_solution(solution, number, n):
    """
    Display solution number, array representation,
    and chessboard representation.
    """

    print(f"\n{'─' * 55}")
    print(f"                    SOLUTION {number}")
    print(f"{'─' * 55}")

    print(f"Position: {solution}")

    display_board(solution, n)


# ============================================================
# DISPLAY SUMMARY TABLE
# ============================================================

def display_summary(results):
    """
    Display a summary of N-Queens results.
    """

    print("\n" + "=" * 75)
    print("                     PERFORMANCE SUMMARY")
    print("=" * 75)

    print(
        f"{'N':>8}"
        f"{'Solutions':>15}"
        f"{'Placements':>18}"
        f"{'Backtracks':>18}"
    )

    print("-" * 75)

    for n, solutions, placements, backtracks in results:

        print(
            f"{n:>8}"
            f"{solutions:>15}"
            f"{placements:>18}"
            f"{backtracks:>18}"
        )

    print("=" * 75)


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    print("\n" + "=" * 75)
    print("              N-QUEENS PROBLEM")
    print("                  BACKTRACKING")
    print("=" * 75)

    print("\nObjective:")
    print(
        "Place N queens on an N × N chessboard such that "
        "no two queens attack each other."
    )

    print("\nTechnique: Backtracking")
    print("Time Complexity: O(N!)")
    print("Space Complexity: O(N)")

    # --------------------------------------------------------
    # Test different board sizes
    # --------------------------------------------------------

    test_sizes = [4, 6, 8]
    results = []

    for n in test_sizes:

        solutions, placements, backtracks = solve_n_queens(n)

        # Store results
        results.append(
            (n, len(solutions), placements, backtracks)
        )

        # Display basic result
        print("\n" + "-" * 75)

        print(
            f"N = {n}  |  "
            f"Solutions = {len(solutions)}  |  "
            f"Placements = {placements}  |  "
            f"Backtracks = {backtracks}"
        )

        print("-" * 75)

        # Display all solutions only for N = 4
        if n == 4:

            print("\nAll solutions for 4-Queens:")

            for number, solution in enumerate(
                solutions, start=1
            ):
                display_solution(
                    solution,
                    number,
                    n
                )

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    display_summary(results)

    # --------------------------------------------------------
    # Final message
    # --------------------------------------------------------

    print("\n✓ N-Queens problem solved successfully!")
    print("✓ Backtracking algorithm completed.")
    print("=" * 75)


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
