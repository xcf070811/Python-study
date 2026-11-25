"""
练习一：个人介绍

要求：
1. 接收姓名
2. 接收年龄
3. 接收身高
4. 输出：

```
text
姓名：xxx
年龄：xxx
明年年龄：xxx
身高：xxx 米
```

"""
name=input("请输入你的姓名；")
age=int(input("请输入你的年龄："))        # 转成整数
height=input("请输入你的身高：")

print(f"姓名：{name}")
print(f"年龄{age}")
print(f"明年年龄：{age + 1 }")
print(f"身高；{height}米")

"""
练习二：计算器
接收两个整数：

```
请输入第一个整数：
请输入第二个整数：
```

输出：
```
和：
差：
积：
商：
余数：
平方和：
```

"""
a=int(input("请输入第一个整数"))
b=int(input("请输入第二个整数"))

print(f"和；{a+b}")
print(f"差；{a-b}")
print(f"积；{a*b}")
print(f"商；{a/b}")
print(f"余数；{a%b}")
print(f"平方和；{a**2+b**2}")
