#存在多个判断条件式if和逻辑运算符的情况
price=int(input("输入商品的单价:"))

if(100 <= price <= 500) or (price % 100 == 0):
    print("该商品有打折优惠")
else:
    print("该商品没有优惠")
