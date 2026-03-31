D = list(map(int,input().split()))
X = int(D[0])
Y = int(D[1])
Z = int(D[2])

l = [X,Y,Z]
l.sort()

print(l[0])
print(l[1])
print(l[2])
print()
print(X)
print(Y)
print(Z)


# if X < Y:
#     if Y < Z:
#         print(X)
#         print(Y)
#         print(Z)
#     elif Y > Z:
#         print(X)
#         print(Z)
#         print(Y)
#     elif Z < X:
#         print(Z)
#         print(X)
#         print(Y)

# elif Y < X:
#     if X < Z:
#         print(Y)
#         print(X)
#         print(Z)
#     elif X > Z:
#         print(Y)
#         print(Z)
#         print(X)
#     elif Z < Y:
#         print(Z)
#         print(Y)
#         print(X)

# print(X)
# print(Y)
# print(Z)
"""
XYZ
XZY

ZXY
ZYX

YXZ
YZX

"""