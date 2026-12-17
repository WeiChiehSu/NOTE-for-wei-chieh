# import numpy
# Stage 1.3.3 — Multiple Index Mapping
# Combining Multiple Physical Quantities
print("Combining Multiple Physical Quantities")
k_point1 = [0.0, 0.25, 0.5]
energy1 = [  # k,n
    [-2.0, -0.5, 1.2, 3.0],
    [-1.8, -0.2, 1.5, 3.2],
    [-1.5,  0.1, 1.8, 3.5]
]
band_name1 = ["Band A", "Band B", "Band C", "Band D"]
selected_state1 = []
for i1 in range(len(energy1)):#k
    for j1 in range(len(energy1[i1])):# n
        E1 = energy1[i1][j1]
        if -0.3 <= E1 <= 0.3:
            k_value1 = k_point1[i1]
            band1 = band_name1[j1]
            selected_state1.append([i1,j1,k_value1,band1,E1])
print("Selected state :",selected_state1)
# Three-dimensional Array
print("Three-dimensional Array")
spin2 = ["up", "down"]
energy2 = [
    [
        [-2.0, 0.5],
        [-1.5, 0.8]
    ],
    [
        [-1.8, 0.3],
        [-1.2, 0.6]
    ]
]
for s1 in range(len(energy2)):
    for k2 in range(len(energy2[s1])):
        for n2 in range(len(energy2[s1][k2])):
            E2 = energy2[s1][k2][n2]
            print(spin2[s1],k2,n2,E2)
# Flat Index Mapping 一維索引與多維索引轉換
print("Flat Index Mapping")
number_column = 4
i3 = 2;j3 = 1
I3 = number_column*i3+j3
print(I3)
row_index = I3//number_column
column_index = I3%number_column
print(row_index)
print(column_index)
# Exercise 1.3.3 — Spin-resolved Electronic State Search
print("Exercise — Spin-resolved Electronic State Search")
spin = ["up", "down"]

k_point = [0.0, 0.25, 0.5]

band = [1, 2, 3, 4]

energy = [
    [
        [-1.5, -0.3, 0.2, 1.8],
        [-1.2,  0.1, 0.6, 2.0],
        [-0.8,  0.4, 0.9, 2.2]
    ],
    [
        [-1.8, -0.4, 0.3, 1.5],
        [-1.4, -0.2, 0.5, 1.7],
        [-1.0,  0.0, 0.8, 1.9]
    ]
]

orbital_weight = [
    [
        [0.2, 0.8, 0.6, 0.1],
        [0.3, 0.9, 0.7, 0.2],
        [0.4, 0.5, 0.8, 0.1]
    ],
    [
        [0.1, 0.7, 0.9, 0.3],
        [0.2, 0.4, 0.8, 0.2],
        [0.3, 0.9, 0.6, 0.1]
    ]
]
Selected = []
for s in range(len(energy)):
    for k in range(len(energy[s])):
        for n in range(len(energy[s][k])):
            energy_s = energy[s][k][n]
            wei = orbital_weight[s][k][n]
            if energy_s >= -0.5:
                if energy_s <= 0.5:
                    if wei >= 0.7:
                        Selected.append([spin[s],s,k_point[k],k,band[n],n,energy_s,wei])
print("Selected state :",Selected)
a = len(energy)
a1 = len(energy[0])
a2 = len(energy[0][0])
flat = []
for s4 in range(a):
    for k4 in range(a1):
        for n4 in range(a2):
            flat_value = energy[s4][k4][n4]
            flat.append(flat_value)
print(flat)
I = s4*a1*a2 + k4*a2 + n4

%runfile C:/Users/user/Downloads/untitled2.py --wdir
Combining Multiple Physical Quantities
Selected state : [[1, 1, 0.25, 'Band B', -0.2], [2, 1, 0.5, 'Band B', 0.1]]
Three-dimensional Array
up 0 0 -2.0
up 0 1 0.5
up 1 0 -1.5
up 1 1 0.8
down 0 0 -1.8
down 0 1 0.3
down 1 0 -1.2
down 1 1 0.6
Flat Index Mapping
9
2
1
Exercise — Spin-resolved Electronic State Search
Selected state : [['up', 0, 0.0, 0, 2, 1, -0.3, 0.8], ['up', 0, 0.25, 1, 2, 1, 0.1, 0.9], ['down', 1, 0.0, 0, 2, 1, -0.4, 0.7], ['down', 1, 0.0, 0, 3, 2, 0.3, 0.9], ['down', 1, 0.25, 1, 3, 2, 0.5, 0.8], ['down', 1, 0.5, 2, 2, 1, 0.0, 0.9]]
[-1.5, -0.3, 0.2, 1.8, -1.2, 0.1, 0.6, 2.0, -0.8, 0.4, 0.9, 2.2, -1.8, -0.4, 0.3, 1.5, -1.4, -0.2, 0.5, 1.7, -1.0, 0.0, 0.8, 1.9]
