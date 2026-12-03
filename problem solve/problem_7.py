def find_uniq(xs):
    for num in xs:
        if xs.count(num)==1:
            return num

print(find_uniq([1, 1, 3, 4,4, 5, 5,8]))