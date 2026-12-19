text = "Python is fun and Python is powerful"
words = text.split()
d = {}
for i in words:
    d[i] = d.get(i, 0) + 1
print(d)