#Задание 8. Таблица умножения
#Создай функцию multiplication_tableНет, которая выводит таблицу умножения для числа n (от 1 до 10).
#Пример:

#5 × 1 = 5
#5 × 2 = 10
#...

def multiplication_table(n):
    for i in range(1, 11):
        result = n * i
        print(f"{n} * {i} = {result}")

print(multiplication_table(10))