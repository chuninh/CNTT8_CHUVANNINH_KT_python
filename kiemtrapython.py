# câu 1 :
price = int (input("nhập giá tiền của sản phẩm :"))
quantity = int(input("nhập số lượng sản phẩm "))
total = price * quantity 
if total >1000000 :
    total = total * 0.9 
    print(f"số tiền khách phải trả là {total}")
else :
     print(f"số tiền khách phải trả là {total}")


# câu 2 :
pass_word = "123456"

count = 0 

while count != 3 :
    pass_word_my = input("vui lòng nhập mật khẩu của bạn :")
    if pass_word_my == pass_word:
        print("đăng nhập thành công ")
        break
    else :
        print("mật khẩu sai .vui lòng nhập lại ")
        count += 1
        if count == 3:
            print("tài khoản đã bị khóa ")

# câu 3 :

number_of_cartons =0
total_quantity_good =0 
while True :
    quantity_good= int(input("nhập số lượng sản phẩm :"))
    if quantity_good >0 :
        number_of_cartons += 1
        total_quantity_good = total_quantity_good + quantity_good
    elif quantity_good < 0:
        print("số lượng ko hợp lệ ,bỏ qua thùng này ")
        continue
    else :
        break

print(f"tổng số thùng hàng đã đếm là {number_of_cartons}")
print(f"tổng số lượng sản phẩm thu được là : {total_quantity_good}")

