def number1(data):
    result = 0
    for i in range(len(data[0])):
        tmp_result = int(data[0][i])
        mult = False
        if data[len(data) - 2][i] == "*":
            mult = True
        for j in range(1, len(data) - 2):
            if mult:
                tmp_result *= int(data[j][i])
            else:
                tmp_result += int(data[j][i])
        result += tmp_result
    print(result)

def number2(data):
    lengths = []
    result = 0
    tmp_result = 0
    mult = False
    for i in range(len(data) - 1):
        lengths.append(len(data[i]))
    max_length = max(lengths)
    for i in range(len(data) - 1):
        for j in range(max_length - lengths[i]):
            data[i] += " "
    for j in range(max_length):
        number = 0
        if data[len(data) - 2][j] == "*":
            print(tmp_result, "*")
            result += tmp_result
            tmp_result = 0
            mult = True
        elif data[len(data) - 2][j] == "+":
            result += tmp_result
            tmp_result = 0
            mult = False
        for i in range(len(data) - 2):
            if data[i][j] != " ":
                number = int(data[i][j]) + number * 10
        if mult and number != 0 and tmp_result != 0:
            tmp_result *= number
        elif number != 0:
            tmp_result += number
    result += tmp_result
    print(result)

def main():
    file = open("../res/6_2025")
    data = file.read().split("\n")
    data2 = data.copy()
    for i in range(len(data)):
        data[i] = data[i].split()


    number1(data)
    number2(data2)

if __name__ == '__main__':
    main()