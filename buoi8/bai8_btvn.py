import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=== BAI 1 ===")
df = pd.read_csv("C:\\Users\\ADMIN\\Documents\\PYTHON-PRIVATE\\buoi8\\sinhvien.csv")

# Doi ten cot sang khong dau de in ra man hinh khong bi loi font Windows
df_view = df.rename(columns={"giải tích": "giai_tich", "triết": "triet"})
print("5 dong dau:")
print(df_view.head())

print("\nSo dong, so cot:", df.shape)

print("\nSo sinh vien theo lop:")
print(df["class"].value_counts())

cols_mon = ["giải tích", "triết", "dstt"]
print("\nSo diem thieu tung mon:")
print(df_view[["giai_tich", "triet", "dstt"]].isnull().sum())

print("\n=== BAI 2 ===")
df["average"] = (df["giải tích"] + df["triết"] + df["dstt"]) / 3

df_du = df.dropna(subset=["average"])
so_du = len(df_du)
so_thieu = df["average"].isnull().sum()
print(f"So sinh vien du diem: {so_du}, chua tinh duoc average: {so_thieu}")

top3 = df_du.sort_values(by="average", ascending=False)[["name", "class", "average"]].head(3)
print("\nTop 3 sinh vien diem cao nhat:")
print(top3.round({"average": 2}))

print("\n=== BAI 3 ===")
df_filled = df.copy()
medians = df_filled[cols_mon].median()
print("Trung vi tung mon:")
print(medians.rename(index={"giải tích": "giai_tich", "triết": "triet"}))

df_filled[cols_mon] = df_filled[cols_mon].fillna(medians)
df_filled["average"] = (df_filled["giải tích"] + df_filled["triết"] + df_filled["dstt"]) / 3

print("So gia tri thieu average trong df_filled:", df_filled["average"].isnull().sum())
print("So gia tri thieu average trong df goc:", df["average"].isnull().sum())

print("\n=== BAI 4 ===")
dstt_theo_lop = df.groupby("class")["dstt"].agg(["count", "mean"])
print("Thong ke DSTT theo lop:")
print(dstt_theo_lop)

fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")


axes[0].bar(dstt_theo_lop.index, dstt_theo_lop["mean"], color="steelblue")
axes[0].set_title("Diem DSTT trung binh theo lop")
axes[0].set_xlabel("Lop")
axes[0].set_ylabel("Diem trung binh")
axes[0].set_ylim(0, 10)

axes[1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], edgecolor="black", color="skyblue")
axes[1].set_title("Phan bo diem DSTT")
axes[1].set_xlabel("Diem")
axes[1].set_ylabel("So sinh vien")
axes[1].set_xticks([0, 2, 4, 6, 8, 10])

plt.savefig("bao_cao_diem.png", dpi=150, bbox_inches="tight")
plt.show()

print("\n=== BAI 5 ===")
tuan = [1, 2, 3, 4, 5]
gio_an = [3, 5, 4, 6, 8]
gio_binh = [2, 3, 5, 5, 6]

plt.figure(figsize=(8, 4))
plt.plot(tuan, gio_an, color="blue", marker="o", label="An")
plt.plot(tuan, gio_binh, color="orange", marker="s", label="Binh")
plt.title("So gio tu hoc cua An va Binh trong 5 tuan")
plt.xlabel("Tuan")
plt.ylabel("So gio tu hoc")
plt.xticks(tuan)
plt.legend()
plt.grid(alpha=0.3)

plt.savefig("gio_tu_hoc.png", dpi=150, bbox_inches="tight")
plt.show()
print("Nhan xet Bai 5: So gio tu hoc cua An tang manh (tu 3 len 8 gio) du co giam nhe o tuan 3, trong khi Binh tang deu dan va on dinh qua cac tuan (tu 2 len 6 gio).")

print("\n=== BAI 6 ===")
df_scatter = df.dropna(subset=["giải tích", "dstt"])
print("So sinh vien du diem Giai tich va DSTT:", len(df_scatter))

plt.figure(figsize=(7, 5))
mau_lop = {"AI01": "tab:blue", "AI02": "tab:orange", "AI03": "tab:green"}

for lop in ["AI01", "AI02", "AI03"]:
    sub = df_scatter[df_scatter["class"] == lop]
    plt.scatter(sub["giải tích"], sub["dstt"], color=mau_lop[lop], label=lop, s=60)

plt.title("Tuong quan diem Giai tich va DSTT theo lop")
plt.xlabel("Giai tich")
plt.ylabel("DSTT")
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.legend(title="Lop")
plt.grid(alpha=0.3)

plt.savefig("diem_hai_mon.png", dpi=150, bbox_inches="tight")
plt.show()
print("Nhan xet Bai 6: Diem Giai tich va DSTT co xu huong dong bien (sinh vien diem cao mon nay thuong cao mon kia), nhom lop AI01 va AI02 tap trung o muc diem cao hon AI03.")


fig, axes = plt.subplots(2, 2, figsize=(12, 9), layout="constrained")

axes[0, 0].bar(dstt_theo_lop.index, dstt_theo_lop["mean"], color="steelblue")
axes[0, 0].set_title("Diem DSTT trung binh theo lop")
axes[0, 0].set_xlabel("Lop")
axes[0, 0].set_ylabel("Diem")
axes[0, 0].set_ylim(0, 10)


axes[0, 1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], edgecolor="black", color="skyblue")
axes[0, 1].set_title("Phan bo diem DSTT")
axes[0, 1].set_xlabel("Diem")
axes[0, 1].set_ylabel("So sinh vien")
axes[0, 1].set_xticks([0, 2, 4, 6, 8, 10])

axes[1, 0].plot(tuan, gio_an, color="blue", marker="o", label="An")
axes[1, 0].plot(tuan, gio_binh, color="orange", marker="s", label="Binh")
axes[1, 0].set_title("So gio tu hoc cua An va Binh")
axes[1, 0].set_xlabel("Tuan")
axes[1, 0].set_ylabel("So gio")
axes[1, 0].set_xticks(tuan)
axes[1, 0].legend()
axes[1, 0].grid(alpha=0.3)

for lop in ["AI01", "AI02", "AI03"]:
    sub = df_scatter[df_scatter["class"] == lop]
    axes[1, 1].scatter(sub["giải tích"], sub["dstt"], color=mau_lop[lop], label=lop, s=60)
axes[1, 1].set_title("Diem Giai tich va DSTT theo lop")
axes[1, 1].set_xlabel("Giai tich")
axes[1, 1].set_ylabel("DSTT")
axes[1, 1].set_xlim(0, 10)
axes[1, 1].set_ylim(0, 10)
axes[1, 1].legend(title="Lop")
axes[1, 1].grid(alpha=0.3)

plt.savefig("tong_quan_diem.png", dpi=150, bbox_inches="tight")
plt.show()

df_filled.to_csv("sinhvien_ketqua.csv", index=False, encoding="utf-8-sig")
print("\nDa luu sinhvien_ketqua.csv thanh cong!")

lop_cao_nhat = dstt_theo_lop["mean"].idxmax()
print(f"\nNhan xet 1: Lop {lop_cao_nhat} co diem DSTT trung binh cao nhat.")
print("Nhan xet 2: Viec dien diem thieu bang trung vi giup cac sinh vien bi thieu diem co gia tri average uoc tinh (thay vi NaN), con diem trung binh cua nhung sinh vien da du 3 mon ban dau hoan toan khong thay doi.")