# 列表是什么
# 列表可以按顺序保存多个值，用方括号[]表示
names = ["小赵", "小张", "小红"]
scores = [88, 95, 72]
mixed = ["Python", 3, True]

# 可以用print()查看列表
print(names)

# 列表里的元素有顺序，也可以重复；
numbers = [3, 5, 3, 8]

# 读取元素；索引从0开始
names = ["小赵", "小张", "小红"]

print(names[0])  # 小赵
print(names[1])  # 小张
print(names[2])  # 小红

"""
如果列表长度是 `n`，
正向索引范围是 `0` 到 `n - 1`。
访问不存在的索引会触发 `IndexError`：
"""
# 列表长度可以这样取得
print(len(names))

# 修改元素
# 通过索引给元素重新赋值
names = ["小赵", "小张", "小红"]
names[2] = "小蓝"

print(names)
# 要修改的位置必须存在；不能通过names[3]=...给列表末尾添加新元素

# 添加元素
# 在末尾添加，用append():
names = ["小赵", "小张"]
names.append("小红")

print(names)

# 在指定位置插入，用insert（索引，值）；
names.insert(2, "小兰")
print(names)
# 插入后，原来该位置及后面的元素会往后移动

# 删除元素
# 按索引删除，用del；
names = ["小赵", "小张", "小红"]
del names[2]

print(names)
# 删除末尾元素并取回他，用pop():
last_name = names.pop()
print(last_name)
print(names)
# 删除指定位置元素并取回它，用pop(索引)；
remove_name = names.pop(0)
# 按值删除，用remove（）
names.remove("小李")

# 遍历列表
# 只需要元素时，直接遍历；
scores = [88, 95, 72]
# 依次把列表里每一个数字拿出来，放到变量score里，然后打印
for scores in scores:
    print(scores)

# 需要索引时，使用range（len（...））
for i in range(len(scores)):
    print(i, scores[i])
"""
len(scores)：算出列表长度，这里是 3
range(3)：生成数字 0,1,2（下标从 0 开始！）
i就是下标，scores[i] 就是这个下标对应的分数
"""
# range(n)产生0到 n - 1，所以这个循环不会访问不存在的scores[n]

# 遍历时的计数和求和
# 统计符合条件的元素；
scores = [88,95,72,59]
count = 0

for scores in scores:
    if scores >= 60:
        count +=1

print(count)
# 求和可以用循环；
total =0

for scores in scores:
    total +=scores

print(total)
# 也可以用内置函数；
print(sum(scores))
print(max(scores))
print(min(scores))

# 排序
"""
.sort()：列表自带方法，原地改原列表，返回值是 None
sorted()：内置函数，不改原列表，返回一个新排好的列表
.reverse()：只是颠倒顺序，不是排序
"""
# 直接修改原列表
scores=[88,95,72]
scores.sort()
print(scores)

# 降序排列
scores.sort(reverse=True)    # reverse=True 是参数，意思排序之后反过来，变成从大到小

# 不修改原列表，而是创建新列表
scores=[88,95,72]
sorted_scores=sorted(scores)

print(scores)  # 原顺序不变
print(sorted_scores)  # 排好序的新列表

"""
这两个容易混淆：
a.sort()：修改 a，通常不把它的结果赋给变量
sorted(a)：返回排序后的新列表
"""

# 反转当前顺序
scores.reverse()
# reverse()是反转现有顺序，并不等于排序

# 切片
# 切片用于取列表的一段；
letters=["a","b","c","d","e"]

"""
切片格式：列表[起始:结束:步长]
核心铁律：取左不取右，结束位置的元素不包含进来
letters = ["a", "b", "c", "d", "e"]
  索引：     0    1    2    3    4
print(letters[1:4])
起始 = 1：从索引 1（b）开始拿
结束 = 4：到索引 4 为止，但是不要索引 4（e）
拿到索引 1、2、3 → `['b','c','d']`，和图里结果一致
"""

print(letters[1:4])
# 切片的右边界不包含在内
letters[:3]  # 从开头取到索引 2
letters[2:]  # 从索引2取到末尾
letters[-2:] # 最后两个元素
letters[::-1]  # 反转后得到新列表
# 切片不会直接删除原列表元素
party = letters[1:3]   # letters本身一点没变,切片只是复制一段出来，不是删掉原列表元素

# 复制列表的坑
# 下面不是复制
a=[1,2,3]
b=a
b.append(4)

print(a)  # [1,2,3,4]
# a和b指向同一个列表

# 复制列表可以使用切片或 .copy（）
a=[1,2,3]
b=a[:]
#也可以写：b=a.copy()

b.append(4)

print(a) #[1,2,3]
print(b) #[1,2,3,4]

# 输入一行整数并处理
"""
输入格式：
5
12 18 7 20 15
其中第一行表示元素数量，第二行是整数列表
"""
n=int(input())
numbers = list(map(int,input().split()))

"""
input()：读取第二行 "12 18 7 20 15"
.split()：按空格切割，自动切成字符串列表 ["12","18","7","20","15"]
map 作用：把前面每一个字符串，挨个用 int()转成整数
结果：12,18,7,20,15（这是一个迭代器，还不是列表）
list把 map 转出来的一堆数字，打包成列表
最后numbers = [12,18,7,20,15]
"""
print(numbers)
print(len(numbers))
print(sum(numbers))
