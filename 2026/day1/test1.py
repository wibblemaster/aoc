import os
from collections import Counter

def main():
    with open("data2", "r") as file:
        data = file.read()

    numbers = [int(x) for x in data.split()]
    print(numbers)
    counts = Counter(numbers)
    top_3 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]

    print(top_3)
    print(top_3[0][0] * top_3[1][0] * top_3[2][0])

    least_3 = sorted(counts.items(), key=lambda x: x[1])[:3]
    print(least_3)
    print(least_3[0][0] * least_3[1][0] * least_3[2][0])

if __name__ == "__main__":
    main()