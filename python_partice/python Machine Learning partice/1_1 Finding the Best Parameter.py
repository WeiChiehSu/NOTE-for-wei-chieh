# Stage 1.1 — Introduction to Machine Learning
# Finding the Best Parameter
# Grid Search : Hooke's Law
print("Grid Search : Hooke's Law")
# Data Collection
x1 = 2
actual_force = -10
# Data Collection
k_values = [1, 2, 3, 4, 5, 6, 7]
# Model Selection
min_error = float("inf")
best_k = None
for i1 in range(len(k_values)):
    # Parameter Search
    F = -k_values[i1]*x1
    # Error Calculation
    error = abs(F-actual_force)
    # Parameter Optimization
    if error < min_error:
        min_error = error
        best_k = k_values[i1]
print("Best k:", best_k)
print("Minimum error:", min_error)
# Prediction new data 
new_x = 6
prediction_F = -best_k*new_x
print("Predicted new force:", prediction_F)
# Stage 1.1 — Exercise 1 Finding the Best Model Parameter
print("Exercise 1 Finding the Best Model Parameter")
# Data Collection
x = 4
actual_y = 23
# Model Selection y = ax
a_values = [2, 3, 4, 5, 6, 7, 8]
min_error_y = float("inf")
best_a = None
best_index = None
# Prediction
new_x = 10
for i in range(len(a_values)):
    y = a_values[i]*x
    # error 
    error_y = abs(y - actual_y)
    # Parameter Optimization
    if error_y < min_error_y:
        min_error_y = error_y
        best_a = a_values[i]
        best_index = i
print("Best parameter:",best_a)
print("Best index:",best_index)
print("Minimum error:",min_error_y)
# Prediction new data 
prediction_y = best_a*new_x
print("Predicted y: ",prediction_y)


%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Grid Search : Hooke's Law
Best k: 5
Minimum error: 0
Predicted new force: -30
Exercise 1 Finding the Best Model Parameter
Best parameter: 6
Best index: 4
Minimum error: 1
Predicted y:  60
