# shiyanlou-code

实验楼课程练习代码归档。

## jump7.py

输出 1 到 100 之间需要跳过的数字之外的整数。跳过规则：

- 7 的倍数
- 个位数字为 7
- 十位数字为 7

### 运行

```bash
python3 jump7.py
```

### 实现说明

脚本使用 `continue` 跳过满足任一条件的数字，其余数字依次打印：

- `a % 7 == 0`：7 的倍数
- `a % 10 == 7`：个位为 7
- `a // 10 == 7`：十位为 7

## even_odd.py

判断输入整数是奇数还是偶数。

```bash
python3 even_odd.py
```

## fizz_buzz.py

输出 1 到 100 的 FizzBuzz 结果：3 的倍数输出 `Fizz`，5 的倍数输出 `Buzz`，同时满足时输出 `FizzBuzz`。

```bash
python3 fizz_buzz.py
```

## max_number.py

从连续输入的一组数字中找出最大值，直接回车结束输入。

```bash
python3 max_number.py
```
