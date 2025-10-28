class students:

    school = 'GTPL'
    
    def __init__(self, m1,m2,m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def average(self):
        return(self.m1 + self.m2 + self.m3)/3

    @classmethod
    def getschool(cls):
        return cls.school
    
    @staticmethod
    def info():
        print("This is a student class.. in abc module")
s1 = students(24,36,48)
s2 = students(35,46,28)

print(students.getschool())
print(s2.average())
students.info()