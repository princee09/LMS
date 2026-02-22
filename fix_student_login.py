"""Fix student login by verifying and recreating accounts if needed"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from accounts.models import CustomUser
from smart_attendance.models import Student

print("="*60)
print("STUDENT LOGIN FIX UTILITY")
print("="*60)

# Check current state
total_students = Student.objects.count()
print(f"\nTotal Student profiles in database: {total_students}")

if total_students == 0:
    print("\n⚠️  No students found! Run: python manage.py generate_smart_data")
    exit(1)

# Check if CustomUser accounts exist
students_with_users = 0
students_without_users = []

for student in Student.objects.all()[:10]:  # Check first 10
    try:
        user = student.user
        if user:
            students_with_users += 1
    except:
        students_without_users.append(student.uid)

print(f"Students with CustomUser accounts (first 10): {students_with_users}/10")

if students_without_users:
    print(f"\n⚠️  Found students WITHOUT CustomUser: {students_without_users}")
else:
    print("\n✅ All checked students have CustomUser accounts")

# Test login for first 3 students
print("\n" + "="*60)
print("TESTING LOGIN (First 3 students):")
print("="*60)

from django.contrib.auth import authenticate

for i in range(1, 4):
    uid = f"STU{i:04d}"
    password = f"{uid}@123"
   
    user = CustomUser.objects.filter(username=uid).first()
    if not user:
        print(f"\n{uid}: ❌ USER NOT FOUND")
        continue
    
    print(f"\n{uid}:")
    print(f"  Username: {user.username}")
    print(f"  Role: {user.role}")
    print(f"  Active: {user.is_active}")
    
    # Test authentication
    auth_user = authenticate(username=uid, password=password)
    if auth_user:
        print(f"  ✅ LOGIN WORKS with password: {password}")
    else:
        print(f"  ❌ LOGIN FAILS with password: {password}")
        print(f"  Checking password hash...")
        if user.check_password(password):
            print(f"  ✅ Password hash is correct")
        else:
            print(f"  ❌ Password hash is WRONG - FIXING...")
            user.set_password(password)
            user.save()
            print(f"  ✅ Password reset to: {password}")

print("\n" + "="*60)
print("DONE")
print("="*60)
print("\nTry logging in with:")
print("Username: STU0001")
print("Password: STU0001@123")
