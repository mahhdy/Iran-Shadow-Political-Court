import json
import re

# Paths
tex_file = r'd:\Code\Books\Iran Shadow Political Court\Shadow Political Court for Iran.tex' # Original file
json_file = r'd:\Code\Books\Iran Shadow Political Court\extracted_messages.json'
report_file = r'd:\Code\Books\Iran Shadow Political Court\Comparison_Report.md'

with open(json_file, 'r', encoding='utf-8') as f:
    messages = json.load(f)

with open(tex_file, 'r', encoding='utf-8') as f:
    tex_content = f.read()

def clean_latex(text):
    # Remove commands like \section{...}, \keyword{...}, \en{...}, \textbf{...}
    # But keep the content inside the braces
    text = re.sub(r'\\\w+(\*)?(\[[^\]]*\])?\{([^}]+)\}', r'\3', text)
    # Remove environments tags
    text = re.sub(r'\\begin\{[^}]+\}(\[[^\]]*\])?', '', text)
    text = re.sub(r'\\end\{[^}]+\}', '', text)
    # Remove miscellaneous commands
    text = re.sub(r'\\[a-zA-Z]+', '', text)
    # Remove comments
    text = re.sub(r'%.*$', '', text, flags=re.MULTILINE)
    # Clean up multiple whitespaces/newlines
    text = re.sub(r'\n+', '\n', text)
    return text.strip()

def clean_json_text(text):
    # Remove section numbers like 1.1 or ۱.۱ at the start of lines
    text = re.sub(r'^[0-9\.\-\s]+', '', text, flags=re.MULTILINE)
    text = re.sub(r'^[۰-۹\.\-\s]+', '', text, flags=re.MULTILINE)
    # Remove chat artifacts like separators ⸻
    text = text.replace('⸻', '')
    return text.strip()

# Defining semantic blocks for comparison
mapping = [
    {
        "title": "خلاصه‌ی اجرایی",
        "json_id": 287626,
        "tex_start": "\\chapter*{خلاصه‌ی اجرایی}",
        "tex_end": "\\section*{چرا «دادگاه در سایه»؟}"
    },
    {
        "title": "فصل ۱ - خلأ نهادی",
        "json_id": 287632,
        "tex_start": "\\section{خلأ نهادی در جنبش گذارخواهی ایران}",
        "tex_end": "\\subsection{دسته‌ی دوم: تصمیم‌های با آثار سیاسی‌ـ‌اجتماعی}"
    },
    {
        "title": "فصل ۱ - دسته‌بندی تصمیمات",
        "json_ids": [287633, 287634],
        "tex_start": "\\subsection{دسته‌ی دوم: تصمیم‌های با آثار سیاسی‌ـ‌اجتماعی}",
        "tex_end": "\\section{چرا وضعیت «اضطراری» است؟}"
    }
]

report = "# گزارش مقایسه‌ای محتوای متن (بدون کد)\n\n"
report += "در این گزارش، ستون سمت چپ متن استخراج شده از لاتکس و ستون سمت راست متن بازنویسی شده از جیسون است.\n\n"

for item in mapping:
    # Get TeX block
    start_tag = item['tex_start']
    end_tag = item['tex_end']
    start_idx = tex_content.find(start_tag)
    end_idx = tex_content.find(end_tag, start_idx) if start_idx != -1 else -1
    
    if start_idx == -1 or end_idx == -1:
        old_text_clean = "بخش در فایل لاتکس یافت نشد"
    else:
        old_text_raw = tex_content[start_idx:end_idx]
        old_text_clean = clean_latex(old_text_raw)

    # Get JSON block(s)
    new_text_raw = ""
    target_ids = item.get('json_ids', [item.get('json_id')])
    for jid in target_ids:
        msg = next((m for m in messages if m['id'] == jid), None)
        if msg:
            new_text_raw += msg['text'] + "\n"
    
    new_text_clean = clean_json_text(new_text_raw)

    report += f"## {item['title']}\n\n"
    report += "| متن قدیمی (LaTeX) | متن جدید (بازنویسی شده) |\n"
    report += "| :--- | :--- |\n"
    
    o_lines = [l.strip() for l in old_text_clean.split('\n') if l.strip()]
    n_lines = [l.strip() for l in new_text_clean.split('\n') if l.strip()]
    
    max_l = max(len(o_lines), len(n_lines))
    for i in range(max_l):
        o = o_lines[i] if i < len(o_lines) else "-"
        n = n_lines[i] if i < len(n_lines) else "-"
        report += f"| {o} | {n} |\n"
    
    report += "\n---\n\n"

with open(report_file, 'w', encoding='utf-8') as f:
    f.write(report)
