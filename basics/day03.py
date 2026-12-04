# 比较运算会产生
# 布尔值只有两种；True(真)和False(假)
print(5 > 3)  # True
print(5 == 3)  # False
"""
常见比较运算符：
|运算符| 含义 | 示例 |
| `==`| 等于 | `age == 18` |
| `!=`|不等于| `age != 18` |
| `>` | 大于 | `score > 60` |
| `<` | 小于 | `score < 60` |
| `>=`| 大于或等于 | `score >= 60` |
| `<=`| 小于或等于 | `score <= 60` |
注意：`=` 是赋值，`==` 才是比较
"""

# if: 条件成立时执行
age = int(input("请输入年龄；"))

if age >=18:
    print("你已成年")

# if/else：二选一
number = int(input("请输入一个整数："))

if number % 2 == 0:
    print("偶数")
else:
    print("奇数")

# if/elif/else:多种情况
score = int(input("请输入成绩："))

if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("需要继续努力")

"""
elif是“否则如果”
程序从上往下判断，遇到第一个成立的条件就执行，然后跳过后面的分支
所以条件通常从高到低写
如果把score >= 60放在最前面，95 分也会先匹配“及格”，
后面的判断就不会执行
"""

# 组合条件：and、or、not
# and：两个条件都成立
age = 20

if age >=18 and age <=60:
    print("成年且满60岁")
# python也支持范围比较：
if 18<= age <60:
    print("成年且未满60岁")

# or：至少一个条件成立
day = input("请输入星期：")

if day =="周六"or day =="周日":
    print("今天休息")

# not:把真假反过来
is_raining = False

if not is_raining:
    print("可以出门")

# 判断值是否在列表中
# in 检查元素是否存在：
players = ["小赵","小张","小红"]
name = input("请输入姓名；")

if name in players:
    print("找到了")
else:
    print("不在列表中")

# not in 检查元素是否不存在
banned_name = ["张三","李四"]
name = input("请输入姓名；")

if name not in banned_name:
    print("可以加入")

# 在循环中筛选列表元素
# 把列表和循环、条件组合起来，可以筛选数据
scores = [88,59,72,100,60]

for score in scores:
    if score >=60:
        print(score)

# 统计及格人数：
scores = [88,59,72,100,60]
passed_count = 0

for score in scores:
    if score >=60:
        passed_count +=1

print(passed_count)

"""
循环变量要取有意义的名字，例如 score
不要把列表变量本身当作循环变量
不推荐：score_list 会被循环变量覆盖
for score_list in score_list:
    print(score_list)
"""

# 空列表、字符串也可以判断
# 空容器代表”没有内容“，在条件中被视为假
names = []

if names:
    print("列表里有人")
else:
    print("列表是空的")

"""
等价的明确写法：
if len(names) > 0:
    print("列表里有人")
if names:是 Python 中常见且简洁的写法
"""

# 字符串比较
# 字符串可以直接比较，但大小写不同会被视为不同内容：
answer = input("继续吗？请输入yse:")

if answer.lower() =="yes":
    print("继续")
"""
.lower()会返回小写形式
因此输入YES、yes、Yes都能匹配
"""