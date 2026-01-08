# Asterisk tree pattern

def asterisk_tree(height):
    length = 2 * height - 1
    stars = 1
    for i in range(1, height + 1):
        print(("*" * stars).center(length))
        stars += 2
    for i in range(height // 2):
        print(("*").center(length))
asterisk_tree(10)

# Tree math function

def ten(x):
    print(f"\nInitial value: {x}\n")
    for i in range(10):
        x += 2
        print(x)
    print("\nFinal value:")
    print(x)
ten(1)

# Range for i in tree math = asterisk_tree parameter value for height (10)
# x parameter for math function value = initial value of stars (1)