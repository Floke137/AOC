class Node:
    def __init__(self, name, parents, space=0):
        self.name = name
        self.space = space
        self.children = []
        self.parents = parents


def number1(data):
    start = Node("/", [])
    pointer = start
    result = []
    summe = 0
    for line in data:
        if line.startswith("$ cd .."):
            pointer = pointer.parents[-1]
            continue
        if line.startswith("$ cd /"):
            pointer = start
            continue
        if line.startswith("$ cd"):
            for child in pointer.children:
                if child.name == line[len("$ cd "):]:
                    pointer = child
                    continue
            if pointer.name == line[len("$ cd "):]:
                continue
            print("ERROR:", pointer.name, "has no child", line[5:])
            continue
        if line.startswith("$ ls"):
            continue
        if line.startswith("dir"):
            new_parents = pointer.parents + [pointer]
            node = Node(line[4:], new_parents)
            pointer.children.append(node)
            result.append(node)
            continue
        else:
            file = line.split(" ")
            if len(file) != 2:
                continue
            new_parents = pointer.parents + [pointer]
            pointer.children.append(Node(file[1], new_parents, int(file[0])))

            for parent in new_parents:
                parent.space += int(file[0])
                if parent in result:

                    if parent.space > 100000:
                        result.remove(parent)
    for directory in result:
        summe += directory.space
    print(summe)
    return result


def number2(data):
    start = Node("/", [])
    pointer = start
    result = []
    for line in data:
        print(line)
        if line.startswith("$ cd .."):
            pointer = pointer.parents[-1]
            continue
        if line.startswith("$ cd /"):
            pointer = start
            continue
        if line.startswith("$ cd"):
            for child in pointer.children:
                if child.name == line[len("$ cd "):]:
                    pointer = child
                    continue
            if pointer.name == line[len("$ cd "):]:
                continue
            print("ERROR:", pointer.name, "has no child", line[5:])
            continue
        if line.startswith("$ ls"):
            continue
        if line.startswith("dir"):
            new_parents = pointer.parents + [pointer]
            node = Node(line[4:], new_parents)
            pointer.children.append(node)
            continue
        else:
            file = line.split(" ")
            if len(file) != 2:
                continue
            new_parents = pointer.parents + [pointer]
            pointer.children.append(Node(file[1], new_parents, int(file[0])))

            for parent in new_parents:
                parent.space += int(file[0])
                if parent not in result and parent.space > 8381165:
                    result.append(parent)
    minimum = 83811650
    for directory in result:
        if directory.space < minimum:
            minimum = directory.space
    print(result)
    print(minimum)
    return result

def main():
    file = open("../res/7_2022")
    data = file.read().split("\n")

    number1(data)
    number2(data)

if __name__ == '__main__':
    main()