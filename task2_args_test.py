def func_param(a, b=10, *args, **kwargs):
    print(f"\na={a}, b={b}")
    print(f"可变位置参数args：{args}")
    print(f"可变关键字参数kwargs：{kwargs}")

print("\n=====任务2测试=====")
func_param(1)
func_param(1,20,3,4,5,name="张三",age=20)