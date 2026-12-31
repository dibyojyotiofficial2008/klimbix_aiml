class Student:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills


s1 = Student("Dibyojyoti", ["Python", "C++", "Git"])
s2 = Student("Rohan", ["Java", "SQL"])
s3 = Student("Abhishek", ["Machine Learning", "PyTorch", "Data Analysis"])

stu = [s1, s2, s3]

for i in stu:
    print(f"Name: {i.name}")
    print(f"Skills: {', '.join(i.skills)}")
    print("-" * 25)