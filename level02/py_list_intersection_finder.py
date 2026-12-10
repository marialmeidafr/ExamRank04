def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []
    commom: set = set(lists[0])
    for lst in lists[1:]:
        commom &= set(lst)
    final: list[int] = list(commom)
    for _ in range(len(final):
        for i in range(len(final) - 1): 
            if final[i] > final[i + 1]:
                tmp = final[i]
                final[i] = final[i + 1]
                final[i + 1] = tmp
    return final


if __name__ == "__main__":
    print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))
    print("[2, 3]\n")
    print(list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]))
    print("[4]\n")
    print(list_intersection_finder([[1, 2, 3], [4, 5, 6]]))
    print("[]\n")
    print(list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]))
    print("[1, 2, 3]\n")
    print(list_intersection_finder([]))
    print("[]\n")
    print(list_intersection_finder([[1, 2, 3], []]))
    print("[]\n")
    print(list_intersection_finder([[5]]))
    print("[5]")
