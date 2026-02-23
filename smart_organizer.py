import os
import shutil
from pathlib import Path
from collections import defaultdict

downloads = Path.home() / "Downloads"

# מיפוי חכם לפי שם קובץ ותוכן
topic_keywords = {
    "לימודים": ["מערכת", "שיעור", "תרגיל", "מבחן", "לימוד", "קורס", "הרצאה", "תשפ"],
    "עבודה": ["חשבונית", "משכורת", "עבודה", "פרויקט", "דוח"],
    "אישי": ["תעודה", "רפואי", "ביטוח", "בנק"],
    "התקנות": ["setup", "install", "claude", ".exe", ".msi"],
    "קוד": [".py", ".js", ".html", ".css", ".cpp", ".java", ".json"],
    "תמונות": [".jpg", ".png", ".webp", ".gif", ".jpeg"],
    "וידאו": [".mp4", ".avi", ".mkv", ".mov"],
    "מסמכים": [".pdf", ".docx", ".doc", ".xlsx", ".pptx"],
    "ארכיונים": [".zip", ".rar", ".7z"],
    "אודיו": [".mp3", ".wav", ".m4a"],
}

def get_topic(file_path):
    name = file_path.name.lower()
    ext = file_path.suffix.lower()
    
    for topic, keywords in topic_keywords.items():
        for keyword in keywords:
            if keyword in name or keyword == ext:
                return topic
    return "אחר"

# סריקה וארגון
stats = defaultdict(int)
print("סורק קבצים...\n")

for item in downloads.iterdir():
    if item.is_file():
        topic = get_topic(item)
        topic_dir = downloads / topic
        topic_dir.mkdir(exist_ok=True)
        
        dest = topic_dir / item.name
        if dest.exists():
            base = item.stem
            ext = item.suffix
            counter = 1
            while dest.exists():
                dest = topic_dir / f"{base}_{counter}{ext}"
                counter += 1
        
        shutil.move(str(item), str(dest))
        stats[topic] += 1
        print(f"{item.name} -> {topic}/")

print(f"\nסיכום:")
for topic, count in sorted(stats.items()):
    print(f"   {topic}: {count} קבצים")
print(f"\nסיימתי! כל הקבצים מאורגנים בתיקיות לפי נושאים")
