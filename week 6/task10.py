class Employee:
    def __init__(self, name: str, position: str, salary: float):
        self.name = name
        self.position = position
        self.salary = salary

    def raise_salary(self, percentage: float):
        if percentage >= 0:
            self.salary *= (100 + percentage) / 100
        else:
            print("Percentage must not be negative.")


employee = Employee("Sam Taylor", "Developer", 32000)
employee.raise_salary(5)
print(f"{employee.name}: GBP {employee.salary:.2f}")
