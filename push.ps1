# Автоматический пуш проекта в GitHub (НЕ пушить сам файл)
param([string]$commitMessage = "Day05 update")

git init
git remote add origin https://github.com/MuslimUfa/currency_converter.git
git add main.py requirements.txt install_requirements.ps1 README.md LICENSE
git commit -m $commitMessage
git branch -M main
git push -u origin main
