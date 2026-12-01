"""判断输入整数是奇数还是偶数，并输出结果。"""

number = int(input('请输入一个整数：'))

if number % 2 == 0:
    print(f'{number} 是偶数')
else:
    print(f'{number} 是奇数')
