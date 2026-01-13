import random

def load_questions_from_txt(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    if len(lines) % 5 != 0:
        print(f"Предупреждение: строк не кратно 5 → возможно последний вопрос неполный")

    for i in range(0, len(lines), 5):
        if i + 4 >= len(lines):
            break
        question = lines[i]
        options = lines[i+1 : i+5]
        if len(options) == 4:
            questions.append((question, options))
        else:
            print(f"Неполный вопрос около строки {i+1}")

    return questions


def run_quiz():
    filename = "test.txt"   # ← поменяй на имя своего файла

    try:
        all_questions = load_questions_from_txt(filename)
    except FileNotFoundError:
        print(f"Файл {filename} не найден.")
        return
    except Exception as e:
        print(f"Ошибка чтения: {e}")
        return

    if not all_questions:
        print("Вопросы не найдены. Проверь файл.")
        return

    total_available = len(all_questions)
    print(f"Всего вопросов в файле: {total_available}\n")

    while True:
        try:
            n = input(f"Сколько вопросов проходить? (1–{total_available}): ").strip()
            num_questions = int(n)
            if 1 <= num_questions <= total_available:
                break
            print(f"Введите число от 1 до {total_available}")
        except ValueError:
            print("Нужно ввести целое число")

    print(f"\nТест на {num_questions} вопросов (в случайном порядке)\n")
    print("Отвечай буквой A, B, C или D (регистр не важен)\n")

    random.shuffle(all_questions)
    selected = all_questions[:num_questions]

    correct_count = 0

    for idx, (q_text, original_options) in enumerate(selected, 1):
        correct_text = original_options[0]          # первый вариант — правильный

        # Перемешиваем варианты
        shuffled_options = original_options[:]
        random.shuffle(shuffled_options)

        # Находим, какая теперь буква у правильного ответа
        correct_letter = chr(65 + shuffled_options.index(correct_text))

        print(f"Вопрос {idx}/{num_questions}:")
        print(q_text)
        print()

        # Выводим варианты ТАК, КАК ОНИ ЕСТЬ в файле (с их буквами)
        for opt in shuffled_options:
            print(opt)

        print()

        while True:
            ans = input("→ Твой ответ: ").strip().upper()
            if ans in ["A", "B", "C", "D"]:
                break
            print("Только A, B, C или D")

        if ans == correct_letter:
            print("Правильно! ✓\n")
            correct_count += 1
        else:
            print(f"Неправильно. Правильный: {correct_letter}\n")

    print("═" * 50)
    print(f"Результат: {correct_count} правильных из {num_questions}")
    print(f"Процент: {correct_count / num_questions * 100:.1f}%")
    if correct_count == num_questions:
        print("Отлично! 100% ✓🎉")
    print("═" * 50)


if __name__ == "__main__":
    run_quiz()
