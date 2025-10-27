# 计算器程序
def add(a, b):
    """加法运算"""
    return a + b

def subtract(a, b):
    """减法运算"""
    return a - b

def multiply(a, b):
    """乘法运算"""
    return a * b

def divide(a, b):
    """除法运算"""
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b

def power(a, b):
    """幂运算"""
    return a ** b

if __name__ == "__main__":
    print("欢迎使用简单计算器！")
    print("支持的运算：+, -, *, /, **")
    print("示例：2 + 3 =", add(2, 3))
    print("示例：2 ** 3 =", power(2, 3))
    print("这是在B1分支上的修改")
    print("这是在C4分支上的修改 - 已合并")

