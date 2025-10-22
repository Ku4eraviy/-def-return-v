#Задание 9. Факториал (через функцию)
#Напиши функцию factorialНет, которая возвращает факториал числа n.
#Пример:
#print(factorial(5))  # 120

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))