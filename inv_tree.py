# Upsidedown Tree

# Color function for green text
def green(text: str) -> str:
    return f"\033[92m{text}\033[0m"

# Color function for red text
def red(text: str) -> str:
    return f"\033[91m{text}\033[0m"

def tree(height):
    length = height * 2 - 1
    stars = 21
    for j in range(6):
        print(("*").center(length))
    for i in range(1, height + 1):
        print(("*" * stars).center(length))
        stars -= 2
tree(12)

# Check if num is divisible by three for stars

def eval_num():
    for i in range(1, 101):
        if i % 3 == 0:
            print(green(f"{i} is divisible by 3"))
        else:
            print(red(f"{i} is not divisible by 3"))
eval_num()