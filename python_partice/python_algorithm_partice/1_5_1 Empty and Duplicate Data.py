# Stage 1.5.1 — Empty and Duplicate Data
# Empty and Duplicate Data
data1 = []
if len(data1) == 0:
    print("No data available")
else:
    min_value1 = data1[0]
    for i1 in range(len(data1)):
        if data1[i1] < min_value1:
            min_value1 = data1[i1]
    print(min_value1)
# Duplicate Data
print("")
print("Searching All Matching Indices:")
# Step 1 — Find the minimum value
data2 = [5, 2, 8, 2, 6, 2, 9]
min_value2 = float("inf")
for i2 in range(len(data2)):
    if data2[i2] < min_value2:
        min_value2 = data2[i2]
# Step 2 — Find all corresponding indices
min_indices2 = []
for j2 in range(len(data2)):
    if data2[j2] == min_value2:
        min_indices2.append(j2)
print(min_value2)
print(min_indices2)
# Single-pass Search
print("")
print("Single-pass Search:")
data3 = [5, 2, 8, 2, 6, 2, 9]
min_value3 = float("inf")
min_indices3 = []
for i3 in range(len(data3)):
    if data3[i3] < min_value3:
        min_value3 = data3[i3]
        min_indices3 = [i3]
    elif data3[i3] == min_value3:
        min_indices3.append(i3)
print(min_value3)
print(min_indices3)
# Exercise 1.5.1 — Degenerate Electronic States
print("")
print("Degenerate Electronic States: ")
energy = [-2.5, 1.2, -3.8, 0.5, -3.8, 2.4, -1.6, -3.8]
#energy = [3.5]
#energy = []
min_energy = float("inf")
min_index = []
if len(energy) == 0:
    print("No electronic states available")
else:
    for i in range(len(energy)):
        if energy[i] < min_energy:
            min_energy = energy[i]
            min_index = [i]
        elif energy[i] == min_energy:
            min_index.append(i)
    print("Minimum energy: ",min_energy,"eV")
    print("State indices: ",min_index)
    if len(min_index) <= 1:
        print("Non-degenerate State")
    else:
        print("Degeneracy: ",len(min_index))


%runfile C:/Users/user/Downloads/untitled2.py --wdir
No data available

Searching All Matching Indices:
2
[1, 3, 5]

Single-pass Search:
2
[1, 3, 5]

Degenerate Electronic States: 
Minimum energy:  -3.8 eV
State indices:  [2, 4, 7]
Degeneracy:  3
