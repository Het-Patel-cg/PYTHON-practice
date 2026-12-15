# def make_counter():
#     count = 0
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#     return increment
# counter = make_counter()
# print(counter())  
# print(counter())  
# print(counter())


# count = 0

# def increment():
#     global count
#     count += 1
#     return count

# print(increment())
# print(increment())
# print(increment())



# square = lambda number: number * number
# print(square(5))


# check_num = lambda a: "positive" if a > 0 else "negative" if a<0 else "zero"

# print(check_num(0))


# check_marks = lambda marks: "A" if marks >= 90 else "B" if marks >= 80 else "fail" if marks <= 35 else "C"

# print(check_marks(34)) 


# numbers = [23, 15, 42, 31, 18]

# result = sorted(numbers, key=lambda n: n % 10)

# print(result)

# import math
# print(math.ceil(5.2))



# import datetime
# print(datetime.datetime.now().year)


# import het

# print("module name:", __name__)

# def greet():
#     print("hello students")



# numbers = [1, 2, 3, 4, 5];
# result = numbers.pop(3)
# print(numbers)



# numbers = [1, 2, 3, 4, 5];
# result = numbers.append(2);
# print(numbers)



# numbers = [1, 2, 3, 4, 5];
# result = numbers.insert(6,7);
# print(numbers)



# numbers = [1, 2, 3, 4, 5];
# result = numbers.extend([6,7]);
# print(numbers)


# numbers = [1, 2, 3, 4, 5];
# result = numbers.remove(3)
# print(numbers)

# numbers = [1, 2, 3, 4, 5];
# result = numbers.clear()
# print(numbers)


# numbers = [1, 2, 3, 4, 5];
# result = numbers.index(5)
# print(result)


# numbers = [1, 2, 3, 4, 5,3];
# result = numbers.count(3)
# print(result)



# numbers = [5,2,1,3,4];
# result = numbers.sort()
# print(numbers)



# numbers = [1, 2, 3, 4, 5];
# result = numbers.reverse()
# print(numbers)



# numbers = [1, 2, 3, 4, 5];
# del numbers[2]
# print(numbers)

# for matrix input code #

# row = int(input("enter any number of rows: "))
# col = int(input("enter any number of columns: "))
# matrix = []         
# for i in range(row):
#     lst = []
#     for j in range(col):
#         element = int(input(f"Enter element for row {i,j}: "))
#         lst.append(element)
#     matrix.append(lst)

# for i in range(row):
    # for j in range(col):
        # print(matrix[i])
    # print()



# numbers = {10, 20, 30}
# numbers.pop()
# print(numbers)


# numbers = {10, 20, 30}
# numbers.clear()
# print(numbers)


# numbers = {10, 20,30}
# numbers.add(40)
# print(numbers)


# numbers = {10,20, 30}
# numbers.discard(20)
# print(numbers)

# numbers = {10, 20, 30}
# numbers.remove(10)
# print(numbers)



# set = {}
# print(set)


# person = {"name": "het", "age": 18, 1:"hi"}
# person.update({"course":["python", {"marks":92}]})
# print(person["course"][1]["marks"])



# file = open("data/marks.txt", "r", encoding="utf-8")
# total = 0
# count = 0
# for line in file:
#     text = line.strip()
#     if text!= "":
#         marks = int(text)
#         total += marks
#         count += 1
# file.close()
# print("total:", total)
# if count > 0:
#     print("average:", total / count)
# else:
#     print("no marks available")




# with open("story.txt", "r", encoding="utf-8") as file:
#     count = 0
#     for char in file.read():
#         if not char.isspace():
#             count += 1
#     print(count)


