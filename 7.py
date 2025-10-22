#Задание 7. Подсчёт гласных в слове
#Напиши функцию count_vowels(word), которая считает количество гласных букв в слове.
#Подсказка: используй цикл и строку 'аеёиоуыэюя' (для русского) или 'aeiou' (для английского).

def count_vowels(word):
    vowels = 'аеёиоуыэюяaeiou'
    count = 0

    for letter in word.lower():
        if letter in vowels:
            count += 1

    return count

print(count_vowels("хочу курить"))