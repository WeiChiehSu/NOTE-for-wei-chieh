import numpy

# Stage 1.1.3 — Unique Pair Search
# Conditional Pair Search
# basis: Conditional Search
print("Conditional Search")
data1 = [3, 12, 5, 18, 7, 20]
select = 10
selected_value = []
selected_index = []
for i1 in range(len(data1)):
    if data1[i1] > select:
        selected_value.append(data1[i1])
        selected_index.append(i1)
print(selected_value)
print(selected_index)
# use Conditional Search on the Pairwise Comparison
print("use Conditional Search on the Pairwise Comparison")
data2 = [2, 4, 5, 8]
mult_min = 15
mult_max = 30
selected_data_value = []
selected_data_pair = []
for i2 in range(len(data2)):
    for j2 in range(i2,len(data2)):
        mult_value = data2[i2]*data2[j2]
        if mult_max > mult_value and mult_value > mult_min:
            selected_data_value.append(mult_value)
            selected_data_pair.append([i2,j2])
print(selected_data_value)
print(selected_data_pair)
# Exercise 1.1.3 — Particle Interaction Search
print("Exercise")
x1 = [-6, 3, 8, -2, 5, 0, 12]
x = numpy.array(x1)
dis_vlue = []
dis_pairs = []
selected_dis_pair = []
selected_dis_value = []
for i in range(len(x)):
    for j in range(i+1,len(x)):
        dis = numpy.abs(x[i]-x[j])
        dis_vlue.append(dis)
        dis_pairs.append([i,j])
        if dis >= 2 and dis <= 5:
            selected_dis_pair.append([i,j])
            selected_dis_value.append(dis)
print("Interaction pairs:",selected_dis_pair)
print("Interaction distances: ",selected_dis_value)
print("Number of interacting pairs: ",len(selected_dis_pair))

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Conditional Search
[12, 18, 20]
[1, 3, 5]
use Conditional Search on the Pairwise Comparison
[16, 16, 20, 25]
[[0, 3], [1, 1], [1, 2], [2, 2]]
Exercise
Interaction pairs: [[0, 3], [1, 2], [1, 3], [1, 4], [1, 5], [2, 4], [2, 6], [3, 5], [4, 5]]
Interaction distances:  [np.int64(4), np.int64(5), np.int64(5), np.int64(2), np.int64(3), np.int64(3), np.int64(4), np.int64(2), np.int64(5)]
Number of interacting pairs:  9
