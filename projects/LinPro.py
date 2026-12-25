import numpy as np

# =====================================================
# STAGE 1: Create the data
# =====================================================
rng = np.random.default_rng(42)

n = 100
size = rng.random(n) * 10                 # house sizes between 0 and 10
true_w, true_b = 3, 4                     # the "secret" answer we want to recover
noise = rng.normal(0, 2, n)
price = true_w * size + true_b + noise

X = size.reshape(-1, 1)                   # (100, 1)  2D features
y = price                                 # (100,)    1D target

print("X shape:", X.shape, "| y shape:", y.shape)

# =====================================================
# STAGE 2: Add bias column + train/test split
# =====================================================
X_b = np.hstack([np.ones((n, 1)), X])     # first column of 1s = bias term -> (100, 2)

idx = rng.permutation(n)                  # shuffle indexes
split = int(0.8 * n)                      # 80% train, 20% test
train_idx, test_idx = idx[:split], idx[split:]

X_train, X_test = X_b[train_idx], X_b[test_idx]
y_train, y_test = y[train_idx], y[test_idx]

print("Train:", X_train.shape, "| Test:", X_test.shape)


# =====================================================
# Helper functions
# =====================================================
def predict(X, theta):
    return X @ theta


def mse(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)


def r2_score(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    return 1 - ss_res / ss_tot


# =====================================================
# STAGE 3: Find weights the math way (normal equation)
# =====================================================
theta_ne = np.linalg.solve(X_train.T @ X_train, X_train.T @ y_train)
print("\n--- Normal equation ---")
print(f"b = {theta_ne[0]:.3f} (true {true_b}), w = {theta_ne[1]:.3f} (true {true_w})")

# =====================================================
# STAGE 4: Predict + measure error
# =====================================================
train_pred = predict(X_train, theta_ne)
test_pred = predict(X_test, theta_ne)

print(f"Train MSE: {mse(y_train, train_pred):.3f}")
print(f"Test  MSE: {mse(y_test, test_pred):.3f}")
print(f"Test  R^2: {r2_score(y_test, test_pred):.3f}")

# =====================================================
# STAGE 5: Gradient descent
# =====================================================
theta_gd = np.zeros(X_train.shape[1])     # start with all zeros
lr = 0.02                                 # learning rate
epochs = 3000
m = len(y_train)
losses = []

for epoch in range(epochs):
    pred = X_train @ theta_gd
    error = pred - y_train
    grad = (2 / m) * (X_train.T @ error)  # gradient of MSE
    theta_gd = theta_gd - lr * grad
    losses.append(mse(y_train, pred))

    if epoch % 500 == 0:
        print(f"Epoch {epoch:4d} | loss = {losses[-1]:.4f}")

print("\n--- Gradient descent ---")
print(f"b = {theta_gd[0]:.3f}, w = {theta_gd[1]:.3f}")
print(f"Test MSE: {mse(y_test, predict(X_test, theta_gd)):.3f}")

# =====================================================
# STAGE 6: Compare + multiple features
# =====================================================
print("\n--- Comparison ---")
print("Normal equation:", theta_ne)
print("Gradient descent:", theta_gd)
print("Max difference:", np.abs(theta_ne - theta_gd).max())

# Multiple features: price = 4 + 3*size + 2*rooms - 1.5*age
print("\n--- Multiple features ---")
n2 = 200
size2 = rng.random(n2) * 10
rooms = rng.integers(1, 6, n2)
age = rng.random(n2) * 30
price2 = 4 + 3 * size2 + 2 * rooms - 1.5 * age + rng.normal(0, 2, n2)

X2 = np.column_stack([np.ones(n2), size2, rooms, age])   # bias + 3 features
theta2 = np.linalg.solve(X2.T @ X2, X2.T @ price2)
print("Learned [b, size, rooms, age]:", np.round(theta2, 3))
print("True    [b, size, rooms, age]: [4, 3, 2, -1.5]")
print("R^2:", round(r2_score(price2, X2 @ theta2), 3))

# Predict a new house: size 6, 3 rooms, 10 years old
new_house = np.array([1, 6, 3, 10])
print("Predicted price for new house:", round(float(new_house @ theta2), 2))