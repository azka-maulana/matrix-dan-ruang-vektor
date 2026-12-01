import numpy as np

# 1
A = np.array([[120, 80, 60], [90, 110, 40], [70, 60, 100]])
B = np.array([[100, 95, 70], [85, 120, 55], [90, 50, 110]])
p = np.array([[25], [18], [15]])
c = np.array([[17], [12], [10]])

S = A + B
D = B - A
pendapatan = S @ p
laba = S @ (p - c)
total_produk = S.T @ np.ones((3, 1), dtype=int)

print("\n === Nomor 1 ===")
print(f"S:\n {S}")
print(f"D:\n {D}")
print(f"Pendapatan (ribu): {pendapatan.flatten()}")
print(f"Laba Kotor (ribu): {laba.flatten()}")
print(f"Total per Produk : {total_produk.flatten()}")

# 2
N = np.array([[80, 70, 75], [65, 60, 58], [90, 85, 88], [70, 55, 62]])
w = np.array([[0.25], [0.35], [0.40]])
R = np.array([[0, 0, 0], [0, 10, 0], [0, 0, 0], [0, 8, 0]])

N_aksen = N + R
rata_kelas = (N.T @ np.ones((4, 1))) / 4
w_baru = np.array([[0.30], [0.30], [0.40]])

print("\n === Nomor 2 ===")
print(f"Nilai Awal     : {np.round((N @ w).flatten(), 2)}")
print(f"Nilai Perbaikan: {np.round((N_aksen @ w).flatten(), 2)}")
print(f"Rata-rata Kelas: {np.round(rata_kelas.flatten(), 2)}")
print(f"Bobot Baru (N'): {np.round((N_aksen @ w_baru).flatten(), 2)}")

# 3
Q = np.array([[20, 15, 10], [25, 10, 20]])
R = np.array([[0.5, 0.4, 8, 0.2], [0.4, 0.5, 6, 0.3], [0.6, 0.3, 2, 0.4]])
c = np.array([[12], [15], [2], [40]])
K = Q @ R

print("\n === Nomor 3 ===")
print(f"K:\n {K}")
print(f"K.T: {K.T}")
print(f"Biaya (QR)c (ribu): {(K @ c).flatten()}")
print(f"Biaya Q(Rc) (ribu): {(Q @ (R @ c)).flatten()}")

# 4
A = np.array([[0, 1, 1, 0], [1, 0, 0, 1], [1, 1, 0, 0], [0, 1, 0, 0]])
A2 = A @ A

A_baru = A.copy()
A_baru[3, 0] = 1  # Tambah trayek B -> T

print("\n === Nomor 4 ===")
print(f"A + A^2:\n {A + A2}")
print(f"Trayek keluar: {A.sum(axis=1)} | Trayek masuk: {A.T.sum(axis=1)}")
print(f"A_baru + A_baru^2:\n{A_baru + (A_baru @ A_baru)}")

# 5
P = np.array([[1, 4, 2], [1, 1, 3]])
S = np.array([[2, 0], [0, 1]])
R = np.array([[0, -1], [1, 0]])
T = np.array([[3, 3, 3], [-1, -1, -1]])

P1 = R @ (S @ P)
P2 = S @ (R @ P)

print("\n === Nomor 5 ===")
print(f"P1 = R(SP):\n {P1}")
print(f"P2 = S(RP):\n {P2}")
print(f"RS:\n {R @ S}")
print(f"SR:\n {S @ R}")
print(f"P1 + T:\n {P1 + T}")
print(f"P.T:\n {P.T}")