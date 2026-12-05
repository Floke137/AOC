import math
import time


def number1(data):
    distances = {}
    final = []
    for i in range(len(data) - 1):
        x, y, z = data[i].split(",")
        for j in range(i):
            a, b, c = data[j].split(",")
            dist = math.sqrt(pow(int(x) - int(a), 2) + pow(int(y) - int(b), 2) + pow(int(z) - int(c), 2))
            distances.update({dist: (data[i], data[j])})
    for i in range(1000):
        minimum = min(distances.keys())
        minimals = distances[minimum]
        tmp_idx = -1
        tmp = ""
        added = False
        for j in range(len(final)):
            if minimals[0] in final[j] and minimals[1] in final[j]:
                added = True
                break
            if minimals[0] not in final[j] and minimals[1] in final[j]:
                if tmp_idx != -1:
                    final[tmp_idx] += final[j]
                    final.pop(j)
                    added = True
                    break
                tmp_idx = j
                tmp = minimals[0]
            if minimals[0] in final[j] and minimals[1] not in final[j]:
                if tmp_idx != -1:
                    final[tmp_idx] += final[j]
                    final.pop(j)
                    added = True
                    break
                tmp_idx = j
                tmp = minimals[1]
        if not added and tmp_idx != -1:
            final[tmp_idx].append(tmp)
        elif not added:
            final.append([])
            final[len(final) - 1].append(minimals[0])
            final[len(final) - 1].append(minimals[1])
        distances.pop(minimum)
    lengths = [len(x) for x in final]
    lengths.sort()
    lengths.reverse()
    result = lengths[0]
    for i in range(1, 3):
        result *= lengths[i]
    return result

def number2(data):
    distances = {}
    final = []
    for i in range(len(data) - 1):
        x, y, z = data[i].split(",")
        for j in range(i):
            a, b, c = data[j].split(",")
            dist = math.sqrt(pow(int(x) - int(a), 2) + pow(int(y) - int(b), 2) + pow(int(z) - int(c), 2))
            distances.update({dist: (data[i], data[j])})
    while True:
        minimals = distances.pop(min(distances.keys()))
        tmp_idx = -1
        tmp = ""
        added = False
        for j in range(len(final)):
            if minimals[0] in final[j] and minimals[1] in final[j]:
                added = True
                break
            if minimals[0] not in final[j] and minimals[1] in final[j]:
                if tmp_idx != -1:
                    final[tmp_idx] += final[j]
                    final.pop(j)
                    added = True
                    if len(final[tmp_idx]) == len(data) - 1:
                        x, _, _ = minimals[0].split(",")
                        a, _, _ = minimals[1].split(",")
                        return int(a) * int(x)
                    break
                tmp_idx = j
                tmp = minimals[0]
            if minimals[0] in final[j] and minimals[1] not in final[j]:
                if tmp_idx != -1:
                    final[tmp_idx] += final[j]
                    final.pop(j)
                    added = True
                    if len(final[tmp_idx]) == len(data) - 1:
                        x, _, _ = minimals[0].split(",")
                        a, _, _ = minimals[1].split(",")
                        return int(a) * int(x)
                    break
                tmp_idx = j
                tmp = minimals[1]
        if not added and tmp_idx != -1:
            final[tmp_idx].append(tmp)
            if len(final[tmp_idx]) == len(data) - 1:
                x, _, _ = minimals[0].split(",")
                a, _, _ = minimals[1].split(",")
                return int(a) * int(x)
        elif not added:
            final.append([])
            final[len(final) - 1].append(minimals[0])
            final[len(final) - 1].append(minimals[1])



def main():
    file = open("../res/8_2025")
    data = file.read().split("\n")
    start = time.time()
    print(number1(data), "seconds:", time.time() - start)
    print(number2(data), "seconds:", time.time() - start)

if __name__ == '__main__':
    main()