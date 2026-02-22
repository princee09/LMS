import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_campus.settings')

try:
    django.setup()
    print("✓ Django setup successful")
    
    from smart_attendance.models import Student, Teacher, Class
    print("✓ Models imported successfully")
    
    # Try to run check
    from django.core.management import call_command
    print("\nRunning Django check...")
    call_command('check')
    print("✓ Django check passed")
    
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
