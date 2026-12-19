# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 3 | Question: 3.2


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (
            f"{self.emp_id} | {self.name} | {self.department} | "
            f"Salary: {self.calculate_salary():.2f}"
        )


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_ratio):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_ratio = float(attendance_ratio)

    def calculate_salary(self):
        return self.base_salary * self.attendance_ratio


if __name__ == "__main__":
    staff = [
        FullTimeEmployee("E1", "Rao", "AIML", 50000, 12000, 8000, 5000),
        PartTimeEmployee("E2", "Tutor", "CSE", 600, 45),
        Intern("E3", "Prachi Dehariya", "R&D", 15000, 0.95),
    ]

    for member in staff:
        print(member.display_info())

    total_payroll = sum(member.calculate_salary() for member in staff)
    print(f"Total Payroll: {total_payroll:.2f}")