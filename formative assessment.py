class BankAccount:
    def __init__(self, account_holder: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.account_holder = account_holder
        self.__balance = balance

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount

    def get_balance(self) -> float:
        return self.balance

class Employee:
    def __init__(self, name: str, base_salary: float):
        self.name = name
        self.base_salary = base_salary
        self.account = BankAccount(name, 0.0)

    def calculate_pay(self) -> float:
        return self.base_salary

class SalariedEmployee(Employee):
    def __init__(self, name: str, base_salary: float, monthly_bonus: float):
        super().__init__(name, base_salary)
        self.monthly_bonus = monthly_bonus

    def calculate_pay(self) -> float:
        return self.base_salary + self.monthly_bonus

class HourlyEmployee(Employee):
    def __init__(self, name: str, hours_worked: float, hourly_rate: float):
        super().__init__(name, base_salary=0.0)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_pay(self) -> float:
        if self.hours_worked <= 40:
            return self.hours_worked * self.hourly_rate
        reguler_pay = 40 * self.hourly_rate
        overtime_pay = (self.hours_worked-40) * (self.hourly_rate*1.5)
        return reguler_pay + overtime_pay




if __name__ == "__main__":
    salaried = SalariedEmployee("Aidan Hedges", base_salary=2500.00, monthly_bonus=300.00)
    hourly = HourlyEmployee("Sarah Jenkins", hours_worked=45, hourly_rate=20.00)

    for employee in [salaried, hourly]:
        pay = employee.calculate_pay()
        employee.account.deposit(pay)
        print(f"{employee.name} | Pay: GBP {pay:.2f} | Account Balance: GBP {employee.account.balance:.2f}")

    account = salaried.account
    transactions = True

    while transactions:
        decision = input("\nWould you like to make a deposit [D], withdrawal [W], or exit [E]: ").upper()

        if decision == "D":
            try:
                deposit_amount = float(input("Enter deposit amount: "))
                account.deposit(deposit_amount)
            except ValueError as error:
                print(f"Error: {error}")
            print(f"Balance: GBP {account.balance:.2f}")

        elif decision == "W":
            try:
                withdrawal_amount = float(input("Enter withdrawal amount: "))
                account.withdraw(withdrawal_amount)
            except ValueError as error:
                print(f"Error: {error}")
            print(f"Balance: GBP {account.balance:.2f}")

        elif decision == "E":
            transactions = False
        else:
            print("Invalid option. Please try again.")