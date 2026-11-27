import random
max_try=5
min_num=1
max_num=100
answer=random.randint(min_num,max_num)
print(f"猜数字游戏！数字范围{min_num}~{max_num}，你一共有{max_try}次机会！")
for i in range(max_try):
    guess=int(input(f"第{i+1}次猜测，请输入数字："))
    if guess==answer:
        print("猜对了！游戏结束！")
        break
    elif guess>answer:
        print("太大了！继续猜")
    else:
        print("太小了！继续猜")
else:
    print(f"次数用完，游戏结束！正确答案是：{answer}")