
def find_it(seq):
    for i in seq:
        count = seq.count(i)

        if count % 2 != 0:
            return i
print(find_it([8, 8, 8, 5, 5, 2, 2]))