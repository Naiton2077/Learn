from dataclasses import dataclass
from enum import Enum, auto

class UserRole(Enum):
    ADMIN = auto()
    USER = auto()

class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float):
        self.balance += amount
        if amount <= 0:
            raise ValueError('pozitive balance cyka!')

    def get_info(self) -> str:
        return f"Владелец: {self.owner}, Баланс: {self.balance}"

@dataclass
class User:
    name: str
    age: int
    role: UserRole = UserRole.USER

def greet_user(user: User) -> str:
    if user.role == UserRole.ADMIN:
        return f"Админ {user.name}"
    else:
        return f"Пользователь {user.name}"

'''if __name__ == "__main__":
    # Создаем объект BankAccount
    account = BankAccount(owner="Иван", balance=1000)
    account.deposit(500)
    print(account.get_info())  # Вывод: Владелец: Иван, Баланс: 1500.0

    # Создаем объект User с ролью ADMIN
    admin_user = User(name="Алексей", age=30, role=UserRole.ADMIN)
    print(greet_user(admin_user))  # Вывод: Админ Алексей'''