def number1(data):
    count = 0
    for num in data:
        pairs = num.split(",")
        p1 = pairs[0].split("-")
        p2 = pairs[1].split("-")
        if ((int(p1[0]) <= int(p2[0]) and int(p1[1]) >= int(p2[1]))
                or (int(p2[0]) <= int(p1[0]) and int(p2[1]) >= int(p1[1]))):
            count += 1
    print(count)

def number2(data):
    count = 0
    for num in data:
        pairs = num.split(",")
        p1 = pairs[0].split("-")
        p2 = pairs[1].split("-")
        if (((int(p2[1]) >= int(p1[0]) >= int(p2[0]))
            or (int(p2[1]) >= int(p1[1]) >= int(p2[0])))
            or ((int(p1[1]) >= int(p2[0]) >= int(p1[0]))
            or (int(p1[1]) >= int(p2[1]) >= int(p1[0])))):
            count += 1
    print(count)

def main():
    file = open("../res/4_2022")
    data = file.read().split()

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()