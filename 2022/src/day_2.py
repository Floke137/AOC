def number1(data):
    result = 0
    for i in range(int(len(data) / 2)):
        score = 0
        match data[i * 2 + 1]:
            case "X":
                score += 1
                match data[i * 2]:
                    case "A":
                        score += 3
                    case "B":
                        score += 0
                    case "C":
                        score += 6
            case "Y":
                score += 2
                match data[i * 2]:
                    case "A":
                        score += 6
                    case "B":
                        score += 3
                    case "C":
                        score += 0
            case "Z":
                score += 3
                match data[i * 2]:
                    case "A":
                        score += 0
                    case "B":
                        score += 6
                    case "C":
                        score += 3
        result += score
    print(result)

def number2(data):
    result = 0
    for i in range(int(len(data) / 2)):
        score = 0
        match data[i * 2 + 1]:
            case "X":
                score += 0
                match data[i * 2]:
                    case "A":
                        score += 3
                    case "B":
                        score += 1
                    case "C":
                        score += 2
            case "Y":
                score += 3
                match data[i * 2]:
                    case "A":
                        score += 1
                    case "B":
                        score += 2
                    case "C":
                        score += 3
            case "Z":
                score += 6
                match data[i * 2]:
                    case "A":
                        score += 2
                    case "B":
                        score += 3
                    case "C":
                        score += 1
        result += score
    print(result)

def main():
    file = open("../res/2_2022")
    data = file.read().split()

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()