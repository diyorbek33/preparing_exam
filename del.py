import re

input_file = "t.txt"
output_file = "output.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

cleaned = []

for line in lines:
    # Удаляем a) b) c) d) в начале строки
    line = re.sub(r"^[abcd]\)\s*", "", line)
    cleaned.append(line)

with open(output_file, "w", encoding="utf-8") as f:
    f.writelines(cleaned)

print("Готово. Результат сохранён в", output_file)
