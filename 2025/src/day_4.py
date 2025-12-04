def number1(data):
    result = 0
    for i in range(len(data) - 1):
        for j in range(len(data[i])):
            around = 0
            if i != 0 and j != 0 and data[i - 1][j - 1] == "@": #left top
                around += 1
            if i != 0 and data[i - 1][j] == "@": #top
                around += 1
            if i != 0 and j != len(data[i]) - 1 and data[i - 1][j + 1] == "@": #right top
                around += 1
            if j != len(data[i]) - 1 and data[i][j + 1] == "@": #right
                around += 1
            if i != len(data) - 2 and j != len(data[i]) - 1 and data[i + 1][j + 1] == "@": #right bottom
                around += 1
            if i != len(data) - 2 and data[i + 1][j] == "@": #bottom
                around += 1
            if i != len(data) - 2 and j != 0 and data[i + 1][j - 1] == "@": #left bottom
                around += 1
            if j != 0 and data[i][j - 1] == "@": #left
                around += 1
            if around < 4 and data[i][j] == "@":
                result += 1
    print("1:", result)
    return result

def number1_copy(data):
    result = 0
    for i in range(len(data) - 1):
        for j in range(len(data[i])):
            around = 0
            if i != 0 and j != 0 and data[i - 1][j - 1] == "@": #left top
                around += 1
            if i != 0 and data[i - 1][j] == "@": #top
                around += 1
            if i != 0 and j != len(data[i]) - 1 and data[i - 1][j + 1] == "@": #right top
                around += 1
            if j != len(data[i]) - 1 and data[i][j + 1] == "@": #right
                around += 1
            if i != len(data) - 2 and j != len(data[i]) - 1 and data[i + 1][j + 1] == "@": #right bottom
                around += 1
            if i != len(data) - 2 and data[i + 1][j] == "@": #bottom
                around += 1
            if i != len(data) - 2 and j != 0 and data[i + 1][j - 1] == "@": #left bottom
                around += 1
            if j != 0 and data[i][j - 1] == "@": #left
                around += 1
            if around < 4 and data[i][j] == "@":
                data[i] = data[i][:j] + "x" + data[i][j + 1:]
                result += 1
    print(result)
    return result

def number2(data):
    result = 0
    tmp_result = number1_copy(data)
    result = tmp_result
    while tmp_result > 0:
        tmp_result = number1_copy(data)
        result += tmp_result
    print(result)

def main():
    file = open("../res/4_2025")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()