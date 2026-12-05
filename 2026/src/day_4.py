def number1(data):
    summe = 0
    for barcode in data:
        for i in range(1, len(barcode) + 1):
            snippet = barcode[:i]
            for j in range(0, len(barcode) + 1, i):
                snippet, fits = compare(snippet, barcode[j:j + i])
                if not fits:
                    break
            else:
                summe += i
                break
    print(summe)


def compare(snippet, barcode):
    for i in range(len(barcode)):
        if snippet[i] == "?" and barcode[i] != "?":
            snippet = snippet[:i] + barcode[i] + snippet[i + 1:]
            continue
        elif barcode[i] == "?" or snippet[i] == barcode[i]:
            continue
        return snippet, False
    return snippet, True

def number2(data):
    barcode = "".join(data)
    for i in range(1, len(barcode) + 1):
        snippet = barcode[:i]
        for j in range(0, len(barcode) + 1, i):
            snippet, fits = compare(snippet, barcode[j:j + i])
            if not fits:
                break
        else:
            print(i)
            break

def main():
    file = open("../res/4_2026")
    data = file.read().split("\n")

    number1(data[:-1])
    number2(data[:-1])

if __name__ == '__main__':
    main()