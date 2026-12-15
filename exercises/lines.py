import sys

if len(sys.argv) != 2:
    sys.exit('Wrong Argument')

count = 0

try:
    with open(sys.argv[1], 'r') as file:
        for line in file:
            stripped = line.strip()
            if stripped == '' or stripped.startswith("#"):
                continue
            count += 1
except FileNotFoundError:
    sys.exit('Missing File')

print(count)
