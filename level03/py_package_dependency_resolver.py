def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    deps = {p: {d for d in ds if d in packages} for p, ds in packages.items()}
    result: list[str] = []
    while deps:
        wave = [p for p, ds in deps.items() if not ds]
        if not wave:
            return []
        while wave:
            smallest = min(wave)
            wave.remove(smallest)
            result.append(smallest)
            del deps[smallest]
            for ds in deps.values():
                ds.discard(smallest)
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
