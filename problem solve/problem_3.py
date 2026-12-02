def narcissistic( value ):
    total = 0
    num = len(str(value))
    for i in str(value):
        result = int(i) ** num
        total = total + result

    if total == value:
        return True
    else:
        return False
print(narcissistic(234))