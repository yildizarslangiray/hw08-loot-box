import random

def  open_box():
    gold = random.randint(20, 100)
    item = random.choice(["potion", "scroll", "gem"])
    return gold, item

if __name__ == "__main__":
    print(open_box())