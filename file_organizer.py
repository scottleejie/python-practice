import os
import shutil
folder = "./test_files"
os.makedirs(folder, exist_ok=True)
for name in ["report.docx","photo.png","data.xlsx","notes.txt","manual.pdf","image.jpg"]:
        with open(os.path.join(folder, name),"w",encoding="utf-8") as f:
         f.write("test")
rules = {
     ".docx": "文档",".pdf": "文档",".txt": "文档",
     ".png": "图片",".jpg": "图片",
     ".xlsx": "表格"
}
for filename in os.listdir(folder):
    ext = os.path.splitext(filename)[1].lower()
    category = rules.get(ext, "其他")
    category_folder = os.path.join(folder, category)
    os.makedirs(category_folder, exist_ok=True)
    print(f"{filename} 属于 {category} 类别")
    shutil.move(os.path.join(folder, filename), os.path.join(category_folder, filename))