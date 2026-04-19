import json
import re

# Paths
tex_file = r'd:\Code\Books\Iran Shadow Political Court\Shadow Political Court for Iran.tex'
json_file = r'd:\Code\Books\Iran Shadow Political Court\extracted_messages.json'
report_file = r'd:\Code\Books\Iran Shadow Political Court\Comparison_Report.md'

with open(json_file, 'r', encoding='utf-8') as f:
    messages = json.load(f)

with open(tex_file, 'r', encoding='utf-8') as f:
    tex_content = f.read()

def clean_latex_block(text):
    # Strip common latex commands to get raw persian content
    text = re.sub(r'\\\w+(\*)?(\[[^\]]*\])?\{([^}]+)\}', r'\3', text)
    text = re.sub(r'\\begin\{[^}]+\}(\[[^\]]*\])?', '', text)
    text = re.sub(r'\\end\{[^}]+\}', '', text)
    text = re.sub(r'\\[a-zA-Z]+', '', text)
    text = re.sub(r'%.*$', '', text, flags=re.MULTILINE)
    return text.strip()

def clean_json_block(text):
    # Remove prefix numbers like 1.1, 1.1.2
    text = re.sub(r'^[۰-۹0-9\.\-\s]+', '', text, flags=re.MULTILINE)
    # Remove chat artifacts
    text = text.replace('⸻', '\n---\n')
    return text.strip()

mapping = [
    {
        "title": "خلاصه‌ی اجرایی و پیشنهاد اصلی",
        "json_ids": [287626],
        "tex_start": "\\chapter*{خلاصه‌ی اجرایی}",
        "tex_end": "\\section*{چرا «دادگاه در سایه»؟}"
    },
    {
        "title": "فصل ۱: خلأ نهادی و دسته اول تصمیمات",
        "json_ids": [287632],
        "tex_start": "\\section{خلأ نهادی در جنبش گذارخواهی ایران}",
        "tex_end": "\\subsection{دسته‌ی دوم: تصمیم‌های با آثار سیاسی‌ـ‌اجتماعی}"
    },
    {
        "title": "فصل ۱: تصمیمات دسته دوم و سوم",
        "json_ids": [287633, 287634],
        "tex_start": "\\subsection{دسته‌ی دوم: تصمیم‌های با آثار سیاسی‌ـ‌اجتماعی}",
        "tex_end": "\\section{چرا وضعیت «اضطراری» است؟}"
    },
    {
        "title": "فصل ۱: چرا وضعیت اضطراری است؟",
        "json_ids": [287637],
        "tex_start": "\\section{چرا وضعیت «اضطراری» است؟}",
        "tex_end": "\\section{ماتریس واکنش جمهوری اسلامی}" # Assuming this tag or next section
    }
]

report = "# گزارش نهایی مقایسه بلوکی محتوا\n\n"
report += "این گزارش مقایسه‌ای بین بلاک‌های اصلی متن کتاب و نسخه ویراستاری شده است.\n\n"

for item in mapping:
    # Extract TeX block
    s = tex_content.find(item['tex_start'])
    e = tex_content.find(item['tex_end'], s) if s != -1 else -1
    
    old_text = clean_latex_block(tex_content[s:e]) if s != -1 and e != -1 else "یافت نشد"
    
    # Extract JSON block
    new_text_raw = ""
    for jid in item['json_ids']:
        msg = next((m for m in messages if m['id'] == jid), None)
        if msg: new_text_raw += msg['text'] + "\n"
    new_text = clean_json_block(new_text_raw)

    report += f"## {item['title']}\n\n"
    report += "### متن اصلی (LaTeX)\n"
    report += f"{old_text}\n\n"
    report += "### متن جدید (ویراستاری شده)\n"
    report += f"{new_text}\n\n"
    report += "---\n\n"

with open(report_file, 'w', encoding='utf-8') as f:
    f.write(report)
