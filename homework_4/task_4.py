def merge (a, b, reverse = False):
    merged = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])

    return merged[::-1] if reverse else merged


print(merge([1, 3, 10], [0, 4, 7, 9]))
print(merge([1, 3, 10], [0, 4, 7, 9], True))