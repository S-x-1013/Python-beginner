def deco(func):
    def wrapper():
        print("【函数执行前】")
        func()
        print("【函数执行后】")
    return wrapper

@deco
def hello():
    print("hello，这是原函数内容")

print("\n=====任务5测试（装饰器）=====")
hello()