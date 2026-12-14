# 商品数据：列表里装字典
products = [
    {"name": "键盘", "stock": 15},
    {"name": "鼠标", "stock": 0},
    {"name": "显示器", "stock": 5},
]


def sell_product(product_name, buy_count):
    for product in products:
        if product["name"] == product_name:
            if product["stock"] >= buy_count:
                product["stock"] = product["stock"] - buy_count
                return {
                    "status": "success",
                    "message": f"{product['name']} 卖出 {buy_count} 件，剩余 {product['stock']} 件",
                }
            else:
                return {
                    "status": "error",
                    "message": f"{product_name} 库存不足，当前只有 {product['stock']} 件",
                }
    return {"status": "error", "message": "查无此商品"}


print(sell_product("键盘", 3))
print(sell_product("鼠标", 1))
print(sell_product("显卡", 1))

# 再卖一次键盘，验证库存真的被扣了
print(sell_product("键盘", 2))
