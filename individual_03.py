word = "рпроцессо"

target = "процессор"

print(f"Исходное слово: {word}")
print(f"Целевое слово: {target}")

steps = []
current = list(word)

current.append(current.pop(0))
steps.append(''.join(current))


print("\nШаги преобразования:")
for i, step in enumerate(steps, 1):
    print(f"{i}. {step}")