import random

def load_questions_from_txt(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]  # убираем ВСЕ пустые строки и оставляем только текст

    i = 0
    while i < len(lines):
        if i >= len(lines):
            break
        # Текущая строка — вопрос
        question = lines[i]
        i += 1

        # Следующие 4 строки — варианты (если не хватает — пропускаем)
        if i + 3 >= len(lines):
            print(f"Предупреждение: не хватает вариантов для вопроса '{question}'")
            break

        options = lines[i:i+4]
        questions.append((question, options[:]))
        i += 4  # переходим к следующему вопросу

    return questions

def run_quiz():
    filename = "test.txt"  # ← измени, если твой файл называется иначе

    try:
        questions = load_questions_from_txt(filename)
    except FileNotFoundError:
        print(f"Файл {filename} не найден. Положи рядом со скриптом.")
        return
    except Exception as e:
        print(f"Ошибка: {e}")
        return

    if not questions:
        print("Не найдено вопросов. Проверь, что в файле только текст вопросов и вариантов, с пустыми строками между ними.")
        return

    print(f"Найдено {len(questions)} вопросов. Тест начинается!\n")
    print("Отвечай A, B, C или D\n")

    correct_count = 0
    total = len(questions)

    # random.shuffle(questions)  # раскомментируй, если хочешь случайный порядок вопросов

    for num, (question_text, original_options) in enumerate(questions, 1):
        correct_answer_text = original_options[0]  # правильный всегда первый

        shuffled_options = original_options[:]
        random.shuffle(shuffled_options)

        correct_letter = chr(65 + shuffled_options.index(correct_answer_text))

        print(f"Вопрос {num}/{total}:")
        print(question_text)
        print()

        for j, opt in enumerate(shuffled_options):
            print(f"{chr(65 + j)}. {opt}")

        print()

        while True:
            answer = input("Твой ответ: ").strip().upper()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print("Введи только A, B, C или D!")

        if answer == correct_letter:
            print("Правильно! ✅\n")
            correct_count += 1
        else:
            print(f"Неправильно ❌. Правильный: {correct_letter}\n")

    print("=" * 50)
    print(f"Тест закончен! Правильных: {correct_count} из {total}")
    print(f"Процент: {correct_count / total * 100:.1f}%")
    if correct_count == total:
        print("Молодец! Всё правильно! 🎉")
    print("=" * 50)

if __name__ == "__main__":
    run_quiz()
