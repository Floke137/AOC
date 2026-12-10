import copy


def number1(data):
    connections = dict()
    for row in data:
        f, s = row.split("-")
        to = s.split(",")
        if f not in connections:
            connections[f] = to
        else:
            connections[f].extend(to)
        for t in to:
            if t not in connections:
                connections[t] = [f]
            else:
                connections[t].append(f)
    length = len(connections)
    seen = [id for id in connections if len(connections[id]) < 4]
    new = copy.deepcopy(seen)
    while len(seen) != length:
        new_new = []
        for id in new:
            for connect in connections[id]:
                if connect not in seen:
                    seen.append(connect)
                    new_new.append(connect)
        new = new_new
    print(int(new[0]))

def number2(data):
    connections = dict()
    for row in data:
        f, s = row.split("-")
        to = s.split(",")

        if f not in connections:
            connections[f] = to
        else:
            connections[f].extend(to)
        for t in to:
            if t not in connections:
                connections[t] = [f]
            else:
                connections[t].append(f)
    d1 = bfs_distance("1", connections)
    d2 = bfs_distance("2", connections)
    d3 = bfs_distance("3", connections)
    print("1", d1, "47,30")
    print("2", d2, "29,59")
    print("3", d3, "56,35")
    # TODO: not finished

def bfs_distance(start,connections):
    seen = [start]
    new = copy.deepcopy(seen)
    n = 0
    while "2026" not in new:
        n += 1
        new_new = []
        for id in new:
            for connect in connections[id]:
                if connect not in seen:
                    seen.append(connect)
                    new_new.append(connect)
        new = new_new
    return n

def main():
    file = open("../res/6_2026")
    data = file.read().split()

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()