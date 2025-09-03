a = [-2, 2]
b = [-1, 1]

temp = input()
location = [0, 0]

location[1] = ord(temp[0]) - 96
location[0] = int(temp[1])

count = 0

for i in a:
    if 1 > location[0] + i or 8 < location[0] + i:
        continue
    for j in b:
        if location[1] + j <= 8 and location[1] + j >= 1:
            count += 1

for i in a:
    if 1 > location[1] + i or 8 < location[1] + i:
        continue
    for j in b:
        if location[0] + j <= 8 and location[0] + j >= 1:
            count += 1

print(count)


# =============================================================

# # 현재 나이트의 위치 입력받기
# input_data = input()
# row = int(input_data[1])
# column = int(ord(input_data[0])) - int(ord('a')) + 1

# # 나이트가 이동할 수 있는 8가지 방향 정의
# steps = [(-2, -1), (-1, -2), (1, -2), (2, -1), (2, 1), (1, 2), (-1, 2), (-2, 1)]

# # 8가지 방향에 대하여 각 위치로 이동이 가능한지 확인
# result = 0
# for step in steps:
#     # 이동하고자 하는 위치 확인
#     next_row = row + step[0]
#     next_column = column + step[1]
#     # 해당 위치로 이동이 가능하다면 카운트 증가
#     if next_row >= 1 and next_row <= 8 and next_column >= 1 and next_column <= 8:
#         result += 1

# print(result)