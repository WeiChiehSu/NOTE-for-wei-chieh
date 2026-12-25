# Stage 1.5.3 — Searching Without Valid Solutions
# Sentinel Value
# Example 1 — Sentinel Value Search
print("Example 1 — Sentinel Value Search: ")
data1 = [-3, -5, 0, -2, -8]
min_value1 = float("inf")
min_index1 = -1
for i1 in range(len(data1)):
    value1 = data1[i1]
    if value1 >0:
        if value1 < min_value1:
            min_value1 = value1
            min_index1 = i1
if min_index1 == -1:
    print("No valid solution")
else:
    print("Minimum value",min_value1)
    print("Minimum index",min_index1)
# Example 2 — Boolean Flag Search
print("")
print("Example 2 — Boolean Flag Search: ")
data2 = [-5, -2, 8, 3, 7, -1]
found2 = False
min_value2 = float("inf")
min_index2 = -1
for i2 in range(len(data2)):
    value2 = data2[i2]
    if value2 > 0:
        if value2 < min_value2:
            min_value2 = value2
            min_index2 = i2
            found2 = True
if found2 is True:
    print("Minimum value",min_value2)
    print("Minimum index:",min_index2)
else:
    print("No valid solution")
# Example 3 — Handling Missing Results
print("")
print("Example 3 — Handling Missing Results: ")
energy3 = [1.5, None, 2.8, None, 0.0]
valid_energy3 = []
invalid_index3 = []
for i3 in range(len(energy3)):
    if energy3[i3] is None:
        invalid_index3.append(i3)
    else:
        valid_energy3.append(energy3[i3])
print(valid_energy3)
print(invalid_index3)
# Example 4 — Global Minimum vs. Local Minimum
print("")
print("Example 4 — Global Minimum vs. Local Minimum: ")
data4 = [
    [5, 2, 8],
    [7, 4, 6],
    [9, 3, 1]
]
local_minimum4 = []
local_indices4 = []
for i4 in range(len(data4)):
    min_value4 = float("inf")
    min_index4 = -1
    for j4 in range(len(data4[i4])):
        value4 = data4[i4][j4]
        if value4 < min_value4:
            min_value4 = value4
            min_index4 = j4
    local_indices4.append(min_index4)
    local_minimum4.append(min_value4)
print(local_minimum4)
print(local_indices4)
# Exercise 1.5.3 — Electronic States Near the Fermi Level
print("")
print("Exercise 1.5.3 — Electronic States Near the Fermi Level:")
k_point = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
energy = [
    [2.5, 4.8, 5.3, 7.2],
    [1.8, 3.2, 6.1, 8.5],
    [3.5, 4.7, 5.0, 6.2],
    [2.1, 4.5, 5.8, 7.4],
    [1.5, 2.8, 6.5, 9.0],
    [3.0, 4.9, 5.4, 6.8]
]
fermi_energy = 5.0
energy_window = 0.5   
Closest_band_indices = []
Closest_electronic_energies = []
Closest_band_indices_range = []
Minimum_energy_differences = []
energy_electron = []
energy_electron_range = []
count = 0
if len(k_point) == 0:
    print("No valid measurements available")
else:
    for i in range(len(energy)):
        min_energy = float("inf")
        min_index = -1
        for j in range(len(energy[i])):
            delta_energy = abs(energy[i][j] - fermi_energy)
            if delta_energy < min_energy:
                min_energy = delta_energy
                min_index = j
        if min_index == -1:
            Closest_electronic_energies.append(None)
            Closest_band_indices.append(None)
            energy_electron.append(None)
        else:
            Closest_electronic_energies.append(min_energy)
            Closest_band_indices.append(min_index)
            energy_electron.append(energy[i][min_index])
    for k in range(len(Closest_band_indices)):
        if Closest_electronic_energies[k] <= energy_window:
            Minimum_energy_differences.append(Closest_electronic_energies[k])
            Closest_band_indices_range.append(Closest_band_indices[k])
            energy_electron_range.append(energy_electron[k])
            count = count + 1 
        else:
            Minimum_energy_differences.append(None)
            Closest_band_indices_range.append(None)
            energy_electron_range.append(None)
    print("Closest band indices: ",Closest_band_indices_range)
    print("Closest electronic energies: ",energy_electron_range)
    print("Minimum energy differences: ",Minimum_energy_differences)
    print("Number of valid k-points: ",count)
    print("Number of invalid k-points: ",len(k_point)-count)



    %runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Example 1 — Sentinel Value Search: 
No valid solution

Example 2 — Boolean Flag Search: 
Minimum value 3
Minimum index: 3

Example 3 — Handling Missing Results: 
[1.5, 2.8, 0.0]
[1, 3]

Example 4 — Global Minimum vs. Local Minimum: 
[2, 4, 1]
[1, 1, 2]

Exercise 1.5.3 — Electronic States Near the Fermi Level:
Closest band indices:  [1, None, 2, 1, None, 1]
Closest electronic energies:  [4.8, None, 5.0, 4.5, None, 4.9]
Minimum energy differences:  [0.20000000000000018, None, 0.0, 0.5, None, 0.09999999999999964]
Number of valid k-points:  4
Number of invalid k-points:  2
