n = int(input("Enter you value: "))
count = 0
for i in range (1, n+1):
    if i % 2 != 0:
        count = count+i
print(f"The sum = {count}")

