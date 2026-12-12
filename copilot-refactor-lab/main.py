"""Small examples of sorting and numeric operations."""

# This bubble_sort function has been refactored.
def bubble_sort(values):
    """Return a sorted copy of a list using bubble sort.

    Args:
        values: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    result = values.copy()

    for i in range(len(result) - 1):
        swapped = False

        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


# This sum_of_squares function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)


if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(numbers))
