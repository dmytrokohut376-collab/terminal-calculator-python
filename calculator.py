a = int(input("Введите первое число: "))
b = input("Введите знак уравнения: (+, -, *, /)")
c = int(input("Введите второе число: "))
if b == "+":
    result = a + c
elif b == "-":
    result = a - c
elif b == "*":
    result = a * c
elif b == "/":
    result = a / c
else:
    result = "Ошибка! Вы ввелли не знак уравнения."
print(result)