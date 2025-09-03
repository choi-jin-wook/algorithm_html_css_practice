def recursive_function(i):
    if i == 100:
        return
    print("recursive function")
    recursive_function(i + 1)
    print(i, "recursive function end")



recursive_function(0)