# File I/O Review 01 — EPC Report Processing
file = open("epc_review.txt","r")
data = file.readlines()
file.close()
for i in range(len(data)):
    data_strip = data[i].strip()
    print(data_strip)
print(data[0].strip())
print(data[1].strip())
value = []
v_dir = {}
data_epc = data[2].strip().split(":")
data_epc_value = float(data_epc[1])
value.append(data_epc_value)
name_epc = data_epc[0]
v_dir[name_epc] = data_epc_value
data_l = data[3].strip().split(":")
name_log = data_l[0]
data_log = data_l[1].split()
data_log_value = float(data_log[0])
value.append(data_log_value)
v_dir[name_log] = data_log_value
data_tc = data[4].strip().split(":")
data_tc_value = data_tc[1].split()
data_tc_float = float(data_tc_value[0])
name_tc = data_tc[0]
value.append(data_tc_float)
v_dir[name_tc] = data_tc_float
print(value)
print("Lambda: ",value[0])
print("Omega_log: ",value[1])
print("Tc: ",value[2])
epc_re = open("epc_result.txt","w")
epc_re.write(f"Lambda: {value[0]}\n")
epc_re.write(f"Omega_log: {value[1]}\n")
epc_re.write(f"Tc: {value[2]}\n")
epc_re.close() 

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Material: V
Method: DFPT
Electron-phonon coupling: 0.75
Logarithmic phonon frequency: 220.0 K
Critical temperature: 7.50 K
Material: V
Method: DFPT
[0.75, 220.0, 7.5]
Lambda:  0.75
Omega_log:  220.0
Tc:  7.5 
