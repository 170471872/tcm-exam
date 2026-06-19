#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成单文件离线HTML，把420题数据嵌入JS变量"""

import json, os

BASE = os.path.dirname(os.path.abspath(__file__))

# 1. 读题库
with open(os.path.join(BASE, "questions.json"), "r", encoding="utf-8") as f:
    DATA = json.load(f)

TYPE_LABEL = {"single": "单选题", "multi": "多选题", "judge": "判断题"}
SCORE_MAP = {"single": 1, "multi": 1.5, "judge": 0.5}

# 2. 构建题目列表
all_qs = []
for tk in ["single", "multi", "judge"]:
    for q in DATA.get(tk, []):
        entry = {
            "_orig_num": q["num"],
            "type": tk,
            "type_label": TYPE_LABEL[tk],
            "question": q["question"],
            "answer": q["answer"],
            "score": SCORE_MAP[tk],
        }
        if "options" in q:
            entry["options"] = q["options"]
        all_qs.append(entry)

print(f"题目总数: {len(all_qs)}")

# 3. 格式化为JS数组（每个题一个对象）
def q_to_js(q):
    """单题转JS对象字符串"""
    parts = [
        f'"_orig_num":{q["_orig_num"]}',
        f'"type":"{q["type"]}"',
        f'"type_label":{json.dumps(q["type_label"], ensure_ascii=False)}',
        f'"question":{json.dumps(q["question"], ensure_ascii=False)}',
        f'"answer":{json.dumps(q["answer"], ensure_ascii=False)}',
        f'"score":{q["score"]}',
    ]
    if "options" in q:
        parts.append(f'"options":{json.dumps(q["options"], ensure_ascii=False)}')
    return "{" + ",".join(parts) + "}"

lines = []
for q in all_qs:
    lines.append("  " + q_to_js(q))
js_data = "[\n" + ",\n".join(lines) + "\n]"

print(f"JS数据长度: {len(js_data)}")

# 4. 读模板，替换占位符
tpl_path = os.path.join(BASE, "exam_template.html")
with open(tpl_path, "r", encoding="utf-8") as f:
    tpl = f.read()

if "__DATA__" not in tpl:
    print("ERROR: 模板中未找到 __DATA__ 占位符")
    raise SystemExit(1)

html_out = tpl.replace("__DATA__", js_data)

# 5. 写 exam.html
out_path = os.path.join(BASE, "exam.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_out)

size = os.path.getsize(out_path)
print(f"已生成: {out_path}")
print(f"文件大小: {size} bytes ({size/1024:.1f} KB)")

# 6. 基本验证
with open(out_path, "r", encoding="utf-8") as f:
    content = f.read()
if "__DATA__" in content:
    print("WARN: 存在未替换的 __DATA__")
else:
    print("占位符检查: OK")
# 检查JS括号匹配
start = content.find("<script>")
end = content.find("</script>")
if start > 0 and end > start:
    js = content[start+8:end]
    print(f"JS长度: {len(js)}")
    print(f"大括号: {{ = {js.count('{')}, }} = {js.count('}')}")
    print(f"中括号: [ = {js.count('[')}, ] = {js.count(']')}")
    print(f"小括号: ( = {js.count('(')}, ) = {js.count(')')}")
