import heapq


def greedy_best_first(map_object, start, destination):
    queue = [(map_object.guess_distance(start, destination), 0, start)]
    previous = {}
    visited = set()
    checked = []
    number = 0

    while queue:
        _, _, place = heapq.heappop(queue)
        if place in visited:
            continue

        visited.add(place)
        checked.append(place)

        if place == destination:
            return map_object.make_path(previous, start, destination), checked

        for neighbor in map_object.open_neighbors(place):
            if neighbor not in visited:
                previous[neighbor] = place
                number += 1
                priority = map_object.guess_distance(neighbor, destination)
                heapq.heappush(queue, (priority, number, neighbor))

    return None, checked
