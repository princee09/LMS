import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')
django.setup()

try:
    from smart_attendance.models import Student, Teacher, Class
    print("✓ Models imported successfully!")
    print(f"✓ Student model: {Student}")
    print(f"✓ Teacher model: {Teacher}")
    print(f"✓ Class model: {Class}")
except Exception as e:
    print(f"✗ Error importing models: {e}")
    import traceback
    traceback.print_exc()
