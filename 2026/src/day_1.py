def number1(data):
    sorted_data = sorted(data[:-1])

    current_n = sorted_data[0]
    current_am = 1
    top_n = []
    top_am = []
    for number in sorted_data[1:]:
        if number == current_n:
            current_am += 1
            continue
        else:
            if len(top_am) < 3:
                top_n.append(current_n)
                top_am.append(current_am)
            elif top_am[top_am.index(min(top_am))] < current_am:
                idx = top_am.index(min(top_am))
                top_am[idx] = current_am
                top_n[idx] = current_n
            current_am = 1
            current_n = number
    print(int(top_n[0]) * int(top_n[1]) * int(top_n[2]))

def number2(data):
    sorted_data = sorted(data[:-1])

    current_n = sorted_data[0]
    current_am = 1
    top_n = []
    top_am = []
    for number in sorted_data[1:]:
        if number == current_n:
            current_am += 1
            continue
        else:
            if len(top_am) < 3:
                top_n.append(current_n)
                top_am.append(current_am)
            elif top_am[top_am.index(max(top_am))] > current_am:
                idx = top_am.index(max(top_am))
                top_am[idx] = current_am
                top_n[idx] = current_n
            current_am = 1
            current_n = number
    print(int(top_n[0]) * int(top_n[1]) * int(top_n[2]))

def main():
    file = open("../res/1_2026")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()