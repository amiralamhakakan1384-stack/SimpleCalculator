print("ماشین حساب ساده")

print("1) جمع")
print("2) تفریق")
print("3) ضرب")
print("4) تقسیم")
print("5) توان")
print("6) باقیمانده")

op = int(input("عملیات مورد نظر را انتخاب کنید: "))

num1 = float(input("عدد اول را وارد کنید: "))
num2 = float(input("عدد دوم را وارد کنید: "))

if op == 1:
    print("نتیجه:", num1 + num2)

elif op == 2:
    print("نتیجه:", num1 - num2)

elif op == 3:
    print("نتیجه:", num1 * num2)

elif op == 4:
    if num2 == 0:
        print("تقسیم بر صفر امکان پذیر نیست")
    else:
        print("نتیجه:", num1 / num2)

elif op == 5:
    print("نتیجه:", num1 ** num2)

elif op == 6:
    print("نتیجه:", num1 % num2)

else:
    print("انتخاب اشتباه است")