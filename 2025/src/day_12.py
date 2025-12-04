def number1(data):
    ...

def number2(data):
    ...

def main():
    file = open("../res/12_2025")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()