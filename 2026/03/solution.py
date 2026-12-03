def read_file() -> set[tuple[int, int]]:
    with open("input.txt") as f:
        return {
            (x, y)
            for y, row in enumerate(f.read().splitlines())
            for x, cell in enumerate(row)
            if cell == "#"
        }


def count_squares(trees, allow_rotation=False) -> int:
    count = 0

    for x1, y1 in trees:
        for x2, y2 in trees:
            delta_x = x2 - x1
            delta_y = y2 - y1

            if delta_x == delta_y == 0:
                continue

            is_rotated = delta_x != 0 and delta_y != 0
            if not allow_rotation and is_rotated:
                continue

            c = (x2 - delta_y, y2 + delta_x)
            d = (x1 - delta_y, y1 + delta_x)

            if c in trees and d in trees:
                count += 1

    return count // 4


def main():
    trees = read_file()

    print(f"Part 1: {count_squares(trees)}")
    print(f"Part 2: {count_squares(trees, allow_rotation=True)}")


if __name__ == "__main__":
    main()
