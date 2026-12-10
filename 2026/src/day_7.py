def number1(data):
    coords = dict()
    betweens = []
    froms = []
    for d in data:
        d = d.split()
        if d[2] == "between":
            if d[0] in coords:
                coords[d[0]].append(("b", d[3], d[5]))
            else:
                coords[d[0]] = [("b", d[3], d[5])]
            for b in betweens:
                if b[0] == d[0] and d[3] in b[1]:
                    x = b[1][1]
                    if d[5] == b[1][1]:
                        x = b[1][0]
                    if d[5] not in coords:
                        coords[d[5]] = []
                    if x not in coords:
                        coords[x] = []
                    coords[d[5]].append(("i", x))
                    coords[x].append(("i", d[5]))
                elif b[0] == d[0] and d[5] in b[1]:
                    x = b[1][1]
                    if d[3] == b[1][1]:
                        x = b[1][0]
                    if d[3] not in coords:
                        coords[d[3]] = []
                    if x not in coords:
                        coords[x] = []
                    coords[d[3]].append(("i", x))
                    coords[x].append(("i", d[3]))
                elif d[3] in b[1] and d[5] in b[1]:
                    if d[0] not in coords:
                        coords[d[0]] = []
                    if b[0] not in coords:
                        coords[b[0]] = []
                    coords[d[0]].append(("i", b[0]))
                    coords[b[0]].append(("i", d[0]))
            betweens.append((d[0], (d[3], d[5])))
        elif d[2] == "at":
            x, y = d[3].split(",")
            if d[0] in coords:
                coords[d[0]].append(("a", x, y))
            else:
                coords[d[0]] = [("a", x, y)]
        elif d[3] == "from":
            dx, dy = d[2].split(",")
            if d[0] in coords:
                coords[d[0]].append(("f", dx, dy, d[4]))
            else:
                coords[d[0]] = [("f", dx, dy, d[4])]
            for f in froms:
                if d[0] == f[0] and (dx, dy) == f[1]:
                    if d[4] not in coords:
                        coords[d[4]] = []
                    if f[2] not in coords:
                        coords[f[2]] = []
                    coords[d[4]].append(("i", f[2]))
                    coords[f[2]].append(("i", d[4]))
                elif d[4] == f[2] and (dx, dy) == f[1]:
                    if d[0] not in coords:
                        coords[d[0]] = []
                    if f[0] not in coords:
                        coords[f[0]] = []
                    coords[d[0]].append(("i", f[0]))
                    coords[f[0]].append(("i", d[0]))
            froms.append((d[0], (dx, dy), d[4]))
        else:
            print("ERROR:", d)
    print(rec_coords(coords["SHOVEL"], coords, ["SHOVEL"]))
    return coords

def rec_coords(v, coords, visited_ids):
    print(visited_ids)
    for c in v:
        if c[0] == "a":
            return int(c[1]), int(c[2])
        elif c[0] == "f":
            if c[3] not in coords.keys() or c[3] in visited_ids:
                print("SKIP f:", c[3], "not in coords", c[3] not in coords.keys(), "in visited_ids", c[3] in visited_ids)
                continue
            visited_ids.append(c[3])
            coords_x = rec_coords(coords[c[3]], coords, visited_ids)
            visited_ids.remove(c[3])
            if coords_x is None:
                continue
            return coords_x[0] + int(c[1]), coords_x[1] + int(c[2])
        elif c[0] == "b":
            if c[1] not in coords.keys() or c[1] in visited_ids or c[2] not in coords.keys() or c[2] in visited_ids:
                print("SKIP b:", c[1], "not in coords", c[1] not in coords.keys(), "in visited_ids", c[1] in visited_ids)
                print("SKIP b:", c[2], "not in coords", c[2] not in coords.keys(), "in visited_ids", c[2] in visited_ids)
                continue
            visited_ids.append(c[1])
            coords_a = rec_coords(coords[c[1]], coords, visited_ids)
            visited_ids.remove(c[1])
            if coords_a is None:
                continue
            visited_ids.append(c[2])
            coords_b = rec_coords(coords[c[2]], coords, visited_ids)
            visited_ids.remove(c[2])
            if coords_b is None:
                continue
            return (coords_a[0] + coords_b[0]) // 2, (coords_a[1] + coords_b[1]) // 2
        elif c[0] == "i":
            if c[1] not in coords.keys() or c[1] in visited_ids:
                print("SKIP i:", c[1], "not in coords", c[1] not in coords.keys(), "in visited_ids", c[1] in visited_ids)
                continue
            visited_ids.append(c[1])
            coords_x = rec_coords(coords[c[1]], coords, visited_ids)
            visited_ids.remove(c[1])
            if coords_x is None:
                continue
            return coords_x
    return None

def number2(coords):
    print(rec_coords(coords["X"], coords, ["X"]))

def main():
    file = open("../res/7_2026")
    data = file.read().split("\n")

    coords = number1(data[:-1])
    number2(coords)

if __name__ == '__main__':
    main()