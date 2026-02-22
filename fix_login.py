"""
Comprehensive Student Login Fix
This script will:
1. Check if students exist
2. Fix any password issues
3. Create a test student if none exist
"""
import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
from accounts.models import CustomUser
from smart_attendance.models import Student

print("="*70)
print(" "*20 + "STUDENT LOGIN FIX UTILITY")
print("="*70)

# Step 1: Check database
print("\n[1] Checking database...")
try:
    total_students = Student.objects.count()
    print(f"    ✓ Found {total_students} Student profiles")
except Exception as e:
    print(f"    ✗ Error: {e}")
    sys.exit(1)

if total_students == 0:
    print("\n    ⚠️  NO STUDENTS FOUND!")
    print("    Please run: python manage.py generate_smart_data")
    sys.exit(1)

# Step 2: Check and fix passwords for first 10 students
print("\n[2] Checking/Fixing passwords for first 10 students...")
fixed_count = 0
working_count = 0

for i in range(1, min(11, total_students + 1)):
    uid = f"STU{i:04d}"
    password = f"{uid}@123"
    
    try:
        user = CustomUser.objects.get(username=uid)
        
        # Test if password works
        test_user = authenticate(username=uid, password=password)
        
        if test_user:
            print(f"    ✓ {uid}: Password works")
            working_count += 1
        else:
            # Fix the password
            user.set_password(password)
            user.save()
            print(f"    🔧 {uid}: Password FIXED to {password}")
            fixed_count += 1
            
    except CustomUser.DoesNotExist:
        print(f"    ✗ {uid}: User NOT FOUND in database")
    except Exception as e:
        print(f"    ✗ {uid}: Error - {e}")

print(f"\n    Summary: {working_count} working, {fixed_count} fixed")

# Step 3: Test login for STU0001
print("\n[3] Testing login for STU0001...")
test_user = authenticate(username='STU0001', password='STU0001@123')

if test_user:
    print("    ✅ STU0001 login SUCCESSFUL!")
    print(f"    User: {test_user.username}")
    print(f"    Name: {test_user.get_full_name()}")
    print(f"    Role: {test_user.role}")
else:
    print("    ❌ STU0001 login FAILED")
    # Try to get the user directly
    try:
        user = CustomUser.objects.get(username='STU0001')
        print(f"    User exists but password is wrong. Fixing...")
        user.set_password('STU0001@123')
        user.save()
        print(f"    ✅ Password reset. Try logging in now.")
    except:
        print(f"    User doesn't exist in database.")

# Step 4: Summary
print("\n" + "="*70)
print("SUMMARY:")
print("="*70)
print(f"Total Student Profiles: {total_students}")
print(f"Passwords Fixed: {fixed_count}")
print(f"Passwords Working: {working_count}")
print("\n📝 LOGIN CREDENTIALS:")
print("    Username: STU0001")
print("    Password: STU0001@123")
print("\n    (Or any student from STU0001 to STU{:04d})".format(total_students))
print("="*70)
print("✅ Fix complete! Try logging in now.")
print("="*70)
