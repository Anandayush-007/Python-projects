class Programmer():
    company="Microsoft"
    def __init__(self, name, salary, language):
        self.name=name
        self.salary=salary
        self.language=language

a=Programmer("Anand",1202121,"Python")
print(a.name,a.salary,a.language,a.company)