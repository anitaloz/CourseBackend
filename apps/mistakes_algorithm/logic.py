import re
import random


def generate_tasks(code, lang, count):
    # Приводим язык к нижнему регистру для надежности
    target_lang = lang.lower().strip()

    # Общий список всех возможных мутаций
    mutations = [
        {"name": "Math: Op Flip", "pat": r'\s\+\s', "rep": " - ", "langs": ["python", "java", "javascript"]},
        {"name": "Math: Power", "pat": r'\*\*', "rep": "*", "langs": ["python"]},
        {"name": "Math: Boundary", "pat": r'<(?!=)', "rep": "<=", "langs": ["python", "java", "javascript"]},
        {"name": "Logic: Equality", "pat": r'==', "rep": "=", "langs": ["python", "java", "javascript"]},
        {"name": "Logic: Not Equal", "pat": r'!=', "rep": "==", "langs": ["python", "java", "javascript"]},
        {"name": "Logic: And/Or", "pat": r'\sand\s', "rep": " or ", "langs": ["python"]},
        {"name": "Py: Float/Int", "pat": r'float\(', "rep": "int(", "langs": ["python"]},
        {"name": "Py: Input/Print", "pat": r'input\(', "rep": "print(", "langs": ["python"]},
    ]

    # Фильтруем только по языку
    available_mutations = [m for m in mutations if target_lang in m["langs"]]

    all_possible_tasks = []
    lines = code.split('\n')

    for idx, line in enumerate(lines):
        if len(line.strip()) < 3:
            continue

        for mut in available_mutations:
            if re.search(mut["pat"], line):
                broken_line = re.sub(mut["pat"], mut["rep"], line, count=1)

                # Создаем контекст (2 строки до и 2 после)
                start = max(0, idx - 2)
                end = min(len(lines), idx + 3)

                snippet_lines = lines[start:end].copy()
                snippet_lines[idx - start] = broken_line

                all_possible_tasks.append({
                    "description": f"В этом фрагменте {target_lang.capitalize()} кода допущена ошибка. Найдите её.",
                    "full_code_snippet": "\n".join(snippet_lines),
                    "broken_line": broken_line.strip(),
                    "correct_answer": line.strip(),
                })

    random.shuffle(all_possible_tasks)

    # Убираем дубликаты строк и ограничиваем количество
    final_tasks = []
    seen_lines = set()
    for t in all_possible_tasks:
        if t["correct_answer"] not in seen_lines:
            final_tasks.append(t)
            seen_lines.add(t["correct_answer"])
        if len(final_tasks) >= int(count):
            break

    return final_tasks