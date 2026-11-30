#=====任务1：统计字符串长度，字符，数字，空格，其他字符=====
s=input("请输入一串字符：")
length=len(s)
letter=0
digit=0
space=0
other=0
for ch in s:
    if ch.isalpha():
        letter+=1
    elif ch.isdigit():
        digit+=1
    elif ch.isspace():
        space+=1
    else:
        other+=1
print("=====任务一字符统计=====")
print(f"总长度:{length}")
print(f"字母数量:{letter}")
print(f"数字数量:{digit}")
print(f"空格数量:{space}")
print(f"其他字符:{other}\n")

#=====任务2：判断回文=====
print("=====任务2 回文判断=====")
s2=input("输入要判断的字符串：")
temp=s2.replace(" ","").lower()
if temp==temp[::-1]:
    print(f"'{s2}'是回文\n")
else:
    print(f"'{s2}'不是回文\n")

#======任务3：字串查找、替换、分割连接=====
print("=====任务3：字串查找、替换、分割连接=====")
s3=input("输入原始字符串：")
sub=input("输入要查找的子串：")
new_sub=input("输入替换成的子串：")
idx=s3.find(sub)
if idx!=-1:
    print(f"子串{sub}第一次出现位置：{idx}")
else:
    print("为找到该子串")
s_replace=s3.replace(sub,new_sub)
print(f"替换后：{s_replace}")
lst=s3.split()
print(f"split分割结果：{lst}")
join_str="-".join(lst)
print(f"用'-'连接：{join_str}\n")

#=====任务4：f-string格式化输出学生信息=====
print("=====任务4：f-string格式化输出学生信息=====")
name="张三"
id_num="2025001"
score1=88.5
score2=92
avg=(score1+score2)/2
print(f"{'姓名':<6}{'学号'}:<12{'语文':<8}{'数学':<8}{'平均分':<8}")
print(f"{name:<6}{id_num:<12}{score1:<8}{score2:<8}{avg:<8.1f}\n")

#=====任务5：综合小程序【单词统计】=====
print("=====任务5：单词统计小程序=====")
text=input("输入一段英文句子：")
word_list=text.split()
count=len(word_list)
print(f"单词总数：{count}")
print("单词列表：",word_list)