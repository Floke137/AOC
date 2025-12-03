def number1(data):
    print(data)
    summe = 0
    array = []
    for i in range(len(data) - 1):
        array.append([])
        for j in range(len(data[i])):
            array[i].append(int(data[i][j]))
    for i in range(len(array)):
        for j in range(len(array[i])):
            if j == 0 or j == len(array[i]) - 1 or i == 0 or i == len(array) - 1:
                summe += 1
                continue
            if max(array[i][:j]) < array[i][j]:
                summe += 1
                continue
            if max(array[i][j + 1:]) < array[i][j]:
                summe += 1
                continue
            if max([array[k][j] for k in range(i)]) < array[i][j]:
                summe += 1
                continue
            print(array[i][j], [array[k][j] for k in range(i, len(array))])
            if max([array[k][j] for k in range(i + 1, len(array))]) < array[i][j]:
                summe += 1
                continue
    print("summe", summe)



def number2(data):
    maximum = 0
    array = []
    for i in range(len(data) - 1):
        array.append([])
        for j in range(len(data[i])):
            array[i].append(int(data[i][j]))
    for i in range(len(array)):
        for j in range(len(array[i])):
            ...

    print("maximum", maximum)

def main():
    file = open("../res/8_2022")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()