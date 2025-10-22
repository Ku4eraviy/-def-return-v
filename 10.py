#Задание 10. Калькулятор
#Создай функцию calculator(a, b, op),
#где op — это строка с операцией: "+", "-", "*", "/".
#Функция должна выполнять соответствующую операцию и возвращать результат.
#Если операция неверная — возвращай сообщение об ошибке.

#Пример:
#print(calculator(10, 2, '/'))  # 5.0

def calculator (a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b

print(calculator(5, 5, "*"))
