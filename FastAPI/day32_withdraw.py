data = [{"name": "张飞", "money": 1000}, {"name": "关羽", "money": 300}]


def withdraw(target_name, amount):
    for i in data:
        if i["name"] == target_name:
            if i["money"] >= amount:
                i["money"] = i["money"] - amount
                print(f"{i['name']} 扣款 {amount}，剩余 {i['money']}")
            else:
                print(f"{i['name']}余额不足")


withdraw("张飞", 200)
withdraw("关羽", 500)
