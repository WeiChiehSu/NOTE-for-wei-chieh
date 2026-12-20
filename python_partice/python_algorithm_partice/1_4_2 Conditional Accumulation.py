# Stage 1.4.2 — Conditional Accumulation
# Conditional Accumulation
data1 = [2, 5, 3, 8, 6]
count1 = 0 
total1 = 0
for i1 in range(len(data1)):
    if data1[i1] > 4:
        total1 = total1 + data1[i1]
        count1 = count1 + 1
print("count: ",count1)
print("total: ",total1)
# Weighted Accumulation
energy2 = [-0.8, -0.2, 0.3, 0.9]
orbital_weight2 = [0.2, 0.8, 0.6, 0.3]
count2 = 0
total_weight2 = 0.0
for i2 in range(len(energy2)):
    if energy2[i2] <= 0.5:
        if energy2[i2] >= -0.5:
            count2 = count2 + 1
            total_weight2 = total_weight2 + orbital_weight2[i2]
print("count:",count2)
print("total weight:",total_weight2)
# Local Accumulation vs. Global Accumulation
data3 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
global_total3 = 0
local_results3 = []
for i3 in range(len(data3)):
    local_total3 = 0
    for j3 in range(len(data3[i3])):
        local_total3 = local_total3 + data3[i3][j3]
        global_total3 = global_total3 + data3[i3][j3]
    local_results3.append(local_total3)
print("local results : ",local_results3)
print("global total: ",global_total3)
# Energy-resolved EPC Accumulation
print("EX. Energy-resolved EPC Accumulation: ")
phonon_energy = [
    [2.0, 5.0, 10.0, 18.0],
    [3.5, 8.0, 15.0, 22.0],
    [4.2, 6.5, 12.0, 20.0],
    [1.8, 7.5, 14.0, 25.0]
]
epc = [
    [0.25, 0.40, 0.60, 0.15],
    [0.30, 0.55, 0.45, 0.10],
    [0.20, 0.65, 0.35, 0.12],
    [0.80, 0.50, 0.70, 0.08]
]
q_weight = [0.1, 0.2, 0.3, 0.4]
select_energy = []
select_epc = []
Weighted_EPC = []
total_epc = []
total = 0
for i in range(len(phonon_energy)):
    local_k = 0
    for j in range(len(phonon_energy[i])):
        energy = phonon_energy[i][j]
        if energy >= 5:
            if energy <= 15:
                local_k = local_k + epc[i][j]*q_weight[i]
                select_energy.append(energy)
                select_epc.append(epc[i][j])
                Weighted_EPC.append(q_weight[i]*epc[i][j])
                total = total +epc[i][j]*q_weight[i]
    total_epc.append(local_k)
print("Partial EPC at each q-point: ",select_epc)
print("Weighted EPC contributions: ",Weighted_EPC)
print("Total partial EPC: ",total_epc,"Total :",total)

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
count:  3
total:  19
count: 2
total weight: 1.4
local results :  [6, 15, 24]
global total:  45
EX. Energy-resolved EPC Accumulation: 
Partial EPC at each q-point:  [0.4, 0.6, 0.55, 0.45, 0.65, 0.35, 0.5, 0.7]
Weighted EPC contributions:  [0.04000000000000001, 0.06, 0.11000000000000001, 0.09000000000000001, 0.195, 0.105, 0.2, 0.27999999999999997]
Total partial EPC:  [0.1, 0.2, 0.3, 0.48] Total : 1.08
