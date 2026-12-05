def read_file() -> list[str]:
    with open("input.txt") as f:
        return f.read().splitlines()

def min_instructions(barcode: str) -> int:
    known = [(i, color) for i, color in enumerate(barcode) if color != '?']

    for k in range(1, len(barcode)):
        pattern = {}

        for i, color in known:
            if pattern.setdefault(i % k, color) != color:
                break
        else:
            return k

    return len(barcode)


def main():
    barcodes = read_file()
    part1 = sum(min_instructions(b) for b in barcodes)
    part2 = min_instructions("".join(barcodes))

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()