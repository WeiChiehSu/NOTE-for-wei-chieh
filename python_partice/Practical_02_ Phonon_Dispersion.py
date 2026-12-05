# Practical 02 — Phonon Dispersion
import numpy

# Live Coding 08 — Mode-resolved EPC Analysis
x = [0.0, 0.25, 0.5, 0.75]
q_points = numpy.array(x)
y = [
    [0.0, 0.0, 0.0],
    [1.2, 2.5, 3.8],
    [2.1, 3.4, 4.5],
    [1.8, 2.9, 4.2]
]
frequencies = numpy.array(y)
z = [
    [0.00, 0.00, 0.00],
    [0.15, 0.32, 0.28],
    [0.22, 0.41, 0.12],
    [0.18, 0.35, 0.25]
]
couplings = numpy.array(z)
# Total coupling at each q-point:
print("Total coupling at each q-point:")
for i in range(len(q_points)):
    print("q = ",q_points[i],":",numpy.sum(couplings[i,:]))
# Total coupling of each mode:
print("Total coupling of each mode")
total_coupling = {}
for i in range(couplings.shape[1]):
    print("Mode ",i+1,":",numpy.sum(couplings[:,i]))
    total_coupling[i] = numpy.sum(couplings[:,i])
# Find the phonon mode with the largest total coupling contribution
max_coupling = max(total_coupling.values())
for i in total_coupling:
    if total_coupling[i] == max_coupling:
        print("Strongest mode: ",i+1)
# Find the largest individual coupling contribution and its corresponding q-point, mode number, and frequency.
individual_coupling = numpy.max(couplings)
print("Largest individual coupling: ",individual_coupling)
for i in range(couplings.shape[0]):
    for j in range(couplings.shape[1]):
        if couplings[i,j] == individual_coupling:
            individual_i = i
            individual_j = j
print("Corresponding q-point: ",q_points[individual_i])
print("Corresponding mode: ",individual_j+1)
print("Corresponding frequency: ",frequencies[individual_i,individual_j],"THz")
# Calculate the percentage of the overall coupling contributed by phonons with frequencies below 3 THz.
overall = numpy.sum(couplings)
print("Overall coupling: ",overall)
con = frequencies < 3
con_coupling = couplings[con]
con_over = numpy.sum(con_coupling)
print("Low-frequency coupling: ",con_over)
print("Low-frequency contribution: ",(con_over/overall)*100,"%")

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Total coupling at each q-point:
q =  0.0 : 0.0
q =  0.25 : 0.75
q =  0.5 : 0.75
q =  0.75 : 0.78
Total coupling of each mode
Mode  1 : 0.55
Mode  2 : 1.08
Mode  3 : 0.65
Strongest mode:  2
Largest individual coupling:  0.41
Corresponding q-point:  0.5
Corresponding mode:  2
Corresponding frequency:  3.4 THz
Overall coupling:  2.28
Low-frequency coupling:  1.22
Low-frequency contribution:  53.50877192982456 %
