def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if not nums or k > len(nums) or k <= 0:
        return []
    result: list[int] = []
    line: list[int] = []
    for i in range(len(nums)):
        while line and line[0] <= i - k:
            line.pop(0)
        while line and nums[line[-1]] <= nums[i]:
            line.pop()
        line.append(i)
        if i >= k - 1:
            result.append(nums[line[0]])
    return result


if __name__ == "__main__":
    print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
    print([3, 3, 5, 5, 6, 7], "\n")
    print(sliding_window_maximum([1, 2, 3, 4, 5], 2))
    print([2, 3, 4, 5], "\n")
    print(sliding_window_maximum([5, 4, 3, 2, 1], 1))
    print([5, 4, 3, 2, 1], "\n")
    print(sliding_window_maximum([1, 2, 3], 3))
    print([3], "\n")
    print(sliding_window_maximum([1, 2, 3], 4))
    print([], "\n")
    print(sliding_window_maximum([], 2))
    print([], "\n")
    print(sliding_window_maximum([1, 2, 3], 0))
    print([])
