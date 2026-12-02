import math
#
# def is_int(num):
#     if num < 0:
#         return False
#
#     root = math.sqrt(num)
#
#     if int(root) == root:
#         return True
#     else:
#         return False
# print(is_int(-4))

def is_square(n):
    if n < 0:
        return False

    root = math.sqrt(n)
    if int(root) == root:
        return True
    else:
        return False


print(is_square(25))