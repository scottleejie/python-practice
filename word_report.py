from docx import Document
from openpyxl import Workbook, load_workbook
doc = Document()
ws = load_workbook("sales_report.xlsx").active

doc.add_heading("每周工作报告1", 0)
for row in ws.iter_rows(min_row=2, values_only=True):
    name, sales, commission, over_10k = row
    doc.add_paragraph(f"姓名：{name}")
    doc.add_paragraph(f"销售额：{sales}元")
    doc.add_paragraph(f"提成：{commission}元")
    doc.add_paragraph(f"是否过万：{over_10k}")
# doc.add_paragraph("姓名：张三")
# doc.add_paragraph("部门：研发部")
# doc.add_heading("本周完成", level=1)
# doc.add_paragraph("客户拜访5次。", style="List Number")
# doc.add_paragraph("完成了项目A的开发工作 。", style="List Number")
# doc.add_paragraph("编写了项目B的测试用例。", style="List Number")
doc.save("weekly_report.docx")
print("已生成每周工作报告 weekly_report.docx")