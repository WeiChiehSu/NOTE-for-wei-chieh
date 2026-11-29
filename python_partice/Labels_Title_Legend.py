# Matplotlib Lesson 2 — Labels, Title & Legend

import numpy
import matplotlib.pyplot

ph_data = numpy.loadtxt("dos_example.dat",skiprows=1)
ph_fr = ph_data[:,0]
ph_en = ph_data[:,1]
matplotlib.pyplot.plot(ph_fr, ph_en)
matplotlib.pyplot.xlabel("Energy(ev")
matplotlib.pyplot.ylabel("DOS (state/ev)")
matplotlib.pyplot.title("Electronic Dos")
matplotlib.pyplot.show()

# 2

x_1 = numpy.linspace(0, 2*numpy.pi, 100)
y_1 = numpy.sin(x_1)
y_2 = numpy.cos(x_1)
matplotlib.pyplot.plot(x_1, y_1, label="sin(x)", color="red", linestyle=":", linewidth=6)
matplotlib.pyplot.plot(x_1, y_2, label="cos(x)", color="green", linestyle="-.", linewidth=2)
matplotlib.pyplot.xlabel("x")
matplotlib.pyplot.ylabel("y")
matplotlib.pyplot.title("Trigonometric Functions")

matplotlib.pyplot.legend()
matplotlib.pyplot.show()

# Practice 02 — Multiple Scientific Curves

x = numpy.linspace(-3, 3, 500)
z1 = x**2
z2 = x**2 + 2
z3 = x**2 - 2
matplotlib.pyplot.plot(x, z1, label="z1", color="black", linestyle="-", linewidth=2)
matplotlib.pyplot.plot(x, z2, label="z2", color="red", linestyle="--", linewidth=2)
matplotlib.pyplot.plot(x, z3, label="z3", color="blue", linestyle=":", linewidth=2)
matplotlib.pyplot.xlabel("x")
matplotlib.pyplot.ylabel("y")
matplotlib.pyplot.title("Comparison of Functions")
matplotlib.pyplot.legend()
matplotlib.pyplot.show()
