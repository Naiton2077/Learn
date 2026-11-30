import json

def save_high_earners_to_file(json_filename, txt_filename, min_salary):
    try:
        with open(json_filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            
            if "employees" not in data:
                return "Ошибка: нет данных о сотрудниках"
            
            employee_salary = [
                emp["name"] for emp in data["employees"] if emp["salary"] >= min_salary
            ]
            
            with open(txt_filename, "w", encoding="utf-8") as txt_file:
                txt_file.write("\n".join(employee_salary))
                return True
    except FileNotFoundError:
        return "Ошибка: файл не найден"
        
print(save_high_earners_to_file("employees.json", "salary countdown.txt", 6000))