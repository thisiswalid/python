def square_digits(num):
    data = ""
    for number in str(num):
        square = int(number) ** 2
        data += str(square)
    return int(data)
print(square_digits(123))

