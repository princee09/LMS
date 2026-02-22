"""
Student Statistics Viewer
Run this to see student stats in a nice format
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from smart_attendance.models import Student, AttendanceRecord
from accounts.models import CustomUser

print("="*80)
print(" "*25 + "STUDENT STATISTICS DASHBOARD")
print("="*80)

# Overall stats
total_students = Student.objects.count()
students_with_face = Student.objects.filter(is_face_enrolled=True).count()
total_users = CustomUser.objects.filter(role='STUDENT').count()

print(f"\n📊 OVERALL STATISTICS:")
print(f"   Total Students: {total_students}")
print(f"   Students with Face Enrolled: {students_with_face}")
print(f"   Face Enrollment Rate: {(students_with_face/total_students*100):.1f}%" if total_students > 0 else "   Face Enrollment Rate: 0%")

# Class-wise breakdown
print(f"\n📚 CLASS-WISE BREAKDOWN:")
from django.db.models import Count
classes = Student.objects.values('class_assigned__name', 'class_assigned__branch').annotate(
    student_count=Count('id')
).order_by('class_assigned__branch', 'class_assigned__name')[:10]

for cls in classes:
    if cls['class_assigned__name']:
        print(f"   {cls['class_assigned__name']} ({cls['class_assigned__branch']}): {cls['student_count']} students")

# Sample students
print(f"\n👥 SAMPLE STUDENTS (First 10):")
print(f"{'UID':<12} {'Name':<25} {'Class':<20} {'Face Enrolled':<15} {'Attendance %'}")
print("-"*80)

students = Student.objects.select_related('user', 'class_assigned').all()[:10]
for student in students:
    name = student.user.get_full_name()[:24]
    class_name = student.class_assigned.name if student.class_assigned else 'N/A'
    face_status = '✅ Yes' if student.is_face_enrolled else '❌ No'
    attendance = f"{student.get_attendance_percentage():.1f}%"
    
    print(f"{student.uid:<12} {name:<25} {class_name:<20} {face_status:<15} {attendance}")

# Attendance stats
print(f"\n📈 ATTENDANCE STATISTICS:")
total_records = AttendanceRecord.objects.count()
present_records = AttendanceRecord.objects.filter(status='present').count()

print(f"   Total Attendance Records: {total_records}")
print(f"   Present Records: {present_records}")
if total_records > 0:
    print(f"   Overall Attendance Rate: {(present_records/total_records*100):.1f}%")

print("\n" + "="*80)
print("💡 TIP: Login to Django Admin for full details: http://127.0.0.1:8000/admin/")
print("="*80)
