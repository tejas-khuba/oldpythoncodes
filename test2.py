class Student:
    @classmethod
    def getschool(cls):
        return cls.school
    
    @staticmethod
    def getinfo():
        print("Hello Wordle!")
    school="Telusko"

s1=Student()

print(s1.getschool())
Student.getinfo()
s1.getinfo()
