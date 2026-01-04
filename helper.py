# -*- coding: utf-8 -*-
# @Time    : 2026/1/4 14:31
# @Author  : yangyuexiong
# @Email   : yang6333yyx@126.com
# @File    : helper.py
# @Software: PyCharm

import dis
import inspect
from collections import Counter

from matplotlib import rcParams

# 设置中文字体
rcParams['font.sans-serif'] = ['Heiti TC']
rcParams['axes.unicode_minus'] = False

import matplotlib.pyplot as plt
import numpy as np

from func import quick_sort, _quick_sort_inplace, _partition

# === 分析函数字节码并统计 opcode 出现次数 ===
functions = [quick_sort, _quick_sort_inplace, _partition]
all_opcodes = set()
counters = {}

for f in functions:
    counter = Counter(instr.opname for instr in dis.Bytecode(f))
    counters[f.__name__] = counter
    all_opcodes.update(counter.keys())

all_opcodes = sorted(all_opcodes)

# === 构建矩阵 ===
matrix = []
for f in functions:
    row = [counters[f.__name__].get(op, 0) for op in all_opcodes]
    matrix.append(row)

matrix = np.array(matrix)

# === 绘制热力图 ===
plt.figure(figsize=(18, 6))
im = plt.imshow(matrix, cmap='YlGnBu', aspect='auto')

# X 轴：opcode
plt.xticks(ticks=np.arange(len(all_opcodes)), labels=all_opcodes, rotation=90)
# Y 轴：函数名
plt.yticks(ticks=np.arange(len(functions)), labels=[f.__name__ for f in functions])

plt.colorbar(im, label='出现次数')
plt.title('quick_sort 系列函数字节码热力图')
plt.tight_layout()

# ✅ 保存为 PNG
plt.savefig('quick_sort_opcode_heatmap.png', dpi=150)
print("[INFO] 热力图已保存为 quick_sort_opcode_heatmap.png")

if __name__ == '__main__':
    print(inspect.getsource(quick_sort))
    dis.dis(quick_sort)
    print(dis.Bytecode(quick_sort).dis())
