input_unit_price = int(input("Nhap don gia cho mot san pham: "))
input_quantity = int(input("Nhap so luong cho san pham: "))

total_price = input_unit_price * input_quantity
if total_price >= 1000000:
    discount = total_price * 0.1
    amount_reduced = total_price - discount
    print("Ban phai thanh toan tong so tien la: ", int(amount_reduced))
else:
    print("Ban phai thanh toan tong so tien la: ", int(total_price))