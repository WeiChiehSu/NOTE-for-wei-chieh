# Stage 1.3.2 — Two-dimensional Array Search
# One-dimensional Array
energy1 = [1.2, 2.5, 3.8, 4.1]
a1 = energy1[2]
# Two-dimensional Array
energy2 = [
    [-2.0, -0.5, 1.2, 3.0],
    [-1.8, -0.2, 1.5, 3.2],
    [-1.5,  0.1, 1.8, 3.5]
]
a2 = energy2[1][2]
number_k1 = len(energy2)
number_band1 = len(energy2[0])
# Nested Loops
for k1 in range(len(energy2)):
    for n1 in range(len(energy2[k1])):
        value_1 = energy2[k1][n1]
        print(value_1,k1,n1)
# Searching Electronic States
print("Searching Electronic States")
energy2 = [
    [-2.0, -0.5, 1.2, 3.0],
    [-1.8, -0.2, 1.5, 3.2],
    [-1.5,  0.1, 1.8, 3.5]
]
selected_energy2 = []
selected_indices2 = []
for i2 in range(len(energy2)):
    for j2 in range(len(energy2[i2])):
        value_2 = energy2[i2][j2]
        if value_2 <= 0.5:
            if value_2 >= -0.5:
                selected_energy2.append(value_2)
                selected_indices2.append([i2,j2])
print("selected_energy : ",selected_energy2)
print("selected_indices : ",selected_indices2)
# Exercise 1.3.2 — Maximum Mode-resolved Electron-Phonon Coupling
print("Exercise : Maximum Mode-resolved Electron-Phonon Coupling")
phonon_energy = [
    [2.5, 5.2, 12.0, 20.5],
    [3.1, 7.8, 15.2, 22.0],
    [4.5, 9.1, 18.3, 25.1],
    [1.8, 6.4, 11.5, 19.8],
    [3.8, 8.2, 14.6, 23.5]
]

epc = [
    [0.12, 0.35, 0.28, 0.05],
    [0.18, 0.52, 0.31, 0.08],
    [0.25, 0.48, 0.65, 0.12],
    [0.85, 0.72, 0.42, 0.09],
    [0.22, 0.58, 0.37, 0.11]
]
Maximum_EPC_onstant = float("-inf")
q_point_index = []
Phonon_mode_index = []
Phonon_energy = []
for i in range(len(phonon_energy)):
    for j in range(len(phonon_energy[i])):
        energy = phonon_energy[i][j]
        if energy <= 15:
            if energy >= 5:
                epc_strength = epc[i][j]
                if epc_strength > Maximum_EPC_onstant:
                    Maximum_EPC_onstant = epc_strength
                    q_point_index = [i,j]
                    Phonon_mode_index = [i,j]
                    Phonon_energy = energy
print("Maximum EPC constant: ",Maximum_EPC_onstant)
print("q-point index: ",q_point_index)
print("Phonon mode index: ",Phonon_mode_index)
print("Phonon energy: ",Phonon_energy,"meV")

%runfile C:/Users/user/Downloads/untitled2.py --wdir
-2.0 0 0
-0.5 0 1
1.2 0 2
3.0 0 3
-1.8 1 0
-0.2 1 1
1.5 1 2
3.2 1 3
-1.5 2 0
0.1 2 1
1.8 2 2
3.5 2 3
Searching Electronic States
selected_energy :  [-0.5, -0.2, 0.1]
selected_indices :  [[0, 1], [1, 1], [2, 1]]
Exercise : Maximum Mode-resolved Electron-Phonon Coupling
Maximum EPC constant:  0.72
q-point index:  [3, 1]
Phonon mode index:  [3, 1]
Phonon energy:  6.4 meV
