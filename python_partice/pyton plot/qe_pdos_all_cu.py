import numpy
import matplotlib.pyplot

file_name = "Cu-fcc"
material = "Cu"
total_atom_number = 1
file_label = ["s","p","d"]

# get ef
data_ef_file = open(f"pw.{file_name}.nscf.out","r")
data_ef = data_ef_file.readlines()
data_ef_file.close()
for i in range(len(data_ef)):
    if "the Fermi energy" in data_ef[i]:
        ef_ev = data_ef[i].strip().split("is")
        ef_str = ef_ev[1].split()
        ef = float(ef_str[0])
    else:
        print("no find ef")
    
energy =[]
dos = []
for z in range(total_atom_number):
    for i in range(len(file_label)):
        data_pdos = numpy.loadtxt(f"{file_name}.pdos.pdos_atm#{z+1}({material})_wfc#{i+1}({file_label[i]})",skiprows=1)
        data_energy = data_pdos[:,0]
        energy.append(data_energy)
        data_pdos_all = data_pdos[:,1]
        dos.append(data_pdos_all)

colors = ["black","magenta","darkgreen"]
orbital_label = ["S","P","D",]
matplotlib.pyplot.figure(figsize=(8,6))
for j in range(3):
    matplotlib.pyplot.plot(energy[0]-ef, dos[j],color=colors[j],linestyle="-",linewidth=2,label=orbital_label[j])
matplotlib.pyplot.xlim(-5, 5)
matplotlib.pyplot.ylim(0, 3)
matplotlib.pyplot.axvline(x=0,color="red",linestyle="--",label="fermi-level")
matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel(r"$E-E_F$ (eV)")
matplotlib.pyplot.ylabel("DOS (states/eV)")
matplotlib.pyplot.title(f"{material}-electronic pdos")
