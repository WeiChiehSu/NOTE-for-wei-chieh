materials = ["Fe", "Cu", "Nb", "Fe", "Al",
             "Cu", "Fe", "Nb", "Cu", "Fe"]

masses = [2.0, 1.5, 3.0, 4.0, 2.5,
          2.0, 1.0, 2.0, 3.0, 5.0]

total_mass = {}

for i in range(len(masses)):
    if materials[i] in total_mass:
        total_mass[materials[i]] = total_mass[materials[i]] + masses[i]
    else:
        total_mass[materials[i]] = masses[i]
for j in total_mass:
    print("material is",j,":","the total mass is ",total_mass[j])
    
highest = max(total_mass.values())
for z in total_mass:
    if highest == total_mass[z]:
        print("Material with the highest total mass: ",z)
        print("Total mass: ",total_mass[z],"g")

%runfile C:/Users/user/Downloads/untitled2.py --wdir
material is Fe : the total mass is  12.0
material is Cu : the total mass is  6.5
material is Nb : the total mass is  5.0
material is Al : the total mass is  2.5
Material with the highest total mass:  Fe
Total mass:  12.0 g
