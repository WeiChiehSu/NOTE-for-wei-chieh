import numpy

# Problem — Electronic Band Gap Analysis

x = [-5.2, -3.1, -1.5, -0.8, 0.6,
            1.2, 2.4, 3.5, 4.1]
energies = numpy.array(x)
fermi_energy = 0.0
occupied = energies < 0; unoccupied = energies > 0
occupied_energies = energies[occupied];unoccupied_energies = energies[unoccupied]
occupied_number = occupied_energies.shape[0];unoccupied_number = unoccupied_energies.shape[0]
VBM = numpy.max(occupied_energies);CBM = numpy.min(unoccupied_energies)
Band_gap = numpy.abs(VBM-CBM)
print("Occupied states: ",occupied_number)
print("Unoccupied states: ",unoccupied_number)
print("VBM: ",VBM,"eV")
print("CBM",CBM,"eV")
print("Band gap: ",Band_gap,"eV")

#test pw.Cu-fcc.scf.out Electronic Band Gap Analysis

scf_out = open("pw.Cu-fcc.scf.out","r")
scf_inf = scf_out.readlines()
scf_out.close()
# get ef
for i in range(len(scf_inf)):
    if "the Fermi energy is" in scf_inf[i]:
        #print(scf_inf[i])
        ev = scf_inf[i].strip().split("is")
        ef_o = ev[1].split()
        ef = float(ef_o[0])
# get Kohn-Sham states
for i in range(len(scf_inf)):
    if "number of Kohn-Sham states" in scf_inf[i]:
        #print(scf_inf[i])
        sentence = scf_inf[i].strip().split("=")
        nbnd = int(sentence[1].strip())        
# get Gamma energy
energy = []
n = 0
for i in range(len(scf_inf)):
    if "k = 0.0000 0.0000 0.0000" in scf_inf[i]:
        #print(scf_inf[i])
        while len(energy) < nbnd:
            value = scf_inf[i+2+n]
            get_value = value.strip().split()
            for j in range(len(get_value)):
                get_all = float(get_value[j])
                energy.append(get_all)
            n = n + 1
            #print(get_value)
#  Electronic Band Gap Analysis

Cu_energies = numpy.array(energy)
Cu_fermi_energy = ef
Cu_occupied = Cu_energies < Cu_fermi_energy; Cu_unoccupied = Cu_energies > Cu_fermi_energy
Cu_occupied_energies = Cu_energies[Cu_occupied];Cu_unoccupied_energies = Cu_energies[Cu_unoccupied]
Cu_occupied_number = Cu_occupied_energies.shape[0];Cu_unoccupied_number = Cu_unoccupied_energies.shape[0]
Cu_VBM = numpy.max(Cu_occupied_energies);Cu_CBM = numpy.min(Cu_unoccupied_energies)
Cu_Band_gap = numpy.abs(Cu_VBM-Cu_CBM)
print("Cu_Occupied states: ",Cu_occupied_number)
print("Cu_Unoccupied states: ",Cu_unoccupied_number)
print("Cu_VBM: ",Cu_VBM,"eV")
print("Cu_CBM",Cu_CBM,"eV")
print("Cu_Gamma_Band gap: ",Cu_Band_gap,"eV")

# %runfile C:/Users/user/Downloads/untitled2.py --wdir
Occupied states:  4
Unoccupied states:  5
VBM:  -0.8 eV
CBM 0.6 eV
Band gap:  1.4 eV
Cu_Occupied states:  6
Cu_Unoccupied states:  4
Cu_VBM:  10.4064 eV
Cu_CBM 35.4361 eV
Cu_Gamma_Band gap:  25.029700000000005 eV
