def number1(data):
    array = []
    result = 0
    for i in range(len(data) - 1):
        array.append([])
        for j in range(len(data[i])):
            array[i].append(int(data[i][j]))
    for bank in array:
        first_digit = max(bank[:-1])
        first_index = bank.index(first_digit) + 1
        second_digit = max(bank[first_index:])
        result += int(str(first_digit) + str(second_digit))
    print("1:", result)


def number2(data):
    array = []
    result = 0
    for i in range(len(data) - 1):
        array.append([])
        for j in range(len(data[i])):
            array[i].append(int(data[i][j]))
    for bank in array:
        index = 0
        string_number = ""
        for i in range(11):
            digit = max(bank[index:-(11-i)])
            index += bank[index:-(11-i)].index(digit) + 1
            string_number += str(digit)
        digit = max(bank[index:])
        string_number += str(digit)
        result += int(string_number)
    print("2:", result)

def main():
    file = open("../res/3_2025")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()