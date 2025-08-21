print(1 < 1)
print(1 < 2)
print(1 <= 0)
print(1 <= 1)
print(1 <= 2)

print(1 == 1)
print(1 == 2)
print(3 != 3)
print(3 != 2)

a = 1
b = 2
print(a > b)
print(a >= b)
print(a >= a)

c = 'yes'
d = 'no'
print(c == d)
print(c != d)

a = ['one', 'two']
b = ['one', 'two', 'three']
print(a == b)
print(a != b)

print((9 > 7) and (2 < 4))   #Both expressions are True
print((9 > 9) and (2 < 4))   #One expression is True
print((8 == 8) and (6 != 6)) #One expression is True
print((8 == 9) and (6 != 6)) #Both expressions are False
print(not(3 <= 1))           #The expression is False

a = 1
b = 5
print(not((b <= a) and (a <= b)))

a = ['Happy', 'Motivated', 'Positive']
print('Happy' in a)
print('Negative' in a)

print('Happy' not in a)
print('Negative' not in a)

a = 1
b = 2
print((a == 1) and not (b > 3))
