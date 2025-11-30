def number1(data):
    print(data)
    chars = [data[0], data[1], data[2], data[3]]
    for i in range(len(data) - 5):
        if chars[0] not in chars[-3:] and chars[1] not in chars[-2:] and chars[1] != chars[0] and chars[2] != chars[3] and chars[2] not in chars[:2] and chars[3] not in chars[:3]:
            return i + 4
        chars.pop(0)
        chars.append(data[i + 4])
        print(chars)
    return i + 4


def number2(data):
    print(data)
    chars = []
    for i in range(14):
        chars.append(data[i])
    for i in range(len(data) - 15):
        no_duplicates = True
        for j in range(len(chars)):
            if chars.count(chars[j]) != 1:
                no_duplicates = False
        if no_duplicates:
            return i + 14
        chars.pop(0)
        chars.append(data[i + 14])
        print(chars)
    return i + 14

def main():
    file = open("../res/6_2022")
    data = file.read()

    print(number1(data))
    print(number2(data))

if __name__ == '__main__':
    main()