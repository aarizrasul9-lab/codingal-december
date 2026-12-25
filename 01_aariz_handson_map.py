numbers1 = [1, 2, 3, 4, 5, 6]
numbers2 = [7, 8, 9, 10, 11, 12]
result = map(lambda x, y: x + y, numbers1, numbers2)
print("Addition of two lists")
print(list(result))


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
def sq(n):
    return n*n
square = list(map(sq, nums))
print("Square of number in list")
print(square)