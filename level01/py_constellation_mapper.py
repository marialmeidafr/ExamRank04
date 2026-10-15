def constellation_mapper(stars: list[tuple[int, int]], size: int) -> list[str]:
    constelations: set = set(stars)
    star_list: list[str] = []
    for y in range(size):
        row: str = ""
        for x in range(size):
            if (x, y) in constelations:
                row += "*"
            else:
                row += "."
        star_list.append(row)
    return star_list


if __name__ == "__main__":
    print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))
    print("['*..', '.*.', '..*']\n")
    print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))
    print("['.*.', '***', '.*.']\n")
    print(constellation_mapper([], 2))
    print("['..', '..']\n")
    print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))
    print("['*.', '.*']\n")
    print(constellation_mapper([(0, 0), (5, 5)], 3))
    print("['*..', '...', '...']\n")
    print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))
    print("['.*.', '.*.', '.*.']")
