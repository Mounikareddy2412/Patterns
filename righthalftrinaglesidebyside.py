n = 4
space = 2 * n - 2   # initial space count

for i in range(1, n + 1):
    # left side (increasing numbers)
    for j in range(1, i + 1):
        print(j, end="")

    # middle spaces
    for j in range(space):
        print(" ", end="")

    # right side (decreasing numbers)
    for j in range(i, 0, -1):
        print(j, end="")

    print()
    space -= 2  # reduce spaces each row
