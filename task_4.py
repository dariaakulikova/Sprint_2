class EmployeeSalary:
    hourly_payment = 400
    
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, hours, rest_days):
        if hours is None:
            return (7 - rest_days) * 8
        return hours

    @classmethod
    def get_email(cls, name, email):
        if email is None:
            return f"{name}@email.com"
        return email

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment
        
    def salary(self):
        actual_hours = self.get_hours(self.hours, self.rest_days)
        return actual_hours * self.hourly_payment

#проверки работы методов класса EmployeeSalary
#dasha = EmployeeSalary('Daria_Kulikova', 48, 2, 'dariaakulikova@gmail.com')
#print(dasha.get_hours(dasha.hours, dasha.rest_days))
#print(dasha.get_hours(None, dasha.rest_days))
#print(dasha.get_email(dasha.name, dasha.email))
#print(dasha.get_email(dasha.name, None))
#print(dasha.salary())
#EmployeeSalary.set_hourly_payment(1100)
#print(dasha.salary())