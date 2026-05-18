# input: string: name,mã bệnh án , khoa 
# giải pháp :gán các biến cho các input và có kiểu dữ liệu string

#code
name = input("Nhập tên bệnh nhân: ")
code = input("Nhập mã bệnh nhân: ")
examination_department = input("Nhập khoa khám chỉ định: ")

print(f'Bệnh nhân: {name}');
print(f'Mã bệnh án: {code}');
print(f'Chuyển tới: {examination_department}')