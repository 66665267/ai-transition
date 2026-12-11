employess = [
    {"name": "张飞", "base_salary": 5000, "late_days": 0, "overtime_hours": 10},
    {"name": "关羽", "base_salary": 8000, "late_days": 2, "overtime_hours": 0},
    {"name": "赵云", "base_salary": 6000, "late_days": 0, "overtime_hours": 0},
]


def find_salary(target_name):
    for emp in employess:
        if emp["name"] == target_name:
            base = emp["base_salary"]
            late = emp["late_days"]
            overtime = emp["overtime_hours"]
            jiabanfei = overtime * 100
            if late == 0:
                quanqian = 500
                koukuan = 0
            else:
                quanqian = 0
                koukuan = late * 200
            shifa = base + jiabanfei + quanqian - koukuan
            return f"{emp['name']}的实发工资是：{shifa}元"
    return "查无此人，请核对姓名！"


print(find_salary("关羽"))
print(find_salary("张飞"))
print(find_salary("马超"))
