# 第一个此程序
# `print()` 的作用是把内容输出到屏幕：
print("hello,python")

print("第一个程序")
print(100)
print(3.14)
# 每个 `print()` 默认自动换行。

# 变量
# 变量用于存储数据
name = "小明"
age = 18
height = 1.75
is_study = True
"""
  变量由;
    - 等号左边：变量名
    - 等号右边：变量值
  变量名规则：
    - 使用字母、数字和下划线
    - 数字不能开头
    - 区分大小写
    - 不要使用 Python 关键字，如 `class`、`for`、`while`
    - 推荐使用小写加下划线：
"""
user_name = "笑春风"  # 下标行，中标不行

# 不好的命名
a = "xiao ming"
b = 18

# 好的命名
name = "xiao ming"
age = 18

age = 18
print(age)

age = 19
print(age)

# 字符串
# 字符串就是文本，用单引号或双引号包裹
name = "xiao ming"
city = "北京"
# 字符串拼接
first_name = "Eric"
last_name = "Matthes"
full_name = first_name + " " + last_name  # 这里有个空格

print(full_name)

# 字符串和数字不能直接相加，使用 str()转换
age = 18
print("年龄：" + str(age))
# 更推荐使用f-string
name = "xiao ming"
age = 18

print(f"{name}今年{age}岁")
"""
f就是format的缩写，代表格式化字符串。
写法：f"内容"
- 引号前面加这个 f`Python 就知道：这个字符串里面，大括号 `{ }` 里面放的是变量 / 算式，要把它替换成值。
- 没有这个 `f`，`{name}` 就只是普通文字，不会被替换。
- 花括号中的变量会自动转换为字符串
"""
# 字符串大小写
name = "Eric Matthes"

print(name.lower())
print(name.upper())
print(name.title())
# 注意：这些方法不会自动修改原变量
name = "Eric Matthes"
name.lower()
print(name)
# 若要改变量，需要赋值
name = name.lower()

# 数字
# 整数
age = 18
year = 2026
count = -18

# 浮点数
height = 1.75
temperature = 36.5

# 基本运算
print(2 + 3)  # + 加法
print(2 - 3)  # - 减法
print(2 * 3)  # * 乘法
print(2 / 3)  # / 除法，结果可能是小数
print(2 // 3)  # //整数除法
print(2 % 3)  # % 求余数
print(2 ** 3)  # **乘方

# 数字中的下划线只影响阅读
universe_age = 14_000_000_000
print(universe_age)

# 浮点数要注意精度
"""
   计算机用二进制存储浮点数，
   0.1、0.2 在二进制里是无限循环小数，
   存的时候就有舍入误差，
   相加后误差放大，
   所以0.1+0.2≠0.3
"""
print(0.1 + 0.2)
# 解决方法，用 math.isclose()，不要直接==
import math

a = 0.1 + 0.2
print(math.isclose(a, 0.3))

# 输入
  # input()接收用户输入，得到的永远是字符串
name=input("请输入你的名字：")
print(f"你好，{name}")

  #注意：输入数字时必须转换
age=input("请输入你的年龄：")
print(type(age))
"""
在控制台输入18，看起来是数字，但是age存的是字符串 "18"
type()`查看类型，输出 <class 'str'>
坑：字符串不能直接和数字计算，
比如 `age + 1` 会直接报错
"""

age=int(input("请输入年龄："))
print(type(age))
"""
int(...)就是强制类型转换：把 input 拿到的数字字符串，变成整数
输入18之后，age是整数18，类型 <class 'int'>
这时就可以：age + 1、if age >= 18:`这种数值判断了
"""
  #如果要输入小数（比如身高 1.75），就用 float() 转换
height=float(input("请输入身高；"))
