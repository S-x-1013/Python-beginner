class Student:
    def __init__(self,name,student_id,score):
        self.name=name
        self.student_id=student_id
        self.score=score

class Classrooom:
    def __init__(self,class_name):
        self.class_name=class_name
        self.students=[]

    def add_student(self,student):
        self.students.append(student)

    def __len__(self):
        return len(self.students)

    def __str__(self):
        return f"[{self.class_name}] 班级，当前共有{len(self)}名学生"

print("\n---任务4测试---")
my_class=Classrooom("计算机2301班")
my_class.add_student(Student("赵六","202303",85))
my_class.add_student(Student("孙七","202304",92))
print(my_class)
print(f"班级总人数：{len(my_class)}")