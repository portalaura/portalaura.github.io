import pickle
import csv

f = open("test.txt", "w")
data = "Hello, World!"
f.write(data)
f.close()

f = open("test.bin", "wb")
data = [1, 2, 3, 4, 5]
pickle.dump(data, f)
f.close()

f = open("test.csv", "w", newline="")
writer = csv.writer(f)
data = ["Name", "Age", "City"]
writer.writerow(data)
f.close()