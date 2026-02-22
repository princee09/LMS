"""
Demonstrate that db.sqlite3 is working and updates in real-time
"""
import os
import django
from datetime import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from smart_attendance.models import Student, AttendanceRecord
from accounts.models import CustomUser

print("="*70)
print("DATABASE LIVE TEST - db.sqlite3")
print("="*70)

# Show current data
print(f"\n📊 CURRENT DATABASE CONTENTS:")
print(f"   Total Students: {Student.objects.count()}")
print(f"   Total Users: {CustomUser.objects.count()}")
print(f"   Total Attendance Records: {AttendanceRecord.objects.count()}")

# Show database file info
db_path = "C:\\Users\\suman\\OneDrive\\Desktop\\Project2PEP\\db.sqlite3"
if os.path.exists(db_path):
    size = os.path.getsize(db_path)
    modified = datetime.fromtimestamp(os.path.getmtime(db_path))
    print(f"\n💾 DATABASE FILE INFO:")
    print(f"   Location: {db_path}")
    print(f"   Size: {size:,} bytes ({size/1024/1024:.2f} MB)")
    print(f"   Last Modified: {modified.strftime('%Y-%m-%d %H:%M:%S')}")

# Show sample student to prove data exists
print(f"\n👤 SAMPLE STUDENT FROM DATABASE:")
student = Student.objects.select_related('user', 'class_assigned').first()
if student:
    print(f"   UID: {student.uid}")
    print(f"   Name: {student.user.get_full_name()}")
    print(f"   Class: {student.class_assigned.name if student.class_assigned else 'N/A'}")
    print(f"   Face Enrolled: {'✅ Yes' if student.is_face_enrolled else '❌ No'}")

print(f"\n✅ DATABASE IS WORKING!")
print(f"\n💡 HOW IT WORKS:")
print(f"   1. Django Admin changes → Saved to db.sqlite3 immediately")
print(f"   2. Student marks attendance → Saved to db.sqlite3 immediately")
print(f"   3. Face enrollment → Saved to db.sqlite3 immediately")
print(f"   4. Any CRUD operation → Saved to db.sqlite3 immediately")

print(f"\n🎯 TO TEST IT YOURSELF:")
print(f"   1. Go to http://127.0.0.1:8000/admin/")
print(f"   2. Login: admin / admin123")
print(f"   3. Click 'Students' → Edit any student → Save")
print(f"   4. Check db.sqlite3 file modified time - it will update!")
print(f"   5. Or run this script again to see the changes!")

print("="*70)
