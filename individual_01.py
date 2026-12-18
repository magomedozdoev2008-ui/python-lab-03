sentence = input("Введите предложение: ")
symbol1 = input("Введите первый символ: ")
symbol2 = input("Введите второй символ: ")

lst = []

for index, symbol in enumerate(sentence):
    if symbol == symbol1 or symbol == symbol2:
        lst.append((index, symbol))

if lst:
    print("Найденные вхождения:")
    for pos, symbol in lst:
        print(f"Позиция {pos + 1} (индекс {pos}): '{symbol}'")
else:
    print("Заданные символы не найдены в предложении.")