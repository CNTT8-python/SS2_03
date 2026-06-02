print("=== PHÂN LOẠI ƯU TIÊN BỆNH NHÂN THEO TUỔI ===")

patient_name = input("Nhập họ và tên bệnh nhân: ")

# Kiểm tra bẫy dữ liệu tên
if patient_name == "":
    print("Lỗi: Tên không hợp lệ!")
else:
    patient_age = int(input("Nhập tuổi bệnh nhân: "))

    # Kiểm tra bẫy dữ liệu tuổi
    if patient_age < 0 or patient_age > 150:
        print("Lỗi: Tuổi nằm ngoài phạm vi con người (0-150)!")
    else:
        # Phân luồng bệnh nhân
        if patient_age < 6:
            result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
        elif patient_age >= 80:
            result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
        else:
            result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

        # In phiếu khám
        print("\n=== PHIẾU KHÁM BỆNH ===")
        print("Họ và tên:", patient_name)
        print("Tuổi:", patient_age)
        print("Kết quả phân luồng:", result)