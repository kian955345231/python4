n = 4

i = 1

while i <= n:
    j = 1

    while j <= n - i:
        print(" ", end="")
        j = j + 1

    j = 1

    while j <= 2 * i - 1:
        print("*", end="")
        j = j + 1

    print()
    i = i + 1

i = n - 1

while i >= 1:
    j = 1

    while j <= n - i:
        print(" ", end="")
        j = j + 1

    j = 1

    while j <= 2 * i - 1:
        print("*", end="")
        j = j + 1

    print()
    i = i - 1