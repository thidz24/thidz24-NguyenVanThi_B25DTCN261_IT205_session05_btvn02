branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

total_students = 0

for branch in range (1, branch_count+1):
    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count+1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên")

# Chi nhánh 1 hiển thị đúng 83 vì total_students bắt đầu từ 0, cộng dồn đúng 83.
# Chi nhánh 2 hiển thị 143 thay vì 60 vì total_students không được reset về 0 trước khi vào chi nhánh 2, nên 60 bị cộng thêm vào 83 còn tồn đọng từ chi nhánh 1.
# Sửa code
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))


for branch in range (1, branch_count+1):
    print(f"\nChi nhánh {branch}")
    total_students = 0

    for classroom in range(1, class_count+1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên")