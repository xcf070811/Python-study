# 字典：键和值的对应关系
# 字典用{}表示，每一项是“键：值”
student = {
    "name":"小明",
    "age": 18,
    "score": 92
}
# 读取值时，用键作为索引
print(student["name"])
print(student["score"])
# 字典没有“第0项”这种位置索引；主要通过键来访问。

# 新增和修改
# 给已有的键赋值会修改它；给新键赋值会新增一项
student["score"] = 95  # 修改分数
student["city"] = "太原"  # 新增城市
print(student)

# 删除字典项目
del student["age"]
# 也可以用pop()删除并取出对应的值
score = student.pop("score")
print(score)

# 安全读取；get（）
# 直接读取不存在的键会报错
# 用 get（）可以指定默认值
grade = student.get("grade","暂未登记")
"""
键存在：返回对应的值
键不存在：返回默认值"暂未登记"
value = student.get("grade")
如果省略默认值，找不到键时会返回None：
"""

# 遍历字典
# 遍历键
student = {"name":"小明","score":92}

for key in student:
    print(key)

# 遍历值
for value in student:
    print(value)

# 同时遍历键和值
for key,value in student.items():
    print(key,value)
# items()每次提供一对键和值，可以分别放进 key 和 value

# 字典计数：非常实用的模式
# 统计每个字母出现了几次
text = "banana"
counts = {}

for ch in text:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1

print(counts)

# 也可以用 get() 简化
counts = {}

for ch in  text:
    counts[ch] =counts.get(ch,0) + 1
"""
如果 ch 已经在字典里，就取出当前次数。
如果不在，就先把次数当作 0
在此基础上加 1，再保存回字典
"""

# 列表与字典可以组合
# 一个学生对应多科成绩：
scores = {
    "小明":[90,85,92],
    "小红":[78,88,91]
}
# 读取小明的数学成绩（这里假设列表第 1 项是数学）
print(scores["小明"][1])
# 字典里也可以放另一个字典：
students = {
    "小明":{"age":18,"score":92},
    "小红":{"age":19,"score":88}
}

print(students["小明"]["score"])
# 这叫嵌套字典。先通过外层键找到学生，再通过内层键找到具体信息

# 集合：不重复的元素
# 集合使用{}，或者用 set（）创建
numbers = {1,2,2,3}
print(numbers)
# 重复的2会自动合并，只留下一个
# 注意：创建空集合要写
empty_set = set()
# 不能写empty_set = {}，因为{}是空字典

# 添加与删除
numbers.add(4)
numbers.discard(2)
# discard() 删除指定元素；即使元素不存在也不会报错

# 用集合去重
numbers = [3,1,3,2,1]
unique_numbers = set(numbers)

print(unique_numbers)

# 集合不保证按原列表顺序输出。如果题目要求排序
print(sorted(set(numbers)))

"""
{}：字典（还有集合）
[]：列表
()：元组、括号
|结构    | 保存内容 | 适合做什么            |
|字典dict| 键和值  | 根据姓名查分数、统计次数 |
|集合set |不重复的值| 去重、快速判断是否存在   |
"""