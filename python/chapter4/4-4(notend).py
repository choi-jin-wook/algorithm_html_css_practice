lengthX, lengthY = map(int, input().split())
y, x, direction = map(int, input().split())

ground = []

for i in range(lengthY):
    temp = list(map(int, input().split()))
    ground.append(temp)


j = 0

if direction == 0:
    steps = [[1, 0], [0, -1], [-1, 0], [0, 1]]
elif direction == 1:
    steps = [[0, 1], [1, 0], [0, -1], [-1, 0]]
elif direction == 2:
    steps = [[-1, 0], [1, 0], [1, 0], [0, -1]]
elif direction == 3:
    steps = [[0, -1], [-1, 0], [0, 1], [1, 0]]

moved = True

if ground[y][x] == 0:
    ground[y][x] = 1
    count = 1
else:
    count = 0

while moved:
    moved = False
    for i in range(4):
        dx = x + steps[i][1]
        dy = y + steps[i][0]
        print(dy, dx)
        if ground[dy][dx] == 0:
            print(ground[y][x])
            ground[y][x] = 1
            x = dx
            y = dy
            count = count + 1
            moved = True
            break
    
    
print(count)

# 4 4 
# 1 1 0
# 1 1 1 1
# 1 0 0 1
# 1 1 0 1
# 1 1 1 1
# 어찌저찌 품;;