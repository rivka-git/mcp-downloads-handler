import os
import shutil
from pathlib import Path

downloads = Path.home() / "Downloads"

rules = {
    "לימודים_אוניברסיטה": ["מערכת", "שיעור", "תרגיל", "מבחן", "תשפ", "סמסטר", "גיטין", "יבמות", "דף"],
    "לימודים_קורסים": ["קורס", "הרצאה", "לימוד"],
    "מסמכים_חשבוניות": ["חשבונית", "קבלה", "invoice", "tlush", "tich"],
    "מסמכים_אישי": ["תעודה", "רפואי", "ביטוח", "זהות"],
    "מסמכים_רזומה": ["רזומה", "resume", "cv"],
    "פיתוח_קוד": [".py", ".js", ".html", ".css", ".cpp", ".java", ".sql", ".json"],
    "מדיה_תמונות": [".jpg", ".png", ".webp", ".gif", ".jpeg", ".bmp", ".svg"],
    "מדיה_וידאו": [".mp4", ".avi", ".mkv", ".mov", "vid-", "video", "mvi_"],
    "מדיה_אודיו": [".mp3", ".wav", ".m4a", ".flac", ".amr"],
    "כלים_התקנות": ["setup", "install", "claude", ".exe", ".msi", ".dmg", "installer", "web-installer"],
    "ארכיונים": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "מסמכים_PDF": [".pdf"],
    "מסמכים_Office": [".docx", ".doc", ".xlsx", ".pptx", ".xls"],
    "מסמכים_קטלוגים": ["קטלוג", "catalog"],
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
folders_to_process = []

# מצא את כל התיקיות שצריך לעבד
for item in downloads.iterdir():
    if item.is_dir() and not any(x in item.name for x in ["_", "IKEA_files"]):
        folders_to_process.append(item)

print(f"מעבד {len(folders_to_process)} תיקיות...")

# עבור על כל תיקייה ועל כל הקבצים בה
for folder in folders_to_process:
    print(f"\nמעבד תיקייה: {folder.name}")
    
    for root, dirs, files in os.walk(folder):
        root_path = Path(root)
        
        for file in files:
            file_path = root_path / file
            category = smart_categorize(file_path)
            
            target_dir = downloads / category
            target_dir.mkdir(exist_ok=True)
            
            dest = target_dir / file
            if dest.exists():
                base = file_path.stem
                ext = file_path.suffix
                counter = 1
                while dest.exists():
                    dest = target_dir / f"{base}_{counter}{ext}"
                    counter += 1
            
            try:
                shutil.move(str(file_path), str(dest))
                moved += 1
            except:
                pass

print(f"\n\nסיימתי! הועברו {moved} קבצים")
