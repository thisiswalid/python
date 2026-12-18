# def duplicate_encode(word):
#     word = word.lower()
#     result = ""
#
#     for ch in word:
#         if word.count(ch) == 1:
#             result += "("
#         else:
#             result += ")"
#
#     return result

word = "walid"
word = word.lower()
result = ""
for ch in word:
    if word.count(ch) == 1:
        result += "("
    else:
        result += ")"

print(result)