# Guide: Push All 3 Week 1 Repositories to Your GitHub Account

All three folders are initialized as real local Git repositories with clean `.gitignore`, `README.md`, and Week 1 commits. Because GitHub login credentials belong to you, follow these steps once to publish them:

## 1. Create 3 empty repositories on GitHub (no README/.gitignore)
1. `bit-week1-nvidia-ai-data`
2. `bit-week1-microsoft-imagine-cup`
3. `bit-week1-samsung-solve-for-tomorrow`

## 2. Push each local repo (replace `<YOUR_GITHUB_USERNAME>`)

```powershell
# Domain 1 — NVIDIA
cd "C:\Users\harsh\.gemini\antigravity\scratch\bit-open-hiring-week1\domain1-nvidia-ai-data"
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/bit-week1-nvidia-ai-data.git
git push -u origin main

# Domain 2 — Microsoft Imagine Cup
cd "C:\Users\harsh\.gemini\antigravity\scratch\bit-open-hiring-week1\domain2-microsoft-imagine-cup"
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/bit-week1-microsoft-imagine-cup.git
git push -u origin main

# Domain 3 — Samsung Solve for Tomorrow
cd "C:\Users\harsh\.gemini\antigravity\scratch\bit-open-hiring-week1\domain3-samsung-solve-for-tomorrow"
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/bit-week1-samsung-solve-for-tomorrow.git
git push -u origin main
```

## 3. Finish your baseline scores honestly
Before submitting your report, run each quiz once in your terminal and enter your real score in `baseline_results.md` (and in the Word report):

```powershell
py day1_baseline_assessment.py
```

Then commit & push your updated `baseline_results.md`:
```powershell
git add baseline_results.md
git commit -m "Record honest Week 1 baseline assessment score"
git push
```
