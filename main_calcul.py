#!/usr/bin/env python3
"""
二分法求解 x^2 - 2 = 0
基于介值定理：若 f(a) * f(b) < 0，则 (a, b) 内至少存在一个根。
"""

import os


def f(x):
    """目标函数 f(x) = x^2 - 2"""
    return x * x - 2


def bisection(a, b, tol):
    """
    二分法求根。
    参数:
        a, b: 区间端点
        tol:  精度（区间长度阈值）
    返回:
        (近似根, 迭代次数)
    """
    fa, fb = f(a), f(b)

    if fa * fb > 0:
        raise ValueError("区间端点函数值同号，不满足介值定理条件，无法保证有根。")

    iterations = 0
    while (b - a) / 2.0 > tol:
        iterations += 1
        mid = (a + b) / 2.0
        fm = f(mid)

        if fm == 0:
            return mid, iterations

        if fa * fm < 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm

    root = (a + b) / 2.0
    return root, iterations


def save_result(root, iterations, a, b, tol, filename="result.txt"):
    """把结果和迭代次数保存到文件。"""
    with open(filename, "w", encoding="utf-8") as fp:
        fp.write("二分法求解 x^2 - 2 = 0\n")
        fp.write(f"初始区间: [{a}, {b}]\n")
        fp.write(f"精度: {tol}\n")
        fp.write(f"近似根: {root:.10f}\n")
        fp.write(f"迭代次数: {iterations}\n")
    print(f"结果已保存到 {os.path.abspath(filename)}")


def main():
    try:
        a = float(input("请输入区间左端点 a: "))
        b = float(input("请输入区间右端点 b: "))
        tol = float(input("请输入精度 tol（例如 1e-6）: "))
    except ValueError:
        print("输入无效，请输入数字。")
        return

    if tol <= 0:
        print("精度必须为正数。")
        return

    try:
        root, iterations = bisection(a, b, tol)
    except ValueError as e:
        print(e)
        return

    print(f"近似根: {root:.10f}")
    print(f"迭代次数: {iterations}")

    save_result(root, iterations, a, b, tol)


if __name__ == "__main__":
    main()
