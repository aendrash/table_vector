# Table Vector Extraction Pipeline (MinerU + Python)

This repository contains an end-to-end Python pipeline for extracting structured information (tables / content) from PDFs, converting them into images, processing them using MinerU, and generating JSON / JSONL outputs suitable for downstream tasks such as vectorization, RAG, or analysis.

The project is built using **Python virtual environments**, **Jupyter notebooks for experimentation**, and **GitHub for version control**.

---

## 📁 Project Structure

table_vector/
│
├── A.ipynb # Experimental notebook (exploration / testing)
├── B.ipynb # Experimental notebook
├── main.py # Main execution script
├── main_jsonl.py # JSONL generation pipeline
│
├── mineru_0_40.json # MinerU config / output (small, tracked)
├── mineru_combined.jsonl # Combined JSONL output
├── rnd.json # Test / sample JSON
│
├── requirements.txt # Python dependencies
├── .gitignore # Git ignore rules
└── README.md # Project documentation



### Ignored (not pushed to GitHub)
venv/ # Virtual environment (local only)
.ipynb_checkpoints/ # Jupyter auto-generated files
data/ # Large or raw data
output_images/ # Generated images
pdf_to_images/ # Generated intermediates



---

## ⚙️ Environment Setup (From Scratch)

### 1️⃣ Install Python
- Python **3.10.x** recommended
- Verify:
```bash
python --version
2️⃣ Create and Activate Virtual Environment (Windows)
bash
Copy code
python -m venv venv
venv\Scripts\activate
You should see:

scss
Copy code
(venv)
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
To regenerate dependencies (if needed):

bash
Copy code
pip freeze > requirements.txt
📓 Jupyter Notebook Setup (Anaconda + Jupyter)
Create Conda Environment
bash
Copy code
conda create -n table_vector_env python=3.10
conda activate table_vector_env
Install Jupyter Kernel
bash
Copy code
pip install jupyter ipykernel
python -m ipykernel install --user --name table_vector_env --display-name "Python (table_vector_env)"
Launch Jupyter

jupyter notebook
Inside Jupyter:


Kernel → Change Kernel → Python (table_vector_env)
▶️ Running the Pipeline
Run main processing script


python main.py
Generate JSONL output


python main_jsonl.py
🔄 Git Workflow (What Was Done)
Initialize Git


git init
git branch -M main
Add files and commit
bash
Copy code
git add .
git commit -m "Initial commit: table vector pipeline with MinerU"
Connect to GitHub


git remote add origin https://github.com/aendrash/table_vector.git
Push to GitHub


git push -u origin main
Authentication was completed via GitHub browser OAuth using Git Credential Manager.

🔐 Authentication Notes
GitHub does not support password-based git push

Authentication was done using:

Browser-based OAuth (Git Credential Manager)

OR Classic Personal Access Token (ghp_...)

Tokens are never committed to the repository

🧠 Best Practices Followed
❌ Virtual environment NOT committed

✅ Dependencies tracked via requirements.txt

❌ Generated / large files ignored

✅ Clean repo structure

✅ Reproducible setup

🚀 Next Improvements (Optional)
Add GitHub Actions (lint / tests)

Convert notebooks into production scripts

Add vector database integration

Add logging & config management

Add dataset versioning (DVC / LFS)

📌 Maintainer
Author: Aendra Shukla
Repo: https://github.com/aendrash/table_vector

📝 License
Currently unlicensed (private / internal use).



---

## ✅ What to do next

1. Save this as `README.md`
2. Commit it:
```bash
git add README.md
git commit -m "Add project README"
git push
