# task 1
# text = input()
# words = text.split()
# print(len(words))


# task 2
# words = input().split()
# longest = words[0]
# for word in words:
#     if len(word) > len(longest):
#         longest = word
# print(longest)


# task 3
# text = input().lower()
# vowels = "аэиоуөү"
# count = 0
# for i in text:
#     if i in vowels:
#         count += 1
# print(count)


# task 4
# text = input()
# word = input()
# words = text.split()
# print(words.count(word))


# task 5
# words = input().split()
# words.sort()
# result = " ".join(words)
# print(result)


# task 6
# words = input().split()
# for word in words:
#     if word == word[::-1]:
#         print(word, end=" ")


# task 7
# names = input().split()
# for name in names:
#     print(name, len(name))


# task 8
# text = input()
# max_count = 0
# max_char = ""
# for i in text:
#     count = text.count(i)
#     if count > max_count:
#         max_count = count
#         max_char = i
# print(max_char, max_count)


# task 9
# words = input().split()
# result = []
# for word in words:
#     if word not in result:
#         result.append(word)
# print(" ".join(result))


# task 10
# students = input().split()
# names = []
# scores = []
# for student in students:
#     name, score = student.split(":")
#     names.append(name)
#     scores.append(int(score))
# max_score = max(scores)
# for i in range(len(scores)):
#     if scores[i] == max_score:
#         print(names[i], scores[i])






# ############################  8md har tasknuud   ###################################
# task 1
# words = input().split()
# longest = ""
# second = ""
# for word in words:
#     if word not in words[:words.index(word)]:
#         if len(word) > len(longest):
#             second = longest
#             longest = word
#         elif len(word) > len(second) and len(word) < len(longest):
#             second = word
# print(second)


# task 2
# text = input()
# result = ""
# count = 1
# for i in range(1, len(text)):
#     if text[i] == text[i - 1]:
#         count += 1
#     else:
#         result += text[i - 1] + str(count)
#         count = 1
# result += text[-1] + str(count)
# print(result)



# task 3
# words = input().split()
# result = []
# for word in words:
#     result.append(word[::-1])
# print(" ".join(result))


# task 4
# words = input().split()
# a = "aeiou"
# max_count = 0
# max_word = ""
# for word in words:
#     count = 0
#     for i in word.lower():
#         if i in a:
#             count += 1
#     if count > max_count:
#         max_count = count
#         max_word = word
# print(max_word, max_count)


# task 5
# word1 = input().lower()
# word2 = input().lower()
# if sorted(word1) == sorted(word2):
#     print("YES")
# else:
#     print("NO")


# task 6
# words = input().split()
# unique = []
# for word in words:
#     if word not in unique:
#         unique.append(word)
# longest = 0
# second = 0
# for word in unique:
#     if len(word) > longest:
#         second = longest
#         longest = len(word)
#     elif len(word) > second and len(word) < longest:
#         second = len(word)
# for word in unique:
#     if len(word) == second:
#         print(word)
#         break


# task 7
# text = input().lower().replace(" ", "")
# if text == text[::-1]:
#     print("YES")
# else:
#     print("NO")


# task 8
# words = input().split()
# result = []
# for word in words:
#     for i in word:
#         if i.isdigit():
#             result.append(word)
#             break
# if len(result) > 0:
#     print(" ".join(result))
# else:
#     print("NO")


# task 9
# password = input()
# upper = 0
# lower = 0
# digit = 0
# special = 0
# for i in password:
#     if i.isupper():
#         upper += 1
#     elif i.islower():
#         lower += 1
#     elif i.isdigit():
#         digit += 1
#     elif i in "!@#$":
#         special += 1
# if len(password) >= 8 and upper > 0 and lower > 0 and digit > 0 and special > 0 and " " not in password:
#     print("STRONG")
# else:
#     print("WEAK")



# task 10
# students = input().split()
# names = []
# scores = []
# for student in students:
#     name, score = student.split(":")
#     names.append(name)
#     scores.append(int(score))
# highest = max(scores)
# print("Highest:", end=" ")
# for i in range(len(scores)):
#     if scores[i] == highest:
#         print(names[i], end=" ")
# average = sum(scores) / len(scores)
# print()
# print("Average:", round(average, 1))
# print("Above average:", end=" ")
# for i in range(len(scores)):
#     if scores[i] > average:
#         print(names[i], end=" ")
# print()
# print("Failed:", end=" ")

# for i in range(len(scores)):
#     if scores[i] < 60:
#         print(names[i], end=" ")