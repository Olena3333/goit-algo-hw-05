def upper_bound_binary_search(arr: list, target : float) -> tuple:
    low = 0 
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]
        iterations += 1

        if guess == target:
            return iterations, guess
        elif guess > target:
            upper_bound = guess
            high = mid - 1
        else:
            low = mid + 1
    
    return iterations, upper_bound

# Тести:
arr = [1.1, 1.2, 1.3, 1.4, 1.8, 4.1]
print(upper_bound_binary_search(arr, 1.1))  # Виведе: (2, 1.1)
print(upper_bound_binary_search(arr, 4))  # Виведе: (3, 4.1)
print(upper_bound_binary_search(arr, 1.2))  # Виведе: (3, 1.2)
print(upper_bound_binary_search(arr, 0))  # Виведе: (2, 1.1)