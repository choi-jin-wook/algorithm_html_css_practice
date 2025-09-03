num = int(input())
move = input().split()

x, y = 1, 1

for direction in move:
    if direction == 'L':
        if x > 1:
            x = x - 1
        else:
            continue
    elif direction == "R":
        if x < num:
            x = x + 1
        else:
            continue
    elif direction == 'U':
        if y > 1:
            y = y - 1
        else:
            continue
    elif direction == "D":
        if y < num:
            y = y + 1
        else:
            continue


print(y, x)


# 정답 코드

# n = int(input())
# moves = input().split()

# x, y = 1, 1

# # 이동 방향 정의
# dx = [0, 0, -1, 1]  # L, R, U, D에 따른 x 이동
# dy = [-1, 1, 0, 0]  # L, R, U, D에 따른 y 이동
# directions = ['L', 'R', 'U', 'D']

# for move in moves:
#     for i in range(4):
#         if move == directions[i]:
#             nx = x + dx[i]
#             ny = y + dy[i]
#             # 공간을 벗어나는지 확인
#             if 1 <= nx <= n and 1 <= ny <= n:
#                 x, y = nx, ny
#             break  # 방향 찾았으면 더 이상 검사할 필요 없음

# print(y, x)
