import sys
import numpy as np

print("Python:", sys.executable)
print("NumPy:", np.__version__)
scores = np.array(
    [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]],
    dtype=float,
)
avg_students = scores.mean(axis=1)

# 2. Trung bình từng môn (tính dọc theo từng cột -> axis=0)
avg_subjects = scores.mean(axis=0)

# 3. Lọc mọi điểm từ 8 trở lên
high_scores = scores[scores >= 8]

print("[bai2]Trung binh moi hoc vien:", avg_students)
print("[bai2]Trung binh moi mon:", avg_subjects)
print("[bai2]Diem tu 8 tro len:", high_scores)
