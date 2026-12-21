shop_list = []
print("""####### SHOPPING LIST #######
      1.Amount of Money
      2.Add Shopping
      3.View List
      4.Exit""")
user = int(input("Choose a category: "))

while True:
    if user == 1:
        money = input("Amount of Money: ")
        shop_list.append(money)
        break

    elif user == 2:
        shop = input("Enter Shoping: ")
        shop_list.append(shop)

    elif user == 3:
        print(shop_list)

    else:
        break
