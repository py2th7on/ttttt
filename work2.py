print("選擇轉換類型:")
print("1: 公里 -> 英里")
print("2: 英里 -> 公里")
print("3: 攝氏 -> 華氏")
print("4: 華氏 -> 攝氏")
print("5: 公斤 -> 磅")
print("6: 磅 -> 公斤")
option = int(input("請輸入選項(1-6): "))

if option == 1:
    value=float(input("請輸入數值"))
    result = value * 0.621371
    print("結果: ",result,"英里")
elif option == 2:
    value=float(input("請輸入數值"))
    result = value / 0.621371
    print("結果: ",result," 公里")
elif option == 3:
    value=float(input("請輸入數值"))
    result = (value * 9/5) + 32
    print("結果:", result, "°F")
elif option == 4:
    value=float(input("請輸入數值"))
    result = (value - 32) * 5/9
    print("結果: ",result, "°C")
elif option == 5:
    value=float(input("請輸入數值"))
    result = value * 2.20462
    print("結果:",result,"磅")
elif option == 6:
    value=float(input("請輸入數值"))
    result = value / 2.20462
    print("結果:" ,result,"公斤")
else:
    print("無效選項，請輸入 1-6。")
