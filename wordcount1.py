import jieba
from collections import Counter
note = """今天讨论了项目进度。张三负责前端开发，李四负责后端接口。
下周需要完成测试。项目进度要加快。后端接口文档要补齐。"""
words = [w for w in jieba.cut(note) if len(w) > 1 and not w.isspace()]
counter = Counter(words)
for word, count in counter.most_common(5):
    print(f"{word}: {count} 次")

