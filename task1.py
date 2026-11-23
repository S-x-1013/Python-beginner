from functools import reduce
list_of_sets=[
    {1,2,3},
    {3,4,5},
    {5,6,7}
]
result=reduce(lambda a,b:a|b,list_of_sets)
print("并集：",result)
