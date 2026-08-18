import random
nums = [random.randint(0, 100) for _ in range(10)]
print("随机10个自然数：", nums)
n=len(nums)

// 顺着冒
for i in range(n):
    for j in range(n-i-1):
        if nums[j]>nums[j+1]:
            nums[j], nums[j+1] = nums[j+1], nums[j]
print(nums)

// 逆着冒
for i in range(n):
    for j in range(n-1, i,-1):
        if nums[j-1]>nums[j]:
            nums[j], nums[j-1] = nums[j-1], nums[j]
print(nums)
