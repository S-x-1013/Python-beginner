from functools import reduce
data = [1,2,3,4,5,6,7,8,9,10]

map_res = list(map(lambda x:x*2, data))
filter_res = list(filter(lambda x:x%2==0, data))
reduce_res = reduce(lambda x,y:x+y, data)

print("\n=====任务4测试=====")
print(f"map乘2：{map_res}")
print(f"filter偶数：{filter_res}")
print(f"reduce求和：{reduce_res}")