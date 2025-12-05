import time


def sum_of_cubed_elements(n: list):
    return sum(list(map(lambda x: x**3, n)))

def sum_of_elements_squared(n: list):
    return (sum(n))**2

def verify_nicomanachus_theorem(n):
    start = time.perf_counter()
    n_list = list(range(1, n+1))
    cubed_result = sum_of_cubed_elements(n_list)
    squared_result = sum_of_elements_squared(n_list)
    stop = time.perf_counter()
    assert cubed_result == squared_result
    print(f"Result of the sum of cubed elements: {cubed_result}")
    print(f"Result of the sum of elements to the power of 2: {cubed_result}")
    print(f"Time taken: {stop - start}")


if __name__ == '__main__':
    n = int(input("Number of n elements to calculate: "))
    verify_nicomanachus_theorem(n)