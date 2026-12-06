def calc_allowance(days,daily_rate):
    
        return days * daily_rate
name = input("员工姓名：")
days = int(input("出差天数："))
rate = float(input("日补助标准："))    
if days >10:
    amount = calc_allowance(days,rate)*0.9
else:
    amount = calc_allowance(days,rate)

print(f"{name}的出差补助金额为：{amount:.1f}元")
    
