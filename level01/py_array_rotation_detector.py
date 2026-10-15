def array_rotation_detector(arr1: list[int], arr2: list[int]) -> bool:
    if not arr1 and not arr2:
        return True
    if len(arr1) != len(arr2):
        return False
    new = arr1 * 2
    for i in range(len(new)):
        if new[i:i + len(arr2)] == arr2:
            return True
    return False


if __name__ == "__main__":
    print(array_rotation_detector([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 3, 4, 5], [2, 3, 4, 5, 1]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 3], [1, 3, 2]))
    print(False, "\n")
    print(array_rotation_detector([1, 2, 3], [1, 2]))
    print(False, "\n")
    print(array_rotation_detector([], []))
    print(True, "\n")
    print(array_rotation_detector([1, 1, 1], [1, 1, 1]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 3], [3, 1, 2]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 1, 3], [1, 3, 1, 2]))
    print(True, "\n")
    print(array_rotation_detector([1, 2, 3], [2, 1, 3]))
    print(False, "\n")
    print(array_rotation_detector([1, 2, 3], [4, 5, 6]))
    print(False, "\n")
    print(array_rotation_detector([7], [7]))
    print(True, "\n")
    print(array_rotation_detector([7], [8]))
    print(False, "\n")
    print(array_rotation_detector([], [1]))
    print(False)
