# Stage 1.2 — Features and Labels
# Supervised Learning (監督式學習)(訓練樣本)
# Multiple Training Samples (評估模型對每筆資料的預測)
# Python Example — Multiple Training Samples
# Features
X = [1, 2, 3, 4, 5]
# # Labels
y = [-5, -11, -14, -21, -25]
# Model parameter
k = 5

predictions = []
errors = []
print("Multiple Training Samples")
for i in range(len(X)):
    pre_F = -k*X[i]
    different = abs(pre_F-y[i])
    predictions.append(pre_F)
    errors.append(different)
print("Predictions:", predictions)
print("Errors:", errors)
# Exercise : Evaluating a Model with Multiple Samples
# b = ca**2
print("Evaluating a Model with Multiple Samples")
a = [1, 2, 3, 4, 5]
b = [3, 11, 29, 46, 78]
c = 3
predicted_value = []
absolute_error = []
maximum_absolute_error = float("-inf")
maximum_absolute_error_index = None
for i1 in range(len(a)):
    pre_b = c*(a[i1]**2)
    a_e = abs(b[i1]-pre_b)
    predicted_value.append(pre_b)
    absolute_error.append(a_e)
    if a_e > maximum_absolute_error:
        maximum_absolute_error = a_e
        maximum_absolute_error_index = i1
print("Predictions:",predicted_value)
print("Absolute errors:",absolute_error)
print("Maximum error:",maximum_absolute_error)
print("Maximum error index:",maximum_absolute_error_index)
# Print the feature and label of that sample.
print("Feature:",a[maximum_absolute_error_index])
print("Label:",b[maximum_absolute_error_index])

%runfile C:/Users/user/Downloads/untitled2.py --wdir
Multiple Training Samples
Predictions: [-5, -10, -15, -20, -25]
Errors: [0, 1, 1, 1, 0]
Evaluating a Model with Multiple Samples
Predictions: [3, 12, 27, 48, 75]
Absolute errors: [0, 1, 2, 2, 3]
Maximum error: 3
Maximum error index: 4
Feature: 5
Label: 78
