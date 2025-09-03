N = int(input())
graph = []

maxNum = -1
minNum = 101

for i in range(N):
    temp = list(map(int, input().split()))
    tempMaxNum = max(temp)
    tempMinNum = min(temp)

    if tempMaxNum > maxNum:
        maxNum = tempMaxNum

    if tempMinNum < minNum:
        minNum = tempMinNum

    graph.append(temp)


visited = [[-1 for i in range(N)] for i in range(N)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

def dfs(y, x, max):
    if graph[y][x] == 0:
        return False
    
    if visited[y][x] == 0:
        return False
    
    visited[y][x] = 0

    for i in range(4):
        nx = dx[i] + x
        ny = dy[i] + y

        if nx >= N or nx < 0 or ny >= N or ny < 0:
            continue
        if visited[ny][nx] == 0:
            continue
        if graph[ny][nx] > max:
            dfs(ny, nx, max)

    return True

maxResult = 0


for i in range(minNum, maxNum + 1):
    tempResult = 0
    for x in range(N):
        for y in range(N):
            if dfs(y, x, i):
                tempResult += 1

    if tempResult > maxResult:
        maxResult = tempResult


print(maxResult)