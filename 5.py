#Задание 5. Максимум из трёх чисел
#Напиши функцию max_of_three(a, b, c), которая возвращает наибольшее из трёх переданных чисел (без использования max()).

def max_of_three(a, b, c):
    if a > b and a > c:
        return a
    elif b > c and b > a:
        return b
    else:
        return c

print(max_of_three(1, 2, 3))