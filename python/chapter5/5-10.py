# N, M = map(int, input().split())

# graph = []
# result = 0

# for i in range(N):
#     temp = list(map(int, input()))
#     graph.append(temp)


# def dfs(y, x):
#     if x < 0 or x > M - 1 or y < 0 or y > N - 1:
#         return False
    
#     if graph[y][x] == 0:
#         graph[y][x] = 1
#         dfs(y + 1, x)
#         dfs(y - 1, x)
#         dfs(y, x + 1)
#         dfs(y, x - 1)
#         return True
#     else: 
#         return False

# for y in range(M):
#     for x in range(N):
#         if dfs(y, x) == True:
#             result += 1

# print(result)


# 15 14
# 00000011110000
# 11111011111110
# 11011101011110
# 11011101000000
# 11011111111111
# 11011111111100
# 11000000011111
# 01111111111111
# 00000000011111
# 01111111110000
# 00011111110000
# 00000011110000
# 11111111110011
# 11100011111111
# 11100011111111

N, M = map(int, input().split())
graph = []


for i in range(N):
    temp = list(map(int, input()))
    graph.append(temp)

def dfs(y, x):
    if x < 0 or x >= M or y < 0 or y >= N:
        return False
    if graph[y][x] == 0:
        graph[y][x] = 1
        dfs(y + 1, x)
        dfs(y - 1, x)
        dfs(y, x + 1)
        dfs(y, x - 1)
        return True
    else:
        return False
    

count = 0
for y in range(N):
    for x in range(M):
        print(y, x)
        if dfs(y, x) == True:
            count += 1


print(count)