import matplotlib.pyplot as plt

def number1(data):
    maximum = 0
    for i in range(len(data) - 1):
        x, y = data[i].split(",")
        for j in range(i):
            a, b = data[j].split(",")
            tmp = (int(x) - int(a) + 1) * (int(y) - int(b) + 1)
            if tmp > maximum:
                maximum = tmp
            tmp = (int(a) - int(x) + 1) * (int(y) - int(b) + 1)
            if tmp > maximum:
                maximum = tmp
            tmp = (int(x) - int(a) + 1) * (int(b) - int(y) + 1)
            if tmp > maximum:
                maximum = tmp
            tmp = (int(a) - int(x) + 1) * (int(b) - int(y) + 1)
            if tmp > maximum:
                maximum = tmp
    print(maximum)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f"({self.x}, {self.y})"

class Line:
    def __init__(self, p1, p2):
        if p1.x == p2.x:
            if p1.y < p2.y:
                self.p1 = p1
                self.p2 = p2
            else:
                self.p1 = p2
                self.p2 = p1
            self.axis = "x"
        elif p1.y == p2.y:
            if p1.x < p2.x:
                self.p1 = p1
                self.p2 = p2
            else:
                self.p1 = p2
                self.p2 = p1
            self.axis = "y"
        else:
            print("ERROR: same point")
            self.p1 = p1
            self.p2 = p2
    def __str__(self):
        return f" Line: ({self.p1}, {self.p2})"

class Square:
    def __init__(self, p1, p2):
        if p1.x < p2.x:
            if p1.y < p2.y:
                self.left_top = Point(p1.x, p1.y)
                self.right_top = Point(p2.x, p1.y)
                self.left_bottom = Point(p1.x, p2.y)
                self.right_bottom = Point(p2.x, p2.y)
            else:
                self.left_top = Point(p1.x, p2.y)
                self.right_top = Point(p2.x, p2.y)
                self.left_bottom = Point(p1.x, p1.y)
                self.right_bottom = Point(p2.x, p1.y)
        else:
            if p1.y < p2.y:
                self.left_top = Point(p2.x, p1.y)
                self.right_top = Point(p1.x, p1.y)
                self.left_bottom = Point(p2.x, p2.y)
                self.right_bottom = Point(p1.x, p2.y)
            else:
                self.left_top = Point(p2.x, p2.y)
                self.right_top = Point(p1.x, p2.y)
                self.left_bottom = Point(p2.x, p1.y)
                self.right_bottom = Point(p1.x, p1.y)

    def __str__(self):
        return "Square(lt:{}, rt:{}, lb:{}, rb:{})".format(self.left_top, self.right_top, self.left_bottom, self.right_bottom)

    def square_size(self):
        return ((self.right_top.x - self.left_top.x + 1)
                * (self.left_bottom.y - self.left_top.y + 1))

def number2_2(data):
    squares = []
    for i in range(len(data)):
        x, y = data[i].split(",")
        for j in range(i):
            a, b = data[j].split(",")
            if int(y) == 50265 or int(b) == 50265 or int(y) == 48498 or int(b) == 48498:
                square = Square(Point(int(x), int(y)), Point(int(a), int(b)))
                squares.append((square.square_size(), square))
    while True:
        max_idx, max_sq, max_size = max_square(squares)
        print("Square", max_idx, max_sq, max_size)
        if max_sq is None:
            print("ERROR: no square")
            break
        if not max_sq.right_top.y == 50265 or max_sq.right_bottom.y == 48498:
            squares.pop(max_idx)
            continue
        collision = False
        checker = [False, False, False, False]
        check_lt = False
        check_rt = False
        check_lb = False
        check_rb = False
        lt_idx = []
        lb_idx = []
        rt_idx = []
        rb_idx = []
        for i in range(len(data)):
            x, y = data[i].split(",")
            x = int(x)
            y = int(y)
            #print(Point(int(x), int(y)))
            '''
            if max_sq.left_top.x < x < max_sq.right_top.x and y <= max_sq.left_top.y:
                checker[0] = True
            if max_sq.left_top.x < x < max_sq.right_top.x and y >= max_sq.right_bottom.y:
                checker[1] = True
            if max_sq.left_top.y < y < max_sq.left_bottom.y and x <= max_sq.left_top.x:
                checker[2] = True
            if max_sq.left_top.y < y < max_sq.left_bottom.y and x >= max_sq.right_bottom.x:
                checker[3] = True
            if x <= max_sq.left_top.x and y <= max_sq.left_top.y:
                check_lt = True
                lt_idx.append(i)
            if x >= max_sq.right_top.x and y <= max_sq.right_top.y:
                check_rt = True
                rt_idx.append(i)
            if x <= max_sq.left_bottom.x and y >= max_sq.left_bottom.y:
                check_lb = True
                lb_idx.append(i)
            if x >= max_sq.right_bottom.x and y >= max_sq.right_bottom.y:
                check_rb = True
                rb_idx.append(i)'''

            if max_sq.left_top.x < x < max_sq.right_top.x and max_sq.left_top.y < y < max_sq.left_bottom.y:
                print(x, y)
                collision = True
                break
        #print(collision)
        '''
        if check_lb and check_lt:
            checker[2] = True
        if check_rb and check_rt:
            checker[3] = True
        if check_lt and check_rt:
            checker[0] = True
        if check_rb and check_lb:
            checker[1] = True'''
        if not collision:# and checker[0] and checker[1] and checker[2] and checker[3]:
            print(max_idx, max_sq, max_size, checker)
            plot(data, max_sq)
            return
        squares.pop(max_idx)

def number2(data):
    squares = []
    for i in range(len(data)):
        x, y = data[i].split(",")
        for j in range(i):
            a, b = data[j].split(",")
            square = Square(Point(int(x), int(y)), Point(int(a), int(b)))
            squares.append((square.square_size(), square))
    while True:
        max_idx, max_sq, max_size = max_square(squares)
        print("Square", max_idx, max_sq, max_size)
        if max_sq is None:
            print("ERROR: no square")
            break
        collision = False
        checker = [False, False, False, False]
        for i in range(len(data)):
            x, y = data[i].split(",")
            a, b = data[(i + 1) % len(data)].split(",")
            #print(Point(int(x), int(y)), Point(int(a), int(b)))
            line = Line(Point(int(x), int(y)), Point(int(a), int(b)))
            line_left = Line(max_sq.left_top, max_sq.left_bottom)
            line_right = Line(max_sq.right_top, max_sq.right_bottom)
            line_top = Line(max_sq.left_top, max_sq.right_top)
            line_bottom = Line(max_sq.left_bottom, max_sq.right_bottom)

            check_bottom = max_sq.left_bottom.x + (max_sq.right_bottom.x - max_sq.left_bottom.x) // 2
            check_top = max_sq.left_top.x + (max_sq.right_top.x - max_sq.left_top.x) // 2
            check_left = max_sq.left_top.y + (max_sq.left_bottom.y - max_sq.left_top.y) // 2
            check_right = max_sq.right_top.y + (max_sq.right_bottom.x - max_sq.right_top.x) // 2

            print_line_box(line, max_sq)
            if line.axis == "x":
                if line.p1.x < check_top:
                    print("1", line)
                    checker[0] = True
                if line.p1.x > check_bottom:
                    print("2", line)
                    checker[1] = True
                #check with top/bottom
                if line.p1.y <= line_top.p1.y <= line.p2.y and line_top.p1.x < line.p1.x < line_top.p2.x and line_left.p1.x < line.p2.x < line_right.p1.x:
                    collision = True
                    break
                if line.p1.y <= line_bottom.p1.y <= line.p2.y and line_bottom.p1.x < line.p1.x < line_bottom.p2.x and line_left.p1.x < line.p1.x < line_right.p1.x:
                    collision = True
                    break
            elif line.axis == "y":
                # check with left/right
                if line.p1.y < check_left:
                    print("3", line)
                    checker[2] = True
                if line.p1.y > check_right:
                    print("4", line)
                    checker[3] = True
                if line.p1.x <= line_left.p1.x <= line.p2.x and line_left.p1.y < line.p1.y < line_left.p2.y and line_top.p1.y < line.p2.y < line_bottom.p1.y:
                    collision = True
                    break
                if line.p1.x <= line_right.p1.x <= line.p2.x and line_right.p1.y < line.p1.y < line_right.p2.y and line_top.p1.y < line.p1.y < line_bottom.p1.y:
                    collision = True
                    break
            else:
                print("ERROR: wrong axis")
        #print(collision)
        if not collision and checker[0] and checker[1] and checker[2] and checker[3]:
            print(max_idx, max_sq, max_size, checker)
            break
        squares.pop(max_idx)

def print_line_box(line, max_sq):
    for j in range(10):
        for i in range(15):
            if (i, j) == (max_sq.left_top.x, max_sq.left_top.y) or (i, j) == (max_sq.right_top.x, max_sq.right_top.y) or (i, j) == (max_sq.left_bottom.x, max_sq.left_bottom.y) or (i, j) == (max_sq.right_bottom.x, max_sq.right_bottom.y):
                if (i, j) == (line.p1.x, line.p1.y) or (i, j) == (line.p2.x, line.p2.y):
                    print("#", end="")
                else:
                    print("H", end="")
            elif (i, j) == (line.p1.x, line.p1.y) or (i, j) == (line.p2.x, line.p2.y):
                print("_", end="")
            else:
                print(".", end="")
        print()

def plot(data, square):
    x1 = []
    y1 = []
    x2 = [int(square.left_top.x), int(square.right_top.x), int(square.right_bottom.x), int(square.left_bottom.x), int(square.left_top.x)]
    y2 = [int(square.left_top.y), int(square.right_top.y), int(square.right_bottom.y), int(square.left_bottom.y), int(square.left_top.y)]
    for i in range(len(data)):
        x, y = data[i].split(",")
        x1.append(int(x))
        y1.append(int(y))
    x1.append(int(data[0].split(",")[0]))
    y1.append(int(data[0].split(",")[1]))

    plt.figure(figsize=(10, 6), dpi=300)  # Größere Figur und höhere Auflösung
    plt.plot(x1, y1, marker='o', markersize=1, label='Polygon', color='blue')  # Punkte zeichnen
    plt.fill(x1, y1, alpha=0.3, color='blue')  # Polygon ausfüllen
    plt.plot(x2, y2, marker='x', markersize=1, label='Square', color='red')  # Punkte zeichnen
    plt.fill(x2, y2, alpha=0.4, color='red')  # Polygon ausfüllen
    plt.title('Polygon')
    plt.xlabel('X-Achse')
    plt.ylabel('Y-Achse')
    plt.grid()
    plt.axis('equal')  # Gleiche Skalierung für die Achsen
    plt.legend()
    plt.savefig('polygon_high_quality.png', dpi=300)
    plt.show()

def max_square(squares):
    max_value = 0
    max_sq = None
    max_idx = -1
    for i in range(len(squares)):
        s, sq = squares[i]
        if s > max_value:
            max_value = s
            max_sq = sq
            max_idx = i
    return max_idx, max_sq, max_value



def main():
    file = open("../res/9_2025")
    data = file.read().split("\n")

    number1(data)
    #number2(data[:-1])
    number2_2(data[:-1])

if __name__ == '__main__':
    main()