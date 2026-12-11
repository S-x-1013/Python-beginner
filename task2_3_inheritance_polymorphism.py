class Person:
    def __init__(self,name):
        self.name=name

    def introduce(self):
        print(f"我是一个人，我的名字是{self.name}")

class Student(Person):
    def __init__(self, name,student_id):
        super().__init__(name)
        self.student_id=student_id

    def introduce(self):
        print(f"大家好，我是学生{self.name},我的学号是{self.student_id}")

class Teacher(Person):
    def __init__(self, name,subject):
        super().__init__(name)
        self.subject=subject

    def introduce(self):
        print(f"大家好，我是老师{self.name},我教{self.subject}课。")

print("\n---任务2&3测试---")
people=[Student("李四","202302"),Teacher("王老师","Python")]
for person in people:
    person.introduce()