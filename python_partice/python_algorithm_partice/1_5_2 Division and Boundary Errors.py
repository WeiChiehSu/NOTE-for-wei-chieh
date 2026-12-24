# Stage 1.5.2 — Division and Boundary Errors
# Example 1 — Safe Division
print("Example 1 — Safe Division")
numerator1 = [10, 20, 30, 40, 50]
denominator1 = [2, 0, 5, 0, -2]
result1 = []
valid_index1 = []
invalid_index1 = []
for i1 in range(len(numerator1)):
    if denominator1[i1] != 0:
        value1 = numerator1[i1]/denominator1[i1]
        result1.append(value1)
        valid_index1.append(i1)
    else:
        invalid_index1.append(i1)
print(result1)
print(valid_index1)
print(invalid_index1)
# 2、Near-zero Values
# Example 2 — Near-zero Filtering
print("")
print("Example 2 — Near-zero Filtering")
data2 = [2.0, 0.0, 1e-12, -3.0, -1e-10, 0.5]
tol2 = 1e-8
valid_value2 = []
invalid_value2 = []
for i2 in range(len(data2)):
    if abs(data2[i2]) > tol2:
        valid_value2.append(data2[i2])
    else:
        invalid_value2.append(data2[i2])
print(valid_value2)
print(invalid_value2)
# Floating-point Precision
print("")
print("Floating-point Precision Problem:")
a3 = 0.1; b3 = 0.2; c3 = 0.3;
result3 = a3 + b3
print("0.1 +0.2 =",result3);print(result3 == c3);print(result3 - c3)
# Example 3 — Floating-point Comparison
print("Example 3 — Floating-point Comparison:")
d4 = 0.1 +0.2
f4 = 0.3
tol3 = 1e-10
difference3 = d4 -f4
if abs(difference3) <= tol3:
    print("Numerically equal")
else:
    print("Different")
# Example 4 — Numerical Degeneracy
print("")
print("Example 4 — Numerical Degeneracy: ")
energy4 = [
    -3.8000000000,
    -3.7999999998,
    -3.8000000001,
     1.2000000000,
     2.5000000000
]
tol4 = 1e-6
min_energy4 = float("inf")
min_indices4 = []
for i4 in range(len(energy4)):
    if energy4[i4] < min_energy4:
        min_energy4 = energy4[i4]
for j4 in range(len(energy4)):
    if abs(energy4[j4] - min_energy4) <= tol4:
        min_indices4.append(j4)
print(min_energy4)
print(min_indices4)
print(len(min_indices4))
# Exercise 1.5.2 — Harmonic Force Constant Estimation
print("")
print("Exercise 1.5.2 — Harmonic Force Constant Estimation: ")
displacement = [
    0.0,
    1e-12,
    -1e-10,
    0.001,
    -0.002,
    0.005,
    -0.008,
    0.010,
    -0.015,
    0.020,
    1e-6
]
force = [
    0.000001,
    0.000002,
    -0.000003,
    -0.0051,
    0.0098,
    -0.0252,
    0.0401,
    -0.0499,
    0.0820,
    -0.1150,
    -0.000006
]
tol = 1e-6
max_displacement = 0.01
# step 0
Valid_indices = []
Invalid_indices = []
Valid_displacements = []
Force_constants = []
# step 1
if len(displacement) == 0:
    print("No valid measurements available")
else:
    for i in range(len(displacement)):
        if max_displacement >= abs(displacement[i]) > tol:
            Valid_indices.append(i)
            Valid_displacements.append(displacement[i])
            K = - force[i]/displacement[i]
            Force_constants.append(K)
        else:
            Invalid_indices.append(i)
    if len(Valid_indices) == 0:
        print("No valid measurements available")
    else:
        print("Valid indices: ",Valid_indices)
        print("Invalid indices: ",Invalid_indices)
        print("Valid displacements: ",Valid_displacements)
        print("Force constants: ",Force_constants)
        print("Number of valid measurements:",len(Valid_indices))
        print("Number of invalid measurements: ",len(Invalid_indices))
        # step 3
        average_harmonic_force = 0
        for j in range(len(Valid_displacements)):
            Harmonic_force_constant = Force_constants[j]/len(Valid_displacements)
            average_harmonic_force = average_harmonic_force + Harmonic_force_constant
        print("Average force constant: ",average_harmonic_force,"eV/Å²")


%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Example 1 — Safe Division
[5.0, 6.0, -25.0]
[0, 2, 4]
[1, 3]

Example 2 — Near-zero Filtering
[2.0, -3.0, 0.5]
[0.0, 1e-12, -1e-10]

Floating-point Precision Problem:
0.1 +0.2 = 0.30000000000000004
False
5.551115123125783e-17
Example 3 — Floating-point Comparison:
Numerically equal

Example 4 — Numerical Degeneracy: 
-3.8000000001
[0, 1, 2]
3

Exercise 1.5.2 — Harmonic Force Constant Estimation: 
Valid indices:  [3, 4, 5, 6, 7]
Invalid indices:  [0, 1, 2, 8, 9, 10]
Valid displacements:  [0.001, -0.002, 0.005, -0.008, 0.01]
Force constants:  [5.1000000000000005, 4.8999999999999995, 5.04, 5.012499999999999, 4.99]
Number of valid measurements: 5
Number of invalid measurements:  6
Average force constant:  5.008500000000001 eV/Å²
