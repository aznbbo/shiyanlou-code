"""输出 1 到 100 的 FizzBuzz 结果。

3 的倍数输出 Fizz，5 的倍数输出 Buzz，同时满足时输出 FizzBuzz。
"""

for number in range(1, 101):
    if number % 15 == 0:
        print('FizzBuzz')
    elif number % 3 == 0:
        print('Fizz')
    elif number % 5 == 0:
        print('Buzz')
    else:
        print(number)
