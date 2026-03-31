n = 0
p = 0
for i in range(6):
    A = float(input())
    if A > 0:
        n += 1
        p += A

print(f"{n} valores positivos")
print("{:.1f}".format(p/n))