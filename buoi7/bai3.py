import sys
import numpy as np

# Cấu hình UTF-8 để in tiếng Việt không bị lỗi trên Windows
sys.stdout.reconfigure(encoding='utf-8')

print("--- BÀI 3: ĐỔI ĐƠN VỊ NHIỆT ĐỘ ---")

# 1. Tạo mảng nhiệt độ C
temps_c = np.array([25, 27, 26, 30, 28, 24, 29], dtype=float)

# 2. Tính trung bình, thấp nhất, cao nhất
avg_c = temps_c.mean()
min_c = temps_c.min()
max_c = temps_c.max()

# 3. Đổi toàn bộ mảng sang độ F (phép toán trên cả mảng, không dùng vòng lặp)
temps_f = temps_c * 9 / 5 + 32

# In kết quả kèm nhãn rõ ràng
print("[Bài 3] Nhiệt độ trung bình (°C):", avg_c)
print("[Bài 3] Nhiệt độ thấp nhất (°C):", min_c)
print("[Bài 3] Nhiệt độ cao nhất (°C):", max_c)
print("[Bài 3] Mảng nhiệt độ (°F):", temps_f)
print("[Bài 3] Số lượng phần tử mảng (°F):", temps_f.size)