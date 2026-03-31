A = int(input())

H = A // 3600
M = int(((A / 3600)-(A // 3600)) * 60)
ss = (((A / 3600)-(A // 3600)) * 60) - M
S = round(ss * 60)

print(f"{H}:{M}:{S}")