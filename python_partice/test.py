import numpy

data = [
    "Material: Nb",
    "Number of k-points: 4",
    "Number of bands: 5",
    "Fermi energy: 2.50 eV",
    "k-point: 0.00 0.00 0.00",
    "-2.50 -0.80 1.20",
    "3.10 5.20",
    "k-point: 0.25 0.00 0.00",
    "-2.10 -0.50",
    "2.20 3.40 5.50",
    "k-point: 0.50 0.00 0.00",
    "-1.80 -0.20 2.80 3.90 5.80",
    "k-point: 0.75 0.00 0.00",
    "-2.00",
    "-0.40 1.90",
    "3.50 5.40"
]
# Extract the material name, number of k-points, number of bands, and Fermi energy.
material_name = data[0].strip().split(":")
name = material_name[1].strip()
print("Material: ",name)
material_kps = data[1].strip().split(":")
kps = int(material_kps[1].strip())
print("Number of k-points: ",kps)
material_band = data[2].strip().split(":")
band = int(material_band[1].strip())
print("Number of bands: ",band)
material_ef = data[3].strip().split(":")
ef = material_ef[1].split()
ef_vlue = float(ef[0])
print("Fermi energy: ",ef_vlue,"eV")
# Extract all k-point coordinates and electronic energy levels
k_points = []
energy = []
n = 4
while len(k_points) < kps:
    n_k = 0
    k_points_wait = []
    energy_eait = []
    k = data[n].strip().split(":")
    k1 = k[1].split()
    for i in range(len(k1)):
        k2 = float(k1[i])
        k_points_wait.append(k2)
    while len(energy_eait) < band:
        e = data[n+n_k+1].strip().split()
        for j in range(len(e)):
            e1 = float(e[j])
            energy_eait.append(e1)
        n_k = n_k + 1
    n = n + n_k + 1
    k_points.append(k_points_wait)
    energy.append(energy_eait)
# Shift all energy levels by the Fermi energy.
k_points_numpy = numpy.array(k_points)
energy_numpy = numpy.array(energy)
energy_shift = energy_numpy - ef_vlue
# Calculate the highest and lowest shifted energy at each k-point.
highest_energy = []
for i in range(energy_shift.shape[0]):
    he = numpy.max(energy_shift[i,:])
    highest_energy.append(he)
lowest_energy = []
for i in range(energy_shift.shape[0]):
    le = numpy.max(energy_shift[i,:])
    lowest_energy.append(le)
print("Highest shifted energy at each k-point:",highest_energy)
print("Lowest shifted energy at each k-point:",lowest_energy) 
