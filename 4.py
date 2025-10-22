#Задание 4. Проверка чётности
#Создай функцию is_evenНет, которая возвращает True, если число чётное, и False, если нечётное.
#Выведи на экран результат вызова функции.

#Пример:
#print(is_even(4))  # True

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

print(is_even(4))
print(is_even(5))