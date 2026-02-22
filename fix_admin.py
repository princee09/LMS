from django.contrib.auth import get_user_model

User = get_user_model()

# Check if admin exists
admin_users = User.objects.filter(username='admin')
print(f"Admin users found: {admin_users.count()}")

for user in admin_users:
    print(f"Username: {user.username}")
    print(f"Email: {user.email}")
    print(f"Is superuser: {user.is_superuser}")
    print(f"Is staff: {user.is_staff}")
    print(f"Role: {user.role}")
    print(f"Has usable password: {user.has_usable_password()}")
    print("---")

# If no admin, create one
if admin_users.count() == 0:
    print("Creating admin user...")
    admin = User.objects.create_superuser(
        username='admin',
        email='admin@smartcampus.edu',
        password='admin123',
        first_name='System',
        last_name='Administrator',
        role='ADMIN'
    )
    print(f"Admin created: {admin.username}")
else:
    # Reset password for existing admin
    admin = admin_users.first()
    admin.set_password('admin123')
    admin.is_superuser = True
    admin.is_staff = True
    admin.role = 'ADMIN'
    admin.save()
    print(f"Admin password reset for: {admin.username}")

print("\nAdmin credentials:")
print("Username: admin")
print("Password: admin123")
