import sys
from pathlib import Path
sys.path.insert(0, 'src')

from services.downloads_service import DownloadsService

# סריקת תיקיית ההורדות
downloads_path = Path.home() / 'Downloads'
service = DownloadsService(str(downloads_path))
result = service.scan_downloads()

if result['success']:
    stats = result['stats']
    
    print(f"📊 ניתוח תיקיית ההורדות")
    print("=" * 50)
    print(f"\n📈 סטטיסטיקה כללית:")
    print(f"   סה\"כ קבצים: {stats['total_files']}")
    print(f"   גודל כולל: {stats['total_size_mb']:.2f} MB")
    
    print(f"\n📁 קבצים לפי קטגוריה:")
    for cat, data in sorted(stats['by_category'].items()):
        print(f"   • {cat}: {data['count']} קבצים ({data['size_mb']:.2f} MB)")
    
    print(f"\n📄 10 סוגי הקבצים המובילים:")
    sorted_exts = sorted(stats['by_extension'].items(), key=lambda x: x[1]['count'], reverse=True)[:10]
    for ext, data in sorted_exts:
        print(f"   • {ext}: {data['count']} קבצים ({data['size_mb']:.2f} MB)")
else:
    print(f"❌ שגיאה: {result['message']}")
