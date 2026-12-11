class Student:
    def __init__(self,name,student_id,score):
        self.name=name
        self.student_id=student_id
        self.score=score

    def display_info(self):
        print(f"学生姓名:{self.name},学号：{self.student_id},成绩：{self.score}")

print("---任务1测试---")
stu1=Student("张三","202301",85)
stu1.display_info()