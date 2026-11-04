# def linear_search(L , j):
#     for i in range(len(L)):
#         if L[i] == j: 
#             return i
#     return -1
# nums = [7, 3, 9, 4, 1, 8]
# print(linear_search(nums, 4))
# a = list(map(int, input().split()))
# b = int(input())
# result = linear_search (a, b)
# print(result)




# def linear (L, t):
#     for x, i in enumerate(L):
#         if i == t:
#             return x
#     return - 1
# a = list(map(int, input().split()))
# b = int(input())
# result = linear(a, b)
# print(result)




# task 1
# def linear (L, t):
    # for x, i in enumerate(L):
    #     if i == t:
    #         return x
    # return - 1
# a = list(map(int, input().split()))
# numbers = [10, 25, 7, 40, 15]
# b = int(input())
# if linear(numbers, b) != - 1:
#     print("Oldloo")
# else:
#     print("Oldsongui")



# task 2
# def linear (L, t):
#     for x, i in enumerate(L):
#         if i == t:
#             return x
#     return - 1
# numbers = [5, 12, 8, 20, 3]
# target = int(input())
# result = linear (numbers, target)
# print(result)


# task 3
# def linear (L, t):
#     for x, i in enumerate(L):
#         if i == t:
#             return x
#     return - 1
# numbers = [4, 7, 4, 9, 4, 2]
# a = int(input())
# result = linear (numbers, a)
# print(result)


# task 4
# def linear (L, t):
#     count = 0
#     for i in L:
#         if i == t:
#             count += 1
#     return count
# numbers = [5, 2, 5, 8, 5, 1, 5]
# a = int(input())
# print(linear(numbers, a))


# task 5
# def nana(a,b):
#     erhem = -1
#     for i in range(len):
#         if a[i]==b:
#             erhem = i
#     return erhem
# a = list(map(int,input(":").split()))d
# b = int(input("p"))
# print(nana(a,b))


# task 6
# def linear (L, t):
#     for x, i in enumerate(L):
#         if i == t:
#             return x
#     return - 1
# students = ["Bat", "Saraa", "Bold", "Anu", "Temuulen"]
# c = input()
# if linear(students, c) != -1:
#     print("Oldloo")
# else:
#     print("Oldsongui")


# task 7
# def linear (L, t):
#     for x, i in enumerate(L):
#         if i == t:
#             return x
#     return -1
# numbers = [-5, -2, -8, 4, 7, 10]
# a = int(input())


# task 8
# numbers = list(map(int,input("toonuud og: ").split()))
# index = -1

# for i in range(len(numbers)):
#     if numbers[i] > 15:
#         index = i
#         break
# if index == -1:
#     print("oldsongui")
# else:
#     print(numbers[i])

# task 9
# def a(students, target):
#     for i in students:
#         if i[0] == target:
#             return i [1]
#     return -1


# students = []
# m = int(input("heden listtein: "))

# for i in range(m):
#     name = input("ner: ")
#     age = int, input("nas: ").split()
#     students.append([name, age])


# target = input("haih ner: ")

# print(a(students, target))







######################################






# task 1
# numbers = list(map(int,input("toonuud og: ").split()))

# for i in range(len(numbers)):
#     if numbers[i] % 2 != 0:
#         print(i)
#         break

# def ehnii_sondgoi_index(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] % 2 != 0:
#             return i

# numbers = list(map(int,input("toonuud og; ").split()))

# print(ehnii_sondgoi_index(numbers))
# task 2
# def ih_too(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] > 10:
#             return numbers[i]

# numbers = list(map(int,input("toonuud og: ").split()))
# print(ih_too(numbers))

# task 3
# def tegiin_index(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] == 0:
#             return [i]

# numbers = list(map(int,input("toonuud og: ").split()))
# print(tegiin_index(numbers))

# task 4
# def ih_too(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] > 5 :
#             return numbers[i]

# numbers = list(map(int,input('toonuud og: ').split()))
# print(ih_too(numbers))

# task 5
# def sorog_too(numbers):
#     count = 0
#     for i in range(len(numbers)):
#         if numbers[i] < 0:
#             count += 1
#     return count

# numbers = list(map(int,input("toonuud og: ").split()))
# print(sorog_too(numbers))

# task 6
# def target_baga(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] < target:
#             return numbers[i]

# numbers = list(map(int,input("toonuud og: ").split()))
# target = int(input("target og; "))
# print(target_baga(numbers))'

# task 7
# def ih_tegsh(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] % 2 == 0:
#             return numbers[i]
        
# numbers = list(map(int,input("toonuud og: ").split()))
# print(ih_tegsh(numbers))

# task 8
# def nuhtsol(numbers):
#     for i in range(len(numbers)):
#         if numbers[i] > 15 and numbers[i] % 2 != 0:
#             return i

# numbers = list(map(int,input("toonuud og: ").split()))
# print(nuhtsol(numbers))

# task 9
# def ehnii_80_aas_deesh(students):
#     for student in students:          
#         if student[1] > 80:
#             return student[0]
#     return "80-аас дээш оноотой сурагч алга"


# students = []

# n = int(input("Сурагчдын тоо: "))

# for i in range(n):
#     name = input("Нэр: ")
#     score = int(input("Оноо: "))
#     students.append([name, score])

# print(ehnii_80_aas_deesh(students))

# task 10
# def suuliin_sondgoi_index(numbers):
#     index = -1
#     for i in range(len(numbers)):
#         if numbers[i] % 2 != 0:
#             index = i
#     return index

# numbers = [4, 7, 10, 13, 8, 21, 6]
# print(suuliin_sondgoi_index(numbers))

# task 11
# def buh_index(numbers, target):
#     indexuud = []
#     for i in range(len(numbers)):
#         if numbers[i] == target:
#             indexuud.append(i)
#     return indexuud

# numbers = [4, 7, 4, 9, 4, 2, 4]
# target = int(input("Haih too: "))
# indexuud = buh_index(numbers, target)

# if len(indexuud) == 0:
#     print("oldsongui")
# else:
#     for i in indexuud:
#         print(f"Index: {i}")

# task 12
# def onoo_shalgah(students, ner):
#     for student in students:
#         if student[0] == ner:
#             if student[1] >= 60:
#                 return "Tentssen"
#             else:
#                 return "Tentseegui"
#     return "Oldsongui"

# students = [
#     ["Bat", 65],
#     ["Saraa", 82],
#     ["Bold", 74],
#     ["Anu", 91],
#     ["Temuulen", 78]
# ]
# ner = input("Ner: ")
# print(onoo_shalgah(students, ner))