# Stage 1.3 — Index & Loop Control
# Stage 1.3.1 — Adjacent Element Comparison（相鄰元素比較）
# data[i]、data[i+1] ==> range(len(data)-1)
# data[i-1]、data[i] ==> range(1,len(data))
# data[i-1]、data[i]、data[i+1] ==> range(1,len(data)-1)
print("Adjacent Comparison")
data = [3, 8, 2, 10, 6]
difference = []
selected_value = []
selected_pair = []
for i1 in range(len(data)-1):
    dif = data[i1+1]-data[i1]
    difference.append(dif)
    if dif > 0:
        selected_value.append(dif)
        selected_pair.append([i1,i1+1])
print(difference)
print(selected_value)
print(selected_pair)
# Exercise 1.3.1 — Maximum Phonon Energy Change
print("Exercise — Maximum Phonon Energy Change")
q = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]
energy = [0.0, 4.2, 8.5, 10.1, 16.8, 14.2, 12.5, 13.0]
# Find the largest absolute phonon energy change between two consecutive q-points.
maximum_absolute_energy = float("-inf")
q_point_indices = []
q_point_coordinates = []
if len(q) < 2:
    print("no valid interval is available")
else:
    for i in range(1,len(q)):
        energy_dif = abs(energy[i]-energy[i-1])
        if energy_dif > maximum_absolute_energy:
            maximum_absolute_energy = energy_dif
            q_point_indices = [i,i-1]
            q_point_coordinates = [q[i],q[i-1]]
print("Maximum energy change: ",maximum_absolute_energy)
print("q-point indices: ",q_point_indices)
print("q-point coordinates: ",q_point_coordinates)

%runfile C:/Users/user/Downloads/untitled2.py --wdir
Adjacent Comparison
[5, -6, 8, -4]
[5, 8]
[[0, 1], [2, 3]]
Exercise — Maximum Phonon Energy Change
Maximum energy change:  6.700000000000001
q-point indices:  [4, 3]
q-point coordinates:  [0.4, 0.3]
