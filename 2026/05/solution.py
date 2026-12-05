def read_file() -> list[str]:
    with open("input.txt") as f:
        return [button.strip("[]") for button in f.read().split()]


def press_button(value: int, button: str) -> int:
    if button == "oct":
        return int(f"{value:o}")
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        source, target = button.split("->")
        return int(str(value).replace(source, target))

    return int(f"{value}{button}")


def sum_reachable_values(
        buttons: list[str],
        max_presses: int | None = None,
        max_value: int | None = None,
) -> int:
    reachable = {0}
    frontier = {0}
    presses = 0

    while frontier:
        if max_presses is not None and presses >= max_presses:
            break

        frontier = {
                       result
                       for value in frontier
                       for button in buttons
                       if (result := press_button(value, button)) >= 0
                          and (max_value is None or result <= max_value)
                   } - reachable

        reachable.update(frontier)
        presses += 1

    return sum(reachable)


def main():
    buttons = read_file()

    part1 = sum_reachable_values(buttons, max_presses=3)
    part2 = sum_reachable_values(buttons, max_value=9999)

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == '__main__':
    main()
