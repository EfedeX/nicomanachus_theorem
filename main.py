import time
import sys


def sum_of_cubed_elements(n: list):
    """Return sum of cubes for elements in n."""
    return sum(x**3 for x in n)


def sum_of_elements_squared(n: list):
    """Return square of the sum of elements in n."""
    return (sum(n))**2


def verify_nicomanachus_theorem(n: int):
    """Verify Nicomachus's theorem for n (1..n)."""
    if n < 1:
        raise ValueError("n must be >= 1")
    start = time.perf_counter()
    n_list = list(range(1, n + 1))
    cubed_result = sum_of_cubed_elements(n_list)
    squared_result = sum_of_elements_squared(n_list)
    stop = time.perf_counter()
    try:
        assert cubed_result == squared_result
        print(f"Result of the sum of cubed elements: {cubed_result}")
        print(f"Result of the sum of elements to the power of 2: {squared_result}")
        print(f"Time taken: {stop - start:.6f}s")
    except AssertionError:
        print("The theorem did not hold for n =", n)
        print(f"cubed_result={cubed_result}, squared_result={squared_result}")


if __name__ == '__main__':
    try:
        if len(sys.argv) > 1:
            n = int(sys.argv[1])
        else:
            n = int(input("Number of n elements to calculate: "))
    except ValueError:
        print("Please provide a valid integer for n.")
        sys.exit(1)
    verify_nicomanachus_theorem(n)