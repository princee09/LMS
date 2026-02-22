# 🎓 Smart Campus Management System

A comprehensive Django-based web application for automating university campus operations including attendance management, food pre-ordering, resource utilization, and remedial class scheduling.

## 📋 Project Overview

**Project Name:** Smart AI-Enabled LPU Campus Management System  
**Domain:** University Campus Automation  
**Tech Stack:** Python Django, HTML/CSS/JavaScript, SQLite  
**Target Users:** Students, Faculty, Campus Administration

## ✨ Features Implemented

### ✅ Module 1: Authentication & User Management
- **Role-Based Access Control** (Student, Faculty, Admin)
- Custom user model with profiles
- Secure login/logout system
- Role-specific dashboards with modern UI

### ✅ Module 2: Smart Attendance Management
- **One-Click Attendance Marking** for faculty
- Real-time attendance tracking
- Student attendance view with percentage calculation
- Course-wise attendance breakdown
- Attendance reports and analytics
- Support for manual and AI-based marking (extensible)

### 🚧 Module 3: Food Pre-ordering System (Coming Soon)
- Time-slot based ordering
- Congestion management
- Demand analytics

### 🚧 Module 4: Resource Management (Coming Soon)
- Classroom utilization tracking
- Faculty workload calculation

### 🚧 Module 5: Remedial Class System (Coming Soon)
- Makeup class scheduling
- Secure code-based attendance

## 🏗️ Project Structure

```
Project2PEP/
├── manage.py
├── requirements.txt
├── README.md
├── smart_campus/              # Main project settings
│   ├── settings.py
│   └── urls.py
├── accounts/                  # Authentication module
│   ├── models.py             # CustomUser, StudentProfile, FacultyProfile
│   ├── views.py              # Login, dashboards
│   ├── decorators.py         # Role-based access control
│   └── management/commands/
│       └── create_sample_data.py
├── attendance/               # Attendance module
│   ├── models.py            # Course, AttendanceSession, Attendance
│   ├── views.py             # Mark/view attendance
│   └── management/commands/
│       └── create_courses.py
├── static/
│   ├── css/
│   │   └── base.css         # Modern design system
│   └── js/
│       └── main.js
└── templates/
    ├── base.html
    ├── accounts/
    │   ├── login.html
    │   ├── student_dashboard.html
    │   ├── faculty_dashboard.html
    │   └── admin_dashboard.html
    └── attendance/
        ├── mark_attendance_list.html
        ├── mark_attendance.html
        └── view_attendance.html
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd C:\Users\suman\OneDrive\Desktop\Project2PEP
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Create sample data:**
   ```bash
   python manage.py create_sample_data
   python manage.py create_courses
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Access the application:**
   Open your browser and go to: `http://127.0.0.1:8000`

## 👤 Test Credentials

### Admin
- **Username:** `admin`
- **Password:** `admin123`
- **Access:** Full system access, analytics, user management

### Faculty
- **Username:** `faculty1`
- **Password:** `faculty123`
- **Access:** Mark attendance, view reports, schedule classes

### Student
- **Username:** `student1` or `student2`
- **Password:** `student123`
- **Access:** View attendance, order food, enter remedial codes

## 🎨 Design Highlights

- **Modern UI:** Glassmorphism effects, gradient backgrounds, smooth animations
- **Responsive Design:** Works on desktop and mobile devices
- **Color-Coded Status:** Visual indicators for attendance percentages
- **Interactive Elements:** Hover effects, auto-hiding alerts, confirmation dialogs

## 📊 Database Schema

### Key Models

**CustomUser**
- Role-based authentication (STUDENT, FACULTY, ADMIN)
- Profile picture, phone number
- One-to-One with StudentProfile or FacultyProfile

**Course**
- Course code, name, faculty assignment
- Many-to-Many with enrolled students
- Tracks semester, section, credit hours

**AttendanceSession**
- Groups attendance for a single class
- Tracks marking method (Manual/AI/QR)
- Links to Course and created_by Faculty

**Attendance**
- Individual student attendance record
- Status: PRESENT, ABSENT, LATE
- Unique constraint: one record per student per session

## 🔧 Technical Implementation

### Backend (Python/Django)
- **ORM:** Django models for database abstraction
- **Decorators:** `@student_required`, `@faculty_required`, `@admin_required`
- **Bulk Operations:** Efficient attendance marking for large classes
- **Query Optimization:** Select_related and prefetch_related for performance

### Frontend (HTML/CSS/JS)
- **CSS Variables:** Design tokens for consistent theming
- **Vanilla JavaScript:** Auto-hide messages, form validation
- **Django Templates:** Server-side rendering with template inheritance

### Security
- **CSRF Protection:** Django's built-in CSRF tokens
- **Role-Based Access:** Decorator-based view protection
- **Password Hashing:** Django's secure password storage

## 📈 Future Enhancements

1. **AI Face Recognition:** OpenCV + face_recognition library for automated attendance
2. **Email/SMS Notifications:** Celery + SMTP for parent notifications
3. **Food Ordering Module:** Complete implementation with payment integration
4. **Resource Analytics:** Classroom utilization heatmaps
5. **Mobile App:** React Native or Flutter companion app
6. **Export Features:** PDF/Excel reports for attendance

## 🎓 Academic Value

### Demonstrates:
- **Full-Stack Development:** Backend (Django) + Frontend (HTML/CSS/JS)
- **Database Design:** Normalized schema, relationships, indexing
- **System Architecture:** Modular design, separation of concerns
- **Real-World Problem Solving:** Addresses actual campus inefficiencies
- **Clean Code:** Well-documented, follows PEP 8 standards

### Independent Thinking:
- Custom attendance session grouping for efficient queries
- Exception-based marking (mark all present, uncheck absent)
- Role-based dashboard routing
- Extensible design for AI integration

## 📝 License

This project is created for educational purposes as part of LPU coursework.

## 👨‍💻 Developer

**Project:** Smart Campus Management System  
**Course:** Python Full Stack Development  
**University:** Lovely Professional University

---

**Note:** This is a working prototype demonstrating core functionality. Additional modules (Cafeteria, Resources, Remedial Classes) are planned for future iterations.
