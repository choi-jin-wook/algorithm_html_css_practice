from collections import deque 

N, M = map(int, input().split())
graph = []
howmany = 0
visited = [[False] * 200] * 200
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

for i in range(N):
    temp = list(map(int, input()))
    graph.append(temp)


def bfs(y, x):
    queue = deque()
    queue.append((y, x))
    while queue:
        y, x = queue.popleft()
        # print(x, y)
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            # print(nx, ny)
            if nx < 0 or nx >= M or ny < 0 or ny >= N:
                continue

            if graph[ny][nx] == 0:
                continue

            if graph[ny][nx] == 1:
                graph[ny][nx] = graph[y][x] + 1
                queue.append((ny, nx))

    
    return graph[N - 1][M - 1]


print(bfs(0, 0))





# def bfs(graph, start, visited):
#     queue = deque([start] )
#     visited[start] = True
#     while queue:
#         v = queue.popleft()
#         print(v, end=" ")
#         for i in graph[v]:
#             if not visited[i]:
#                 queue.append(i)
#                 visited[i] = True

