import random

def load_questions_from_txt(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]  # убираем пустые строки, если вдруг есть

    # Ожидаем ровно группы по 5 строк: вопрос + 4 ответа
    if len(lines) % 5 != 0:
        print(f"Предупреждение: количество строк не кратно 5 → возможно потеряны вопросы в конце файла")

    for i in range(0, len(lines), 5):
        if i + 4 >= len(lines):
            break
        question = lines[i]
        options = lines[i+1 : i+5]

        if len(options) == 4:
            questions.append((question, options))
        else:
            print(f"Неполный блок около строки {i+1}")

    return questions


def run_quiz():
    filename = "output.txt"          # ← поменяй имя файла, если нужно

    try:
        all_questions = load_questions_from_txt(filename)
    except FileNotFoundError:
        print(f"Файл {filename} не найден. Положи его рядом со скриптом.")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    if not all_questions:
        print("Не удалось найти ни одного вопроса. Проверь формат файла.")
        return

    total_available = len(all_questions)
    print(f"Всего найдено вопросов: {total_available}\n")

    # Сколько вопросов проходить
    while True:
        try:
            num = input(f"Сколько вопросов хочешь пройти? (1–{total_available}): ").strip()
            num_questions = int(num)
            if 1 <= num_questions <= total_available:
                break
            print(f"Пожалуйста, введи число от 1 до {total_available}")
        except ValueError:
            print("Нужно ввести целое число")

    print(f"\nЗапускаем тест на {num_questions} вопросов (в случайном порядке)\n")
    print("Отвечай буквой A, B, C или D\n")

    # Перемешиваем вопросы и берём нужное количество
    random.shuffle(all_questions)
    selected = all_questions[:num_questions]

    correct_count = 0

    for idx, (question_text, original_options) in enumerate(selected, 1):
        correct_text = original_options[0]

        shuffled_options = original_options[:]
        random.shuffle(shuffled_options)

        correct_letter = chr(65 + shuffled_options.index(correct_text))

        print(f"Вопрос {idx}/{num_questions}:")
        print(question_text)
        print()

        for j, opt in enumerate(shuffled_options):
            print(f"{chr(65 + j)}. {opt}")

        print()

        while True:
            user_input = input("→ Твой ответ: ").strip().upper()
            if user_input in ["A", "B", "C", "D"]:
                break
            print("Нужно ввести только A, B, C или D")

        if user_input == correct_letter:
            print("Правильно! ✓\n")
            correct_count += 1
        else:
            print(f"Неправильно. Правильный ответ: {correct_letter}\n")

    # Итог
    print("═" * 50)
    print(f"Тест завершён")
    print(f"Правильных ответов: {correct_count} / {num_questions}")
    print(f"Процент верных: {correct_count / num_questions * 100:.1f}%")
    if correct_count == num_questions:
        print("Идеально! 100% правильных ответов 🎉")
    print("═" * 50)


if __name__ == "__main__":
    run_quiz()
