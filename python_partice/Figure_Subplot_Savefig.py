import numpy
import matplotlib.pyplot

x1 = numpy.linspace(-3, 3, 100)
y1 = x1**2
matplotlib.pyplot.figure(figsize=(8,4))
matplotlib.pyplot.plot(x1, y1)
matplotlib.pyplot.show()

# subplot()
r = numpy.linspace(0, 2*numpy.pi, 1000)
s = numpy.sin(r)
c= numpy.cos(r)
matplotlib.pyplot.figure(figsize=(10,4))
matplotlib.pyplot.subplot(1,2,1)
matplotlib.pyplot.plot(r, s, color="red")
matplotlib.pyplot.title("sin(x)")
matplotlib.pyplot.xlabel("x")
matplotlib.pyplot.ylabel("y")
matplotlib.pyplot.subplot(1,2,2)
matplotlib.pyplot.plot(r, c, color="blue")
matplotlib.pyplot.title("cos(x)")
matplotlib.pyplot.xlabel("x")
matplotlib.pyplot.ylabel("y")
matplotlib.pyplot.tight_layout()
matplotlib.pyplot.savefig("my_plot.png", dpi = 300)
matplotlib.pyplot.show()

# Practice 04 — Multiple DOS Subplots
dos_data = numpy.loadtxt("dos_example.dat",skiprows=1)
ph_data = numpy.loadtxt("phonon_dos_practice.dat",skiprows=1)
el_en = dos_data[:,0]
el_dos = dos_data[:,1]
ph_fr = ph_data[:,0]
ph_dos = ph_data[:,1]
matplotlib.pyplot.figure(figsize=(10,4))
matplotlib.pyplot.subplot(1, 2, 1)
matplotlib.pyplot.plot(el_en, el_dos, label="Electronic DOS", color="blue",linewidth=2)
matplotlib.pyplot.title("Electronic DOS")
matplotlib.pyplot.xlabel("Energy (eV)")
matplotlib.pyplot.ylabel("DOS (states/eV)")
matplotlib.pyplot.legend()
matplotlib.pyplot.subplot(1, 2, 2)
matplotlib.pyplot.plot(ph_fr, ph_dos, label="Phonon DOS", color="red",linewidth=2)
matplotlib.pyplot.title("Phonon DOS")
matplotlib.pyplot.xlabel("Frequency (THz)")
matplotlib.pyplot.ylabel("Phonon DOS")
matplotlib.pyplot.legend()
matplotlib.pyplot.tight_layout()
matplotlib.pyplot.savefig("dos_comparison.png", dpi=300)
matplotlib.pyplot.show()
