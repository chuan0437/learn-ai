# 这是一个示例 Python 脚本。
from email import message
from itertools import count
from operator import truediv
from unittest import case

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
#
#
# def print_hi(name):
#     # # 在下面的代码行中使用断点来调试脚本。
#     # print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
#     #
#
# # 按装订区域中的绿色按钮以运行脚本。
# if __name__ == '__main__':
#     print_hi('PyCharm')
#
# # 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
#
# num=1234
# print(num )
# a=10
# b=20
# c=a
# a=b
# b=c
# print(a,b)
# a=70
# b=90
# c=a
# a=b
# b=c
# score=int(input("Enter your score: "))
# else:
#     print("我就回家种地")
# score=670
# # if score>700:
# #     print("我就去清华念书")
# year=input("enter year")
# if year%100!=0 and year%4==0:
#     print("是闰年")
# else:
# #     year%400==0
# #     print("是平年")
# age=int(input("输入你的年龄"))
# if age>=18:
#     print("你已经成年了")
# else:
#     print("你还未成年")
# num=int(input("enter the number"))
# if num>0:
#     print("是正数")
# if num==0:
#     print("是0")
# else:
# #     print("是负数")
# num=int(input("enter the number"))
# if num>0:
#     print("是正数")
# elif num<0:
#     print("是负数")
# else:
#     print("是0")
# a=input("请输入你的账号")
# b=input("请输入你的密码")
#
# if a=="admin" and b=="666888"or a=="zhangsan" and b=="1234" or a=="lisi" and b=="1234":
#     print("恭喜你，成功登录")
# else:
#     print("登录失败，请重新再试")
#
# score=input("请输入你的分数")
# if score>="85":
#     print("优秀")
# elif score>"60" and score<="85":
#     print("及格")
# else:
#     print("不及格")
# money=float(input("输入你所花费的金额"))
# if money>=500:
#     print(f"你的金额满足打八折的要求,只要支付{money*0.8}元")
# elif money>=300 and money<500:
#     print(f"你的金额满足打九折的要求,只要支付{money * 0.9}元")
# else:
#     print(f"没有折扣，你要支付的金额是{money}")
# e=float(input("输入你这个月的用电量"))
# if e<2880:
#     print(f"你这个月的电费是{e*0.4883}元")
# elif e>=2880 and e<=4800:
#     print(f"你这个月的电费是{e*0.5383}元")
# else:
#     print(f"你这个月的电费是{e*0.7883}元")
# i=0
# while i<10:
#     print("Hello World")
#     i=i+1
# else:
# #     print("Goodbye")
# total=0
# i=1
# while i<=100:
#     if i%2==0:
#         total=total+i
#     i=i+1
# # print(total)
# total=0
# for s in range(100,501) :
#     if s % 3 == 0:
#         total += s
# print("100到300之间所有3的倍数的和:",total)
# m=int(input("输入长方形长度:"))
# n=int(input("输入长方形宽度:"))
# for j in range(n):
#     for i in range(m):
#         print("*",end=" ")
# #     print()
# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{i}*{j} = {i*j}",end=" ")
#     print()
# while True:
#     name=input("Please enter your name: ")
#     password=input("Please enter your password: ")
#     if name == "" or password == "":
#         print("Please enter your name and password again")
#         continue
#     if name=="admin" and password=="666888":
#         print("Welcome admin")
#         break
#     elif name == "zhangsan" and password == "1234":
#         print("Welcome admin")
#         break
#     elif name == "lisi" and password == "152684":
# #         print("Welcome admin")
# #         break
# #     else:
# #         print("用户密码错误，请重新输入")
# c=0
# while c<5:
#     name=input("请输入你的账号")
#     password=input("请输入你的密码")
#     if name=="admin" and password=="666888":
#         print("恭喜你成功登录")
#         break
#     elif name=="zhangsan" and password=="1234":
#         print("恭喜你，登录成功")
#         break
#     elif name=="taoge" and password=="888666":
#         print("恭喜你，登录成功")
#         break
#     else:
#         print("账户或者密码错误请重新输入")
#         c+=1
#     if c==5:
# #         print("已经错误五次，不能再操作")
# import random
# random_number = random.randint(1, 100)
# while True:
#     num = int(input("请输入一个数字"))
#     if num>random_number :
#         print("猜大了")
#     elif num<random_number:
#         print("猜小了")
#     else:
#         print("猜对了")
#         print("随机生成的数字是", random_number)
# #         break
# total=0
# for i in range(1,1000,5):
#     total+=i
# print(total)
# list=[1,2,34,4,5,6,7,8]
# print(type(list))
# print(list)
# print(list[-5])
# list[5]="123"
# print(list)
# del list[0]
# print(list)
# for item in list:
# #     print(item)
# print("我的第一次自主提交")
# print("提交人：川")
# num_list=[]
# for i in range(1,21):
#     num_list.append(i**2)
# print(num_list)
# num_list={i**2 for i in range(1,21)}
# print(num_list)
# list1=["m","a","v"]
# list2=["x","c","z"]
# list3=["q","w","e"]
# new_list=sorted(set(list1+list2+list3))
# print(new_list)
# list1=[11,2,31,4,-5,15,17,-28,49,10,-11,16,54,-14,36,-16,87,-39]
# new_list=[]
# for i in list1:
#     if i>0:
#         new_list.append(i)
# # print(new_list)
# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
#          21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
# new_list=[]
# for i in list1:
#     if i%3==0 or i%5==0:
#         new_list.append(i**2)
# # print(new_list)
# s="Hello-World-mydear"
# index=s.find("H")
# print(index)
# c=s.count("H")
# print(c)
# su=s.upper()
# print(su)
# cu=s.lower()
# print(cu)
# v=s.split()
# print(v)
# sr=s.replace("llo","eet")
# print(sr)
# print(s.startswith("eet"))
# print(s.endswith("eet"))
# # print(s)
# ad=input("请输入你的邮箱:")
# if ad.count("@")>=1 and ad.count(".")>=1:
#     print("输入格式正确")
# else:
# #     print("输入格式错误")
# ad=input("请输入你的邮箱:")
# if ad.count("@")==1 and (".") in ad:
# #     print("输入格式正确")
# # else:
#     print("输入格式错误")
# t1=(28,12,45,67,31,4,5,6,5,332)
# t2=[1,2,3,4,5,6,7,7,7,8]
# print(t1)
# print(type(t1))
# print(type(t2))
# print(t1[-3])
# print(t2[-3])
# print(t1[0:4:1])
# print(t1.count(12))
# print(t1.index(45))
# t3=(12,)
# print(type(t3))
# print(t3[:])
# t1=(2,1,3,4,5)
# t2=12,13,45,677,88,64,4
# print(t1,t2)
# a,b,c,d,e=t1
# print(a,b,c,d,e)
# q,*w,e=t1
# print(*w)
# print(q,e)
# *th,last2,last1=t2
# print(*th)
# print(last2)
# print(last1)
# a=10
# b=20
# a,b=b,a
# # t1=(a,b)
# # print(t1)
# a=100
# b=200
# # # c=300
# # # a,b,c=c,a,b
# # # print(a,b,c)
# dict={"zhangsan":670,"lisi":540}
# print(dict)
# print(type(dict))
# dict["zhangsan"]=890
# print(dict)
# dict["wangwu"]=908
# print(dict)
# del dict["wangwu"]
# print(dict)
# print(dict["zhangsan"])
# print(dict.keys())
# print(dict.values())
# print(dict.items())
# # s=dict.pop("zhangsan")
# # print(s)
# # print(dict)
# # for i in dict.keys():
# #     print(f"{i}:{dict[i]}")
# # for k,v in dict.items():
# #     print(f"{k}:{v}")
# shopping_cart={}
# print("欢迎使用购物车系统")
# menu="""""
# ######################购物车系统##############
# #                    1添加购物车             #
# #                    2修改购物车             #
# #                    3删除购物车             #
# #                    4查询购物车             #
# #                    5退出购物车             #
# #############################################
# """
# while True:
#     print(menu)
#     choice=input("请选择你的操作(1-5):")
#     match choice:
#         case "1":
#             name=input("请输入商品名称")
#             price=float(input("请输入商品价格"))
#             num=int(input("请输入商品数量"))
#             if name in shopping_cart:
#             print("商品已经存在，请重新选择")
#             else:
#                 shopping_cart[name]= {"price":price,"num":num}
#                 print("商品添加完毕")
#         case "2":
#             name = input("请输入修改商品名称")
#             price = float(input("请输入商品价格"))
#             num = int(input("请输入最新商品数量"))
#             if name not in shopping_cart:
#                 print("商品不存在，请重新选择")
#             else:
#                 shopping_cart[name] = {"price": price, "num": num}
#                 print("商品修改完毕")
#         case "3":
#             name = input("请输入删除商品名称")
#             if name in shopping_cart:
#                 del shopping_cart[name]
#                 print("商品删除完毕")
#             else:
#                 print("改商品不存在，请重新输入")
#         case "4":
#         for name in shopping_cart.keys():
#             shopping_cart[name] = shopping_cart[name]
# #             print(f"商品名称{name},商品价格{price},商品数量{num}")
# #     case "5":
# #         print("byebye")
# #         break
# #     case _:
# #         print("非法操作不支持！")
# shopping_cart = {}
#
# menu = """
# ######################购物车系统##############
# #                    1添加购物车             #
# #                    2修改购物车             #
# #                    3删除购物车             #
# #                    4查询购物车             #
# #                    5退出购物车             #
# #############################################
# """
#
# print("欢迎使用购物车系统")
#
# while True:
#     print(menu)
#     choice = input("请选择你的操作(1-5):")
#
#     match choice:
#         case "1":
#             name = input("请输入商品名称")
#             price = float(input("请输入商品价格"))
#             num = int(input("请输入商品数量"))
#             if name in shopping_cart:
#                 print("商品已经存在，请重新选择")
#             else:
#                 shopping_cart[name] = {"price": price, "num": num}
#                 print("商品添加完毕")
#
#         case "2":
#             name = input("请输入修改商品名称")
#             price = float(input("请输入商品价格"))
#             num = int(input("请输入最新商品数量"))
#             if name not in shopping_cart:
#                 print("商品不存在，请重新选择")
#                 continue
#             else:
#                 shopping_cart[name] = {"price": price, "num": num}
#                 print("商品修改完毕")
#
#         case "3":
#             name = input("请输入删除商品名称")
#             if name in shopping_cart:
#                 del shopping_cart[name]
#                 print("商品删除完毕")
#             else:
#                 print("该商品不存在，请重新输入")
#
#         case "4":
#             if not shopping_cart:
#                 print("购物车是空的")
#             else:
#                 for name, info in shopping_cart.items():
#                     print(f"商品名称{name}，商品价格{info['price']}，"
#                           f"商品数量{info['num']}")
#
#         case "5":
#             print("byebye")
#             break
#
# #         case _:
# #             print("非法操作不支持！")
# stu_system={}
# menu="""
# #1:添加学生信息#
# #2:修改学生信息#
# #3:删除学生信息#
# #4:查询学生信息#
# #5:列出所有学生#
# #6:统计成绩#
# #7:退出系统#
# """
# print("欢迎使用学生系统")
# while True:
#     print(menu)
#     choice=("请选择你的操作1-7")
#     match choice:
#         case "1":
#           name = input("请输入学生姓名")
#           cn_grade = float(input("请输入语文成绩"))
#           ma_grade = float(input("请输入数学成绩"))
#           eng_grade = float(input("请输入英语成绩"))
#           if name in stu_system:
#             print("学生已添加，不能重复添加")
#           else:
#             stu_system[name] = cn_grade, ma_grade, eng_grade
#             print("恭喜你，录入成功")
#         case "2":
#             cn_grade = float(input("请输入语文成绩"))
#             ma_grade = float(input("请输入数学成绩"))
#             eng_grade = float(input("请输入英语成绩"))
#             if name in stu_system:
#               stu_system[name]=cn_grade, ma_grade, eng_grade
#
#
#             print("学生不存在，请重新输入")
#         case "3":
#             name=input("请输入你要删除的学生姓名")
#             if name in stu_system:
#                 del stu_system[name]
#             else:
#                 print("该学生不存在,请重新输入")
#                 continue
#         case "4":
#             name = input("请输入你要查询的学生姓名")
#             if name in stu_system:
#                 g = stu_system[name]
#                 print(f"{name}：语文{g[0]}，数学{g[1]}，英语{g[2]}，总分{sum(g)}")
#             else:
#                 print("该学生不存在，请重新输入")
#         case "5":
#             if not stu_system:
#                 print("暂无学生信息")
#             else:
#                 for name, g in stu_system.items():
#                     print(f"{name}：语文{g[0]}，数学{g[1]}，英语{g[2]}，总分{sum(g)}")
#         case "6":
#             if not stu_system:
#                 print("暂无学生信息，无法统计")
#             else:
#                 n = len(stu_system)
#                 print(f"学生人数：{n}")
#                 print(f"语文平均分：{sum(g[0] for g in stu_system.values()) / n:.2f}")
#                 print(f"数学平均分：{sum(g[1] for g in stu_system.values()) / n:.2f}")
#                 print(f"英语平均分：{sum(g[2] for g in stu_system.values()) / n:.2f}")
# #
# #         case "7":
# #             print("退出系统，再见")
# #             break
# #
# #         case _:
# #             print("非法操作，请重新输入")
# stu_system = {}
#
# menu = """
# #1:添加学生信息#
# #2:修改学生信息#
# #3:删除学生信息#
# #4:查询学生信息#
# #5:列出所有学生#
# #6:统计成绩#
# #7:退出系统#
# """
#
# print("欢迎使用学生系统")
#
# while True:
#     print(menu)
#     choice = input("请选择你的操作(1-7)：")
#
#     match choice:
#         case "1":
#             name = input("请输入学生姓名：")
#             if name in stu_system:
#                 print("该学生已存在，不能重复添加")
#                 continue
#             cn_grade = float(input("请输入语文成绩："))
#             ma_grade = float(input("请输入数学成绩："))
#             eng_grade = float(input("请输入英语成绩："))
#             stu_system[name] = [cn_grade, ma_grade, eng_grade]
#             print("恭喜你，录入成功")
#
#         case "2":
#             name = input("请输入要修改的学生姓名：")
#             if name not in stu_system:
#                 print("该学生不存在，请重新输入")
#                 continue
#             cn_grade = float(input("请输入修改后的语文成绩："))
#             ma_grade = float(input("请输入修改后的数学成绩："))
#             eng_grade = float(input("请输入修改后的英语成绩："))
#             stu_system[name] = [cn_grade, ma_grade, eng_grade]
#             print("修改成功")
#
#         case "3":
#             name = input("请输入要删除的学生姓名：")
#             if name in stu_system:
#                 del stu_system[name]
#                 print("删除成功")
#             else:
#                 print("该学生不存在，请重新输入")
#
#         case "4":
#             name = input("请输入要查询的学生姓名：")
#             if name in stu_system:
#                 g = stu_system[name]
#                 print(f"{name}：语文{g[0]:g}，数学{g[1]:g}，英语{g[2]:g}，总分{sum(g):g}")
#             else:
#                 print("该学生不存在，请重新输入")
#
#         case "5":
#             if not stu_system:
#                 print("暂无学生信息")
#             else:
#                 for name, g in stu_system.items():
#                     print(f"{name}：语文{g[0]:g}，数学{g[1]:g}，英语{g[2]:g}，总分{sum(g):g}")
#
#         case "6":
#             if not stu_system:
#                 print("暂无学生信息，无法统计")
#             else:
#                 n = len(stu_system)
#                 print(f"学生人数：{n}")
#                 print(f"语文平均分：{sum(g[0] for g in stu_system.values()) / n:.2f}")
#                 print(f"数学平均分：{sum(g[1] for g in stu_system.values()) / n:.2f}")
#                 print(f"英语平均分：{sum(g[2] for g in stu_system.values()) / n:.2f}")
#                 best = max(stu_system.items(), key=lambda kv: sum(kv[1]))
#                 print(f"总分最高：{best[0]}，共 {sum(best[1]):g} 分")
#
#         case "7":
#             print("退出系统，再见")
#             break
#
#         case _:
#             print("非法操作，请重新输入")




