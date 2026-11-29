# Practical 01 — Electronic DOS
import numpy
import matplotlib.pyplot

info = open("dos_practical_info.txt","r")
info.readline()
ef_o = info.readline()
ef_ev = ef_o.strip().split(":")
ef_v = ef_ev[1].split()
ef = float(ef_v[0])
info.close()
dos_data = numpy.loadtxt("dos_practical.dat",skiprows=1)
energy_o = dos_data[:,0]
energy = energy_o - ef
dos_value = dos_data[:,1]
dos_max = numpy.max(dos_value)
dos_av = numpy.mean(dos_value)
up = energy <= 2; down = energy >= -2; rang = up & down
energy_se = energy[rang]; dos_co = dos_value[rang]
matplotlib.pyplot.figure(figsize=(6,5))
matplotlib.pyplot.plot(energy_se, dos_co, color="blue",linestyle="-",label="DOS",linewidth=2)
matplotlib.pyplot.axvline(x=0,color="black",linestyle="--",label="Fermi level")
matplotlib.pyplot.xlim(-2, 2)
matplotlib.pyplot.ylim(0, 4)
matplotlib.pyplot.xlabel("Energy - Ef (eV)")
matplotlib.pyplot.ylabel("DOS (states/eV)")
matplotlib.pyplot.title("Nb Electronic DOS")
matplotlib.pyplot.legend()
matplotlib.pyplot.savefig("Nb_DOS.png", dpi=300)
