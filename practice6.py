data = [
    [0, 1, 1, 0, 1, 0],
    [1, 0, 1, 0, 1, 0],
    [1, 1, 2, 1, 1, 1]
]

def abc(data):
    for y in range(3):
        for x in range(6):
            if data[y][x] == 2:
                print("当たり")
abc(data)