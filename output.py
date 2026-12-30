num1 = float(input())
op = input()
num2 = float(input())
if op == '+':
    print(num1 + num2)
elif op == '-':
    print(num1 - num2)
elif op == '*':
    print(num1 * num2)
elif op == '/':
    print(num1 / num2 if num2 != 0 else "Error")