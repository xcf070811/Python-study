"""
练习 1：学生成绩查询
创建一个字典，保存至少 3 名学生的姓名和分数
输入一个姓名：
找到该姓名：输出对应分数
没找到：输出“查无此人”
提示：用 get()或 in。
"""
# 用 in 判断
score_dict = {
    "小明":92,
    "小红":88,
    "小刚":78
}
name = input("请输入一个姓名：")

if name in score_dict:
    print(score_dict[name])
else:
    print("查无此人")

# 用 get 判断
score_dict = {
    "小明":92,
    "小红":88,
    "小刚":78
}
name = input("请输入一个姓名")
res = score_dict.get(name)
if res is not None:
    print(res)
else:
    print("查无此人")


"""
练习 2：成绩统计
给定分数列表：
scores = [88, 59, 72, 100, 60, 88]
用字典统计每个分数出现的次数。结果中 `88` 应出现 2 次
"""
scores = [88,59,72,100,60,88]
count_dict = {}

for s in scores:
    if s in count_dict:
        count_dict[s] += 1
    else:
        count_dict[s] = 1

print(count_dict)

"""
练习 3：单词频率
输入一行英文单词，例如：
apple banana apple orange banana apple
统计每个单词出现的次数。
提示：
words = input().split()
然后遍历words，用字典记录次数
"""
words = input().split()
freq = {}
for w in words:
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1
print(freq)

"""
练习 4：列表去重并排序
输入一行整数，例如：
3 1 3 2 1 5
去掉重复数字，并按升序输出：
1 2 3 5
提示：集合去重，再使用 sorted()。
"""
nums = list(map(int, input().split()))
unique = set(nums)
result = sorted(unique)
print(" ".join(map(str,result)))
