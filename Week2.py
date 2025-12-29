from functools import reduce
# Task1
a =[1,2,3,4]
print(list(map(lambda x: x*2, a)))
# Task2
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(filter(lambda x: x % 2 == 0, numbers)))
# Task3
words = ["apple", "banana", "cherry", "date"]
print(reduce(lambda a, b: a if len(a) > len(b) else b, words))
# Task4
my_floats = [4.35, 6.09, 3.25, 9.77, 2.16, 8.88, 4.59]
print(list(map(lambda x: round(x**2, 1), my_floats)))
# Task5
my_names = ["olumide", "akinremi", "josiah", "temidayo", "omoseun"]
print(list(filter(lambda name: len(name) <= 7, my_names)))
# Task6
numbers = [1, 2, 3, 4, 5]
print(reduce(lambda a, b: a + b, numbers))