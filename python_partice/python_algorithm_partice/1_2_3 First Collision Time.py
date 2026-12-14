# import numpy
# Stage 1.2.3 — First Collision Time
# example Division by Zero
print("example Division by Zero")
numerator = [8, 6, 12, 4, 10]
denominator = [2, 0, -3, 2, 0]
s_value = []
s_index = []
for i1 in range(len(numerator)):
    if denominator[i1] != 0:
        v = numerator[i1]/denominator[i1]
        if v > 0:
            s_value.append(v)
            s_index.append(i1)
print(s_value)
print(s_index)    
# Exercise 1.2.3 — First Collision Time 
print("Exercise 1.2.3 — First Collision Time")
position = [-6, 4, 10, -2, 7, 0]
velocity = [3, -2, 1, 3, -4, 0]
First_collision_time = float("inf")
Particle_indices = []
for i in range(len(position)):
    x1 = position[i]
    v1 = velocity[i]
    for j in range(i+1,len(position)):
        x2 = position[j]
        v2 = velocity[j]
        if v1 != v2:
            # t = (x2-x1)/(v1-v2)
            t = (x2 - x1)/(v1-v2)
            if t > 0:
                if t < First_collision_time:
                    First_collision_time = t
                    Particle_indices = [i,j]
print("First collision time: ",First_collision_time)
print("Particle indices: ",Particle_indices)

%runfile C:/Users/user/Downloads/untitled2.py --wdir
example Division by Zero
[4.0, 2.0]
[0, 3]
Exercise 1.2.3 — First Collision Time
First collision time:  0.6666666666666666
Particle indices:  [3, 5]
