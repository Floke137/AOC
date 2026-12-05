def number1(data):
    total_dist = 0
    waypoints = ["r", "o", "y", "g", "b", "v"]
    idx_pointer = 0
    for d in data:
        dist = 0
        current_idx = waypoints.index(d)
        if idx_pointer >= current_idx:
            dist += len(waypoints)
        dist += current_idx - idx_pointer
        total_dist += dist
        idx_pointer = current_idx
    print(total_dist)


def number2(data):
    waypoint_order = ["r", "v", "b", "g", "y", "o"]
    data_dict = dict()
    for d in data:
        if d in data_dict:
            data_dict[d] += 1
        else:
            data_dict[d] = 1
    new_data = []
    for waypoint in waypoint_order:
        if waypoint in data_dict:
            new_data.append(waypoint * data_dict[waypoint])
    number1("".join(new_data))

def main():
    file = open("../res/2_2026")
    data = file.read().split("\n")

    number1(data[0])
    number2(data[0])

if __name__ == '__main__':
    main()