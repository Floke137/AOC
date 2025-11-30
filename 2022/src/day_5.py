def number1(data):
    idx = 0
    container = []
    stage2 = False
    for i in range(9):
        container.append([])
    for line in data:
        if len(line) > 1 and line[0] == '' and line[1] == '1':
            if not stage2:
                for i in range(len(container)):
                    container[i].reverse()
                stage2 = True
            continue
        if not stage2:
            ws_count = 0
            for elem in line:
                if elem == '':
                    ws_count += 1
                    if ws_count == 4:
                        ws_count = 0
                        idx = (idx + 1) % 9
                else:
                    container[idx].append(elem)
                    idx = (idx + 1) % 9
        elif line[0] == 'move': #stage2
            quantity = int(line[1])
            location = int(line[3])
            destination = int(line[5])
            for i in range(quantity):
                container[destination - 1].append(container[location - 1].pop())
    for i in range(len(container)):
        print(i, container[i])





def number2(data):
    idx = 0
    container = []
    stage2 = False
    for i in range(9):
        container.append([])
    for line in data:
        if len(line) > 1 and line[0] == '' and line[1] == '1':
            if not stage2:
                for i in range(len(container)):
                    container[i].reverse()
                stage2 = True
            continue
        if not stage2:
            ws_count = 0
            for elem in line:
                if elem == '':
                    ws_count += 1
                    if ws_count == 4:
                        ws_count = 0
                        idx = (idx + 1) % 9
                else:
                    container[idx].append(elem)
                    idx = (idx + 1) % 9
        elif line[0] == 'move':  # stage2
            quantity = int(line[1])
            location = int(line[3])
            destination = int(line[5])
            length = len(container[destination - 1])
            for i in range(quantity):
                container[destination - 1].insert(length, container[location - 1].pop())
    for i in range(len(container)):
        print(i, container[i])
    


def main():
    file = open("../res/5_2022")
    data = file.read().split("\n")
    new_data = []
    for item in data:
        new_data.append(item.split(" "))

    number1(new_data)
    print("\n")
    number2(new_data)

if __name__ == '__main__':
    main()