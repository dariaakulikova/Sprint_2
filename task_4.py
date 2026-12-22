class EmployeeSalary:
    hourly_payment = 400
    
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment
        
    def salary(self):
        return self.hours * self.hourly_payment

#проверки работы методов класса EmployeeSalary
dasha = EmployeeSalary('Daria_Kulikova', 48, 2, 'dariaakulikova@gmail.com')
anna = EmployeeSalary('Anna_Kulikova', None, 3, None)

dasha = EmployeeSalary.get_hours(dasha.name, dasha.hours, dasha.rest_days, dasha.email)
anna = EmployeeSalary.get_hours(anna.name, anna.hours, anna.rest_days, anna.email)
print(dasha.hours) 
print(anna.hours)

dasha = EmployeeSalary.get_email(dasha.name, dasha.hours, dasha.rest_days, dasha.email)
anna = EmployeeSalary.get_email(anna.name, anna.hours, anna.rest_days, anna.email)
print(dasha.email) 
print(anna.email)

print(dasha.salary())
print(anna.salary())

# рассчет зарплаты сотрудников при изменении почасовой оплаты
EmployeeSalary.set_hourly_payment(1100)
print(dasha.salary())
print(anna.salary())