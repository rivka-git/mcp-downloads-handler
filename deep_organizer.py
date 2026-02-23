import os
import shutil
from pathlib import Path

downloads = Path.home() / "Downloads"

# מיפוי מתקדם
rules = {
    "לימודים_אוניברסיטה": ["מערכת", "שיעור", "תרגיל", "מבחן", "תשפ", "סמסטר"],
    "לימודים_קורסים": ["קורס", "הרצאה", "לימוד"],
    "מסמכים_חשבוניות": ["חשבונית", "קבלה", "invoice"],
    "מסמכים_אישי": ["תעודה", "רפואי", "ביטוח"],
    "פיתוח_קוד": [".py", ".js", ".html", ".css", ".cpp", ".java", ".sql"],
    "פיתוח_פרויקטים": ["project", "פרויקט"],
    "מדיה_תמונות": [".jpg", ".png", ".webp", ".gif", ".jpeg", ".bmp", ".svg"],
    "מדיה_וידאו": [".mp4", ".avi", ".mkv", ".mov", "vid-", "video"],
    "מדיה_אודיו": [".mp3", ".wav", ".m4a", ".flac"],
    "כלים_התקנות": ["setup", "install", "claude", ".exe", ".msi", ".dmg"],
    "ארכיונים": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "מסמכים_PDF": [".pdf"],
    "מסמכים_Office": [".docx", ".doc", ".xlsx", ".pptx"],
}

def smart_categorize(file_path):
    name = file_path.name.lower()
    ext = file_path.suffix.lower()
    
    for category, keywords in rules.items():
        for keyword in keywords:
            if keyword in name or keyword == ext:
                return category
    return "אחר"

moved = 0
print("מתחיל ארגון חכם של כל הקבצים...\n")

# עובר על כל הקבצים בכל התיקיות
for root, dirs, files in os.walk(downloads):
    root_path = Path(root)
    
    # דילוג רק על תיקיות שכבר מאורגנות עם קו תחתון
    if "_" in root_path.name and any(x in root_path.name for x in ["לימודים_", "מסמכים_", "מדיה_", "פיתוח_", "כלים_"]):
        continue
    
    for file in files:
        file_path = root_path / file
        category = smart_categorize(file_path)
        
        # יצירת תיקיית יעד
        target_dir = downloads / category
        target_dir.mkdir(exist_ok=True)
        
        # טיפול בקבצים כפולים
        dest = target_dir / file
        if dest.exists() and dest != file_path:
            base = file_path.stem
            ext = file_path.suffix
            counter = 1
            while dest.exists():
                dest = target_dir / f"{base}_{counter}{ext}"
                counter += 1
        
        # העברה
        if dest != file_path:
            try:
                shutil.move(str(file_path), str(dest))
                moved += 1
                print(f"{file} -> {category}/")
            except Exception as e:
                print(f"שגיאה: {file} - {e}")

print(f"\nסיימתי! הועברו {moved} קבצים לתיקיות מאורגנות")
