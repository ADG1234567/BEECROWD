a = []
for i in range(100):
    s = int(input())
    a.append(s)


b = max(a)
f = a.index(b)
print(b)
print(f+1)