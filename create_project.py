import os

folders_files = [
    "app/__init__.py",
    "app/models.py",
    "app/utils.py",
    "app/routes/student.py",
    "app/routes/faculty.py",
    "app/routes/admin.py",
    "app/routes/auth.py",
    "app/templates/layout.html",
    "app/templates/index.html",
    "app/templates/booking_form.html",
    "app/templates/student_dashboard.html",
    "app/templates/faculty_dashboard.html",
    "app/templates/admin_dashboard.html",
    "app/templates/view_booking.html",
    "app/static/css/main.css",
    "app/static/js/main.js",
    "config.py",
    "requirements.txt",
    "run.py",
    "README.md"
]

for path in folders_files:
    folder = os.path.dirname(path)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)
    if not os.path.exists(path):
        with open(path, "w") as f:
            pass  # create empty file
print("All folders and files created!")