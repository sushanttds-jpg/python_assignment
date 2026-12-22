# Q30: S = 1 + x - 2x^2 + 3x^3 - 4x^4 + 5x^5 ... n*x^n (odd powers added, even powers subtracted)
# Same series as bds-semester2-practicals/question_30.py, written with for-else and while-else.


def term(k, x):
    """k-th term: 1 for k=0, then k * x^k with a minus sign on even powers."""
    if k == 0:
        return 1
    return k * x**k if k % 2 else -k * x**k


LIMIT = 1e12  # stop early if the running sum gets absurdly large


def sum_for_else(x, n):
    total = 0
    for k in range(n + 1):
        total += term(k, x)
        if abs(total) > LIMIT:
            print(f"for-else: stopped at term {k}, the sum passed {LIMIT:g}")
            break
    else:  # runs only when the loop was NOT broken
        print(f"for-else: finished all {n + 1} terms")
    return total


def sum_while_else(x, n):
    total = 0
    k = 0
    while k <= n:
        total += term(k, x)
        if abs(total) > LIMIT:
            print(f"while-else: stopped at term {k}, the sum passed {LIMIT:g}")
            break
        k += 1
    else:  # runs only when the condition turned false (no break)
        print(f"while-else: finished all {n + 1} terms")
    return total


if __name__ == "__main__":
    x = float(input("Enter x: "))
    n = int(input("Enter n (>= 1): "))
    if n < 1:
        print("n must be at least 1")
    else:
        print("Sum (for-else):  ", sum_for_else(x, n))
        print("Sum (while-else):", sum_while_else(x, n))
