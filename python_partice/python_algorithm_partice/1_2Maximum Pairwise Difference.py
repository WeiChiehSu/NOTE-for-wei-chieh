import numpy

# Stage 1.1.2 — Maximum Pairwise Difference
# Running Maximum
# Sentinel Value
print("Sentinel Value test")
data = [4, 9, 2, 15, 7]
# max_value = float("-inf") # find max value
min_value = float("inf") #  # find min value
# max_index = 0
min_index = 0
for i1 in range(len(data)):
    #if data[i1] > max_value:
    if data[i1] < min_value:
        # max_value = data[i1]
        min_value = data[i1]
        # max_index = i1
        min_index = i1
# combine
print("combine")
data1 = [2, 3, 5, 7]
max_mult_value = float("-inf")
max_pair = []
for i2 in range(len(data1)):
    for j2 in range(i2+1,len(data1)):
        mult = data1[i2]*data1[j2]
        if mult > max_mult_value:
            max_mult_value = mult
            max_pair = [i2,j2]
# Exercise 1.1.2 — Maximum Pairwise Energy Difference
print("Exercise: Maximum Pairwise Energy Difference")
a = [-2.5, 1.2, -4.8, 3.6, 0.5, -1.7]
energy = numpy.array(a)
energy_different = []
energy_pairs = []
max_energy = float("-inf")
max_energy_pair = []
for i in range(len(energy)):
    for j in range(i+1,len(energy)):
        energy_mult = numpy.abs(energy[i]-energy[j])
        energy_different.append(energy_mult)
        energy_pairs.append([i,j])
        if energy_mult > max_energy:
            max_energy = energy_mult
            max_energy_pair = [i,j]
print("Maximum energy difference:",max_energy)
print("State indices:",max_energy_pair)

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Sentinel Value test
combine
Exercise: Maximum Pairwise Energy Difference
Maximum energy difference: 8.4
State indices: [2, 3]
