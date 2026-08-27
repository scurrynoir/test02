## 1. map：转换，一一映射
> 每个元素经过函数，输出新元素，元素个数不变

```
nums = [1,2,3,4]
res = list(map(lambda x:x*2, nums))
print(res)  # [2,4,6,8]
```
——————————————————————————————————————————————————————————————————————————————————————————
## 2. filter：过滤，筛选元素
> 函数返回 True 就保留，False 丢掉，**元素数量会变少**

```
nums = [1,2,3,4]
# 只保留偶数
res = list(filter(lambda x: x%2==0, nums))
print(res) # [2,4]
```
——————————————————————————————————————————————————————————————————————————————————————————
## 3. reduce：归约，压缩成一个数
> 两两运算，把整个列表**压缩成一个结果**（求和、累乘）

```
from functools import reduce

nums = [1,2,3,4]
# 累加：(((1+2)+3)+4)
res = reduce(lambda a,b: a+b, nums)
print(res) # 10

# 累乘
res2 = reduce(lambda a,b: a*b, nums)
print(res2) # 24
```

### reduce 初始值参数
```
# init=10，初始值是10，再依次加元素
res = reduce(lambda a,b:a+b, [1,2,3], 10)
print(res) # 10+1+2+3 =16
```
——————————————————————————————————————————————————————————————————————————————————————
# 对比等价写法

### map ↔ 列表推导
```
list(map(lambda x:x**2, [1,2,3]))
#等价
[x**2 for x in [1,2,3]]
```


### filter ↔ 列表推导 if
```
list(filter(lambda x:x>1, [0,1,2,3]))
#等价
[x for x in [0,1,2,3] if x>1]
```


### reduce ↔ for 循环累加
```
res = reduce(lambda a,b:a+b, [1,2,3])
#等价
s = 0
for i in [1,2,3]:
    s += i
```

## 使用建议
1. `map`：已有现成函数时很好用；简单转换优先列表推导，可读性更高
2. `filter`：简单条件过滤也优先列表推导式
3. `reduce`：Python3 放到 functools，**不常用**；求和直接用`sum()`，别硬写 reduce
———————————————————————————————————————————————————————————————————————————————————————————
E.G.一串数字，先平方，再筛大于 5 的，最后求和

```
from functools import reduce

nums = [1,2,3,4]

# map平方 → filter筛选 → reduce求和
res = reduce(lambda a,b:a+b, filter(lambda x:x>5, map(lambda x:x**2,nums)))
print(res) # 9+16 =25
```

等价推导式写法（更推荐）

```
res = sum(x**2 for x in nums if x**2>5)
print(res)
```

> 链式 map‑filter‑reduce 写起来很炫，但复杂时阅读吃力，一般优先推导式 / 内置 sum。
