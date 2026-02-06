num = int(input("Enter a decimal number: "))
binary = ""

while num > 0:
    remainder = num % 2
    binary = str(remainder) + binary
    num = num // 2

# nested loop to print binary digits one by one
for i in range(len(binary)):
    for j in range(1):
        print(binary[i], end="")


