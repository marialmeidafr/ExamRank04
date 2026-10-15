def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    remaining: dict[str, int] = {}
    for package, dependencies in packages.items():
        counter = 0
        seen: list[str] = []
        for dependency in dependencies:
            if dependency in packages and dependency not in seen:
                counter += 1
                seen.append(dependency)
        remaining[package] = counter
    result: list[str] = []
    while len(result) < len(packages):
        wave: list[str] = []
        for package, counter in remaining.items():
            if counter == 0:
                wave.append(package)
        if not wave:
            return []
        for i in range(len(wave)):
            smallest = i
            for j in range(i + 1, len(wave)):
                if wave[j] < wave[smallest]:
                    smallest = j
            wave[i], wave[smallest] = wave[smallest], wave[i]
        for package in wave:
            result.append(package)
            remaining[package] = -1
            for other, dependencies in packages.items():
                if package in dependencies:
                    remaining[other] -= 1
    return result


if __name__ == "__main__":
    print(package_dependency_resolver({
        "app": ["database"],
        "database": ["driver"],
        "driver": []
    }))
    print(["driver", "database", "app"])
    print()
    print(package_dependency_resolver({
        "A": [],
        "B": ["A"],
        "C": ["A", "B"]
    }))
    print(["A", "B", "C"])
    print()
    print(package_dependency_resolver({}))
    print([])
    print()
    print(package_dependency_resolver({
        "X": ["Y"],
        "Y": ["X"]
    }))
    print([])
    print()
    print(package_dependency_resolver({
        "web": [],
        "api": [],
        "frontend": ["web"],
        "backend": ["api"]
    }))
    print(["api", "web", "backend", "frontend"])
    print()
    print(package_dependency_resolver({
        "app": ["database", "missing"],
        "database": []
    }))
    print(["database", "app"])
    print()
    print(package_dependency_resolver({
        "app": ["app"]
    }))
    print([])
    print()
    print(package_dependency_resolver({
        "zebra": [],
        "apple": [],
        "middle": []
    }))
    print(["apple", "middle", "zebra"])
    print()
    print(package_dependency_resolver({
        "A": ["B", "B"],
        "B": []
    }))
    print(["B", "A"])
    print()
    print(package_dependency_resolver({
        "A": ["B", "B", "B"],
        "B": ["C", "C"],
        "C": []
    }))
    print(["C", "B", "A"])
