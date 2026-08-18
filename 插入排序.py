import random
nums = [random.randint(0, 100) for _ in range(10)]
print("随机10个自然数：", nums)
n=len(nums)

// 找到位置再插
for i in range(1,n):
    k=i-1
    temp=nums[i]
    while k>=0 and nums[k]<nums[i]:
        k-=1
    for j in range(i,k+1,-1):
        nums[j]=nums[j-1]
    nums[k+1]=temp
print(nums)

//边找边插
for i in range(1,n):
    k=i-1
    temp=nums[i]
    while k>=0 and nums[k]<nums[i]:
        nums[k+1]=nums[k]
        k-=1
    nums[k+1]=temp
print(nums)
