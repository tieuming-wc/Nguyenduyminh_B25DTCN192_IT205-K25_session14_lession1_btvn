# Hàm tính tổng tiền đơn hàng
#def calculate_final_price(price, discount, shipping_fee):
    #total = price - (price * discount) + shipping_fee
    #print("Đã tính xong tổng tiền:", total)
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
#order_total = calculate_final_price(100000, 15000, 0.1)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
#final_payment = order_total + 5000

#print("Khách hàng cần thanh toán:", final_payment)



#15000 bị gán vào discount, còn 0.1 bị gán vào shipping_fee
# 100000 - (100000 * 15000) + 0.1 kq âm
#Dòng lệnh cố tình cộng số 5000 với none tạo ra lỗi không thể cộng hai kiểu dữ liệu khác nhau
#Biến mang giá trị None vì hàm không có lệnh return để xuất kết quả ra ngoài
#print chỉ hiển thị dữ liệu lên màn hình, return trả kết quả về để chương trình có thể lưu trữ và tiếp tục tính toán
#Cách sửa: Thay print(total) bằng return total trong hàm và truyền đúng thứ tự tham số khi gọi hàm
#sửa
# Hàm tính tổng tiền đơn hàng đã sửa lỗi
def calculate_final_price(price, discount, shipping_fee):
    # Tính toán tổng tiền
    total = price - (price * discount) + shipping_fee
    # Dùng return để trả về kết quả thay vì in ra trong hàm
    return total

# Đơn hàng mua áo thun: Giá 100000, giảm 10% (0.1), phí ship 15000
# Truyền đúng thứ tự tham số
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói
final_payment = order_total + 5000

# In kết quả cuối cùng theo yêu cầu
print(f"Khách hàng cần thanh toán: {final_payment}")