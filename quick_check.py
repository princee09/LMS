"""Quick check - Write results to file"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from accounts.models import CustomUser
from smart_attendance.models import Student

with open('student_check_results.txt', 'w') as f:
    f.write("STUDENT CHECK RESULTS\n")
    f.write("="*60 + "\n\n")
    
    # Count students
    total_users = CustomUser.objects.count()
    student_users = CustomUser.objects.filter(role='STUDENT').count()
    smart_students = Student.objects.count()
    
    f.write(f"Total CustomUsers: {total_users}\n")
    f.write(f"Student role users: {student_users}\n")
    f.write(f"Smart Student profiles: {smart_students}\n\n")
    
    # Check first 3 students
    f.write("First 3 Students:\n")
    f.write("-"*60 + "\n")
    
    for i in range(1, 4):
        uid = f"STU{i:04d}"
        user = CustomUser.objects.filter(username=uid).first()
        student = Student.objects.filter(uid=uid).first()
        
        f.write(f"\n{uid}:\n")
        f.write(f"  CustomUser exists: {user is not None}\n")
        if user:
            f.write(f"  Username: {user.username}\n")
            f.write(f"  Role: {user.role}\n")
            f.write(f"  Active: {user.is_active}\n")
        
        f.write(f"  Student profile exists: {student is not None}\n")
    
    f.write("\n" + "="*60 + "\n")
    f.write("Check complete - see results above\n")

print("Results written to: student_check_results.txt")
