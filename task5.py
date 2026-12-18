# 1. 写入+读取 with 版本
with open("test_with.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n第二行\n第三行\n")

with open("test_with.txt", "r", encoding="utf-8") as f:
    print(f.read())

# 2. 统计
with open("test_with.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    lc = len(lines)
    cc = sum(len(i) for i in lines)
    wc = sum(len(i.split()) for i in lines)
    print(f"行数:{lc},字符数:{cc},单词数:{wc}")

# 3. 追加
add_str = input("输入追加内容：")
with open("test_with.txt", "a", encoding="utf-8") as f:
    f.write(add_str + "\n")

# 4. 复制+比较
with open("test_with.txt", "r", encoding="utf-8") as f1, open("copy_with.txt", "w", encoding="utf-8") as f2:
    data = f1.read()
    f2.write(data)

with open("test_with.txt", "r", encoding="utf-8") as f_a, open("copy_with.txt", "r", encoding="utf-8") as f_b:
    print("内容相同" if f_a.read() == f_b.read() else "内容不同")