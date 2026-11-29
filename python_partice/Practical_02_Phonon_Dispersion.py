# Practical 02 — Phonon Dispersion
import numpy
import matplotlib.pyplot

ph_data = numpy.loadtxt("phonon_dispersion_practical.dat",skiprows=1)
nband = ph_data.shape[1]-1
q_path = ph_data[:,0]
fre = []
for z in range(nband):
    fr = ph_data[:,z+1]
    fre.append(fr)
matplotlib.pyplot.figure(figsize=(6,5))
colors = ["blue","red","green"]
postion = [0,1,2,3]
labels = [r"$\Gamma$","H","N",r"$\Gamma$"]
for i in range(nband):
    #matplotlib.pyplot.plot(q_path, ph_data[:,i+1],linewidth=2,label=f"Branch {i+1}",color=colors[i])
    matplotlib.pyplot.plot(q_path,fre[i],linewidth=2,label=f"Branch {i+1}",color=colors[i])
for j in range(len(postion)):
    matplotlib.pyplot.axvline(x=postion[j],color="black",linestyle="--")
matplotlib.pyplot.axhline(y=0,color="black",linestyle="--")
matplotlib.pyplot.xlim(0, 3)
matplotlib.pyplot.ylim(-0.5, 5)
matplotlib.pyplot.xticks(postion,labels)
matplotlib.pyplot.xlabel("High-symmetry points")
matplotlib.pyplot.ylabel("Frequency (THz)")
matplotlib.pyplot.title("Phonon Dispersion")
matplotlib.pyplot.legend()
matplotlib.pyplot.savefig("Phonon_dispersion.png", dpi=300)
