from collections import deque


def breadth_first(map_object, start, destination):
    places = deque([start])
    previous = {}
    visited = {start}
    checked = []

    while places:
        place = places.popleft()
        checked.append(place)

        if place == destination:
            return map_object.make_path(previous, start, destination), checked

        for neighbor in sorted(map_object.open_neighbors(place)):
            if neighbor not in visited:
                visited.add(neighbor)
                previous[neighbor] = place
                places.append(neighbor)

    return None, checked
