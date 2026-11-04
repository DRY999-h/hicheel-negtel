# class player:
#     def __init__(self, name, skins):
#         self.name = name
#         self.skins = skins


# player1 = player("Erhem", 1)
# player2 = player("Enhee", 1)

# print(player1.name)
# print(player1.skins)

# print(player2.name)
# print(player2.skins)



# task 2
# class student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# student1 = student("Naraa", 17)
# student2 = student("Temuulen", 19)

# print(student1.name)
# print(student1.age)

# print(student2.name)
# print(student2.age)




# task 3
# class student:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

# student1 = student("Бат", 18, "12А")

# print(f"ner : {student1.name}")
# print(f"nas : {student1.age}")
# print(f"angi : {student1.grade}")




# task 4
# class student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

# student1 = student("Bat", 85)
# student2 = student("Saraa", 95)

# print(student1.name, student1.score, "onootoi")

# print(student2.name, student2.score, "onootoi")





# task 5
# class student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

#     def add_score(self):
#         self.score += 5

# student1 = student("Bat", 85)
# student1.add_score()
# student2 = student("Saraa", 95)
# student2.add_score()

# print(student1.name ,student1.score)
# print(student2.name ,student2.score)





# task 6
# class student:
#     def __init__(self, name, age ,grade):
        # self.name = name
        # self.age = age
        # self.grade = grade
    
    # def show_info(self):
    #     print(f"Ner : {student1.name}\nNas : {student1.age}\nAngi : {student1.grade}")

# student1 = student("Bat", 20, "12A")
# student1.show_info()





# task 7
# class student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

#     def check_result(self):
#         if self.score >= 60:
#             print(f"{self.name} : Tentssen")
#         else:
#             print(f"{self.name} : Tentseegui")

# student1 = student("Bat", 75)
# student2 = student("Naraa", 45)

# student1.check_result()
# student2.check_result()





# task 8
# class student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

#     def add_score(self):
#         self.score += 5

# student1 = student("Bat", 80)
# student1.add_score()
# student2 = student("Saraa", 95)
# student2.add_score()

# print(f"{student1.name} : {student1.score}")
# print(f"{student2.name} : {student2.score}")




# task 9
# class student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def birthday(self):
#         self.age += 1
#         print(f"{self.name} {self.age} nastai bollo")

# student1 = student("Сараа", 18)
# print(student1.age())
# student1.birthday()
# student1.birthday()




# task 10
# class student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score

#     def get_grade(self):
#         if self.score < 0 or self.score > 100:
#             print("Bolomjguiee")
#         elif self.score >= 90:
#             print(f"{self.name} : {self.score}  A  Dun avsan bna" )
#         elif self.score >= 80:
#             print(f"{self.name} : {self.score}  B  Dun avsan bna ")
#         elif self.score >= 70:
#             print(f"{self.name} : {self.score}  C  Dun avsan bna ")
#         elif self.score >= 60:
#             print(f"{self.name} : {self.score}  D  Dun avsan bna ")
#         else:
#             print(f"{self.name} : {self.score}  F  Dun avsan bna ")

# student1 = student("Bat", 80)
# student1.get_grade()
# student2 = student("Saraa", 93)
# student2.get_grade()
# student3 = student("Naraa", 76)
# student3.get_grade()
# student4 = student("Ganaa", 64)
# student4.get_grade()
# student5 = student("Toogoo", 59)
# student5.get_grade()






# task 11
# class student:
#     def __init__(self, name, irts):
#         self.name = name
#         self.irts = irts

#     def attend(self):
#         self.irts += 1

#     def show_attendace(self):
#         print(f"{self.name} irtsiin too : {self.irts}")

# student1 = student("Bat", 0)
# student2 = student("Saraa", 0)

# student1.attend()
# student1.attend()
# student1.attend()
# student2.attend()
# student2.attend()

# student1.show_attendace()
# student2.show_attendace()






# task 12
# class student:
#     def __init__(self, name, score, irtsiin_huvi):
#         self.name = name
#         self.score = score
#         self.irtsiin_huvi = irtsiin_huvi

#     def check_result(self):
#         if self.score >= 60:
#             if self.irtsiin_huvi >= 80:
#                 print(f"{self.name} : Tetntssen")
#             else:
#                 print(f"{self.name} : Tentseegui")
#         else:
#             print(f"{self.name} : Tentseegui")

# student1 = student("Bat", 80, 10)
# student2 = student("Saraa", 99, 100)

# student1.check_result()
# student2.check_result()



# task 13
# class Device:
#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price
# class Laptop(Device):
#     def __init__(self, brand, price, ram):
#         super().__init__(brand, price)
#         self.ram = ram
#     def show_info(self):
#         print(f"Uildverlegch: {self.brand}\nUne: {self.price}\nRAM: {self.ram} GB")
# laptop1 = Laptop("Apple", 4500000, 16)
# laptop1.show_info()


# #task 14
# class User:
#     def __init__(self, username, email):
#         self.username = username
#         self.email = email
# class Admin(User):
#     def __init__(self, username, email, permission):
#         super().__init__(username, email)
#         self.permission = permission
#     def show_info(self):
#         print(f"Hereglegchiin ner: {self.username}\nImeil: {self.email}\nErh: {self.permission}")
# admin1 = Admin("saraa", "saraa@example.com", "Full Access")
# admin1.show_info()


# #task 15
# class Character:
#     def __init__(self, name, health):
#         self.name = name
#         self.health = health
# class Mage(Character):
#     def __init__(self, name, health, mana):
#         super().__init__(name, health)
#         self.mana = mana
#     def cast_spell(self):
#         if self.mana < 10:
#             print("Mana hureltsehgui")
#         else:
#             self.mana -= 10
#     def show_info(self):
#         print(f"Ner: {self.name}\nAmi: {self.health}\nMana: {self.mana}")
# mage1 = Mage("Gandalf", 100, 25)
# mage1.cast_spell()
# mage1.cast_spell()
# mage1.cast_spell()
# mage1.show_info()