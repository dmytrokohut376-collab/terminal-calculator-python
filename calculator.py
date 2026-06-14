a = int(input("Geben Sie die erste Zahl ein: "))
b = input("Wählen Sie einen Operator aus: (+, -, *, /)")
c = int(input("Geben Sie die zweite Zahl ein: "))
if b == "+":
    result = a + c
elif b == "-":
    result = a - c
elif b == "*":
    result = a * c
elif b == "/":
    result = a / c
else:
    result = "Fehler! Ungültiger Operator."
print(result)
