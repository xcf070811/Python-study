"""
练习 1：列表基本操作

创建列表：
```
colors = ["红", "蓝", "绿"]
```

完成以下操作：
1. 输出第一个颜色
2. 把第二个颜色改成“黄”
3. 在末尾添加“紫”
4. 输出列表长度
"""
colors = ["红", "蓝", "绿"]

print(colors[0])
colors[1] = "黄"
colors.append("紫")
print(len(colors))

"""
练习 2：统计成绩

输入一行整数，输出：
总成绩
最高分
最低分
及格人数（分数不低于 60）
"""
# 读取一行输入，转成整数列表
"""
坑点！！！
int(input())只能读单独一个数字
而input().split()是一行里好多个数字用空格隔开的情况
这是两种完全不一样的输入
"""
scores = list(map(int, input().split()))

total = sum(scores)
max_scores = max(scores)
min_scores = min(scores)
# 及格人数
count = 0
for i in scores:
    if i >= 60:
        count = count + 1

print(total)
print(max_scores)
print(min_scores)
print(count)

"""
练习3：输出反向列表
输入一行整数，将它们反向输出，每个数之间用空格隔开
"""
# 方案一 切片  （原列表不变）
nums = list(map(int, input().split()))
result = nums[::-1]
# 把数字转字符串，用空格拼接输出
print(' '.join(map(str, result)))

# 方案二 reverse ()（原地反转，会修改原列表）
nums = list(map(int, input().split()))
nums.reverse()
print(' '.join(map(str,nums)))
"""
重点分清两个东西，很容易搞混：
nums.reverse() —— 列表反转方法
nums.sort(reverse=True)—— 排序
一个是反转，一个从大到小排
"""

"""
练习 4：按升序输出
输入一行整数，排序后输出，同时保留原列表并输出原顺序
"""
nums = list(map(int,input().split()))
sorted_nums = sorted(nums)

print("原列表；",' '.join(map(str,nums)))
print("排序后；",' '.join(map(str,nums)))

"""
练习 5：购物清单
创建一个空列表，依次添加三个商品；
然后删除其中一个商品，最后逐项输出剩余商品
"""

items = []
items.append("香蕉")
items.append("苹果")
items.append("橘子")

items.remove("苹果")

for good in items:
    print(good)