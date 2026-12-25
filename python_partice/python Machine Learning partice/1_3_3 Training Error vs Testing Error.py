# Stage 1.3.3 — Training Error vs Testing Error
# Check Training MAE Testing MAE (Mean Absolute Error) Generalization Gap
# Check Underfitting Good Generalization Overfitting
# Example — Calculating MAE 
# y = a X
print("Example — Calculating MAE:")
# Training dataset
X_train = [1, 2, 3, 4]
y_train = [3, 7, 8, 12]
# Testing dataset
X_test = [5, 6]
y_test = [17, 15]
# Trained parameter
a = 3
# Calculate Training MAE
train_total_error = 0
for i1 in range(len(X_train)):
    forecast1 = a*X_train[i1]
    error1 = abs(forecast1-y_train[i1])
    train_total_error = train_total_error +error1
train_mae = train_total_error / len(X_train)
print("Training MAE:",train_mae)
# Calculate Testing MAE
test_total_error = 0
for j1 in range(len(X_test)):
    forecast_test1 = a*X_test[j1]
    error_test1 = abs(forecast_test1-y_test[j1])
    test_total_error = test_total_error + error_test1
test_mae = test_total_error/len(X_test)
print("Testing MAE:",test_mae)
# Calculate Generalization Gap
gap1 = (test_mae-train_mae)
print("Generalization gap:",gap1)
# Exercise Evaluating Two Interatomic Potential Models
print("")
print("Evaluating Two Interatomic Potential Models: ")
# Training dataset
X_train = [-1, 0, 1]
y_train = [1, 0, 1]
# Testing dataset
X_test = [-0.8, -0.5, -0.2, 0.2, 0.5, 0.8]
y_test = [0.64, 0.25, 0.04, 0.04, 0.25, 0.64]
# MODEL A y = x**2 and MODEL B y = x**4
# MODEL A
train_total_error_model_A = 0
for i in range(len(X_train)):
    forecast_A = X_train[i]**2
    error_A = abs(forecast_A-y_train[i])
    train_total_error_model_A = train_total_error_model_A + error_A
train_mae_A = train_total_error_model_A/len(X_train)
test_total_error_model_A = 0
for j in range(len(X_test)):
    forecast_A_test = X_test[j]**2
    error_A_test = abs(forecast_A_test-y_test[j])
    test_total_error_model_A = test_total_error_model_A + error_A_test
train_mae_A_test = test_total_error_model_A/len(X_test)
gap_A = -(train_mae_A-train_mae_A_test)
print("Model A")
print("Training MAE:",train_mae_A)
print("Testing MAE:",train_mae_A_test)
print("Generalization gap:",gap_A)
# MODEL B
train_total_error_model_B = 0
for k in range(len(X_train)):
    forecast_B = X_train[k]**4
    error_B = abs(forecast_B-y_train[k])
    train_total_error_model_B = train_total_error_model_B + error_B
train_mae_B = train_total_error_model_B/len(X_train)
test_total_error_model_B = 0
for f in range(len(X_test)):
    forecast_B_test = X_test[f]**4
    error_B_test = abs(forecast_B_test-y_test[f])
    test_total_error_model_B = test_total_error_model_B + error_B_test
train_mae_B_test = test_total_error_model_B/len(X_test)
gap_B = -(train_mae_B-train_mae_B_test)
print("Model B")
print("Training MAE:",train_mae_B)
print("Testing MAE:",train_mae_B_test)
print("Generalization gap:",gap_B)
if train_mae_B_test > train_mae_A_test:
    print("Model with lower testing MAE: A")
elif train_mae_B_test < train_mae_A_test:
    print("Model with lower testing MAE: B")
else:
    print("Model with lower testing MAE: Same")



%runfile 'C:/Users/wei-chieh Su/Downloads/file_test.py' --wdir
Example — Calculating MAE:
Training MAE: 0.5
Testing MAE: 2.5
Generalization gap: 2.0

Evaluating Two Interatomic Potential Models: 
Model A
Training MAE: 0.0
Testing MAE: 3.932039878880763e-17
Generalization gap: 3.932039878880763e-17
Model B
Training MAE: 0.0
Testing MAE: 0.15209999999999999
Generalization gap: 0.15209999999999999
Model with lower testing MAE: A
