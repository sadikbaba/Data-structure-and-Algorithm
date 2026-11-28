def can_deliver(weights, capacity, days_allowed):
    """Return True if all packages can be delivered within days_allowed using this capacity."""
    days = 1
    current_load = 0

    for weight in weights:
        if current_load + weight > capacity:
            days += 1
            current_load = 0
        current_load += weight

        if days > days_allowed:
            return False

        if weight > capacity:
            return False

    return True


def min_capacity(weights, days_allowed):
    """Binary search on the answer — find the minimum truck capacity."""
    left = max(weights)  # at least the heaviest package
    right = sum(weights)  # at most the total weight

    while left <= right:
        mid = (left + right) // 2

        if can_deliver(weights, mid, days_allowed):
            # capacity works → try a smaller one
            right = mid - 1
        else:
            # too small → need bigger capacity
            left = mid + 1

    return left


if __name__ == "__main__":
    weights = [3, 2, 2, 4, 1, 4]
    days = 3

    print(min_capacity(weights, days))  # 6
