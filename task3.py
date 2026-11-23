s=input("输入字符串：")
count_dict={}
for ch in s:
    count_dict[ch]=count_dict.get(ch,0)+1
max_char=max(count_dict,key=count_dict.get)
max_times=count_dict[max_char]
print(f"出现最多的字符：{max_char}，次数：{max_times}")
