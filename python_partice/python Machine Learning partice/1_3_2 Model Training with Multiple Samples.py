# Stage 1.3.2 — Model Training with Multiple Samples
# Total Absolute Error => Multiple Sample Error => Loss Function**
# Error Accumulation(one parament)
print("Error Accumulation(one parament):")
X_train1 = [1, 2, 3]
y_train1 = [-4, -10, -15]
k1 = 4
total_error1 = 0
for i1 in range(len(X_train1)):
    pred1 = -k1*X_train1[i1]
    error1 = abs(y_train1[i1] - pred1)
    total_error1 = total_error1 + error1
print("Total error:",total_error1)
# Nested Loops (maNY Parament)
# Training dataset
print("Nested Loops:")
X_train2 = [1, 2, 3]
y_train2 = [-4, -10, -15]
# Candidate parameters
k_values2 = [4, 5, 6]
# Initialization error
min_error2 = float("inf")
best_k2 = None
all_errors2 = []
# Parameter search (k)
for i2 in range(len(k_values2)):
    total_error2 = 0
    # Training samples
    for j2 in range(len(X_train2)):
        pred2 = -k_values2[i2]*X_train2[j2]
        error2 = abs(y_train2[j2] - pred2)
        total_error2 = total_error2 + error2
    all_errors2.append(total_error2)
    if total_error2 < min_error2:
        min_error2 = total_error2
        best_k2 = k_values2[i2]
print("Total errors:",all_errors2)
print("Best parameter:",best_k2)
print("Minimum training error:",min_error2)
# Model Testing
print("Model Testing:")
X_test2 = [4, 5]
y_test2 = [-21, -24]
test_predictions2 = []
test_errors2 = []
for k2 in range(len(X_test2)):
    pred3 = -best_k2*X_test2[k2]
    error3 = abs(pred3 - y_test2[k2])
    test_predictions2.append(pred3)
    test_errors2.append(error3)
print("Test predictions:",test_predictions2)
print("Test errors:",test_errors2)
# Training a Quadratic Model Using Grid Search
print("Training a Quadratic Model Using Grid Search:")
# function:y =a x**2
X = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
y = [5, 15, 37, 63, 102, 143,
     195, 258, 323, 403, 481, 578]
a_values = [1, 2, 3, 4, 5, 6, 7]
train_ratio = 0.75
train_size = int(train_ratio*len(X))
print("Training size:",train_size)
test_size = len(X) - train_size
print("Testing size:",test_size)
x_train = []
y_train = []
for a in range(train_size):
    x_train.append(X[a])
    y_train.append(y[a])
print("Training features:",x_train)
print("Training labels:",y_train)
x_test = []
y_test = []
for b in range(train_size,len(X)):
    x_test.append(X[b])
    y_test.append(y[b])
print("Testing features:",x_test)
print("Testing labels:",y_test)
# Initialization error
min_error = float("inf")
best_a = None
all_errors = []
# Parameter search a
for i in range(len(a_values)):
    a = a_values[i]
    total_error = 0
    for j in range(len(x_train)):
        pred = a*x_train[j]**2
        error = abs(pred - y_train[j])
        total_error = total_error + error
    all_errors.append(total_error)
    if total_error < min_error:
        min_error = total_error
        best_a = a
print("Total training errors:",all_errors)
print("Best parameter:",best_a)
print("Minimum total training error:",min_error)
for k in range(len(a_values)):
    if a_values[k] == best_a:
        print("Best parameter index:",k)
# Model Testing
Test_predictions = []
Test_absolute_errors = []
Total_testing_error = 0
for f in range(len(x_test)):
    pred_test = best_a*x_test[f]**2
    error_test = abs(pred_test - y_test[f])
    Test_predictions.append(pred_test)
    Test_absolute_errors.append(error_test)
    Total_testing_error = Total_testing_error + error_test
print("Test predictions:",Test_predictions)
print("Test absolute errors:",Test_absolute_errors)
print("Total testing error:",Total_testing_error)

%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Error Accumulation(one parament):
Total error: 5
Nested Loops:
Total errors: [5, 1, 7]
Best parameter: 5
Minimum training error: 1
Model Testing:
Test predictions: [-20, -25]
Test errors: [1, 1]
Training a Quadratic Model Using Grid Search:
Training size: 9
Testing size: 3
Training features: [1, 2, 3, 4, 5, 6, 7, 8, 9]
Training labels: [5, 15, 37, 63, 102, 143, 195, 258, 323]
Testing features: [10, 11, 12]
Testing labels: [403, 481, 578]
Total training errors: [856, 571, 286, 11, 284, 569, 854]
Best parameter: 4
Minimum total training error: 11
Best parameter index: 3
Test predictions: [400, 484, 576]
Test absolute errors: [3, 3, 2]
Total testing error: 8
