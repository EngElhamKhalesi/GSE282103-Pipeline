# GSE282103 Cancer Vaccine & Gene Prioritization Pipeline
**Researcher:** Elham Khalesi (الهام خالصی)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/EngElhamKhalesi/GSE282103-Pipeline/blob/main/notebooks/run_pipeline.ipynb)

# GSE282103 Exploratory RNA-seq Pipeline | Elham Khalesi

**Author / نویسنده: Elham Khalesi**

## English

### Overview and scientific scope
This repository demonstrates an exploratory comparison of siSOWAHA versus siNC count columns, generating per-gene statistics, a volcano plot, and an annotation-keyword immune focus report. The included count matrix is **synthetic demonstration data**, not measurements downloaded from GEO and not biological evidence. This is not a cancer-vaccine design or efficacy pipeline, and keyword hits do not establish immune function, immunogenicity, causality, or clinical benefit. CPM plus log transform and Mann–Whitney testing is a simple exploratory method; with small replicate numbers it is not a substitute for count-aware DESeq2/edgeR models. Replace the demo matrix with verified raw counts and sample metadata before scientific interpretation.

### Push this project to GitHub
1. Extract this ZIP and sign in to GitHub.
2. Create a new empty repository (for example `GSE282103-online-pipeline`).
3. In the extracted project folder run:
   ```bash
   git init
   git add .
   git commit -m "Add GSE282103 exploratory pipeline"
   git branch -M main
   git remote add origin https://github.com/YOUR-NAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```
4. Open the repository's **Actions** tab and enable workflows if GitHub asks.

### Run online with GitHub Actions
Open **Actions → Run GSE282103 exploratory pipeline → Run workflow → Run workflow**. The workflow installs `requirements.txt`, runs both scripts, and uploads an artifact named `GSE282103-pipeline-outputs`. Open the finished run and download that artifact from **Artifacts**.

### Run with Codespaces
Choose **Code → Codespaces → Create codespace on main**. In the terminal run:
```bash
pip install -r requirements.txt
python src/analyze_GSE282103.py --input data/GSE282103_gene_count_matrix.csv --outdir outputs
python src/create_GSE282103_immune_report.py --input outputs/GSE282103_differential_expression.csv --annotations data/GSE282103_gene_count_matrix.csv --outdir outputs
```
Results appear in `outputs/`.

### Run locally or in Termux
Install Python 3.10+ and Git (Termux: `pkg update && pkg install python git`). Clone/download the repository, enter its folder, then run the same three commands above. On Android, use `python -m pip install -r requirements.txt`; some devices may need a current Termux package environment for scientific Python wheels.

## فارسی

### معرفی و دامنهٔ علمی
این مخزن یک تحلیل اکتشافی برای مقایسهٔ ستون‌های شمارش siSOWAHA و siNC ارائه می‌کند و جدول آماری ژن‌ها، نمودار volcano و گزارش تمرکز ایمنی بر پایهٔ کلیدواژه‌های annotation می‌سازد. ماتریس همراه **دادهٔ مصنوعیِ نمایشی** است؛ دادهٔ واقعی GEO یا شواهد زیستی نیست. این پروژه طراحی واکسن سرطان یا سنجش اثربخشی واکسن انجام نمی‌دهد. تطبیق کلیدواژه، عملکرد ایمنی، ایمنی‌زایی، رابطهٔ علّی یا سود بالینی را اثبات نمی‌کند. روش CPM، تبدیل لگاریتمی و آزمون Mann–Whitney صرفاً اکتشافی است و با تعداد کم تکرار جایگزین مدل‌های مناسب شمارش مانند DESeq2/edgeR نمی‌شود. پیش از تفسیر علمی، ماتریس را با شمارش خام تأییدشده و فرادادهٔ نمونه‌ها جایگزین کنید.

### بارگذاری پروژه در GitHub
۱. فایل ZIP را استخراج و در GitHub وارد شوید. ۲. یک مخزن خالی بسازید. ۳. در پوشهٔ پروژه دستورهای `git init`، `git add .`، `git commit -m "Add GSE282103 exploratory pipeline"`، `git branch -M main`، سپس `git remote add origin https://github.com/نام‌کاربری/نام‌مخزن.git` و `git push -u origin main` را اجرا کنید. ۴. در تب **Actions** گردش‌کار را فعال کنید.

### اجرای آنلاین با GitHub Actions
از **Actions → Run GSE282103 exploratory pipeline → Run workflow → Run workflow** اجرا را آغاز کنید. پس از پایان، وارد اجرای موفق شوید و فایل `GSE282103-pipeline-outputs` را از بخش **Artifacts** دریافت کنید.

### اجرای آنلاین در Codespaces
از **Code → Codespaces → Create codespace on main** محیط را باز کنید. در ترمینال `pip install -r requirements.txt` را اجرا کنید و سپس دو دستور اجرای اسکریپت در بخش Codespaces انگلیسی را وارد کنید. نتایج در پوشهٔ `outputs/` ذخیره می‌شوند.

### اجرای محلی یا Termux
Python 3.10 یا جدیدتر نصب کنید. در Termux با `pkg update && pkg install python git` ابزارها را نصب کنید؛ مخزن را دریافت و وارد پوشهٔ آن شوید. سپس `python -m pip install -r requirements.txt` و دو فرمان اجرای اسکریپت در راهنمای انگلیسی را اجرا کنید.
