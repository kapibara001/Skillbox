def maximum(*args):
    maxint = 0

    for i in args:
        maxint = max(maxint, i)

    return maxint


print(maximum(5, 10))
print(maximum(maximum(5, 15), 22))