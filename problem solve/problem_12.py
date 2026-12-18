def square_sum(numbers):
    sum = 0
    for number in numbers:
        sum += number ** 2
    return sum
print(square_sum([1, 2, 2]))