a = int(input("Enter a number: "))

num = []

for i in range(0, a + 1):
    num.append(True)

num[0] = False
num[1] = False

for i in range(2, int(a**0.5) + 1):
    if num[i] == True:
        for j in range(i * i, a + 1, i):
            num[j] = False

for i in range(2, a + 1):
    if num[i]:
        print(i)