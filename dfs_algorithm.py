def depth_first(map_object, start, destination):
    stack = [(start, [start])]
    visited = set()
    checked = []

    while stack:
        place, path = stack.pop()
        if place in visited:
            continue

        visited.add(place)
        checked.append(place)

        if place == destination:
            return path, checked

        for neighbor in sorted(map_object.open_neighbors(place), reverse=True):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return None, checked
