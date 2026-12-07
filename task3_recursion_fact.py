def fact_recursion(n):
    if n == 1 or n == 0:
        return 1
    return n * fact_recursion(n-1)

print("\n=====任务3测试（递归阶乘）=====")
print(f"递归 6! = {fact_recursion(6)}")