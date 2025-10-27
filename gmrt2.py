import numpy as np

def dh_transform(a, alpha, d, theta):
    ca = np.cos(alpha)
    sa = np.sin(alpha)
    ct = np.cos(theta)
    st = np.sin(theta)
    return np.array([
        [ct, -st*ca, st*sa, a*ct],
        [st, ct*ca, -ct*sa, a*st],
        [0.0, sa, ca, d],
        [0.0, 0.0, 0.0, 1.0]
    ])

def fk(dh_parameters):
    T = np.eye(4)
    for (a, alpha, d, theta) in dh_parameters:
        T = T @ dh_transform(a, alpha, d, theta)
    return T

Femur = 92
Tibia = 16
Theta1 = 40
Theta2 = 30

T1 = np.deg2rad(Theta1)
T2 = np.deg2rad(Theta2)

dh_parameters = [
    (Femur, 0.0, 0.0, T1),
    (Tibia, 0.0, 0.0, T2)
]

T_total = fk(dh_parameters)

np.set_printoptions(precision = 6, suppress = True)
print(T_total)
x, y, z = T_total[0, 3], T_total[1, 3], T_total[2, 3]
print(f"End-Effector coordinates: x = {x:.6f}, y = {y:.6f}, z = {z:.6f}")