from collections import deque
import sys
input = sys.stdin.readline


N, M, K, X = map(int, input().split())

graph = [[] for _ in range(N + 1)]
distance = [0] * (N + 1)
# print(distance)

for i in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)

queue = deque()
queue.append(X)


while queue:
    v = queue.popleft()

    for i in graph[v]:
        if distance[i] == 0:
            queue.append(i)
            distance[i] = distance[v] + 1

isNotPresent = True

# print(distance)
for i in range(1, N + 1):
    if distance[i] == K:
        isNotPresent = False
        print(i)

if isNotPresent:
    print(-1)


# 4 4 2 1
# 1 2
# 1 3
# 2 3
# 2 4