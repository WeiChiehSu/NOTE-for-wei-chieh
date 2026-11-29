# Matplotlib Lesson 1 — Basic Plotting

import numpy
import matplotlib.pyplot

print("Matplotlib Lesson 1 — Basic Plotting")

data = [0, 1, 2, 3, 4, 5]
x = numpy.array(data)
y = x**2

matplotlib.pyplot.plot(x, y)
matplotlib.pyplot.show()

x_1 = numpy.linspace(0, numpy.pi ,100)
y_1 = numpy.sin(x_1)
matplotlib.pyplot.plot(x_1, y_1)
matplotlib.pyplot.show()

dos_data = numpy.loadtxt("dos_example.dat",skiprows=1)
energy = dos_data[:,0]
dos = dos_data[:,1]
matplotlib.pyplot.plot(energy, dos)
matplotlib.pyplot.show()

# Practice 01 — Basic Scientific Plotting

print("Practice 01 — Basic Scientific Plotting")
a = numpy.linspace(-5, 5, 100)
b = a**2+2*a+1
matplotlib.pyplot.plot(a, b)
matplotlib.pyplot.show()

# Task B — Phonon DOS
ph_data = numpy.loadtxt("phonon_dos_practice.dat",skiprows=1)
ph_energy = ph_data[:,0]
ph_dos = ph_data[:,1]
matplotlib.pyplot.plot(ph_energy,ph_dos)
matplotlib.pyplot.show()
