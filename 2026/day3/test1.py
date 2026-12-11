import os

def main():
    with open("testdata.txt", "r") as file:
        data = file.readlines()
        print(data)

    acc = 2026

    for i in data:
        line = i.strip().split(' ')
        if len(line) > 5: # We know there's a condition
            if line[7] == "<":
                if acc < int(line[8]):
                    if line[3] == "+":
                        acc += int(line[4])
                    else:
                        acc -= int(line[4])
            else:
                if acc > int(line[8]):
                    if line[3] == "+":
                        acc += int(line[4])
                    else:
                        acc -= int(line[4])
        else:
            if line[3] == "+":
                acc += int(line[4])
            else:
                acc -= int(line[4])
                
    print(acc)

if __name__ == "__main__":
    main()
