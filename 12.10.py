cart = {}

while True:
    print("\n1添加  2修改  3删除  4查看  5退出")
    choice = input("请选择操作(1-5): ")

    if choice == "1":
        name = input("商品名称: ")
        if name in cart:
            print("商品已存在")
        else:
            price = float(input("价格: "))
            num = int(input("数量: "))
            cart[name] = {"price": price, "num": num}
            print("添加成功")

    elif choice == "2":
        name = input("要修改的商品: ")
        if name not in cart:
            print("商品不存在")
        else:
            cart[name]["price"] = float(input("新价格: "))
            cart[name]["num"] = int(input("新数量: "))
            print("修改成功")

    elif choice == "3":
        name = input("要删除的商品: ")
        if name in cart:
            del cart[name]
            print("删除成功")
        else:
            print("商品不存在")

    elif choice == "4":
        if not cart:
            print("购物车是空的")
        else:
            for name, info in cart.items():
                print(f"{name}  单价{info['price']}  数量{info['num']}  小计{info['price'] * info['num']}")

    elif choice == "5":
        print("再见")
        break

    else:
        print("非法输入，请输入 1-5")
