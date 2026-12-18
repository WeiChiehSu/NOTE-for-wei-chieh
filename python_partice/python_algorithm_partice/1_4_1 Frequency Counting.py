# Stage 1.4 — Counting & Accumulation
# Stage 1.4.1 — Frequency Counting
# EX. Dictionary Counting
data1 = [2, 1, 3, 2, 4, 1, 2, 3]
dir1 = {}
for i1 in range(len(data1)):
    if data1[i1] in dir1:
        dir1[data1[i1]] = dir1[data1[i1]] + 1
    else:
        dir1[data1[i1]] = 1
# Discrete Frequency Counting
data2 = [2, 1, 3, 2, 4, 1, 2, 3]
frequency2 = {}
for i2 in range(len(data2)):
    value2 = data2[i2]
    if value2 not in frequency2:
        frequency2[value2] = 1
    else:
        frequency2[value2] += 1
print(frequency2)
# Interval Counting（區間計數）!!!!!!!!
data3 = [0.2, 0.7, 1.3, 1.8, 2.1, 2.4, 2.9, 3.2]
# Step 1
bin_edges3 = [0, 1, 2, 3, 4]
# Step 2
counts3 = [0, 0, 0, 0]
# Step 3 Step 4
for i3 in range(len(data3)):
    for j3 in range(len(bin_edges3)-1):
        value3 = data3[i3]
        lower3 = bin_edges3[j3]
        upper3 = bin_edges3[j3+1]
        if lower3 <= value3 < upper3:
            counts3[j3] += 1
print(counts3)
# Exercise 1.4.1 — Electronic State Distribution
print("Exercise : Electronic State Distribution")
energy = [
    [-3.2, -1.5, -0.5, 0.3, 1.8],
    [-2.7, -1.0,  0.0, 0.8, 2.1],
    [-1.8, -0.8,  0.2, 1.0, 2.5],
    [-2.0, -0.3,  0.6, 1.4, 3.0]
]

bin_edges = [-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0]
counts =[]
for c in range(len(bin_edges)-1):
    ori = 0
    counts.append(ori)
for k in range(len(energy)):
    for n in range(len(energy[k])):
        for j in range(len(bin_edges)-1):
            value = energy[k][n]
            lower = bin_edges[j]
            upper = bin_edges[j+1]
            if value >= lower:
                if value < upper:
                    counts[j] = counts[j] + 1
for z in range(len(bin_edges)-1):
    print("lower :",bin_edges[z],"upper :",bin_edges[z+1],"counts :",counts[z])


%runfile C:/Users/user/Downloads/untitled2.py --wdir
{2: 3, 1: 2, 3: 2, 4: 1}
[2, 2, 3, 1]
Exercise : Electronic State Distribution
lower : -3.0 upper : -2.0 counts : 1
lower : -2.0 upper : -1.0 counts : 3
lower : -1.0 upper : 0.0 counts : 4
lower : 0.0 upper : 1.0 counts : 5
lower : 1.0 upper : 2.0 counts : 3
lower : 2.0 upper : 3.0 counts : 2
