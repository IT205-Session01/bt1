#Chương trình không bị crash nhưng dữ liệu in ra sai vì gọi sai biến
#Mã nguồn sửa lại để chương trình chạy đúng, thông tin in ra khớp chính xác với dữ liệu đã nhập
print(' --- HỆ THỐNG TIẾP NHÂN BỆNH NHÂN --- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');

print(' --- PHIẾU KHÁM BỆNH --- ');
print('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print('Triệu chứng:', symptom);