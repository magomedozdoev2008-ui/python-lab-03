text = input("Введите последовательность слов: ")

result = (
    text
    .replace('чя', 'ча')
    .replace('Чя', 'Ча')
    .replace('ЧЯ', 'ЧА')
    .replace('щя', 'ща')
    .replace('Щя', 'Ща')
    .replace('ЩЯ', 'ЩА')
)

print("Результат после замены:", result)