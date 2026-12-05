class Node:
    def __init__(self, index, length, connections=None):
        if connections is None:
            connections = []
        self.index = index
        self.length = length
        self.connections = connections

    def __repr__(self):
        return str(self.index)

def number1(data):
    for i in range(len(data)):
        goal = []
        for k in range(1, len(data[i][0]) - 1):
            if data[i][0][k] == "#":
                goal.append(True)
            else:
                goal.append(False)
        print("   ", goal)
        for j in range(1, len(data[i]) - 1):
            tmp = [int(n) for n in data[i][j].replace("(", "").replace(")", "").split(",")]
            print(tmp)

def number2(data):
    ...

def main():
    file = open("../res/10_2025")
    data = file.read().split("\n")
    for i in range(len(data) - 1):
        data[i] = data[i].split(" ")

    number1(data[:-1])
    number2(data)

if __name__ == '__main__':
    main()