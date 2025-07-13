def find_min_max(arr):
    if len(arr) == 1:
        return (arr[0], arr[0])
    
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    left_min, left_max = find_min_max(left_half)
    right_min, right_max = find_min_max(right_half)
    
    
    return (min(left_min, right_min), max(left_max, right_max))


if __name__ == "__main__":
   
    test_array1 = [3, 5, 2, 8, 1, 9, 4]
    result1 = find_min_max(test_array1)
    print(f"Test 1 - Array: {test_array1}")
    print(f"Min: {result1[0]}, Max: {result1[1]}")
    assert result1 == (1, 9), "Test 1 failed"

  
    test_array2 = [1, 1, 1, 1]
    result2 = find_min_max(test_array2)
    print(f"\nTest 2 - Array: {test_array2}")
    print(f"Min: {result2[0]}, Max: {result2[1]}")
    assert result2 == (1, 1), "Test 2 failed"

  
    test_array3 = [42]
    result3 = find_min_max(test_array3)
    print(f"\nTest 3 - Array: {test_array3}")
    print(f"Min: {result3[0]}, Max: {result3[1]}")
    assert result3 == (42, 42), "Test 3 failed"

   
    test_array4 = [-5, 10, -3, 8, -1, 0]
    result4 = find_min_max(test_array4)
    print(f"\nTest 4 - Array: {test_array4}")