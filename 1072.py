A = int(input())

en = 0
out = 0
for i in range(A):
    B = int(input())
    if B >= 10 and B <= 20:
        en += 1
    else:
        out += 1

print(f"{en} in")
print(f"{out} out")