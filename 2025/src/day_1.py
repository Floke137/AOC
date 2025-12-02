def number1(data):
    summe = 50
    result = 0
    for line in data:
        if line == "":
            continue
        if line[0] == "R":
            summe = (summe + int(line[1:])) % 100
        elif line[0] == "L":
            summe = (summe - int(line[1:])) % 100
        if summe == 0:
            result += 1
    print(result)
def number2(data):
    summe = 50
    result = 0
    for i in range(len(data)):
        print(data[i])
        if data[i] == "":
            continue
        if data[i][0] == "R":
            summe = summe + int(data[i][1:])
        elif data[i][0] == "L":
            if summe == 0:
                summe = 100
            summe = summe - int(data[i][1:])
        if summe == 0:
            result += 1
            print("null", result)
            continue
        if summe < 0:
            while summe < 0:
                result += 1
                new_summe = summe + 100
                print(summe, new_summe, result)
                summe = new_summe
            if summe == 0:
                result += 1
            continue
        if summe > 99:
            while summe > 99:
                result += 1
                new_summe = summe - 100
                print(summe, new_summe, result)
                summe = new_summe

    print(result)

def main():
    file = open("../res/1_2025")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()