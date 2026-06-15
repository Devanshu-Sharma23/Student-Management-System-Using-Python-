# Student Result Management System

A desktop-based Student Result Management System developed using Python, Tkinter, and SQLite. This application helps educational institutions manage courses, student records, and examination results efficiently through a user-friendly graphical interface.

## Features

### Login System

* Secure admin login
* Authentication-based dashboard access

### Course Management

* Add new courses
* Update course details
* Delete courses
* Search courses
* View all available courses

### Student Management

* Add student records
* Update student information
* Delete student records
* Search students by Roll Number
* Assign courses to students

### Result Management

* Add student marks
* Store examination results
* Prevent duplicate result entries
* Calculate percentages automatically

### View Results

* Search results by Roll Number
* Display marks and percentages
* Delete result records

## Technologies Used

* Python 3.x
* Tkinter (GUI)
* SQLite3 (Database)
* Pillow (Image Processing)

## Project Structure

```text
Student-Result-Management-System/
│
├── login.py
├── dashboard.py
├── student.py
├── course.py
├── result.py
├── view_result.py
├── create_db.py
├── RMS.db
│
├── images/
│   ├── logo_p.png
│   ├── bg.png
│   └── result.png
│
└── README.md
```

## Installation

### Clone Repository

```bash
git clone https://github.com/Devanshu-Sharma23/Student-Management-System-Using-Python.git
```

### Navigate to Project Folder

```bash
cd Student-Management-System-Using-Python
```

### Install Dependencies

```bash
pip install pillow
```

### Run Application

```bash
python login.py
```

## Default Login Credentials

```text
Username: admin
Password: admin
```

## Database

The project uses SQLite database:

```text
RMS.db
```

Tables:

* course
* student
* result

## Screenshots

Add screenshots of:

* Login Window
* Dashboard
* Course Management
* Student Management
* Result Management
* View Results

## Future Enhancements

* Export Results to PDF
* Student Login Portal
* Attendance Management
* Email Notifications
* Advanced Reports & Analytics

## Author

Devanshu Sharma

BCA Student | Python Developer | Data Analyst

## License

This project is developed for educational and learning purposes.
