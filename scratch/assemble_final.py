import json
import re

final_file = r'd:\Code\Books\Iran Shadow Political Court\Shadow_Review_Final.tex'

with open(final_file, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Chapter 2 Header and Achievements
new_ch2_intro = r"""\chapter{انتظارات مثبت و شرایط تقویت‌کننده}\label{chap:expect}

\section{دستاوردهای کلی و راهبردی}

تأسیس «دادگاه در سایه»، در صورت اتکا به اصول شفافیت و استقلال، می‌تواند دستاوردهای زیر را در سطوح مختلف زمانی به ارمغان بیاورد:

\subsection{دستاوردهای کوتاه‌مدت (۰ تا ۱۲ ماه)}

\begin{enumerate}[nosep, label=\textcolor{cGold}{\alph*.}]
	\item \textbf{مرجع واحد و معتبر مستندسازی:} ایجاد یک بانک اطلاعاتی منسجم از نقض‌های حقوق بشر بر پایهٔ استانداردهای بین‌المللی که قابل ارائه به مراجع قضایی و افکار عمومی جهانی باشد.
	\item \textbf{افزایش اعتبار رسانه‌ای جنبش:} صدور آراء مستدل توسط نهادی ساختارمند، بازتاب رسانه‌ای و مرجعیت خبری جنبش را در مقایسه با بیانیه‌های پراکنده به‌شدت تقویت می‌کند.
	\item \textbf{کاهش تنش‌های درونی اپوزیسیون:} وجود یک مرجع داوری در مورد مسائل پرمناقشه (مانند تحریم‌ها)، از میزان فرسایش و شکاف‌های داخلی می‌کاهد.
\end{enumerate}

\subsection{دستاوردهای میان‌مدت (۱ تا ۳ سال)}

\begin{enumerate}[nosep, label=\textcolor{cGold}{\alph*.}]
	\item \textbf{شکل‌گیری رویه‌ی قضایی سایه (\en{Shadow Case Law}):} ایجاد مجموعه‌ای از استدلال‌ها و آراء که می‌تواند به‌عنوان زیربنای حقوقی برای دوران گذار مورد استفاده قرار گیرد.
	\item \textbf{تولید سرمایه‌ی اعتماد برای تعامل بین‌المللی:} دولت‌ها و نهادهای جهانی تمایل بیشتری به همکاری با کنشگرانی دارند که از ساختار داوری و پاسخ‌گویی روشن برخوردارند.
	\item \textbf{تربیت کادر حقوقی برای آینده‌ی ایران:} مشارکت حقوق‌دانان جوان در این فرآیند، بستر آموزشی ارزشمندی برای بازسازی نظام قضایی آینده فراهم می‌کند.
\end{enumerate}

\subsection{دستاوردهای بلندمدت (پس از گذار)}

\begin{enumerate}[nosep, label=\textcolor{cGold}{\alph*.}]
	\item \textbf{تسهیل فرآیند عدالت انتقالی:} اسناد و آراء این نهاد، پایه‌ای مطمئن برای کار کمیسیون‌های حقیقت‌یاب و دادگاه‌های دوران گذار خواهد بود.
	\item \textbf{پیشگیری از عدالت خیابانی و انتقام‌جویی:} وجود سوابق دادرسی و مستندات مستدل، خطر برخوردهای خارج از قانون و انتقام‌های فردی پس از سقوط نظام را به‌طور جدی کاهش می‌دهد.
\end{enumerate}"""

# Use lambda in re.sub to avoid backslash escape processing in replacement string
pattern_ch2 = re.compile(r'\\chapter\{انتظارات مثبت و شرایط کمک‌کننده\}.*?\\subsection\{دستاوردهای بلندمدت \(پس از گذار\)\}.*?\\end\{enumerate\}', re.DOTALL)
content = pattern_ch2.sub(lambda m: new_ch2_intro, content)

with open(final_file, 'w', encoding='utf-8') as f:
    f.write(content)
print("Successfully updated Shadow_Review_Final.tex with Chapter 2 using safe replacement.")
