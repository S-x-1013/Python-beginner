# 自动生成 test.txt
f = open("test.txt", "w", encoding="utf-8")
f.write("第一行内容\n第二行内容\n第三行内容")
f.close()

# 统计
f = open("test.txt", "r", encoding="utf-8")
lines = f.readlines()

line_count = len(lines)
char_count = 0
word_count = 0
for line in lines:
    char_count += len(line)
    word_count += len(line.split())

print("行数：", line_count)
print("字符数：", char_count)
print("单词数：", word_count)
f.close()