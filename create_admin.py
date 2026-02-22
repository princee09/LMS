"""Create admin user if it doesn't exist"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from accounts.models import CustomUser

# Check if admin exists
admin_exists = CustomUser.objects.filter(username='admin').exists()

if admin_exists:
    print("✅ Admin user already exists!")
    print("\nCredentials:")
    print("  Username: admin")
    print("  Password: admin123")
else:
    # Create admin user
    admin = CustomUser.objects.create(
        username='admin',
        email='admin@lpu.edu',
        first_name='Admin',
        last_name='User',
        password=make_password('admin123'),
        role='ADMIN',
        is_staff=True,
        is_superuser=True,
        is_active=True
    )
    print("✅ Admin user created successfully!")
    print("\nCredentials:")
    print("  Username: admin")
    print("  Password: admin123")

print("\nAccess Django Admin at: http://127.0.0.1:8000/admin/")
