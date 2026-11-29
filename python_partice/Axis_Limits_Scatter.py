# Matplotlib Lesson 3 — Axis Limits & Scatter
import numpy
import matplotlib.pyplot

dos_data = numpy.loadtxt("dos_example.dat",skiprows=1)
energy = dos_data[:,0]
dos = dos_data[:,1]
matplotlib.pyplot.plot(energy, dos, label="dos")
matplotlib.pyplot.axvline(x=0,label="ef",color="black",linestyle="--",linewidth=3)
matplotlib.pyplot.axhline(y=0,color="black",linestyle="--",linewidth=3)
matplotlib.pyplot.xlim(-2, 2)
matplotlib.pyplot.ylim(0, 3.5)
matplotlib.pyplot.xlabel("Energy (eV)")
matplotlib.pyplot.ylabel("DOS (states/eV)")
matplotlib.pyplot.legend()
matplotlib.pyplot.show()

# scatter()
o = [1, 2, 3, 4, 5]
x1 = numpy.array(o)
y1 = x1**2
matplotlib.pyplot.plot(x1, y1, color="black",linestyle="--")
matplotlib.pyplot.scatter(x1, y1,color="red",s=100)
matplotlib.pyplot.show()

# Practice 03 — Scientific Plot Formatting

test = numpy.loadtxt("dos_example.dat",skiprows=1)
te = test[:,0]
td = test[:,1]
matplotlib.pyplot.plot(te, td, label="DOS", color="blue", linestyle="-", linewidth=2)
matplotlib.pyplot.scatter(te, td, label="Data points", color="red", s=50) 
matplotlib.pyplot.axvline(x=0,color="black",linestyle="--")
matplotlib.pyplot.axhline(y=0,color="black",linestyle="--")
matplotlib.pyplot.xlim(-3.5, 3.5)
matplotlib.pyplot.ylim(-0.5, 3.5)
matplotlib.pyplot.xlabel("Energy (eV)")
matplotlib.pyplot.ylabel("DOS (states/eV)")
matplotlib.pyplot.title("Electronic DOS")
matplotlib.pyplot.legend()
matplotlib.pyplot.show()
