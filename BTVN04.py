print("=== HỆ THỐNG SÀNG LỌC ĐIỀU KIỆN PHẪU THUẬT ===")

age = int(input("Nhập tuổi bệnh nhân (Age): "))
bp = int(input("Nhập huyết áp tâm thu (Systolic BP - mmHg): "))
sugar = int(input("Nhập đường huyết (Blood Sugar - mg/dL): "))

print("-" * 45)


if age < 0 or bp < 0 or sugar < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (Chỉ số không được âm)!")
    print("Chương trình kết thúc.")

else:

   
    co_loi_y_khoa = False
    
    print("KẾT QUẢ ĐÁNH GIÁ TIỀN PHẪU:")
    
    if age >= 75:
        print("- TỪ CHỐI: Tuổi vượt quá giới hạn cho phép (phải dưới 75 tuổi).")
        co_loi_y_khoa = True
        

    if bp < 90 or bp > 140:
        print("- TỪ CHỐI: Huyết áp tâm thu nguy hiểm (phải trong khoảng 90 - 140 mmHg).")
        co_loi_y_khoa = True
        
    
    if sugar >= 150:
        print("- TỪ CHỐI: Đường huyết quá cao (phải dưới 150 mg/dL).")
        co_loi_y_khoa = True

    print("-" * 45)
    
 
    if co_loi_y_khoa == True:
        print("=> KẾT LUẬN: TỪ CHỐI PHẪU THUẬT.")
    else:
        print("=> KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT.")