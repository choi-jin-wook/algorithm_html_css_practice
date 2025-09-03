hour = int(input())
count = 0


for i in range(hour + 1):
    for j in range(60):
        for k in range(60):
            string = str(i) + str(j) + str(k)
            for time in string:
                if time == '3':
                    count = count + 1
                    break


print(count)