print("\n--- 任务 5：综合设计 ---")

class Person:
    """人类基类"""
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"姓名: {self.name}, 年龄: {self.age}"

class Student(Person):
    """学生类，继承自 Person"""
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.scores = {} # 使用字典保存成绩，例如 {"语文": 90, "数学": 85}

    def add_score(self, subject, score):
        self.scores[subject] = score

    def get_total_score(self):
        return sum(self.scores.values())

    def __str__(self):
        return f"学号: {self.student_id} | {super().__str__()} | 总分: {self.get_total_score()}"

class GradeManager:
    """成绩管理类"""
    def __init__(self):
        self.student_list = []

    def add_student(self, student):
        self.student_list.append(student)

    def show_all_students(self):
        print("--- 所有学生成绩列表 ---")
        for stu in self.student_list:
            print(stu)

    def __len__(self):
        return len(self.student_list)

# 综合测试代码
if __name__ == "__main__":
    # 1. 实例化管理器
    manager = GradeManager()

    # 2. 创建学生对象并录入成绩
    s1 = Student("张三", 20, "S001")
    s1.add_score("Python编程", 95)
    s1.add_score("高等数学", 88)

    s2 = Student("李四", 19, "S002")
    s2.add_score("Python编程", 92)
    s2.add_score("高等数学", 78)

    # 3. 添加到管理器
    manager.add_student(s1)
    manager.add_student(s2)

    # 4. 展示信息
    manager.show_all_students()

    # 5. 测试 __len__
    print(f"\n系统共录入了 {len(manager)} 名学生的成绩。")