import json
import re

# Paths
tex_file = r'd:\Code\Books\Iran Shadow Political Court\Shadow_Review_Temp.tex'
json_file = r'd:\Code\Books\Iran Shadow Political Court\extracted_messages.json'
report_file = r'd:\Code\Books\Iran Shadow Political Court\Comparison_Report.md'

with open(json_file, 'r', encoding='utf-8') as f:
    messages = json.load(f)

with open(tex_file, 'r', encoding='utf-8') as f:
    tex_content = f.read()

def get_tex_section(content, start_marker, end_marker):
    start_idx = content.find(start_marker)
    if start_idx == -1: return ""
    end_idx = content.find(end_marker, start_idx)
    if end_idx == -1: return content[start_idx:start_idx+500] # Fallback
    return content[start_idx:end_idx].strip()

# Extracting specific sections from TeX for comparison
sections = [
    {
        "title": "Executive Summary (خلاصه‌ی اجرایی)",
        "json_id": 287626,
        "tex_start": "\\chapter*{خلاصه‌ی اجرایی}",
        "tex_end": "\\section*{چرا «دادگاه در سایه»؟}"
    },
    {
        "title": "Institutional Gap (خلأ نهادی)",
        "json_id": 287632,
        "tex_start": "\\section{خلأ نهادی در جنبش گذارخواهی ایران}",
        "tex_end": "\\subsection{دسته‌ی دوم: تصمیم‌های با آثار سیاسی‌ـ‌اجتماعی}"
    },
    {
        "title": "Categories of Decisions (دسته دوم و سوم)",
        "json_id": 287633, # and 287634
        "tex_start": "\\subsection{دسته‌ی دوم: تصمیم‌های با آثار سیاسی‌ـ‌اجتماعی}",
        "tex_end": "\\section{چرا وضعیت «اضطراری» است؟}"
    }
]

report = "# گزارش مقایسه‌ای بازنویسی متن کتاب «دادگاه در سایه»\n\n"
report += "این گزارش مقایسه‌ای بین متن اصلی فایل لاتکس و متن بازنویسی شده در فایل `result.json` است.\n\n"

for sec in sections:
    old_text = get_tex_section(tex_content, sec['tex_start'], sec['tex_end'])
    
    # Simple cleaning for report
    old_text = re.sub(r'\\keyword\{([^}]+)\}', r'**\1**', old_text)
    old_text = re.sub(r'\\en\{([^}]+)\}', r'(\1)', old_text)
    
    new_msg = next((m for m in messages if m['id'] == sec['json_id']), None)
    new_text = new_msg['text'] if new_msg else "یافت نشد"
    
    # For category 2/3, combine if needed
    if sec['json_id'] == 287633:
        next_msg = next((m for m in messages if m['id'] == 287634), None)
        if next_msg:
            new_text += "\n\n" + next_msg['text']

    report += f"## {sec['title']}\n\n"
    report += "| متن قدیمی (LaTeX) | متن جدید (JSON) |\n"
    report += "| :--- | :--- |\n"
    
    # Prepare rows by splitting into paragraphs
    old_paras = [p.strip() for p in old_text.split('\n\n') if p.strip()]
    new_paras = [p.strip() for p in new_text.split('\n\n') if p.strip()]
    
    max_len = max(len(old_paras), len(new_paras))
    for i in range(max_len):
        o = old_paras[i].replace('\n', '<br>') if i < len(old_paras) else "-"
        n = new_paras[i].replace('\n', '<br>') if i < len(new_paras) else "-"
        report += f"| {o} | {n} |\n"
    
    report += "\n---\n\n"

with open(report_file, 'w', encoding='utf-8') as f:
    f.write(report)

print(f"Report generated at {report_file}")
