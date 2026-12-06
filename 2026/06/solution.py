from math import isqrt

import networkx as nx


def read_file() -> nx.Graph:
    graph = nx.Graph()

    with open("input.txt") as f:
        for line in f:
            source, targets = line.strip().split("-")
            graph.add_edges_from((source, target) for target in targets.split(","))

    return graph


def rotate(positions):
    return {node: (-y, x) for node, (x, y) in positions.items()}


def mirror(positions):
    return {node: (-x, y) for node, (x, y) in positions.items()}


def translate(positions, dx, dy):
    return {node: (x + dx, y + dy) for node, (x, y) in positions.items()}


def untangle_lights(graph: nx.Graph):
    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    size = isqrt(len(graph))
    grid = nx.grid_2d_graph(size, size)

    matcher = nx.isomorphism.GraphMatcher(graph, grid)
    positions = next(matcher.isomorphisms_iter())

    for orientation in (positions, mirror(positions)):
        for _ in range(4):
            x, y = orientation["1"]
            aligned = translate(orientation, 47 - x, 30 - y)

            if all(aligned[node] == pos for node, pos in anchors.items()):
                return aligned["2026"]

            orientation = rotate(orientation)

    return None


def main():
    graph = read_file()

    print(f"Part 1: {nx.center(graph)[0]}")
    print(f"Part 2: {untangle_lights(graph)}")


if __name__ == "__main__":
    main()
