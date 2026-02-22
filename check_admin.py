"""Check for admin users"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from accounts.models import CustomUser

print("="*60)
print("ADMIN USERS CHECK")
print("="*60)

# Check for superusers
superusers = CustomUser.objects.filter(is_superuser=True)
print(f"\nFound {superusers.count()} superuser(s):")

for user in superusers:
    print(f"\n  Username: {user.username}")
    print(f"  Email: {user.email}")
    print(f"  Is Active: {user.is_active}")
    print(f"  Is Staff: {user.is_staff}")
    print(f"  Is Superuser: {user.is_superuser}")

# Check for admin role users
admin_users = CustomUser.objects.filter(role='ADMIN')
print(f"\n\nFound {admin_users.count()} ADMIN role user(s):")

for user in admin_users:
    print(f"\n  Username: {user.username}")
    print(f"  Email: {user.email}")
    print(f"  Role: {user.role}")
    print(f"  Is Active: {user.is_active}")

print("\n" + "="*60)
if superusers.count() == 0 and admin_users.count() == 0:
    print("NO ADMIN USERS FOUND!")
    print("\nTo create an admin user, run:")
    print("  python manage.py createsuperuser")
else:
    print("\nCommon admin credentials (if you created them):")
    print("  Username: admin")
    print("  Password: admin123")
    print("\nOr check the list above for your admin username")
print("="*60)
