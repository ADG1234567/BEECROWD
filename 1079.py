a= int(input())

for i in range(a):
    b,c,d = list(map(float,input().split()))
    b = b * 2
    c = c * 3
    d = d * 5
    e = b + c + d
    res = e/10
    print("{:.1f}".format(res))