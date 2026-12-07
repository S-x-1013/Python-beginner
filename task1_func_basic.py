def my_max(a,b):
    return a if a>b else b
def is_prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
def factorial(n):
    res=1
    for i in range(1,n+1):
        res*=i
    return res
def fib(n):
    lst=[]
    a,b=0,1
    for _ in range(n):
        lst.append(a)
        a,b=b,a+b
    return lst

print("=====任务1测试=====")
print(f"最大值：{my_max(5,9)}")
print(f"7是素数？{is_prime(7)}")
print(f"5!={factorial(5)}")
print(f"斐波那契前10项：{fib(10)}")