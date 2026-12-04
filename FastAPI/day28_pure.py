# 1. 这是一份原始脏数据（列表里面装字典）
file = [
    {"user": "张飞", "amount": 150, "status": "已付款"},
    {"user": "关羽", "amount": 80, "status": "未付款"},
    {"user": "赵云", "amount": 200, "status": "已付款"},
    {"user": "马超", "amount": "错误数据", "status": "已付款"},  # 脏数据
    {"user": "黄忠", "amount": 50, "status": "已付款"},
]

# 2. 准备一个干净的列表和总金额计数器
clean_file = []
total = 0

print("--- 开始清洗数据 ---")

for ding_dan in file:

    # 4. 用 try...except 抓出那些报错的脏数据（Day 8 学的）
    try:
        # 只要状态是"已付款"的，我们才处理
        if ding_dan["status"] == "已付款":

            # 尝试把金额转成数字，如果遇到字符串会报错，直接跳到 except
            jin_e = int(ding_dan["amount"])

            # 只有大于0的金额才是正常的
            if jin_e > 0:
                total = total + jin_e  # 累加总金额
                clean_file.append(ding_dan)  # 塞进干净数据里
                print(f"成功处理用户：{ding_dan['user']}，金额：{jin_e}元")

    except Exception as e:
        print(f"⚠️ 发现脏数据，已丢弃！用户：{ding_dan.get('user', '未知')}")

# 5. 输出最终结果
print("\n--- 清洗完成 ---")
print(f"最终总销售额：{total}元")
print(f"有效订单数：{len(clean_file)}个")
print("干净的数据列表：", clean_file)
