"""
Created on Mon Nov 30 13:57:28 2026

@author: user
"""

import numpy
import matplotlib.pyplot

material = "Fe"
atom_number = 1
atom_orbital = atom_number*4
read_number = atom_orbital+3

# read dos_up
data_dos_up = numpy.loadtxt("Local.1",skiprows=1)
energy_up = data_dos_up[:,0]
dos_up = []
for i in range(read_number):
    up = data_dos_up[:,i+1]
    dos_up.append(up)

# read dos_down
data_dos_down = numpy.loadtxt("Local.2",skiprows=1)
energy_down = data_dos_down[:,0]
dos_down = []
for i in range(read_number):
    down = -data_dos_down[:,i+1]
    dos_down.append(down)

colors = ["black","magenta","cyan","brown","darkgreen"]
orbital_label = ["total","S","P","D","f"]
matplotlib.pyplot.figure(figsize=(8,6))
#total_=up
matplotlib.pyplot.plot(energy_up, dos_up[0],color=colors[0],linestyle="-",linewidth=2,label=orbital_label[0])
#proj_orbital
for j in range(atom_orbital):
    matplotlib.pyplot.plot(energy_up, dos_up[j+3],color=colors[j+1],linestyle="-",linewidth=2,label=orbital_label[j+1])
#total_=down
matplotlib.pyplot.plot(energy_down, dos_down[0],color=colors[0],linestyle="-",linewidth=2)
#proj_orbital
for j in range(atom_orbital):
    matplotlib.pyplot.plot(energy_down, dos_down[j+3],color=colors[j+1],linestyle="-",linewidth=2)
#fixed picture
matplotlib.pyplot.xlim(-5, 5)
matplotlib.pyplot.ylim(-3, 3)
matplotlib.pyplot.axvline(x=0,color="red",linestyle="--",label="fermi-level")
matplotlib.pyplot.legend()
matplotlib.pyplot.xlabel("Energy(ev)")
matplotlib.pyplot.ylabel("DOs(states/ev)")
matplotlib.pyplot.title(f"{material}-electronic dos")
matplotlib.pyplot.savefig(f"{material}_electron_dos.png", dpi=300)
