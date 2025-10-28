for i in range(4):
    for j in range(4):        # # represention in rectangle
        print("#", end=' ')
    print()

for i in range(4):
    for j in range(i + 1):      # # representation in right angled triangle
        print("#", end=' ')
    print()

for i in range(4):
    for j in range(4 - i):      # # representation in inverted right angled triangle
        print("#", end=' ')
    print()