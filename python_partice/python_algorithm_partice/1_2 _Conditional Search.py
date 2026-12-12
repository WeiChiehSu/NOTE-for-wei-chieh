import numpy

# Stage 1.2 — Conditional Search
# Stage 1.2.1 — Minimum Positive Value
# Conditional Running Minimum
print("Conditional Running Minimum")
data1 = [-8, 3, -2, 0, 7, 1, -4]
min_value = float("-inf")
min_index = -1
for i1 in range(len(data1)):
    value = data1[i1]
    # Nested If
    if value > 0:
        if value > min_value:
            min_value = value
            min_index = i1
# Sentinel Value
if min_index == -1:
    print("No valid solution")
else:
    print(min_value)
    print(min_index)
# Exercise 1.2.1 — Earliest Future Transition Time
print("Exercise 1.2.1 — Earliest Future Transition Time")
x = [-3.5, 8.2, 0.0, 2.4, -1.6, 5.1, 0.8, 3.7]
time = numpy.array(x)
time_value = float("inf")
time_index = [-1]
for i in range(len(time)):
    if time[i] > 0:
        if time[i] < time_value:
            time_value = time[i]
            time_index = i
if time_value == float("inf"):
    print("No valid solution")
else:
    print(time_value)
    print(time_index)

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Conditional Running Minimum
7
4
Exercise 1.2.1 — Earliest Future Transition Time
0.8
6
