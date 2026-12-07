# 这是老板给你的员工数据（列表里装字典）
employees = [
    {"name": "张飞", "base_salary": 5000, "late_days": 0, "overtime_hours": 10},
    {"name": "关羽", "base_salary": 8000, "late_days": 2, "overtime_hours": 0},
    {"name": "赵云", "base_salary": 6000, "late_days": 0, "overtime_hours": 0},
]
for emp in employees:
    name = emp["name"]
    base = emp["base_salary"]
    late = emp["late_days"]
    overtime = emp["overtime_hours"]
    jiabanfei = overtime * 100
    if late == 0:
        quanqin = 500
        koukuan = 0
    else:
        quanqin = 0
        koukuan = late * 200
    shifagongzi = base + jiabanfei + quanqin - koukuan
    print(f"{name}的实发工资是：{shifagongzi}元")
