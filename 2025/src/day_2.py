from turtledemo.chaos import jumpto


def number1(data):
    result = 0
    for num_range in data:
        numbers = num_range.split("-")
        for num in range(int(numbers[0]), int(numbers[1]) + 1):
            if len(str(num)) % 2 == 0 and str(num)[:int(len(str(num)) / 2)] == str(num)[int((len(str(num)) + 1) / 2):]:
                result += num
    print("1:", result)

def number2(data):
    result = 0
    for num_range in data:
        numbers = num_range.split("-")
        for num in range(int(numbers[0]), int(numbers[1]) + 1):
            length = len(str(num))
            #print(str(num)[0:length])
            for step in range(1, length):
                splits = []
                pos = 0
                check = False
                while pos + step <= length:
                    splits.append(str(num)[pos:pos + step])
                    pos = pos + step
                    if pos == length:
                        check = True
                if check:
                    add = True
                    for i in range(len(splits) - 1):
                        if splits[i] != splits[i + 1]:
                            add = False
                            break
                    if add:
                        result += num
                        break
    print("2:", result)

def main():
    file = open("../res/2_2025")
    data = file.read().split("\n")[0].split(",")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()