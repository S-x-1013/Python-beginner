import re

log_text = """2024-03-05 08:12:33 192.168.1.24 GET https://campus.edu.cn/course/detail?id=1024&tab=comment 200 0.031
2024-03-05 08:12:35 192.168.1.24 GET https://campus.edu.cn/static/app.js 200 0.004
2024-03-05 08:13:02 10.12.7.88 POST https://campus.edu.cn/api/login 200 0.152
2024-03-05 08:13:40 10.12.7.88 GET http://mirror.campus.edu.cn/python/re.html 200 0.008
2024-03-05 08:14:11 172.16.32.5 GET https://campus.edu.cn/course/list?page=2&size=20 200 0.047
2024-03-05 08:15:00 172.16.32.5 GET https://campus.edu.cn/course/detail?id=2051 404 0.002
2024-03-05 08:16:27 192.168.1.90 GET https://campus.edu.cn/user/profile?id=7 302 0.005
2024-03-05 08:17:45 10.12.7.88 GET https://campus.edu.cn/api/score?term=2024-2025-1 500 0.233
2024-03-05 08:18:09 192.168.1.24 GET https://campus.edu.cn/static/logo.png 200 0.003
2024-03-05 08:19:52 10.12.7.88 POST https://campus.edu.cn/api/upload 413 1.204
2024-03-05 08:21:16 172.16.32.5 GET https://docs.python.org/zh-cn/3/library/re.html 200 0.318
2024-03-05 08:22:38 192.168.1.90 GET https://github.com/psf/requests/issues/6234 200 0.477
2024-03-05 08:23:01 192.168.1.24 GET https://campus.edu.cn/course/detail?id=1024&tab=homework 200 0.029
2024-03-05 08:24:44 10.12.7.88 GET http://10.0.0.8:8080/health 200 0.001
2024-03-05 08:25:19 172.16.32.5 POST https://campus.edu.cn/api/submit?course=8&round=2 201 0.086
2024-03-05 08:26:57 192.168.1.90 GET https://campus.edu.cn/notice?keyword=regex&page=1 200 0.041
2024-03-05 08:28:03 192.168.1.24 GET https://campus.edu.cn/notice?keyword=妹e达&page=1 200 0.039
2024-03-05 08:29:30 10.12.7.88 GET https://campus.edu.cn/api/user/avatar?id=88 304 0.006
2024-03-05 08:31:12 172.16.32.5 GET https://cdn.static.edu.cn/lib/jquery.min.js 200 0.011
2024-03-05 08:32:48 192.168.1.24 GET https://campus.edu.cn/course/list?page=3&size=50&sort=new 200 0.055
2024-03-05 08:34:20 10.12.7.88 GET https://campus.edu.cn/api/score?term=2024-2025-1 200 0.198
2024-03-05 08:35:51 192.168.1.90 DELETE https://campus.edu.cn/api/comment?id=331 403 0.004
2024-03-05 08:37:06 172.16.32.5 GET https://campus.edu.cn/ 200 0.012
2024-03-05 08:38:39 192.168.1.24 GET https://campus.edu.cn/course/detail?id=9999 404 0.002
2024-03-05 08:40:15 10.12.7.88 GET http://mirror.campus.edu.cn/python/re.html 200 0.007"""

# 正则分组，提取多条结构化字段
# 1：日期，2：时间，3：客户端IP，4：请求方法，5：完整URL，6：状态码
pattern = re.compile(r"(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2}:\d{2})\s+(\d+\.\d+\.\d+\.\d+)\s+(GET|POST|DELETE)\s+(https?://\S+)\s+(\d+)")

# 循环输出每条结构化信息
for item in pattern.finditer(log_text):
    print("===== 一条日志结构化结果 =====")
    print(f"日期：{item.group(1)}")
    print(f"时间：{item.group(2)}")
    print(f"客户端IP：{item.group(3)}")
    print(f"请求方法：{item.group(4)}")
    print(f"完整URL：{item.group(5)}")
    print(f"状态码：{item.group(6)}")