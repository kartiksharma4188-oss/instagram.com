numbers =[1,23,45,67,89]
nums=[]
for i in numbers:
    nums.append(i)
print(nums)    

def appl (fx,value):
    return fx(value)

cube = lambda x:x*x*x
print(appl(cube, 3))

