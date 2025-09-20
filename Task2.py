lst=[1,2,3,4,5,6,7,8,9,10]
print(f"Original list: {lst}")
x=[]
y=[]
for i in range(0,5):
	x.append(lst[i])
print(f"Extracted list: {x}")
for z in range(4,-1,-1):
	y.append(x[z])
print(f"Reversed list: {y}")