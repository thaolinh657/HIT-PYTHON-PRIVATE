import sys
import numpy as np

print("Python:", sys.executable)
print("NumPy:", np.__version__)

# ================= BAI 1 =================
scores = np.array(
    [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]],
    dtype=float,
)

print("[Bai 1] Mang scores:\n", scores)
print("[Bai 1] ndim:", scores.ndim)
print("[Bai 1] shape:", scores.shape)
print("[Bai 1] size:", scores.size)
print("[Bai 1] Cot 2:", scores[:, 1])  

# ================= BAI 2 =================
avg_students = scores.mean(axis=1)
avg_subjects = scores.mean(axis=0)
high_scores = scores[scores >= 8]

print("[Bai 2] Trung binh moi hoc vien:", avg_students)
print("[Bai 2] Trung binh moi mon:", avg_subjects)
print("[Bai 2] Diem tu 8 tro len:", high_scores)

# ================= BAI 3 =================
temps_c = np.array([25, 27, 26, 30, 28, 24, 29], dtype=float)

avg_c = temps_c.mean()
min_c = temps_c.min()
max_c = temps_c.max()
temps_f = temps_c * 9 / 5 + 32

print("[Bai 3] Nhiet do trung binh (do C):", avg_c)
print("[Bai 3] Nhiet do thap nhat (do C):", min_c)
print("[Bai 3] Nhiet do cao nhat (do C):", max_c)
print("[Bai 3] Mang nhiet do (do F):", temps_f)
print("[Bai 3] So luong phan tu mang (do F):", temps_f.size)