def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []
    final_list: list[int] = []
    for item in lists:
        final_list.extend(item)
    for _ in range(len(final_list)):
        for i in range(len(final_list) - 1):
            if final_list[i] > final_list[i + 1]:
                tmp = final_list[i]
                final_list[i] = final_list[i + 1]
                final_list[i + 1] = tmp
    return final_list


if __name__ == "__main__":
    print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))
    print("[1, 2, 3, 4, 5, 6]", "\n")

    print(merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]]))
    print("[1, 2, 3, 4, 5, 6, 7, 8, 9]", "\n")

    print(merge_sorted_lists([[5], [1, 3], [2, 4]]))
    print("[1, 2, 3, 4, 5]", "\n")

    print(merge_sorted_lists([[1, 1, 2], [2, 3, 3]]))
    print("[1, 1, 2, 2, 3, 3]", "\n")

    print(merge_sorted_lists([[], [1, 2, 3]]))
    print("[1, 2, 3]", "\n")

    print(merge_sorted_lists([]))
    print("[]", "\n")

    print(merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]]))
    print("[-5, -3, -1, 0, 2, 4]", "\n")

    print(merge_sorted_lists([[10], [10], [10]]))
    print("[10, 10, 10]", "\n")

    import time

    for size in [1000, 3000, 5000, 10000]:
        test_list = list(range(size, 0, -1))

        start = time.perf_counter()
        merge_sorted_lists([test_list])
        elapsed = time.perf_counter() - start

        print(f"{size} elements: {elapsed:.4f} seconds")
