# input: nhập vào mã ainh viêwn cần cập nhật deiemr , 
# các tên hàm bao gồm : 
# generate_report(records),display_grades(records),update_student_score(),find_valedictorian(records)
# output: danh sách học sinh , thông báo cập nhật , và thông báo khki gặp lỗi , báo cáo thống kê đỗ trượt ,hiển thị sinh viên thủ khoa 
# Luồng thực hiện : Chức năng 1 : hiển thị đanh sách sinh viên duyệt qua dùng vòng for duyệt qua list rồi dùng f string để in ra theo đúng định dạng 
# chức năng 2  cho người dùng nhập vào mã sinh viên , chuẩn hóa mã sinh viên , sau đó dùng for để duyệt qua danh sách , lập điều kiện kiểm tra xem ãm sinh vien có tồn tại hay không 
# nếu tìm thấy cho phép cậu nhật thông tin điểm số và in thông báo ,nếu không tìm thấy thông báo không tìm thấy và thoát chức năng 
# chức năng 3: thống kê số học sinh đỗ và trượt ban đầu đi lấy ra điểm số của các sinh viên , sau đó tính thổng điểm và so sánh , thiết lập thêm 2 biến để lưu trữ số học sinh đỗ và trươt, tính toán % đỗ trượt trên tổng thể số hsinh 
# chức năng 4: tìm ta sinh viên có điểm trung bình môn cao nhất , duyệt qua list sinh viên sau đó đi tính tổng trung bình của từng sinh viên , so sánh điểm trung bình môn và đưa ra sinh viên cao nhất .
# chức năng 5: thiats chuonghew tình 
import math


student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def display_grades(records):
    for i, value in enumerate(records):
        average_score = (value['math'] + value['physics'] + value['chemistry'])/3
        if average_score >=8.0:
            rank = "Giỏi"
        elif average_score >= 6.5:
            rank = "Khá"
        elif average_score >=5:
            rank = "Truneg bình"
        else:
            rank = "Yếu"
        print(f"{i + 1} [{value['student_id'] :<5}] {value['name'] :<20} | Toán: {value['math']:<5} | Lý: {value['physics'] :<5} | Hóa: {value['chemistry'] :<5}  | ĐTB:{round(average_score,2)}-{rank}")
def update_student_score(records):
    while True:
        check_id = False
        input_id = input("Nhập mã sinh viên: ").strip().upper()
        if not input_id:
            print("Mã không hợp lệ")
            continue
        for i,value in enumerate(records):
            if input_id == value['student_id']:
                check_id = True
                break
        if check_id:
            while True:
                choice_score = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa , 4-Thoát): ")
                if not choice_score.isdigit():
                    print("Lựa chọn không hợp lệ")
                    continue
                choice_score = int(choice_score)
                match choice_score:
                    case 1:
                        input_score = float(input("Nhập điểm Toán: "))
                        records[i]['math'] = input_score
                    case 2:
                        input_score = float(input("Nhập điểm Lý: "))
                        records[i]['physics'] = input_score
                    case 3:
                        input_score = float(input("Nhập điểm Hóa: "))
                        records[i]['chemistry'] = input_score
                    case 4:
                        print("Thoát chức năng nhập điểm")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ")
def generate_report(records):
    count_pass = 0
    count_fail = 0
    for value in records:
        average_score = (value['math'] + value['physics'] + value['chemistry'])/3
        if average_score >= 5.0:
            count_pass += 1
        else: 
            count_fail += 1
    print(F"""
--- BÁO CÁO HỌC VỤ --- 
Tổng số học sinh : {len(records)} học sinh
Số lượng qua môn (ĐTB >= 5.0): {count_pass} sinh viên (Chiếm {round((count_pass/(count_pass + count_fail))*100,2)}%)
Số lượng trượt (ĐTB < 5.0): {count_fail} sinh viên (Chiếm {round((count_fail/(count_pass + count_fail))*100,2)}%)
""")
def find_valedictorian(records):
    max_average = (records[0]['math'] + records[0]['physics'] + records[0]['chemistry']) / 3
    top_student = records[0]
    for value in records:
        average_score = (value['math'] + value['physics'] + value['chemistry'])/3
        if max_average < average_score:
            max_average = average_score
            top_student = value
    print(f"""
--- Vinh danh thủ khoa ---
    Sinh viên : {value['name']} (Mã: {value['student_id']}) 
    Điểm trung bình : {round(max_average,2)}
    Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!
""")

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================

''')

    choice = input("Chọn chức năng (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    match choice:
        case 1 :
            display_grades(student_records)
        case 2:
            update_student_score(student_records)
        case 3:
            generate_report(student_records)
        case 4:
            find_valedictorian(student_records)
        case 5:
            print('Cảm ơn bạn đã sử dụng hệ thống!')
            break
        case _ :
            print("Lựa chọn không hợp lệ, vui lòng chọn lại ")