<div dir="rtl" align="center">

# اسکیل مدرن و حرفه‌ای طراحی کاربرگ (`worksheet-designer`)

**یک اسکیل هوشمند برای طراحی کاربرگ‌های آموزشی مدرن، زیبا و آماده چاپ (PDF و HTML) — هم با دریافت صرفاً موضوع و هم با دریافت محتوای خام شما.**

[![English](https://img.shields.io/badge/Docs-English-0F766E?style=for-the-badge)](./README.md)
[![Persian](https://img.shields.io/badge/راهنمای_فارسی-Persian-B45309?style=for-the-badge)](./README_FA.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-334155?style=for-the-badge)](./LICENSE)

</div>

<div dir="rtl">

---

## پیش‌نمایش زنده خروجی ساخته‌شده

نمونه کاربرگ سه‌صفحه‌ای تولیدشده با همین اسکیل (سبک `nordic-minimal`، قطع A4، مصرف جوهر ۵ تا ۹ درصد، بدون بریدگی حاشیه و همراه با صفحه جداگانه کلید پاسخ معلم):

| صفحه ۱ — باکس گرامر با تایم‌لاین، تست و کلوز | صفحه ۲ — ویرایش خطا، مصاحبه مکالمه و نوشتن | صفحه ۳ — صفحه جداگانه کلید پاسخ معلم |
| :---: | :---: | :---: |
| ![صفحه ۱ کاربرگ نمونه](./examples/previews/page-1.png) | ![صفحه ۲ کاربرگ نمونه](./examples/previews/page-2.png) | ![صفحه ۳ کلید پاسخ معلم](./examples/previews/page-3.png) |

> مشاهده فایل‌های نمونه: [فایل HTML نمونه](./examples/demo-present-simple-vs-continuous.html) · [فایل PDF آماده چاپ](./examples/demo-present-simple-vs-continuous.pdf)

---

## چرا `worksheet-designer`؟

بسیاری از کاربرگ‌های تولیدشده با هوش مصنوعی شبیه متن‌های ساده ورد با جاهای خالی تنگ، شکستگی ناهماهنگ صفحات و کادرهای پرجوهر هستند که در فتوکپی مدارس ناخوانا می‌شوند. این اسکیل **اصول آموزشی (ELT/Pedagogy)**، **طراحی گرافیک ادیتوریال** و **مهندسی چاپ و کنترل کیفیت خودکار** را در یک جریان کار حرفه‌ای ترکیب می‌کند:

1. **مبتنی بر بنچمارک ۱۰۰ کاربرگ پردانلود زبان انگلیسی** ([`references/top-100-benchmark.md`](./references/top-100-benchmark.md))
   - بررسی و دسته‌بندی ۱۰۰ الگوی برتر و پردانلود از ۱۲ پلتفرم مطرح دنیا (*iSLCollective، Teachers Pay Teachers، Liveworksheets، Twinkl، British Council، Linguahouse، ESL Brains، Teach-This، AllThingsGrammar، BusyTeacher، K5 Learning / Education.com، Cambridge و Oxford*) و استخراج **۱۲ قانون طلایی کاربرگ‌های محبوب**.
2. **پشتیبانی از هر دو حالت ورودی**
   - **حالت موضوع‌محور (Topic-Only)**: فقط موضوع، سن و سطح زبان را بدهید؛ اسکیل محتوای آموزشی پلکانی (*معرفی بصری ← تمرین کنترل‌شده ← تمرین هدایت‌شده ← تولید/مکالمه ← خودارزیابی + کلید معلم*) را تولید و صفحه‌آرایی می‌کند.
   - **حالت محتوای کاربر (User-Content)**: متن، لغات یا تمرین‌های خودتان را بدهید؛ اسکیل **۱۰۰٪ محتوای شما را حفظ کرده** و آن را به یک کاربرگ مدرن در حد انتشارات بین‌المللی تبدیل می‌کند.
3. **پیشنهاد اجباری سبک و الگو پیش از طراحی (Style & Layout Gate)**
   - پیش از تولید فایل نهایی، ایجنت با بررسی گروه سنی، سطح و نوع چاپ، **۲ تا ۳ ترکیب پیشنهادی از سبک گرافیکی + الگوی چیدمان** (به‌همراه پالت رنگ، فونت و نقشه صفحات) به شما پیشنهاد می‌دهد تا انتخاب یا شخصی‌سازی کنید.
4. **۸ سبک گرافیکی مدرن + حالت اقتصادی فتوکپی (`ink-saver`)** ([`references/design-systems-and-styles.md`](./references/design-systems-and-styles.md))
   - تمام سبک‌ها در [`assets/base-worksheet.css`](./assets/base-worksheet.css) با ویژگی `data-theme` پیاده‌سازی شده‌اند و هر سبکی با `data-print="ink-saver"` فوراً برای چاپ سیاه‌وسفید مدارس بهینه می‌شود.
5. **مهندسی چاپ، خوانایی دیسلکسیا و پشتیبانی کامل فارسی/دوزبانه (RTL/LTR)** ([`references/print-and-accessibility.md`](./references/print-and-accessibility.md))
   - قطع دقیق A4 و US Letter با قوانین CSS `@page`، جلوگیری از تکه‌تکه‌شدن تمرین‌ها بین صفحات (`break-inside: avoid`)، تنظیم ارتفاع خطوط دست‌خط بر حسب میلی‌متر (کودکان `16mm` سه‌خطی تا بزرگسالان `8.8mm`)، فونت‌های خوانا (`Lexend`، `Atkinson Hyperlegible`) و پشتیبانی بومی فارسی و دوزبانه (`Vazirmatn`، `dir="rtl"` و ایزوله‌سازی عبارت‌های انگلیسی با `<bdi>`).
6. **اسکریپت‌های خودکار اعتبارسنجی، خروجی PDF برداری و ممیزی بصری**
   - اسکریپت‌های `validate_worksheet.py` و `render_worksheet.py` کاربرگ را از نظر استانداردهای چاپ و خوانایی بررسی کرده، با Chrome یا Edge محلی به PDF برداری تبدیل می‌کنند و برای کنترل نهایی، از تمام صفحات پیش‌نمایش PNG می‌گیرند.

---

## ۸ سبک گرافیکی آماده برای انتخاب

| شناسه سبک | نام سبک | الهام گرافیکی | مناسب برای |
| :--- | :--- | :--- | :--- |
| `nordic-minimal` | **مینیمال اسکاندیناویایی** | Linguahouse، تحریر مدرن | نوجوانان و بزرگسالان (A2–C1)، گرامر + مکالمه |
| `modern-boho` | **بوهوی مدرن و گرم** | پرفروش‌ترین‌های Canva و TpT | دبستان و متوسطه، واژگان، یادگیری خانگی |
| `magazine-studio` | **مجله‌ای و ادیتوریال** | ESL Brains، چیدمان مجله | درک مطلب، متن‌های خبری و بحث آزاد (B1–C2) |
| `playful-pastel` | **پاستلی و کودکانه** | نسخه مدرن Twinkl و Games4ESL | کودکان ۵ تا ۱۱ سال (Pre-A1 تا A2)، فونیکس، خطوط سه‌خطی |
| `gamified-quest` | **بازی‌محور و بردگیم** | iSLCollective و Teach-This | بردگیم مکالمه، کارت‌های برشی نقش‌آفرینی، چالش گروهی |
| `montessori-botanical` | **مونته‌سوری آرام و خوانا** | کاربرگ‌های مونته‌سوری | سوادآموزی پایه، بار حسی کم و سازگار با دیسلکسیا |
| `academic-exam` | **آکادمیک و آزمونی** | Cambridge، Oxford، Breaking News | آیلتس، تافل، کمبریج، امتحانات مدرسه و کنکور |
| `ink-saver-pro` | **چاپ اقتصادی مدارس** | شبکه سوئیسی سیاه‌وسفید | فتوکپی سیاه‌وسفید با مصرف جوهر کمتر از ۱۰٪ |

---

## راهنمای نصب

### نصب سراسری در Antigravity (ویندوز — PowerShell)
```powershell
git clone https://github.com/abgh255255/worksheet-designer.git "$env:USERPROFILE\.gemini\config\skills\worksheet-designer"
```

### نصب سراسری در macOS / Linux
```bash
git clone https://github.com/abgh255255/worksheet-designer.git ~/.gemini/config/skills/worksheet-designer
```

### نصب محلی در یک پروژه (Antigravity / Claude Code / Codex / Cursor)
```bash
git clone https://github.com/abgh255255/worksheet-designer.git .agents/skills/worksheet-designer
```

### استفاده در هوش مصنوعی‌های تحت وب (ChatGPT / Gemini / Claude Web — بدون نیاز به CLI)

اگر معلم هستید و از محیط‌های برنامه‌نویسی (Antigravity / CLI) استفاده نمی‌کنید، در **۲ قدم ساده** می‌توانید از این اسکیل در چت معمولی وب استفاده کنید:

1. محتوای فایل [`SKILL.md`](./SKILL.md) (و در صورت تمایل [`assets/base-worksheet.css`](./assets/base-worksheet.css)) را کپی کرده و در یک گفتگوی جدید ChatGPT، Gemini یا Claude قرار دهید و در انتهای آن بنویسید:
   > «این دستورالعمل طراحی کاربرگ را با دقت بخوان. اگر آماده هستی، فقط پاسخ بده: **آماده‌ام! موضوع یا محتوای کاربرگت را بفرست.** هنوز هیچ کدی تولید نکن.»
2. پس از تأیید هوش مصنوعی، موضوع یا تمرین‌های خودتان را بفرستید؛ ابتدا **۲ تا ۳ سبک و الگوی پیشنهادی** به شما می‌دهد و سپس یک فایل HTML آماده می‌سازد که کافی است آن را در مرورگر باز کرده و با **`Ctrl+P` ← Save as PDF** (با فعال کردن گزینه *Background graphics*) ذخیره یا چاپ کنید.

### نصب پکیج‌های اختیاری پایتون (برای پیش‌نمایش PNG و سنجش درصد جوهر)
ساخت PDF به‌صورت خودکار با **Google Chrome** یا **Microsoft Edge** نصب‌شده روی سیستم انجام می‌شود (نیازی به دانلود مرورگر اضافه نیست). برای تولید پیش‌نمایش PNG و گزارش کیفی چاپ:
```bash
pip install -r requirements.txt
```

---

## نمونه‌های استفاده (پرامپت‌های پیشنهادی)

پس از نصب، کافی است به‌سادگی به فارسی یا انگلیسی درخواست خود را بنویسید:

- **طراحی از روی موضوع**:
  > «یه کاربرگ مدرن ۲ صفحه‌ای برای موضوع Present Perfect سطح B1 نوجوانان طراحی کن. اول سبک و الگو پیشنهاد بده.»
- **تبدیل محتوای خودتان به کاربرگ دوزبانه مناسب فتوکپی**:
  > «این تمرین‌های درس اول زبان پایه نهم رو برام به یه کاربرگ دوزبانه انگلیسی-فارسی شیک و مناسب فتوکپی سیاه‌وسفید مدرسه تبدیل کن: ...»
- **کاربرگ کودکانه با خط سه‌خطی**:
  > «یک کاربرگ ۱ صفحه‌ای A4 برای کودکان ۶ ساله درباره لغات حیوانات و حروف الفبا با خطوط سه‌خطی تمرین دست‌خط بساز.»
- **بردگیم مکالمه کلاسی**:
  > «یک بردگیم مکالمه ۱ صفحه‌ای درباره موضوع سفر و تعطیلات برای سطح A2–B1 طراحی کن.»

---

## اجرای مستقیم ابزارهای پازل‌ساز، اعتبارسنجی و تولید PDF

```bash
# ۱. تولید دقیق و بدون خطای جدول کلمات (Word Search)، جدول متقاطع (Crossword) و ساعت‌های SVG (بدون نیاز به نصب هیچ پکیجی!)
python scripts/generate_puzzle.py wordsearch --words "apple,banana,cherry,grape,mango,orange" --size 10 --seed 42
python scripts/generate_puzzle.py crossword --pairs "SUNNY:Bright with sunshine|RAINY:Wet weather|CLOUDY:Full of clouds|WINDY:Strong moving air|SNOWY:Winter flakes" --seed 7
python scripts/generate_puzzle.py clocks --times "07:00,08:30,09:15,11:45,03:20,06:05" --all-numbers

# ۲. بررسی خودکار استانداردهای چاپ، دسترسی‌پذیری و ساختار آموزشی
python scripts/validate_worksheet.py examples/demo-present-simple-vs-continuous.html

# ۳. تبدیل به PDF برداری A4 + گرفتن پیش‌نمایش PNG از هر صفحه + گزارش درصد جوهر و حاشیه
python scripts/render_worksheet.py examples/demo-present-simple-vs-continuous.html
```

---

## ساختار پوشه‌ها

```text
worksheet-designer/
├── SKILL.md                               # دستورالعمل اصلی اسکیل و گردش‌کار ۵ مرحله‌ای
├── README.md                              # راهنمای انگلیسی
├── README_FA.md                           # راهنمای فارسی (همین فایل)
├── LICENSE                                # مجوز MIT
├── requirements.txt                       # وابستگی‌های اختیاری پایتون (pymupdf, Pillow)
├── references/
│   ├── top-100-benchmark.md               # بنچمارک ۱۰۰ کاربرگ پردانلود + ۱۲ قانون طلایی
│   ├── design-systems-and-styles.md       # ۸ سبک گرافیکی، پالت‌ها، فونت‌ها و منطق پیشنهاد
│   ├── layout-patterns-catalog.md         # ۶ الگوی صفحه + ۱۶ کامپوننت ماژولار تمرینی
│   └── print-and-accessibility.md         # مهندسی چاپ A4/Letter، ارتفاع خطوط، دیسلکسیا و RTL
├── assets/
│   ├── base-worksheet.css                 # سیستم CSS کامل هر ۸ سبک + حالت اقتصادی و RTL/LTR
│   └── icons.svg                          # ۱۶ آیکون برداری آموزشی SVG
├── scripts/
│   ├── generate_puzzle.py                 # تولیدکننده دقیق جدول Wordsearch، Crossword و ساعت SVG
│   ├── validate_worksheet.py              # لینتر خودکار کیفیت چاپ و ساختار کاربرگ
│   └── render_worksheet.py                # رندر PDF برداری با Chrome/Edge + ممیزی PNG و جوهر
├── examples/
│   ├── demo-present-simple-vs-continuous.html
│   ├── demo-present-simple-vs-continuous.pdf
│   └── previews/                          # تصاویر پیش‌نمایش باکیفیت صفحات
└── evals/
    └── evals.json                         # سناریوهای تست و ارزیابی اسکیل
```

---

## مجوز انتشار

منتشرشده تحت مجوز آزاد [MIT License](./LICENSE).

</div>
