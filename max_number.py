"""从一组输入数字中找出最大值。"""

numbers = []

while True:
    raw = input('输入数字，直接回车结束：')
    if raw == '':
        break
    numbers.append(float(raw))

if numbers:
    print(f'最大值是：{max(numbers)}')
else:
    print('没有输入任何数字')
