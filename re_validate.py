import re

def is_phone(s):
    # 国内手机号：1开头，第二位3-9，后续9位纯数字
    pattern = r'^1[3-9]\d{9}$'
    return re.fullmatch(pattern, s) is not None

def is_email(s):
    # 用户名：不能以 . 开头、结尾；不含中文；域名后缀至少2位字母
    pattern = r'^[a-zA-Z0-9_-]+(\.[a-zA-Z0-9_-]+)*@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.fullmatch(pattern, s) is not None

def is_idcard(s):
    # 18位身份证，年份限定18/19/20，日期范围简单校验，末尾允许数字、X/x
    pattern = r'^[1-9]\d{5}(18|19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]$'
    return re.fullmatch(pattern, s) is not None

data_list = [
    "13812345670",
    "19988123456",
    "18612345678",
    "15012345678",
    "12812345678",
    "138123456789",
    "1381234567",
    "1381234567a",
    "8613812345678",
    "138-1234-5678",
    "13812345678",
    "11012345678",
    "zhang.san@campus.edu.cn",
    "li_si@qq.com",
    "wang5@163.com",
    "zhao.2023@mail.sdu.edu.cn",
    "ABC_123-xyz@sub.example.com",
    "abc@abc",
    "abc.@qq.com",
    ".abc@qq.com",
    "abc@@qq.com",
    "abc@qq.com",
    "中文@qq.com",
    "abc qq@qq.com",
    "abc@qq.c",
    "110110000000000000",
    "320100000000000000",
    "44030520010520452X",
    "510110000000000000",
    "11011000000000000",
    "1101100000000000000",
    "110110000000000000",
    "1101051998030752X4",
    "110105199803075214a",
    "11010519980307521x",
    "11010519980307 5214",
    "1101100000000000",
    "110110000000000000"
]

for item in data_list:
    if is_phone(item):
        print(f"{item} : valid phone")
    elif is_email(item):
        print(f"{item} : valid email")
    elif is_idcard(item):
        print(f"{item} : valid idcard")
    else:
        print(f"{item} : invalid")