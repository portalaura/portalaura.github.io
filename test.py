import pickle
import csv

f = open('test.txt', 'w')
data = 'Hello, World!'
f.write(data)
f.close()

f = open('test.txt', 'r')
d = f.readline()
e = f.readline()
print(d)
print(e)
f.close()