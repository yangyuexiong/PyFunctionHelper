# -*- coding: utf-8 -*-
# @Time    : 2026/1/4 14:29
# @Author  : yangyuexiong
# @Email   : yang6333yyx@126.com
# @File    : func.py
# @Software: PyCharm

def quick_sort(arr):
    """
    快速排序入口函数
    """
    if len(arr) <= 1:
        return arr
    _quick_sort_inplace(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_inplace(arr, low, high):
    """
    原地排序的递归核心
    """
    if low < high:
        # 获取分区索引
        pivot_index = _partition(arr, low, high)

        # 递归排序左半部分和右半部分
        _quick_sort_inplace(arr, low, pivot_index)
        _quick_sort_inplace(arr, pivot_index + 1, high)


def _partition(arr, low, high):
    """
    Hoare 分区方案：使用双指针向中间靠拢
    """
    # 优化点：取中间值作为基准点 (Pivot Selection)
    # 这样可以有效防止在已排序数组上的 O(n^2) 最差情况
    pivot = arr[(low + high) // 2]

    i = low - 1
    j = high + 1

    while True:
        # 向右移动左指针，直到找到大于等于基准值的元素
        i += 1
        while arr[i] < pivot:
            i += 1

        # 向左移动右指针，直到找到小于等于基准值的元素
        j -= 1
        while arr[j] > pivot:
            j -= 1

        # 如果指针相遇或交叉，返回分区点
        if i >= j:
            return j

        # 交换元素
        arr[i], arr[j] = arr[j], arr[i]


if __name__ == '__main__':
    test_data = [3, 6, 8, 10, 1, 2, 1]
    print(f"原始数组: {test_data}")
    quick_sort(test_data)
    print(f"排序后:   {test_data}")
