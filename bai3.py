# input : tên bệnh nhân(str) và tuổi bệnh nhân(int)
# output : hiển thị thông báo 
# đề xuất giải pháp : kiểm tra trường hợp lỗi -> sau đó mới kiểm tra những trường hợp còn lại
# pseudocode : 
# cho người dùng nhập tên và tuổi của bệnh nhân
# kiểm tra trường hợp lỗi : tên trống hoặc tuổi âm hoặc tuổi vượt quá 150 -> thông báo lỗi 
# kiểm tra tiếp từng trường hợp trong đầu bài 
# nếu tuổi từ 80 trở lên -> thông báo 'ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.'
# nếu tuổi từ 6 đến 79 -> thông báo 'KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.'
# trường hợp còn lại -> thông báo 'ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.'

# code python hoàn chỉnh
patient_name = input('Enter patient name : ')
patient_age = int(input('Enter patient age : '))

if patient_name == '' or (patient_age < 0 or patient_age > 150):
    print('LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!')
elif patient_age >= 80:
    print('ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.')
elif patient_age >= 6 and patient_age < 80:
    print('KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.')
else:
    print('ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.')