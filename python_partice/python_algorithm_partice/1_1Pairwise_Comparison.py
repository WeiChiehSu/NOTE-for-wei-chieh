import numpy
# Stage 1.1 — Pairwise Comparison

data = [10, 20, 30, 40]

for i in range(len(data)):
    for j in range(len(data)):
        print(i,j)
print("test-1")
for i in range(len(data)):
    for j in range(i+1,len(data)):
        print(i,j)
print("test-2")
for i in range(len(data)):
    for j in range(i,len(data)):
        print(i,j)
print("test-3")
result = []
pairs = []
for i in range(len(data)):
    for j in range(i+1,len(data)):
        value = data[i]*data[j]
        result.append(value)
        pairs.append([i,j])
print(result)
print(pairs)
C2N = (len(data)*(len(data)-1))/2
if C2N == len(pairs):
    print("Correct")
else:
    print("ERROR")
# Exercise 1.1.1 — Closest Pair of Particles
x1 = [-8, 3, 11, -4, 5, 0]
#x1 = [9]
x = numpy.array(x1)
dis = []
dis_pair = []
if len(x1) <= 1:
    print("ERROR")
else:
    for i in range(len(x)):
        for j in range(i+1,len(x)):
            va = numpy.abs(x[i] - x[j])
            dis.append(va)
            dis_pair.append([i,j])
    # Print the indices of the two closest particles.
    min_dis = dis[0]
    for z in range((len(dis))):
        if dis[z] < min_dis:
            min_dis = dis[z]
    for p in range(len(dis)):
        if dis[p] == min_dis:
            print("index",p)
            break
    print("pair",dis_pair[p])




%runfile C:/Users/user/Downloads/untitled2.py --wdir
0 0
0 1
0 2
0 3
1 0
1 1
1 2
1 3
2 0
2 1
2 2
2 3
3 0
3 1
3 2
3 3
test-1
0 1
0 2
0 3
1 2
1 3
2 3
test-2
0 0
0 1
0 2
0 3
1 1
1 2
1 3
2 2
2 3
3 3
test-3
[200, 300, 400, 600, 800, 1200]
[[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]
Correct
index 7
pair [1, 4]
