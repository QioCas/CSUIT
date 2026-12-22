"""Dự đoán giá nhà California bằng hồi quy tuyến tính tự cài đặt.
"""


import numpy as np


def _as_features(X):
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X.reshape(-1, 1)
    if X.ndim != 2:
        raise ValueError("X phải là mảng một hoặc hai chiều")
    return X


# Tìm trọng số tối ưu bằng gradient descent cho hồi quy tuyến tính.
def optimize(X, y, w, alpha, tol, num_iters):
    X = _as_features(X)
    y = np.asarray(y, dtype=float).reshape(-1)
    if len(X) != len(y):
        raise ValueError("X và y phải có cùng số mẫu")
    X_bias = np.c_[np.ones(len(X)), X]
    w = np.asarray(w, dtype=float).reshape(-1).copy()
    if len(w) != X_bias.shape[1]:
        raise ValueError("w phải gồm hệ số chặn và một hệ số cho mỗi đặc trưng")
    if alpha <= 0 or tol < 0 or num_iters < 0:
        raise ValueError("alpha phải dương; tol và num_iters không được âm")
    for _ in range(num_iters):
        gradient = X_bias.T @ (X_bias @ w - y) / len(y)
        if np.linalg.norm(gradient) < tol:
            break
        w -= alpha * gradient
    return w


def error(X, y, w):
    """Sai số dự đoán trừ giá trị thực."""
    return predict_linear(X, w) - np.asarray(y, dtype=float).reshape(-1)


def predict_single(X, w0, w1):
    return w0 + w1 * X


def predict(X, y):
    """Hệ số hồi quy tuyến tính một biến theo công thức bình phương tối thiểu."""
    X = np.asarray(X, dtype=float).reshape(-1)
    y = np.asarray(y, dtype=float).reshape(-1)
    if len(X) != len(y) or not len(X):
        raise ValueError("X và y phải có cùng số mẫu và không được rỗng")
    centered = X - X.mean()
    denominator = np.sum(centered ** 2)
    if denominator == 0:
        raise ValueError("X phải có ít nhất hai giá trị khác nhau")
    w1 = np.sum(centered * (y - y.mean())) / denominator
    w0 = y.mean() - w1 * X.mean()
    return w0, w1


def predict_linear(X, w):
    X = _as_features(X)
    w = np.asarray(w, dtype=float).reshape(-1)
    if len(w) != X.shape[1] + 1:
        raise ValueError("Số hệ số không khớp với số đặc trưng")
    return np.c_[np.ones(len(X)), X] @ w


def main():
    from sklearn.datasets import fetch_california_housing
    from sklearn.model_selection import train_test_split

    # MedInc: thu nhập trung vị; target: giá nhà trung vị, đơn vị 100.000 USD.
    housing = fetch_california_housing()
    X = housing.data[:, housing.feature_names.index("MedInc")]
    y = housing.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Chuẩn hóa theo tập huấn luyện để gradient descent hội tụ ổn định.
    mean, std = X_train.mean(), X_train.std()
    X_train_scaled = (X_train - mean) / std
    X_test_scaled = (X_test - mean) / std
    w = optimize(X_train_scaled, y_train, np.zeros(2), alpha=0.1,
                 tol=1e-8, num_iters=10000)
    predicted = predict_linear(X_test_scaled, w)
    mae = np.mean(np.abs(error(X_test_scaled, y_test, w)))
    rmse = np.sqrt(np.mean((predicted - y_test) ** 2))

    w0, w1 = predict(X_train, y_train)
    print("Bài toán: dự đoán giá nhà California từ thu nhập trung vị (MedInc)")
    print(f"Số mẫu: {len(X_train)} huấn luyện, {len(X_test)} kiểm tra")
    print(f"Gradient descent: w0={w[0]:.4f}, w1={w[1]:.4f} (X đã chuẩn hóa)")
    print(f"Công thức trực tiếp: w0={w0:.4f}, w1={w1:.4f} (X gốc)")
    print(f"Dự đoán một mẫu: {predict_single(X_test[0], w0, w1):.4f}; "
          f"thực tế: {y_test[0]:.4f} (đơn vị 100.000 USD)")
    print(f"MAE: {mae:.4f}; RMSE: {rmse:.4f} (đơn vị 100.000 USD)")


if __name__ == "__main__":
    main()