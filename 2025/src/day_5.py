def number1(data_range, data_id):
    result = 0
    for num in range(len(data_id)):
        for i in range(len(data_range)):
            min_max = data_range[i].split("-")
            if (int(min_max[0])) <= int(data_id[num]) <= int(min_max[1]):
                result += 1
                break
    print(result)

def number2(data_range):
    min_max_array = []
    concats = 0
    dead_idx = []
    for i in range(len(data_range)):
        min_max = data_range[i].split("-")
        added = False
        for j in range(len(min_max_array)):
            if int(min_max_array[j][0]) <= int(min_max[0]) <= int(min_max_array[j][1]) or int(min_max_array[j][0]) <= int(min_max[1]) <= int(min_max_array[j][1]):
                min_max_array[j] = [min(int(min_max_array[j][0]), int(min_max[0])), max(int(min_max_array[j][1]), int(min_max[1]))]
                added = True
                concats += 1
                break
        if not added:
            min_max_array.append([int(min_max[0]), int(min_max[1])])
    while concats != 0:
        concats = 0
        for i in range(len(min_max_array)):
            if i in dead_idx:
                continue
            for j in range(len(min_max_array)):
                if j in dead_idx or i == j:
                    continue
                if int(min_max_array[j][0]) <= int(min_max_array[i][0]) <= int(min_max_array[j][1]) or int(min_max_array[j][0]) <= int(min_max_array[i][1]) <= int(min_max_array[j][1]):
                    min_max_array[j] = ([min(int(min_max_array[j][0]), int(min_max_array[i][0])), max(int(min_max_array[j][1]), int(min_max_array[i][1]))])
                    concats += 1
                    dead_idx.append(i)
                    break
    ranges = [min_max_array[i] for i in range(len(min_max_array)) if i not in dead_idx]
    result = 0
    for i in range(len(ranges)):
        result += ranges[i][1] - ranges[i][0] + 1
    print(result)



def main():
    file = open("../res/5_2025")
    data = file.read().split("\n")
    data_range = []
    data_id  = []
    for d in range(len(data)):
        if data[d] == '':
            data_range = data[:d]
            data_id = data[d + 1: - 1]
            break

    number1(data_range, data_id)
    number2(data_range)

if __name__ == '__main__':
    main()