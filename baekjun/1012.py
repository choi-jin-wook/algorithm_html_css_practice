import sys
sys.setrecursionlimit(10**6) # 이거 꼭 붙여주가

T = int(input())

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

def dfs(y, x):
    if graph[y][x] == 0:
        return False
    
    if visited[y][x] == 0:
        return False
    
    visited[y][x] = 0

    for i in range(4):
        nx = dx[i] + x
        ny = dy[i] + y

        if nx >= M or nx < 0 or ny >= N or ny < 0:
            continue
        if visited[ny][nx] == 0:
            continue
        if graph[ny][nx] == 1:
            dfs(ny, nx)

    return True

for j in range(T):
    M, N, K = map(int, input().split())
    graph = [[0 for i in range(M)] for i in range(N)]
    visited = [[-1 for i in range(M)] for i in range(N)]
    count = 0


    for i in range(K):
        x, y = map(int, input().split())
        graph[y][x] = 1

    for a in range(M):
        for b in range(N):
            if dfs(b, a):
                count += 1

    print(count)



