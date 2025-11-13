import numpy as np
from sklearn.linear_model import LinearRegression
# X matritsasi: n ta ustun (x1, x2, ..., xn)
# Masalan, 5 ta satr va 4 ta parametr
X = np.array([
    [35,  5,  5, 9],
    [35,  4,  2,  2],
    [60,  1,  5,  7],
    [30, 1, 5, 5],
    [45,  3,  4, 4],
    [55,  2,  3, 6]
])
# Y - natija (bog'liq o'zgaruvchi)
y = np.array([45, 34, 50, 25, 44, 55])
# Model yaratish
model = LinearRegression()
model.fit(X, y)
# Koefitsientlar
a  = model.intercept_   # erkin had
b  = model.coef_        # [b1, b2, ..., bn]
print("a =", a)
print("b =", b)
# Tenglama chiqarish
equation = f"y = {a:.3f}"
for i, bi in enumerate(b, start=1):
    equation += f" + {bi:.3f}·x{i}"
print("Regressiya tenglamasi:")
print(equation)
Test=np.array([45,1,5,3]).reshape(-1, 4)
print("Test natijasi:",model.predict(Test))