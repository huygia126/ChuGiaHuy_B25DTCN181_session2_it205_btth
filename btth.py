import sys

ten_benh_nhan = input("Nhập tên bệnh nhân: ").strip()
năm_sinh_str = input("Nhập năm sinh: ")
so_ngay_benh_str = input("Nhập số ngày bị bệnh: ")
nhiet_do_str = input("Nhập nhiệt độ cơ thể (°C): ")
chi_phi_str = input("Nhập chi phí khám: ")

if not ten_benh_nhan:
    print("Tên bệnh nhân không được để trống")
    sys.exit()

try:
    nam_sinh = int(năm_sinh_str)
    so_ngay_benh = int(so_ngay_benh_str)
    nhiet_do = float(nhiet_do_str)
    chi_phi_kham = float(chi_phi_str)
except ValueError:
    print("Dữ liệu nhập vào không hợp lệ (sai định dạng số)")
    sys.exit()

nam_hien_tai = 2026

if not (1900 <= nam_sinh <= nam_hien_tai):
    print("Năm sinh không hợp lệ")
    sys.exit()

if so_ngay_benh < 0:
    print("Số ngày bị bệnh không hợp lệ")
    sys.exit()

if not (30 <= nhiet_do <= 45):
    print("Nhiệt độ không hợp lệ")
    sys.exit()

if chi_phi_kham <= 0:
    print("Chi phí khám không hợp lệ")
    sys.exit()

tuoi = nam_hien_tai - nam_sinh
phu_phi = 0.1 * chi_phi_kham
tong_chi_phi = chi_phi_kham + phu_phi

if nhiet_do > 38 and so_ngay_benh > 3:
    tinh_trang = "Nguy hiểm"
elif nhiet_do > 38:
    tinh_trang = "Sốt cao"
elif nhiet_do > 37.5:
    tinh_trang = "Sốt nhẹ"
else:
    tinh_trang = "Bình thường"

if tinh_trang == "Nguy hiểm":
    if tuoi > 60:
        muc_uu_tien = "Cấp cứu"
    else:
        muc_uu_tien = "Ưu tiên cao"
else:
    muc_uu_tien = "Bình thường"

muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"


print("\nKẾT QUẢ")
print(f"Tên: {ten_benh_nhan}")
print(f"Tuổi: {tuoi}")
print(f"Nhiệt độ: {nhiet_do} °C")
print(f"Số ngày bệnh: {so_ngay_benh}")
print()
print(f"Tình trạng: {tinh_trang}")
print(f"Mức độ ưu tiên: {muc_uu_tien}")
print()
print(f"Tổng chi phí: {tong_chi_phi} VND")
print(f"Mức chi phí: {muc_chi_phi}")