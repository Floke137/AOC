def number1(data):
    splits = 0
    for l in range(1, len(data) - 1):
        for c in range(len(data[l])):
            if data[l - 1][c] == "|" or data[l - 1][c] == "S":
                if data[l][c] == "^":
                    splits += 1
                    data[l] = data[l][:c - 1] + "|" + data[l][c] + "|" + data[l][c + 2:]
                else:
                    data[l] = data[l][:c] + "|" + data[l][c + 1:]
    print(splits)

def number2(data):
    times = []
    for i in range(len(data[0])):
        if data[0][i] == ".":
            times.append(0)
        else:
            times.append(1)
    for l in range(1, len(data) - 1):
        for c in range(len(data[l])):
            if data[l - 1][c] == "|" or data[l - 1][c] == "S":
                if data[l][c] == "^":
                    times[c - 1] += times[c]
                    times[c + 1] += times[c]
                    times[c] = 0
                    data[l] = data[l][:c - 1] + "|" + data[l][c] + "|" + data[l][c + 2:]
                else:
                    data[l] = data[l][:c] + "|" + data[l][c + 1:]
    print(sum(times), times)

def main():
    file = open("../res/7_2025")
    data = file.read().split("\n")

    number1(data.copy())
    number2(data)

if __name__ == '__main__':
    main()