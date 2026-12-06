import json
import os
FILE = "contacts.json"
def load():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return []
def save(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
contacts = load()
contacts.append({"name": "张三", "dept": "技术部", "phone": "123456789"})    
save(contacts)
print(f"已保存 {len(contacts)} 条联系人信息到 {FILE}")

for c in contacts:
    print(f"姓名: {c['name']}, 部门: {c['dept']}, 电话: {c['phone']}")
    