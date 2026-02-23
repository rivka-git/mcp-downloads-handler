import shutil
from pathlib import Path

downloads = Path.home() / "Downloads"

old_folders = [
    "Archives", "Audio", "Code", "Documents", "DP", 
    "Executables", "Images", "Other", "Videos",
    "אחר", "ארכיונים", "לימודים", "מערכות הפעלה", 
    "עד סוף טבת תשפה", "jm_qvTn6Mwxh0amuXg"
]

deleted = 0
for folder_name in old_folders:
    folder_path = downloads / folder_name
    if folder_path.exists():
        try:
            shutil.rmtree(folder_path)
            print(f"נמחק: {folder_name}")
            deleted += 1
        except:
            print(f"לא ניתן למחוק: {folder_name}")

print(f"\nנמחקו {deleted} תיקיות")
