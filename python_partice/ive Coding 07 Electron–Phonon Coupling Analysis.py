import numpy

x = [1.2, 2.5, 3.8, 4.2, 5.6, 6.1]
frequencies = numpy.array(x)
y = [0.15, 0.32, 0.28, 0.41, 0.12, 0.22]
couplings = numpy.array(y)
total_epc = 0
for i in range(len(couplings)):
    total_epc = total_epc + couplings[i]
large_epc = numpy.max(couplings)
con = couplings == large_epc
c_freq = frequencies[con]
below4 = frequencies < 4
coupling_below4 = couplings[below4]
total_epc_below4 = 0
for i in range(len(coupling_below4)):
    total_epc_below4 = total_epc_below4 + coupling_below4[i]
percentage = (total_epc_below4 /total_epc)*100
print("Total coupling: ",total_epc)
print("Largest coupling: ",large_epc)
print("Corresponding frequency: ",c_freq)
print("Low-frequency coupling: ",total_epc_below4)   
print("Percentage: ",percentage,"%")         

%runfile C:/Users/user/Downloads/untitled2.py --wdir
Total coupling:  1.4999999999999998
Largest coupling:  0.41
Corresponding frequency:  [4.2]
Low-frequency coupling:  0.75
Percentage:  50.000000000000014 %
