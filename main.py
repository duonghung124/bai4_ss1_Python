# input kiểu dữ liệu float, nhịp tim là int
# output kiểu dữ liệu float, int

department = input('Nhập mã bệnh nhân: ');
bodytemperature = float(input('nhập nhiệt độ cơ thể: '));
heartrate = int(input('nhập nhịp tim: '));
print('---KẾT QUẢ CHUẨN HÓA DỮ LIỆU---');
print('mã bệnh nhân:',department);
print('nhiệt độ cơ thể:',bodytemperature);
print('kiểu hệ thống ghi nhận:',type(bodytemperature));
print('nhịp tim:',heartrate);
print('kiểu dữ liệu hệ thống ghi nhận:',type(heartrate));
print('-----------------------------------');
print('thông báo:Dữ liệu hợp lệ.Màn hình Monitor đã sẵn sàng kết nối!');
