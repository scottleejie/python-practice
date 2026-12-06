from openpyxl import Workbook, load_workbook
wb = Workbook()
ws = wb.active
ws.title = "销售报表"
ws.append(["姓名", "销售额", "提成","是否过万"])
ws.append(["张三", 9000, 1000,"否"])
ws.append(["李四", 20000, 2000,"是"])
ws.append(["王五", 15000, 1500,"是"])
wb.save("sales_report.xlsx")
print("已生成销售报表 sales_report.xlsx")

wb2  = load_workbook("sales_report.xlsx")
ws2 = wb2.active
total_sales = sum(row[1].value for row in ws2.iter_rows(min_row=2))
print(f"总销售额: {total_sales}元")