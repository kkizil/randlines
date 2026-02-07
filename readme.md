# randlines

Randomize the order of lines in a text file using a seeded shuffle. Empty lines are preserved in their original positions.

## Usage

```
python randlines.py <file.txt> <seed>
```

- `file.txt` — Path to the text file (modified in place)
- `seed` — Integer seed for reproducible shuffling

## Example

Given `data.txt`:
```
a
b
c

d
e
```

```
python randlines.py data.txt 42
```

Output:
```
c
a
b

e
d
```

Empty lines (line 4) stay in place. The same seed always produces the same result.

## Requirements

Python 3.6+
