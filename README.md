# PyFunctionHelper

Python函数字节码优化分析

### 快速排序函数为例子

- `dis.dis(quick_sort)`直接打印字节码到`stdout`
- `dis.Bytecode(quick_sort)`先生成`Bytecode`对象，再调用`.dis()` 打印，做统计、分析或者过滤

```text
  8           0 RESUME                   0

 12           2 LOAD_GLOBAL              1 (NULL + len)
             12 LOAD_FAST                0 (arr)
             14 CALL                     1
             22 LOAD_CONST               1 (1)
             24 COMPARE_OP              26 (<=)
             28 POP_JUMP_IF_FALSE        2 (to 34)

 13          30 LOAD_FAST                0 (arr)
             32 RETURN_VALUE

 14     >>   34 LOAD_GLOBAL              3 (NULL + _quick_sort_inplace)
             44 LOAD_FAST                0 (arr)
             46 LOAD_CONST               2 (0)
             48 LOAD_GLOBAL              1 (NULL + len)
             58 LOAD_FAST                0 (arr)
             60 CALL                     1
             68 LOAD_CONST               1 (1)
             70 BINARY_OP               10 (-)
             74 CALL                     3
             82 POP_TOP

 15          84 LOAD_FAST                0 (arr)
             86 RETURN_VALUE
```

- 热力图

![heatmap](quick_sort_opcode_heatmap.png)