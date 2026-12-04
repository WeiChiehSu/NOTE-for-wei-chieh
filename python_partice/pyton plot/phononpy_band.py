"""
Created on Fri Dec  4 14:50:32 2026

@author: user
"""

import numpy
import matplotlib.pyplot

material_title = "SiO2"
natom = 6
nband = natom*3
labels = ["A", r"$\Gamma$", "M", "X"]
file = open("band.yaml","r")
data = file.readlines()
file.close()
nqpoint = data[0].strip().split()
kpoint_numbers = int(nqpoint[1])
npath = data[1].strip().split()
hs = int(npath[1])+1
# find the phonon
for f in range(len(data)):
    if "phonon:" in data[f]:
        intial = f
# get kpoint band
kpoint = []
band = []
for i in range(intial+1,len(data),2*nband + 4):
    kp_wait =[]
    nb_wait = []
    q = data[i].strip().split()
    q1_o =q[3].split(",")
    q1 = float(q1_o[0]);kp_wait.append(q1)
    q2_o = q[4].split(",")
    q2 = float(q2_o[0]);kp_wait.append(q2)
    q3 = float(q[5]);kp_wait.append(q3)
    kpoint.append(kp_wait)
    for j in range(nband):
        freq_o = data[i+4+2*j].strip().split(":")
        freq = float(freq_o[1])
        nb_wait.append(freq)
    band.append(nb_wait)
# get numpy
kpoint_calculate = numpy.array(kpoint)
band_calculate = numpy.array(band)
# get path
k_path=[0.0]
path_length = 0.0
for i in range(kpoint_numbers-1):
    length = numpy.sqrt((numpy.abs(kpoint_calculate[i,0]-kpoint_calculate[i+1,0]))**2 + (numpy.abs(kpoint_calculate[i,1]-kpoint_calculate[i+1,1]))**2 + (numpy.abs(kpoint_calculate[i,2]-kpoint_calculate[i+1,2]))**2)
    path_length = path_length + length
    k_path.append(path_length)
k_path_index = numpy.array(k_path)    
# plot
matplotlib.pyplot.figure(figsize=(8,6))
for i in range(nband):
    matplotlib.pyplot.plot(k_path_index, band_calculate[:,i],color="black",linewidth=2)
matplotlib.pyplot.axhline(y=0,color="black",linestyle="--")
# plot High-symmetry points
hk = int((kpoint_numbers-1)/(hs-1))
hp = []
for i in range(hs):
    dis = hk*(i)
    hp.append(dis)
hp_index = numpy.array(hp)
hp_position = k_path_index[hp_index]
for i in range(hs-1):
    matplotlib.pyplot.axvline(x=hp_position[i],color="black",linestyle="-")
matplotlib.pyplot.xlim(hp_position[0],hp_position[-1])
matplotlib.pyplot.xticks(hp_position,labels)
matplotlib.pyplot.ylim(-0.1, numpy.max(band)+1)
matplotlib.pyplot.xlabel("High-symmetry points")
matplotlib.pyplot.ylabel("Frequency (THz)")
matplotlib.pyplot.title(f"{material_title} Phonon Dispersion")    
matplotlib.pyplot.savefig(f"{material_title}_phonon band.png", dpi=300)
