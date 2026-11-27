you=0
liang=0
zhong=0
jige=0
bujige=0
count=0
print("请输入成绩，最多输入10个，输入-1结束输入：")
while count<10:
    score=int(input("请输入成绩："))
    if score==1:
        break
    if 90<=score<=100:
        you+=1
    elif 80<=score<=90:
        liang+=1
    elif 70<=score<=80:
        zhong+=1
    elif 60<=score<=70:
        jige+=1
    elif 0<=60:
        bujige+=1
    else:
        print("输入成绩无效，不计入统计！")
        continue
    count+=1
print(f"优：{you}人，良：{liang}人，中：{zhong}人，及格：{jige}人，不及格：{bujige}人")