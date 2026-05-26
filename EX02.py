# Nguyên nhân: 
#     - Chỉ có if mà thiếu else để xử lý trường hợp đúng nên code vẫn chạy tiếp ngay cả khi điều kiện lỗi
#     - Không dùng else để bỏ qua phần tính bonus nên gửi email với 0 VND dù đã cảnh báo không thưởng
#     - Logic không rõ ràng thiếu structure if-else nên người đọc không biết ý định của code

# Giải pháp: Dùng if-else để tách 2 trường hợp, khi working_days=0: gửi email cảnh báo 0 VND không thưởng

print("---- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ----")

for employee_number in range(1, 4):
    print(f"---- Đang xử lý nhân viên số {employee_number} ----")
    
# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))  
# Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print(f"-> Đã gửi Email: Chúc mừng nhân được {bonus_amount} VND tiền thưởng!")
    
print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")
