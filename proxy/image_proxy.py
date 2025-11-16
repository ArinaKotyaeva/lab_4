from abc import ABC, abstractmethod

class Image(ABC):
    @abstractmethod
    def display(self):
        pass

class RealImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.load_from_disk()
    
    def load_from_disk(self):
        print(f"Загрузка изображения {self.filename} с диска...")
    
    def display(self):
        print(f"Отображение изображения {self.filename}")

class ProxyImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.real_image = None
    
    def display(self):
        if self.real_image is None:
            self.real_image = RealImage(self.filename)
        self.real_image.display()

class BankAccount(ABC):
    @abstractmethod
    def withdraw(self, amount):
        pass
    
    @abstractmethod
    def get_balance(self):
        pass

class RealBankAccount(BankAccount):
    def __init__(self, initial_balance):
        self.balance = initial_balance
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Снято {amount}. Остаток: {self.balance}")
        else:
            print("Недостаточно средств!")
    
    def get_balance(self):
        return self.balance

class BankAccountProxy(BankAccount):
    def __init__(self, initial_balance, is_admin=False):
        self.real_account = RealBankAccount(initial_balance)
        self.is_admin = is_admin
    
    def withdraw(self, amount):
        if not self.is_admin:
            print("Ошибка: Недостаточно прав для снятия средств")
            return
        self.real_account.withdraw(amount)
    
    def get_balance(self):
        return self.real_account.get_balance()