# task 1
# num = int(input("Too: "))
# if num == 0:
#     print("Тэг")
# else:
#     if num > 0:
#         print("Эерэг")
#     else:
#         print("Сөрөг")
#     if num % 2 == 0:
#         print("Тэгш")
#     else:
#         print("Сондгой")


# task 2 
# score = int(input("Too: "))
# if score < 0 or score > 100:
#     print("Буруу оноо")
# elif score >= 90:
#     print("A")
# elif score >= 80:
#     print("B")
# elif score >= 70:
#     print("C")
# elif score >= 60:
#     print("D")
# else:
#     print("F")


# task 3
# year = int(input("On oruul: "))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("Undur jil")
# else:
#     print("Undur jil bish")



# task 4
# a = int(input("A TAL UG: "))
# b = int(input("B TAL UG: "))
# c = int(input("C TAL UG: "))
# if a + b <= c or a + c <= b or b + c <= a:
#     print("Gurvaljin uusgehgui")
# elif a == b == c:
#     print("Tegsh talt")
# elif a == b or a == c or b == c:
#     print("Adil hajuut")
# else:
#     print("Engiin")


# task 5
# km = int(input("km : "))
# hour = int(input())
# if km <= 2:
#     price = 3000
# else:
#     price = 3000 + (km - 2) * 1500
# if hour >= 22 or hour <= 5:
#     price += 2000
# print(price)



# task 6
# n = int(input("too : "))
# total = 0
# for i in range(1, n + 1):
#     if i % 2 == 0:
#         total += i
# print(total)



# task 7
# n = int(input("Too : "))
# total = 0
# while n > 0:
#     digit = n % 10
#     total += digit
#     n //= 10
# print(total)



# task 8
# n = int(input("Too: "))
# reverse = 0
# while n > 0:
#     digit = n % 10
#     reverse = reverse * 10 + digit
#     n //= 10
# print(reverse)


# task 9
# n = int(input("hedn too : "))
# for i in range(1, n + 1):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizBuzz", end=" ")
#     elif i % 3 == 0:
#         print("Fiz", end=" ")
#     elif i % 5 == 0:
#         print("Buzz", end=" ")
#     else:
#         print(i, end=" ")


# task 10
# secret = 37
# count = 0
# while count < 5:
#     n = int(input("target : "))
#     count += 1
#     if n > secret:
#         print("Ih baina")
#     elif n < secret:
#         print("Baga baina")
#     else:
#         print(f"ZOW BNA,{count} OROLDLOGOOR TAALAA.")
#         break
# if count == 5 and n != secret:
#     print(f"{count} OROLDLOGO DUUSLAA,Yalagdsan!")



# task 11
# n = int(input("Too: "))
# for i in range(1, n + 1):
#     for j in range(1, n + 1):
#         print(i * j, end=" ")
#     print()


# task 12
# n = int(input("Too: "))
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))



# task 13
# def find_pairs(arr, target):
#     pairs = []
#     for i in range(len(arr)):
#         for j in range(i + 1, len(arr)):
#             if arr[i] + arr[j] == target:
#                 pairs.append((arr[i], arr[j]))
#     return pairs
# arr = list(map(int, input("LISTEE UG: ").split()))
# target = int(input("target : "))
# print(find_pairs(arr, target))


# task 14
# def most_frequent(arr):
#     max_count = 0
#     result = 0
#     for i in range(len(arr)):
#         count = 0
#         for j in range(len(arr)):
#             if arr[i] == arr[j]:
#                 count += 1
#         if count > max_count:
#             max_count = count
#             result = arr[i]
#     return (result, max_count)
# arr = list(map(int, input("LISTEE UG: ").split()))
# print(most_frequent(arr))


# task 15
# def row_col_sums(matrix):
#     rows = []
#     cols = []
#     for i in range(len(matrix)):
#         total = 0
#         for j in range(len(matrix[i])):
#             total += matrix[i][j]
#         rows.append(total)
#     for j in range(len(matrix[0])):
#         total = 0
#         for i in range(len(matrix)):
#             total += matrix[i][j]
#         cols.append(total)
#     return (rows, cols)
# matrix = []
# n = int(input("Too : "))
# for i in range(n):
#     row = list(map(int, input("LISTEE UG: ").split()))
#     matrix.append(row)
# print(row_col_sums(matrix))


# task 16
# def remove_duplicates(arr):
#     result = []
#     seen = set()
#     for i in arr:
#         if i not in seen:
#             result.append(i)
#             seen.add(i)
#     return result
# arr = list(map(int, input("LISTEE UG: ").split()))
# print(remove_duplicates(arr))



# task 17
# def word_count(text):
#     words = text.split()
#     result = {}
#     for word in words:
#         if word in result:
#             result[word] += 1
#         else:
#             result[word] = 1
#     return result
# text = str(input("JIMSNUUDEE ORUUL: "))
# print(word_count(text))


# task 18
# def averages(grades):
#     avg = {}
#     max_avg = 0
#     best_student = ""
#     for name in grades:
#         total = sum(grades[name])
#         average = total / len(grades[name])
#         avg[name] = average
#         if average > max_avg:
#             max_avg = average
#             best_student = name
#     return avg, best_student
# grades = {
#     "Anar": [80, 90, 70],
#     "Bold": [60, 75, 90],
#     "Saraa": [95, 85, 90]
# }
# print(averages(grades))



# task 19
# python = {"Anar", "Bold", "Saraa", "Dorj"}
# math = {"Bold", "Gerel", "Dorj"}
# both = python & math
# only_python = python - math
# only_math = math - python
# total = python | math
# print("Hoyuland ni yavdag:", both)
# print("Zuvhun Python:", only_python)
# print("Zuvhun Math:", only_math)
# print("Niit suragch:", len(total))



# task 20
# def farthest_point(points):
#     max_distance = -1
#     farthest = None
#     for point in points:
#         x, y = point
#         distance = x**2 + y**2
#         if distance > max_distance:
#             max_distance = distance
#             farthest = point
#     return farthest, max_distance
# n = int(input())
# points = []
# for i in range(n):
#     x, y = map(int, input().split())
#     points.append((x, y))
# print(farthest_point(points))



# task 21
# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True
# def primes_up_to(n):
#     result = []
#     for i in range(2, n + 1):
#         if is_prime(i):
#             result.append(i)
#     return result
# num = int(input("Too oruul: "))
# print("Anhnii too esehiig :", is_prime(num))
# print("Anhnii toonuud:", primes_up_to(num))



# task 22
# def find_all(arr, x):
#     result = []
#     for i in range(len(arr)):
#         if arr[i] == x:
#             result.append(i)
#     return result
# arr = list(map(int, input("Toonuudaa oruul : ").split()))
# x = int(input("target : "))
# print(find_all(arr, x))



# task 23
# def find_phone(book, name):
#     for person in book:
#         n, phone = person
#         if n == name:
#             return phone
#     return "Oldsongui"
# book = [
#     ("Anar", "99112233"),
#     ("Bold", "88001122"),
#     ("Saraa", "95553344")
# ]
# name = input("Ner : ")
# print(find_phone(book, name))



# task 24
# def bs_steps(arr, x):
#     low = 0
#     high = len(arr) - 1
#     steps = 0
#     while low <= high:
#         mid = (low + high) // 2
#         steps += 1
#         if arr[mid] == x:
#             return mid, steps
#         elif arr[mid] < x:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return -1, steps
# arr = list(map(int, input("toonuud oruul: ").split()))
# x = int(input("target : "))
# print(bs_steps(arr, x))



# task 25
# def search_insert(arr, x):
#     low = 0
#     high = len(arr) - 1
#     while low <= high:
#         mid = (low + high) // 2
#         if arr[mid] == x:
#             return mid
#         elif arr[mid] < x:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return low
# arr = list(map(int, input("Toonuud oruul: ").split()))
# x = int(input("target : "))
# print(search_insert(arr, x))




# task 26
# def bubble_sort(arr):
#     arr = arr.copy()
#     count = 0
#     n = len(arr)
#     for i in range(n):
#         swapped = False
#         for j in range(n - 1 - i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 count += 1
#                 swapped = True
#         if swapped == False:
#             break
#     return arr, count
# arr = list(map(int, input("Toonuud oruul: ").split()))
# print(bubble_sort(arr))



# task 27
# def selection_sort(arr):
#     arr = arr.copy()
#     n = len(arr)
#     for i in range(n - 1):
#         min_index = i
#         for j in range(i + 1, n):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#         arr[i], arr[min_index] = arr[min_index], arr[i]
#         print(i + 1, "-r alham:", arr)
#     return arr
# arr = list(map(int, input("Toonuud oruul: ").split()))
# selection_sort(arr)



# task 28
# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#     result = []
#     i = 0
#     j = 0
#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1
#     result += left[i:]
#     result += right[j:]
#     return result
# def sort_unique(arr):
#     sorted_arr = merge_sort(arr)
#     result = []
#     for num in sorted_arr:
#         if len(result) == 0 or result[-1] != num:
#             result.append(num)
#     return result
# arr = list(map(int, input("Toonuud oruul: ").split()))
# print(sort_unique(arr))



# task 29
# def top_three(scores):
#     arr = []
#     for name in scores:
#         arr.append((scores[name], name))
#     arr.sort(reverse=True)
#     result = []
#     for i in range(min(3, len(arr))):
#         result.append(arr[i][1])
#     return result
# scores = {}
# n = int(input("Heden suragch : "))
# for i in range(n):
#     name = input("Ner: ")
#     score = int(input("Onoo: "))
#     scores[name] = score
# print(top_three(scores))



# task 30
# n = int(input("Heden suragch : "))
# scores = []
# for i in range(n):
#     score = int(input("ONOO: "))
#     scores.append(score)
# scores.sort()
# total = 0
# count = 0
# for score in scores:
#     total += score
# average = total / n
# for score in scores:
#     if score > average:
#         count += 1
# print("Eremblegdsen:", scores)
# print("Hamgiin ih:", scores[-1])
# print("Hamgiin baga:", scores[0])
# print("Dundaj:", average)
# print("Dundjaas deesh:", count)