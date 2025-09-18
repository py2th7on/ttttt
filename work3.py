print("選擇轉換類型:length/temperature/weight")
option = (input("請輸入選項: "))
if option == "length":
    v1=float(input("輸入數值"))
    r1 = v1 * 0.621371
    print(v1,"公里 =", r1 ,"英里")
    r2 = v1 /0.621371
    print( v1 ,"英里=",r2,"公里 ")
elif option == "temperatur":
    v1=float(input("輸入數值"))
    r1 = (v1 * 9/5) + 32
    print(v1,"°C =", r1 ,"°F")
    r2 = (v1 - 32) * 5/9
    print( v1 ,"°F=",r2,"°C ")
elif option == "weight":
    v1=float(input("輸入數值"))
    r1 = v1 * 2.20462
    print(v1,"公斤=", r1 ,"磅")
    r2 = v1 / 2.20462
    print( v1 ,"磅=",r2,"公斤")
else:
    print("無效選項")
