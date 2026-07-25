import random

def simulate():
    return {
        "temperature": random.randint(20, 100),
        "smoke": random.randint(0, 100),
        "flame": random.randint(0, 1)
    }

if __name__ == "__main__":
    print(simulate())
