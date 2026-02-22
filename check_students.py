"""Diagnostic script to check student accounts"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from accounts.models import CustomUser
from smart_attendance.models import Student

print("=" * 60)
print("STUDENT ACCOUNT DIAGNOSTIC")
print("=" * 60)

# Check total counts
total_users = CustomUser.objects.count()
total_students_smart = Student.objects.count()
student_users = CustomUser.objects.filter(role='STUDENT').count()

print(f"\nTotal CustomUsers: {total_users}")
print(f"Total Student role users: {student_users}")
print(f"Total Smart Attendance Students: {total_students_smart}")

# Check first few students
print("\n" + "=" * 60)
print("FIRST 5 STUDENTS:")
print("=" * 60)

for i in range(1, 6):
    uid = f"STU{i:04d}"
    print(f"\n{uid}:")
    
    # Check if CustomUser exists
    user = CustomUser.objects.filter(username=uid).first()
    if user:
        print(f"  ✓ CustomUser exists")
        print(f"  - Role: {user.role}")
        print(f"  - Active: {user.is_active}")
        print(f"  - Staff: {user.is_staff}")
        
        # Try to authenticate
        from django.contrib.auth import authenticate
        auth_user = authenticate(username=uid, password=f"{uid}@123")
        if auth_user:
            print(f"  ✓ Password works: {uid}@123")
        else:
            print(f"  ✗ Password fails: {uid}@123")
            # Check if password is set
            if user.has_usable_password():
                print(f"  - Has usable password: YES")
            else:
                print(f"  - Has usable password: NO")
    else:
        print(f"  ✗ CustomUser NOT found")
    
    # Check if Student profile exists
    student = Student.objects.filter(uid=uid).first()
    if student:
        print(f"  ✓ Student profile exists")
        print(f"  - Class: {student.class_assigned.name if student.class_assigned else 'None'}")
    else:
        print(f"  ✗ Student profile NOT found")

print("\n" + "=" * 60)
print("RECOMMENDATION:")
print("=" * 60)

if student_users == 0:
    print("\n⚠️  NO STUDENT USERS FOUND!")
    print("The generate_smart_data command created Student profiles but not CustomUser accounts.")
    print("\nFIX: Run the data generation command again or create CustomUser accounts manually.")
else:
    print(f"\n✓ Found {student_users} student users")
    if student_users != total_students_smart:
        print(f"⚠️  Mismatch: {total_students_smart} Student profiles but only {student_users} CustomUser accounts")

print("\n" + "=" * 60)
