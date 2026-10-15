def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if not nums or k > len(nums) or k <= 0:
        return []
    result: list[int] = []
    deque: list[int] = []
    for i in range(len(nums)):
        while deque and deque[0] <= i - k:
            deque.pop(0)
        while deque and nums[deque[-1]] <= nums[i]:
            deque.pop()
        deque.append(i)
        if i >= k - 1:
            result.append(nums[deque[0]])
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
