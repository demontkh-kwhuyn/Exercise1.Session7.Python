student_name ="  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# student_name.strip()
# student_name.title()

# student_code.strip()
# student_code.upper()

# email.strip()
# email.lower()

# print("Ho ten:", student_name)
# print("Mã học vien:", student_code)
# print("Email:", email)
# Phân tích lỗi
'''
Do tính bất biến của chuỗi nên phương thức .strip()
    ko thể nhảy vào bộ nhớ để xóa khoảng trắng của chuỗi gốc student_name
    thay vào đó nó tạo ra và trả về một chuỗi mới đã được cắt ktrang
    vì lập trình viên k gán chuỗi mới vào đâu cả nên nó lập tức bị hủy bỏ, biến students_name vẫn giữ nguyên gtri

Tương tự như trên, .title() chỉ trả về một chuỗi mới đã viết hoa chữ cái đầu. 
    Hơn nữa, ở dòng trước đó, student_name.strip() không được gán lại,
    nên chuỗi đầu vào của .title() vẫn là chuỗi nguyên bản ban đầu (vẫn còn nguyên khoảng trắng ở hai đầu).

Phương thức .upper() trả về một bản sao chữ hoa của chuỗi nhưng không làm thay đổi biến student_code gốc vì không có phép gán student_code = student_code.upper().

Tương tự, phương thức .lower() tạo ra một chuỗi mới viết thường toàn bộ, nhưng giá trị lưu trong biến email vẫn là chuỗi cũ do thiếu bước gán lại giá trị.

Để các phương thức này có hiệu lực, chúng ta bắt buộc phải gán ngược lại kết quả vào chính biến đó (hoặc một biến mới).

Đồng thời, chúng ta có thể áp dụng kỹ thuật Chain Method (gọi liên tiếp các phương thức) như .strip().title() để xử lý chuỗi gọn gàng hơn trong một dòng lệnh.
'''
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ và tên: ",student_name)
print("Mã học viên: ",student_code)
print("Email: ",email)