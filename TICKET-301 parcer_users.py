import json

def generate_user_report(input_json, output_txt):
    try:
        with open(input_json, "r", encoding="utf-8") as f:
            data = json.load(f)
            report_lines = [
                f"ID: {u.get('id')} | Имя: {u.get('name')} | Возраст: {u.get('age', 0)}"
                for u in data
                if u.get('name')                          # Проверка: имя есть? (не None)
                and u.get('is_active')                    # Проверка: активен?
                and u.get('age', 0) >= 18                 # Проверка: возраст >= 18? (если нет возраста, будет 0)
                ]
            with open(output_txt, "w", encoding="utf-8") as t:
                t.write("\n".join(report_lines))  
                return True               
    except FileNotFoundError:
        return "Ошибка: входной файл не найден"
print(generate_user_report("users.json", "sort_users.txt"))            