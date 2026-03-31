a=[1,2,3,4,5,6,7,8,9,10]
e=[i for i in a if i%2==0]
b={i for i in a if i%2==0}
q={i:i%2==0 for i in a}
y=(i for i in a if i%2==0)
for i in y:
    print(i)
print(e)
print(b)
print(q)
n=[i*i for i in a]
m={i*i for i in a}
w={i:i*i for i in a}
o=(i for i in a if i*i)
for i in o:
    print(i)
print(n)
print(m)
print(w)
k=2
f=[i*k for i in a]
e={i*k for i in a}
u={i:i*k for i in a}
h=(i for i in a if i*k)
for i in h:
    print(i)
print(f)
print(e)
print(u)