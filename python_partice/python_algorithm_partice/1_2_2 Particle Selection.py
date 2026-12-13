# Stage 1.2.2 — Particle Selection
# Multiple Conditions
print("Multiple Conditions")

position = [-3, 5, 2, -1, 7]
velocity = [4, -2, 6, 3, -5]
index_1 = []
pos_1 = []
vel_1 = []
for i1 in range(len(position)):
    if position[i1] > 0: # x> 0
        if velocity[i1] < 0: # v < 0
            index_1.append(i1)
            pos_1.append(position[i1])
            vel_1.append(velocity[i1])
print(index_1)
print(pos_1)
print(vel_1)
# Derived Physical Quantity
print("Derived Physical Quantity")
mass = [2, 3, 1, 4]
velocity_2 = [3, -2, 4, -1]
energy = []
index_e = []
for i2 in range(len(mass)):
    kin = 0.5*mass[i2]*(velocity_2[i2])**2
    if kin > 5:
        energy.append(kin)
        index_e.append(i2)
print(energy)
print(index_e)
# Exercise 1.2.2 — Particle Selection by Momentum and Kinetic Energy
print("Exercise 1.2.2 — Particle Selection by Momentum and Kinetic Energy")
mass_3 = [2, 1, 3, 2, 4, 1, 3]
velocity_3 = [3, -4, 2, -1, 0, 5, -3]
# momentum is positive
momentum = []
# The kinetic energy is between 4 J and 15 J, including both boundaries.
kinetic = []
index_k = []
for i in range(len(mass_3)):
    p = mass_3[i]*velocity_3[i]
    if p > 0:
        k = 0.5*p*velocity_3[i]
        if k >= 4:
            if k <= 15:
                index_k.append(i)
                momentum.append(p)
                kinetic.append(k)
print("Selected particle indices: ",index_k)
print("Selected momenta: ",momentum)
print("Selected kinetic energies: ",kinetic)
print("Number of selected particles: ",len(index_k))

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Multiple Conditions
[1, 4]
[5, 7]
[-2, -5]
Derived Physical Quantity
[9.0, 6.0, 8.0]
[0, 1, 2]
Exercise 1.2.2 — Particle Selection by Momentum and Kinetic Energy
Selected particle indices:  [0, 2, 5]
Selected momenta:  [6, 6, 5]
Selected kinetic energies:  [9.0, 6.0, 12.5]
Number of selected particles:  3
