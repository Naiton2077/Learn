import json

def get_total_salary_for_role(filename, role):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            total_salary = 0
            try:
                for employee in data["employees"]:
                    if employee["role"] == role:
                        total_salary += employee["salary"]
                return total_salary
            except KeyError:
                return 0            
    except FileNotFoundError:
        return "Ошибка: файл не найден"
    
                
    

print(get_total_salary_for_role("employees.json", "dev"))
