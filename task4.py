# 复制
f_src = open("test.txt", "r", encoding="utf-8")
content = f_src.read()
f_src.close()

f_dst = open("copy_test.txt", "w", encoding="utf-8")
f_dst.write(content)
f_dst.close()

# 对比
with open("test.txt", "r", encoding="utf-8") as f1, open("copy_test.txt", "r", encoding="utf-8") as f2:
    if f1.read() == f2.read():
        print("源文件与目标文件内容一致")
    else:
        print("源文件与目标文件内容不一致")