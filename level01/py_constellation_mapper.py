"""ASSIGNMENT
Write a function that maps a constellation of stars onto a grid and returns the visual representation as a list of strings.

The function should:
- Take a list of star coordinates as tuples (row, col) and grid size as integer
- Return a list of strings representing the grid
- Stars are represented by '*' and empty spaces by '.'
- Grid coordinates start from (0, 0) at top-left
- Ignore coordinates outside the grid boundaries
- Handle duplicate coordinates (star appears only once)"""

def constellation_mapper(stars: list[tuple[int, int]], size: int) -> list[str]:
    constelations: set = set(stars)
    star_list: list[str] = []
    for x in range(size):
        row: str = ""
        for y in range(size):
            if (x, y) in constelations:
                row += "*"
            else:
                row += "."
        star_list.append(row)
    return star_list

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
