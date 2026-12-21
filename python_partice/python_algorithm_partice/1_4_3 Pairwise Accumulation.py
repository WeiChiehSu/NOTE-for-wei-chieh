# Stage 1.4.3 — Pairwise Accumulation
# Pairwise Distance Accumulation
position1 = [0, 3, 5, 9]
total_distance1 = 0
total_distance_Accumulation1 = []
pair_indices1 = []
pair_distance1 = []
for i1 in range(len(position1)):
    for j1 in range(i1+1,len(position1)):
        dis1 = abs(position1[i1]-position1[j1])
        pair_indices1.append([i1,j1])
        pair_distance1.append(dis1)
        total_distance1 = total_distance1 + dis1
        total_distance_Accumulation1.append(total_distance1)
print("pair indices: ",pair_indices1)
print("pair distance: ",pair_distance1)
print("total distance: ",total_distance_Accumulation1[-1])
# Local Pairwise Accumulation
data2 = [2, 3, 4]
global_total2 = 0
local_total2 = []
for i2 in range(len(data2)):
    local_total2.append(0)
for j2 in range(len(data2)):
    for z2 in range(j2+1,len(data2)):
        interaction = data2[j2]*data2[z2]
        global_total2 = global_total2 + interaction
        local_total2[j2] = local_total2[j2] + interaction/(len(data2)-1)
        local_total2[z2] = local_total2[z2] + interaction/(len(data2)-1)
print("local total: ",local_total2)
print("global total: ",global_total2)
# EX. Harmonic Pair Potential
print("EX. Harmonic Pair Potential: ")
position = [-3.0, 2.0, 0.0, 6.0, 1.0]
K = 2.0
r0 = 2.0 # Equilibrium bond length
cutoff = 4.0
total_potential = 0
Interacting_particle_pairs = []
Pair_interaction_energies = []
local_energy = []
for a in range(len(position)):
    local_energy.append(0)
for i in range(len(position)):
    for j in range(i+1,len(position)):
        distance = abs(position[i]-position[j])
        if distance <= cutoff:
            if distance != r0:
                rij = distance - r0
                Interacting_particle_pairs.append([i,j])
                harmonic_pair_potential = 0.5*K*rij**2
                Pair_interaction_energies.append(harmonic_pair_potential)
                total_potential = total_potential + harmonic_pair_potential
                local_energy[i] = local_energy[i] + 0.5*harmonic_pair_potential
                local_energy[j] = local_energy[j] + 0.5*harmonic_pair_potential
print("Interacting particle pairs: ",Interacting_particle_pairs)
print("Pair interaction energies: ",Pair_interaction_energies)
print("Number of interacting pairs: ",len(Interacting_particle_pairs))
print("Total interaction energy: ",total_potential,"eV")
print("local energy: ",local_energy) 

%runfile C:/Users/user/Downloads/untitled2.py --wdir
pair indices:  [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]
pair distance:  [3, 5, 9, 2, 6, 4]
total distance:  29
local total:  [7.0, 9.0, 10.0]
global total:  26
EX. Harmonic Pair Potential: 
Interacting particle pairs:  [[0, 2], [0, 4], [1, 3], [1, 4], [2, 4]]
Pair interaction energies:  [1.0, 4.0, 4.0, 1.0, 1.0]
Number of interacting pairs:  5
Total interaction energy:  11.0 eV
local energy:  [2.5, 2.5, 1.0, 2.0, 3.0]
