def count_items(items):
    counts = {}
    for elements in items:
        if elements in counts:
            counts[elements] += 1
        else:
            counts[elements] = 1
    return counts


if __name__ == "__main__":
    print(count_items(["a", "b", "a", "c", "a"]))
