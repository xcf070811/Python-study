"""
练习 1：正数、负数或零
输入一个整数，输出它是正数、负数还是零。
"""
n = int(input())
if n >0:
    print("正数")
elif n > 0:
    print("负数")
else:
    print("零")

"""
练习 2：成绩等级
输入一个 0 到 100 的整数，按以下规则输出：
90 及以上：优秀
80—89：良好
60—79：及格
低于 60：不及格
想一想：
如果输入 101 或 -1
要不要提示“成绩无效”？请自行决定并实现
"""
score = int(input())
if score < 0 or score > 0:
    print("成绩无效")
elif score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >=60:
    print("及格")
else:
    print("不及格")

"""
练习 3：年龄判断
输入年龄：
小于 0：输出“年龄无效”
0—12：输出“儿童”
13—17：输出“青少年”
18 及以上：输出“成年人
”"""
age = int(input())
if age <0:
    print("年龄无效")
elif age <= 12:
    print("儿童")
elif age <=17:
    print("青少年")
else:
    print("成年人")

"""
练习 4：筛选及格成绩
输入一行空格分隔的整数
例如：
88 59 72 100 60
输出所有不低于 60 的分数，并统计及格人数。
提示：
scores = list(map(int, input().split()))
"""
scores = list(map(int,input().split()))
pass_list = [s for  s in scores if s >=60]
print(pass_list)
print("及格人数：",len(pass_list))

"""
练习 5：登录信息判断
设置正确用户名为"python"，
正确密码为"123456"。
分别输入用户名和密码：
两者都正确：输出“登录成功”
否则：输出“用户名或密码错误”
提示：两个条件都正确要用 `and`。
"""
user = input()
pwd = input()
if user =="python" and pwd =="123456":
    print("登陆成功")
else:
    print("用户名或密码错误")