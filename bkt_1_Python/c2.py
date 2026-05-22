count = 0

while True:
    input_pass_word = input("Moi ban nhap mat khau: ")
    if input_pass_word == "123456":
        print("Dang nhap thanh cong")
        break
    else:
        print("Mat khau sai, vui long nhap lai")
        count += 1
        if count == 3:
            print("Tai khoan da bi khoa")
            break
        