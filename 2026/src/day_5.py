import copy


def number1(data):
    data.append("[nA]")
    combinations = []
    for i in range(len(data)):
        for j in range(len(data)):
            for k in range(len(data)):
                combinations.append([data[i],data[j],data[k]])

    reached_numbers = dict()
    for combination in combinations:
        summe = "0"
        for action in combination:
            action = action[1:-1]
            if action == "nA":
                continue
            elif action == "bksp":
                if summe == "0":
                    continue
                elif len(summe) == 1:
                    summe = "0"
                    continue
                else:
                    summe = summe[:-1]
            elif action == "oct":
                summe = oct(int(summe))[2:]
            elif "->" in action:
                first, second = action.split("->")
                for c in range(len(summe)):
                    if summe[c] == first:
                        summe = summe[:c] + second + summe[c+1:]
            elif "*" in action:
                summe = str(int(summe) * int(action[1:]))
            elif "/" in action:
                summe = str(int(summe) // int(action[1:]))
            elif action.isdigit():
                if summe == "0":
                    summe = action
                else:
                    summe = summe + action
            else:
                print("ERROR:", action)
                return
        if summe not in reached_numbers:
            reached_numbers[summe] = combination
    res = 0
    for k in reached_numbers.keys():
        res += int(k)
    print(res)

def number2(data):
    results = dict()
    results["0"] = True
    while any(results.values()):
        n = min([k for k, v in results.items() if v == True])
        results[n] = False
        for action in data:
            next_number = "0"
            action = action[1:-1]
            if action == "nA":
                continue
            elif action == "bksp":
                if len(n) == 1:
                    continue
                else:
                    next_number = n[:-1]
            elif action == "oct":
                next_number = oct(int(n))[2:]
            elif "->" in action:
                first, second = action.split("->")
                next_number = copy.deepcopy(n)
                for c in range(len(n)):
                    if next_number[c] == first:
                        next_number = next_number[:c] + second + next_number[c + 1:]
            elif "*" in action:
                next_number = str(int(n) * int(action[1:]))
            elif "/" in action:
                next_number = str(int(n) // int(action[1:]))
            elif action.isdigit():
                if n == "0":
                    next_number = action
                else:
                    next_number = n + action
            else:
                print("ERROR:", action)
                return
            if next_number not in results and len(next_number) < 5:
                results[next_number] = True
    res = 0
    for k in results.keys():
        res += int(k)
    print(res)

def main():
    file = open("../res/5_2026")
    data = file.read().split()

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()