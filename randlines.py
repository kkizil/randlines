import sys
import random


def main():
    if len(sys.argv) != 3:
        print(f"Usage: python {sys.argv[0]} <file.txt> <seed>")
        sys.exit(1)

    filepath = sys.argv[1]
    seed = int(sys.argv[2])

    with open(filepath, "r") as f:
        lines = f.read().splitlines()

    # Track which positions are empty
    empty_positions = set()
    non_empty_lines = []
    for i, line in enumerate(lines):
        if line.strip() == "":
            empty_positions.add(i)
        else:
            non_empty_lines.append(line)

    # Shuffle non-empty lines with the seed
    random.seed(seed)
    random.shuffle(non_empty_lines)

    # Reconstruct: insert empty lines back at their original positions
    result = []
    non_empty_idx = 0
    for i in range(len(lines)):
        if i in empty_positions:
            result.append("")
        else:
            result.append(non_empty_lines[non_empty_idx])
            non_empty_idx += 1

    # Write back
    with open(filepath, "w") as f:
        f.write("\n".join(result))
        if lines and lines[-1] == "" and len(lines) - 1 in empty_positions:
            f.write("\n")

    print(f"Shuffled {len(non_empty_lines)} lines (kept {len(empty_positions)} empty lines in place)")


if __name__ == "__main__":
    main()
