# Stage 1.3 — Training and Testing Data
# Python Example — Dataset Splitting
# Step 1 — Prepare the Dataset
# Features
x1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Labels
y1 = [5, 11, 14, 21, 25, 29, 36, 40, 46, 49]
# Step 2 — Calculate Training Size
train_ratio1 = 0.8
train_size = int(len(x1)*train_ratio1)
print(train_size)
# Step 3 — Create Empty Lists
x_train = [] ; y_train = []
x_test = [] ; y_test = []
# Step 4 — Split the Dataset
for i1 in range(len(x1)):
    if i1 < train_size:
        x_train.append(x1[i1])
        y_train.append(y1[i1])
    else:
        x_test.append(x1[i1])
        y_test.append(y1[i1])
# Step 5 — Print Results
print("Training features:", x_train)
print("Training labels:", y_train)
print("Testing features:", x_test)
print("Testing labels:", y_test)
# Trained model parameter
a1 = 5 # best parameter
test_predictions1 = []
test_errors1 = []
for j1 in range(len(x_test)):
    pre1 = a1*x_test[j1]
    error1 = abs(pre1 - y_test[j1])
    test_predictions1.append(pre1)
    test_errors1.append(error1)
print("Test predictions:", test_predictions1)
print("Test errors:", test_errors1)
# Stage 1.3.1 — Exercise Training and Testing Dataset Splitting
print("Exercise Training and Testing Dataset Splitting")
X = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
y = [2, 9, 17, 33, 50, 71, 99, 127, 163, 198, 245, 287]
train_ratio = 0.75
a = 2 # best parameter
# Training size:
size = int(len(X)*train_ratio)
print("Training size:",size)
print("Testing size:",len(X)-size)
train_X = [] ; train_y = []
test_X = [] ; test_y = []
for i in range(len(X)):
    if i < size:
        train_X.append(X[i])
        train_y.append(y[i])
    else:
        test_X.append(X[i])
        test_y.append(y[i])
print("Training features:",train_X)
print("Training labels:",train_y)
print("Testing features:",test_X)
print("Testing labels:",test_y)
# Model Testing
predictions = []
errors = []
for j in range(len(test_X)):
    pre = a*((test_X[j])**2)
    error = abs(pre - test_y[j])
    predictions.append(pre)
    errors.append(error)
print("Test predictions:",predictions)
print("Test errors:",errors)
Maximum_test_error = float("-inf")
Corresponding_number = None
for k in range(len(errors)):
    if errors[k] > Maximum_test_error:
        Maximum_test_error = errors[k]
        Corresponding_number = k
print("Maximum test error:",Maximum_test_error)
print("Corresponding feature:",X[size+Corresponding_number])
print("Corresponding label:",y[size+Corresponding_number])

%runfile C:/Users/user/Downloads/untitled2.py --wdir
8
Training features: [1, 2, 3, 4, 5, 6, 7, 8]
Training labels: [5, 11, 14, 21, 25, 29, 36, 40]
Testing features: [9, 10]
Testing labels: [46, 49]
Test predictions: [45, 50]
Test errors: [1, 1]
Exercise Training and Testing Dataset Splitting
Training size: 9
Testing size: 3
Training features: [1, 2, 3, 4, 5, 6, 7, 8, 9]
Training labels: [2, 9, 17, 33, 50, 71, 99, 127, 163]
Testing features: [10, 11, 12]
Testing labels: [198, 245, 287]
Test predictions: [200, 242, 288]
Test errors: [2, 3, 1]
Maximum test error: 3
Corresponding feature: 11
Corresponding label: 245
