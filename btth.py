# Mock Data khởi tạo
blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

# ================== CHỨC NĂNG 1: Xem danh sách ==================
def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return
    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")
    total_volume = 0
    for bag in inventory:
        # Phân tích lỗi: String là immutable, không thể sửa trực tiếp.
        # Giải pháp: dùng split() để bóc tách dữ liệu, sau đó in ra.
        code, donor, blood_type, volume, expiry = bag.split("-")
        total_volume += int(volume)
        print(f"{code:<6} | {donor:<15} | {blood_type:<8} | {volume} ml   | {expiry}")
    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

# ================== CHỨC NĂNG 2: Nhập túi máu mới ==================
def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")
    code = input("Nhập mã túi máu mới: ").strip().upper()
    if not code:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    for bag in inventory:
        if bag.startswith(code):
            print(f"Lỗi: Mã túi máu {code} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor = input("Nhập tên người hiến: ").strip().title()
    if not donor:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()
    volume_str = input("Nhập thể tích (ml): ").strip()
    if not volume_str.isdigit():
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    volume = int(volume_str)
    if volume <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([code, donor, blood_type, str(volume), expiry])
    inventory.append(new_bag)
    print(f"Thành công: Đã nhập túi máu {code} vào kho!")

# ================== CHỨC NĂNG 3: Gia hạn / Sửa ngày hết hạn ==================
def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    code = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not code:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    for i, bag in enumerate(inventory):
        parts = bag.split("-")
        if parts[0] == code:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()
            # Phân tích lỗi: String immutable, không thể sửa trực tiếp.
            # Giải pháp: split() thành list, sửa phần tử index 4, rồi join() lại.
            parts[4] = new_expiry
            inventory[i] = "-".join(parts)
            print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {code}!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {code} trong kho!")

# ================== CHỨC NĂNG 4: Xuất / Hủy túi máu ==================
def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")
    code = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not code:
        print("Lỗi: Mã túi máu không được để trống!")
        return
    for bag in inventory:
        if bag.startswith(code):
            inventory.remove(bag)
            print(f"Thành công: Đã xuất túi máu {code} khỏi kho!")
            return
    print(f"Lỗi: Không tìm thấy túi máu {code} trong kho!")

# ================== CHỨC NĂNG 5: Menu chính ==================
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

# Chạy chương trình
main()
