def number1(data):
    squares = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == '#':
                for k in range(1, len(data) - max(i, j)):
                    if data[i + k][j] == '#' and data[i + k][j + k] == '#' and data[i][j + k] == '#':
                        squares += 1
    print(squares)


def number2(data):
    squares = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            for k in range(1, len(data) - max(i, j)):
                for l in range(k):
                    if data[i][j + l] == '#' and data[i + k - l][j] == '#' and data[i + k][j + k - l] == '#' and data[i + l][j + k] == '#':
                        squares += 1
    print(squares)

def main():
    file = open("../res/3_2026")
    data = file.read().split("\n")

    number1(data[:-1])
    number2(data[:-1])

if __name__ == '__main__':
    main()