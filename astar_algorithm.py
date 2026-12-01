import heapq


def a_star(map_object, start, destination):
    queue = [(map_object.guess_distance(start, destination), 0, start)]
    previous = {}
    visited = set()
    total_distance = {start: 0}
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

        for neighbor, road_length in map_object.open_neighbors(place).items():
            new_distance = total_distance[place] + road_length
            if new_distance < total_distance.get(neighbor, float("inf")):
                total_distance[neighbor] = new_distance
                previous[neighbor] = place
                number += 1
                priority = new_distance + map_object.guess_distance(neighbor, destination)
                heapq.heappush(queue, (priority, number, neighbor))

    return None, checked
