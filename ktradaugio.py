# Câu 1
price = int(input('Nhập đơn giá của sản phẩm: '))
quantity = int(input('Nhập số lượng của sản phẩm: '))

total_price = price * quantity

if total_price >= 1000000:
    total_price = total_price * 0.9
else:
    total_price = total_price

print(f'Số tiền bạn phải trả là: {total_price}')

# Câu 2
password = 123456
count = 0

while True:
    input_password = int(input('Mời nhập mật khẩu: '))

    if count == 2:
        print('Tài khoản đã bị khoá!')
        break

    if input_password != password:
        count += 1
        print('Mật khẩu sai, vui lòng nhập lại!')
        
    elif input_password == password:
        print('Đăng nhập thành công!')
        break

# Câu 3
box_count = int(input('Nhập số thùng hàng: '))
total_product = 0

for box in range(1, box_count + 1):
    print(f'Thùng số {box}')

