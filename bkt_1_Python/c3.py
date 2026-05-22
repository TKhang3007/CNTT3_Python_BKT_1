total_number_of_products = 0
number_of_valid_packages = 0

while True:
    input_number_product = int(input("Nhap so luong cua tung thung: "))
    
    if input_number_product < 0:
        print("so luong khong hop le")
        continue
    elif input_number_product == 0:
        number_of_valid_packages += 1
        break
    else:
        total_number_of_products += input_number_product

print(f"Tong so thung hop le da dem: {number_of_valid_packages}")
print(f"Tong so luong san pham thu duoc: {total_number_of_products}")