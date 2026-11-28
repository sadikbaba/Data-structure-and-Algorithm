def insertion_position(numbers, target):
    left = 0
    right = len(numbers)  # note: len, not len-1

    while left < right:  # note: < not <=
        mid = (left + right) // 2
        if numbers[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left  # this is the insertion index


if __name__ == "__main__":
    tests = [
        ([10, 20, 30, 40, 50], 35, 3),
        ([10, 20, 30, 40, 50], 30, 2),
        ([10, 20, 30], 5, 0),
        ([10, 20, 30], 40, 3),
        ([], 10, 0),
    ]

    for numbers, target, expected in tests:
        result = insertion_position(numbers, target)
        print(f"{numbers}, {target} → {result} (expected {expected})")
