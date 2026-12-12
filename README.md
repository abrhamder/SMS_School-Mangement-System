# EduAddis School Management System (SMS)

> A Python command-line school management application backed by MySQL.

**Project website:** https://eduaddis.rf.gd  
**Application entry point:** `main.py`  
**Database connector:** MySQL Connector/Python

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Main Features](#2-main-features)
3. [Technology Stack and Dependencies](#3-technology-stack-and-dependencies)
4. [Project Structure](#4-project-structure)
5. [System Requirements](#5-system-requirements)
6. [Installation](#6-installation)
7. [MySQL Database Setup](#7-mysql-database-setup)
8. [Database Connection Configuration](#8-database-connection-configuration)
9. [Running the Application](#9-running-the-application)
10. [User Login and Roles](#10-user-login-and-roles)
11. [Module User Guide](#11-module-user-guide)
12. [Reports, PDF, and CSV](#12-reports-pdf-and-csv)
13. [ID Management](#13-id-management)
14. [Email Configuration](#14-email-configuration)
15. [How the Application Works](#15-how-the-application-works)
16. [Troubleshooting](#16-troubleshooting)
17. [Security and Maintenance](#17-security-and-maintenance)
18. [Online Project Information](#18-online-project-information)
19. [Current Package Notes](#19-current-package-notes)

---

## 1. Project Overview

EduAddis School Management System is a Python-based application designed to organize school administration and academic information in a MySQL database. It provides a menu-driven command-line interface for authorized staff.

The supplied project package contains functions for managing branches, staff, student admission and records, academic information, academic years, school email settings, student ID generation, dashboards, and reports.

The application uses a shared database connection and reusable helper functions. Most data operations are performed through SQL queries in the Python modules.

### Intended users

- School super administrators
- School administrators
- Staff members who are given system accounts and appropriate roles

### Main objectives

- Keep school information in a central database.
- Organize student and staff records.
- Manage academic structures such as classes, sections, and subjects.
- Generate student and staff identification information.
- Produce printable and exportable reports.
- Support branch-level email settings.

---

## 2. Main Features

| Module | Main purpose |
|---|---|
| Dashboard | Displays branch-related summary counts, including students, staff, classes, sections, and subjects. |
| Branch | Add, view, edit, and delete school branches. |
| Role | Manage staff roles and their prefixes. |
| Admission | Register students and maintain admission information. |
| Student Detail | View and search student records, including class and section views. |
| Staff | Add, view, search, edit, and delete staff records; filter staff by role. |
| Academic | Manage academic structures such as classes, sections, subjects, allocations, and schedules. |
| ID Management | Generate student IDs for a whole class or a selected class. |
| School Setting | Manage academic years and branch email settings. |
| Reports | Prepare student, staff, branch, role, class/section, subject, and class-schedule reports. |

The available actions depend on the selected menu and the database records configured for the school.

---

## 3. Technology Stack and Dependencies

### 3.1 Programming language

- **Python** — application logic and command-line interface.
- **MySQL** — persistent storage for school records.

Use **Python 3.12 or newer** as the recommended runtime. The supplied `main.py` contains f-string expressions that use modern Python syntax.

### 3.2 External Python libraries used by the source code

These libraries are imported by the supplied project files.

| Library / package | Used for | Imported in |
|---|---|---|
| `mysql-connector-python` | Connecting to MySQL and executing database queries | `database.py` |
| `prompt_toolkit` | Interactive terminal prompts and editing input | `functions.py`, `main.py`, and feature modules |
| `questionary` | Interactive dropdown and checkbox prompts | `functions.py` |
| `rich` | Formatted terminal tables and console output | `functions.py` |
| `bcrypt` | Hashing and checking account passwords | `functions.py` |
| `reportlab` | Creating PDF reports and barcode drawings | `functions.py` |

### 3.3 Python standard-library modules

The following are included with Python and do not need separate `pip install` commands:

| Module | Purpose |
|---|---|
| `datetime` | Date and time operations |
| `random` | Randomized portions of generated identifiers |
| `os` | Operating-system and file-path operations |
| `csv` | CSV report creation |
| `smtplib` | Sending email through SMTP |
| `ssl` | Secure SMTP connections |
| `email.message` | Building email messages |

### 3.4 Install all external dependencies

Open a terminal in the project directory and run:

```bash
python -m pip install --upgrade pip
python -m pip install mysql-connector-python prompt-toolkit questionary rich bcrypt reportlab
```

To verify the installed packages:

```bash
python -m pip show mysql-connector-python prompt-toolkit questionary rich bcrypt reportlab
```

To see all packages installed in the active Python environment:

```bash
python -m pip list
```

> The supplied ZIP does not include a `requirements.txt` file. The installation command above is based on the external imports found in the supplied Python source files.

---

## 4. Project Structure

The supplied source package contains the following Python files:

```text
EduAddis-SMS/
│
├── main.py
├── database.py
├── sql.py
├── functions.py
│
├── dashboard.py
├── branch.py
├── role.py
├── admission.py
├── student_detail.py
├── staff.py
├── academic.py
├── id_management.py
├── school_setting.py
├── report.py
│
└── classs.py
```

### File responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Application entry point, login process, and main navigation menu. |
| `database.py` | Creates the MySQL connection and a dictionary-based cursor. |
| `sql.py` | Shared SQL helper functions for common select, insert, update, delete, and lookup operations. |
| `functions.py` | Reusable input prompts, dropdowns, validation helpers, password functions, tables, ID generation, email functions, and PDF/CSV export functions. |
| `classs.py` | Defines the `Person`, `Student`, and `Staff` classes. |
| `dashboard.py` | Shows summary information for the selected branch. |
| `branch.py` | Branch management operations. |
| `role.py` | Staff role management operations. |
| `admission.py` | Student admission and admission-record operations. |
| `student_detail.py` | Student viewing and searching operations. |
| `staff.py` | Staff registration, viewing, searching, editing, and deletion. |
| `academic.py` | Academic structure management. |
| `id_management.py` | Student ID generation for classes. |
| `school_setting.py` | Academic-year and email configuration. |
| `report.py` | Report selection and PDF/CSV export workflows. |

### How the Python files connect

```text
                         main.py
                            |
          +-----------------+------------------+
          |                 |                  |
      Login/Menu        Feature modules    Dashboard
          |                 |
          |       +---------+-------------------------------+
          |       |         |       |       |       |       |
          |    branch     role  admission staff academic reports ...
          |       |         |       |       |       |
          +-------+---------+-------+-------+-------+
                            |
                      functions.py
                            |
                         sql.py
                            |
                       database.py
                            |
                         MySQL
```

The diagram is a conceptual view of the source-code dependencies. Individual modules import the shared database connection and helper functions where needed.

---

## 5. System Requirements

Before installation, prepare:

- Windows, Linux, or another operating system that supports Python.
- Python 3.12 or newer.
- MySQL Server.
- A MySQL database account with permission to create and modify the application's database tables.
- The project source files.
- An internet connection for installing Python packages and, if enabled, sending email.

You can check Python and pip:

```bash
python --version
python -m pip --version
```

You can check that MySQL is available using your MySQL client or database administration tool.

---

## 6. Installation

### Step 1: Extract the project

Extract the project ZIP into a folder, for example:

```text
C:\EduAddis\SMS
```

### Step 2: Open the project folder

```bash
cd C:\EduAddis\SMS
```

Use the actual folder where you extracted the source files.

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate it on Windows Command Prompt:

```bat
.venv\Scripts\activate.bat
```

Activate it on Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install mysql-connector-python prompt-toolkit questionary rich bcrypt reportlab
```

### Step 5: Prepare the database

Create the MySQL database and import the database schema supplied with your project. See [MySQL Database Setup](#7-mysql-database-setup).

### Step 6: Configure the connection

Edit `database.py` with the correct MySQL host, username, password, and database name. See [Database Connection Configuration](#8-database-connection-configuration).

### Step 7: Start the application

```bash
python main.py
```

---

## 7. MySQL Database Setup

The Python application expects a MySQL database containing the tables referenced in its SQL statements.

The source ZIP supplied for this README contains Python files only. It does **not** contain a database export or complete `CREATE TABLE` schema. Therefore, the exact database schema cannot be reconstructed reliably from this ZIP alone.

### Create the database

For example, using MySQL:

```sql
CREATE DATABASE eduaddis_sms
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Then import the correct SQL backup/schema for this version of EduAddis SMS.

If you have a database export named `database.sql`, you can import it from a terminal:

```bash
mysql -u root -p eduaddis_sms < database.sql
```

Or use a MySQL administration tool such as phpMyAdmin:

1. Open phpMyAdmin.
2. Select the database you created.
3. Open the **Import** tab.
4. Select the SQL file.
5. Start the import.
6. Confirm that the tables were created successfully.

### Database tables referenced by the source

The supplied Python files contain SQL queries referencing tables including:

- `branch`
- `role`
- `staff`
- `student`
- `academic_year`
- `class`
- `section`
- `section_allocation`
- `subject`
- `class_schedule`
- `email_settings`

Other columns and relationships are used by the queries. Use the matching database SQL export for the exact table definitions, indexes, constraints, and relationships.

> Do not create guessed tables or columns just to make the application start. Use the database schema that matches the application source version.

---

## 8. Database Connection Configuration

The database connection is centralized in `database.py`.

The supplied source currently contains this configuration:

```python
import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="database"
    )
    cursor = db.cursor(dictionary=True)

except mysql.connector.Error as error:
    print(f"\n{error}")
```

### Configure your own database

Change the connection values to match your MySQL installation:

```python
import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="eduaddis_sms"
    )

    cursor = db.cursor(dictionary=True)

except mysql.connector.Error as error:
    print(f"\nDatabase connection error: {error}")
```

Replace:

| Setting | Meaning | Example |
|---|---|---|
| `host` | MySQL server address | `localhost` |
| `user` | MySQL username | `root` |
| `password` | Password for that MySQL account | Your configured password |
| `database` | Database name | `eduaddis_sms` |

### Why `dictionary=True` is used

The project reads query results using column names, for example:

```python
staff["first_name"]
staff["role_id"]
```

A dictionary cursor returns each row as a dictionary, so the code can access values by their column names.

### Important connection notes

- The database must exist before the application starts.
- MySQL Server must be running.
- The configured account must have access to the selected database.
- The database name in `database.py` must match the database you imported.
- Keep database credentials private. Do not publish a real password in a public repository.

---

## 9. Running the Application

After configuring Python packages and MySQL:

```bash
python main.py
```

The application checks the database connection and displays a login prompt.

The login process in `main.py`:

1. Requests a username.
2. Requests a password.
3. Searches the `staff` table for the username.
4. Checks the submitted password using the password-checking helper in `functions.py`.
5. Loads the staff member's role information from the `role` table.
6. Opens the main menu when authentication succeeds.

If the login information is incorrect, the application displays an error and asks again.

### Main menu

The supplied `main.py` defines the following menu for the `superadmin` role:

```text
/Main

1. Dashboard
2. Branch
3. Role
4. Admission
5. Student Detail
6. Staff
7. Academic
8. ID Management
9. School Setting
10. Reports
```

Choose a menu number and follow the prompts displayed in the terminal.

---

## 10. User Login and Roles

The application authenticates staff accounts using the `staff` table and retrieves the role prefix from the `role` table.

The main menu shown in the supplied `main.py` is specifically guarded by:

```python
if staff["role_name"] == "superadmin":
```

This means the supplied main-menu implementation explicitly opens that menu for a staff account whose loaded role prefix is `superadmin`.

Although the project includes role-management and staff-role filtering functions, do not assume that every role already has a separate permission-based menu. Confirm the required access behavior in the current source before assigning accounts to real users.

### Password handling

The shared helper functions include:

- `hash_password(password)`
- `check_password(input_password, db_password)`

The source uses `bcrypt` for password hashing and checking.

---

## 11. Module User Guide

### 11.1 Dashboard

**File:** `dashboard.py`

The dashboard retrieves summary counts for the selected branch, including:

- Students
- Staff
- Classes
- Sections
- Subjects

It provides a quick overview of the branch's records.

### 11.2 Branch Management

**File:** `branch.py`

The branch module provides branch-management operations.

The shared SQL helpers include:

- `insert_branch(...)`
- `update_branch(...)`
- `delete_branch(...)`
- `select_all(...)`

Typical workflow:

1. Open **Branch**.
2. Select the required operation.
3. Enter the branch information requested by the program.
4. Review the entered information.
5. Confirm the operation when prompted.

### 11.3 Role Management

**File:** `role.py`

The role module manages staff roles.

The shared SQL functions include:

- `insert_role(role_name, prifix)`
- `update_role(role_name, prifix, id)`
- `delete_role(role_name, id)`

A role prefix is also used by the application when loading a staff member's role.

### 11.4 Student Admission

**File:** `admission.py`

The admission module handles student registration and student-record maintenance.

The supplied source includes workflows for:

- Selecting a branch.
- Selecting a class and section.
- Selecting an academic year.
- Entering student name and personal information.
- Selecting gender.
- Entering date-of-birth information.
- Entering contact information.
- Entering parent information.
- Entering additional student information such as religion, blood group, and mother tongue.
- Setting up a student username and password.
- Reviewing information before confirming the operation.
- Updating and deleting student records.

The exact required fields and validation rules are determined by the current source code and database schema.

**Recommended workflow:**

1. Configure branches, academic years, classes, and sections first.
2. Open **Admission**.
3. Select the student's branch.
4. Select the appropriate academic year, class, and section.
5. Enter the requested student information.
6. Review the information carefully.
7. Confirm the registration.
8. Verify that the student record was saved.

### 11.5 Student Detail

**File:** `student_detail.py`

The student-detail module provides student viewing and search operations.

The supplied menu includes:

- View all students.
- View students in a specific class.
- View students in a specific section.
- Search by student ID.
- Search by student name.

**Recommended workflow:**

1. Open **Student Detail**.
2. Select **View Student** or **Search Student**.
3. Choose the requested view or search method.
4. Enter or select the required student information.
5. Review the displayed record.

### 11.6 Staff Management

**File:** `staff.py`

The staff module includes:

- View all staff.
- Filter staff by role.
- Search staff.
- Add staff.
- Edit staff.
- Delete staff.

The registration workflow requests personal information and account information. It also uses the role and branch records.

**Recommended workflow:**

1. Create the branch.
2. Create the required role.
3. Open **Staff**.
4. Select **Add Staff**.
5. Enter the required staff details.
6. Select the appropriate role and branch when prompted.
7. Enter the account information.
8. Review and confirm the registration.

### 11.7 Academic Management

**File:** `academic.py`

The academic module is responsible for academic structures. The SQL helper file references:

- Classes.
- Sections.
- Subjects.
- Section allocation.
- Class schedules.

The `class_schedule` queries reference period fields such as `period_1`, `period_2`, and other period columns.

**Recommended setup order:**

1. Configure the branch.
2. Configure the academic year.
3. Create the classes.
4. Create the sections.
5. Allocate sections where required.
6. Register subjects.
7. Assign subjects to the appropriate classes.
8. Configure class schedules.

Use the prompts in the Academic menu to complete each operation.

### 11.8 ID Management

**File:** `id_management.py`

The ID Management menu includes:

- Generate IDs for a whole class.
- Generate IDs for a specific class.

The shared functions in `functions.py` include ID-related helpers such as:

- `generate_staff_id(...)`
- `generate_student_id(...)`
- `generate_id(persons, role)`

The generated ID format depends on the branch, role/prefix, and generation parameters used by the source.

### 11.9 School Settings

**File:** `school_setting.py`

The School Setting menu contains:

```text
1. Academic Year
2. Email Setting
3. Return
```

#### Academic Year

The academic-year submenu includes:

- View academic years.
- Add an academic year.
- Assign the default academic year.
- Edit an academic year.
- Delete an academic year.

Configure the correct academic year before registering students.

#### Email Setting

The email-setting submenu includes:

- Add email settings.
- Edit email settings.
- Send a test email.

The supplied implementation uses SMTP settings and includes options for SMTP protocol, port, SSL encryption, and authentication.

### 11.10 Reports

**File:** `report.py`

The report menu includes:

1. Student Report
2. Staff Report
3. Branch Report
4. Role Report
5. Class and Section Report
6. Subject Report
7. Class Schedule Report

The report workflow offers PDF and CSV generation through helper functions in `functions.py`.

---

## 12. Reports, PDF, and CSV

**Main files:** `report.py`, `functions.py`

The shared report functions are:

```python
generate_pdf(title, headers, datas)
generate_csv(title, headers, datas)
```

### PDF reports

The PDF implementation uses ReportLab. The source imports page-size, style, table, and barcode utilities from ReportLab.

The PDF helper is responsible for creating a formatted report from:

- A report title.
- Column headers.
- Data rows.

### CSV reports

The CSV helper uses Python's built-in `csv` module to write tabular data to a CSV file.

CSV files can be opened with spreadsheet applications that support CSV format.

### Generate a report

1. Open **Reports**.
2. Select the required report category.
3. Choose the available output format.
4. Follow the prompts.
5. Open the generated file using the location printed or configured by the report function.

> The ZIP contains the report-generation source code, but the exact output folder and filename convention should be checked in the current `functions.py` implementation.

---

## 13. ID Management

The system includes ID-generation helpers for staff and students.

The helper functions are defined in `functions.py`:

```python
generate_staff_id(branch_id, prifix, len_digit, start_digit_from=1)

generate_student_id(branch_id, prifix, len_digit, start_digit_from=1)

generate_id(persons, role)
```

The ID Management menu currently provides class-based student ID generation workflows.

Before generating IDs:

1. Confirm that the branch exists.
2. Confirm that student records exist.
3. Confirm that the students belong to the correct class.
4. Select the whole-class or specific-class option.
5. Review the generated IDs.

Keep a database backup before performing large-scale ID operations.

---

## 14. Email Configuration

**Files:** `school_setting.py`, `functions.py`

The system has branch-level email configuration and email helper functions.

The shared helper functions include:

- `send_emails(branch_id, receiver_email, subject, body)`
- `email_register_staff(...)`
- `email_register_student(...)`

### Configure email

1. Open **School Setting**.
2. Open **Email Setting**.
3. Add or edit the email configuration for the required branch.
4. Select SMTP as the protocol.
5. Enter the sender email and SMTP username.
6. Enter the SMTP port supported by your email provider.
7. Select the encryption option.
8. Configure SMTP authentication.
9. Save the settings.
10. Use **Send Test Email** to check the configuration.

The supplied source presents SMTP port `465` and SSL as the available selections in its email-setting prompts. Confirm that these match the provider's current SMTP requirements.

### Email requirements

- A working internet connection.
- A valid sender email account.
- Correct SMTP server/provider configuration.
- Correct authentication details when authentication is enabled.
- A valid recipient email address.

Do not publish SMTP passwords or account credentials in source control or public documentation.

---

## 15. How the Application Works

The application follows a menu-driven workflow.

### Startup and authentication

```text
Start application
       |
       v
Connect to MySQL
       |
       v
Request username and password
       |
       v
Find staff account
       |
       v
Check password
       |
       v
Load role information
       |
       v
Open permitted main menu
       |
       v
Select a module
       |
       v
Run module operations
       |
       v
Read/write MySQL records
```

### Shared database access

Feature modules import the shared connection and cursor from `database.py`. This avoids creating a separate connection in every module.

### Shared helper functions

`functions.py` centralizes common tasks such as:

- Reading user input.
- Showing dropdowns and checkboxes.
- Displaying tables.
- Validating and checking passwords.
- Selecting branches and roles.
- Finding academic-year information.
- Sending emails.
- Generating IDs.
- Exporting PDF and CSV reports.

### SQL helper functions

`sql.py` contains reusable SQL operations for common entities. Other modules also contain their own SQL statements for module-specific workflows.

---

## 16. Troubleshooting

### MySQL connection error

**Possible causes:**

- MySQL Server is stopped.
- Incorrect host, username, or password.
- Database does not exist.
- Database name is incorrect.
- The MySQL account lacks permission.

**Checks:**

1. Start MySQL Server.
2. Confirm the credentials in `database.py`.
3. Confirm that the database exists.
4. Confirm that the required SQL schema has been imported.
5. Test the same credentials using your MySQL client.

### `ModuleNotFoundError`

Example:

```text
ModuleNotFoundError: No module named 'questionary'
```

Install the missing package in the same Python environment used to run the application:

```bash
python -m pip install questionary
```

If several packages are missing, install all dependencies:

```bash
python -m pip install mysql-connector-python prompt-toolkit questionary rich bcrypt reportlab
```

### `Access denied for user`

Check the MySQL username, password, host, and permissions.

### `Unknown database`

The database configured in `database.py` does not exist or the name is incorrect. Create the database and import the matching schema.

### `Table doesn't exist`

The database schema has not been imported, or the imported schema does not match this source-code version.

### `Unknown column`

The code and database schema may be from different versions. Use the matching SQL export and verify the table definition before changing queries.

### Email is not sent

Check:

- SMTP provider settings.
- SMTP port and encryption.
- Authentication settings.
- Sender and recipient email addresses.
- Internet connectivity.
- Provider security requirements.

### PDF generation error

Confirm that ReportLab is installed:

```bash
python -m pip show reportlab
```

Install it if necessary:

```bash
python -m pip install reportlab
```

### CSV or PDF file cannot be found

Check the output path used in `generate_csv()` or `generate_pdf()` in `functions.py`. Confirm that the application has permission to create files in that folder.

---

## 17. Security and Maintenance

### Database security

- Use a dedicated MySQL account for the application instead of relying on an unrestricted administrator account.
- Use a strong database password.
- Limit database permissions to what the application needs.
- Back up the database regularly.
- Keep database credentials out of public repositories.

### User-account security

- Use strong passwords for staff accounts.
- Keep account credentials private.
- Assign roles carefully.
- Review staff accounts periodically.
- Do not share administrator accounts.

### Backups

Back up the database before:

- Updating the application.
- Importing a new database schema.
- Performing bulk student or staff changes.
- Deleting records.
- Making major academic-year changes.

Example database backup command:

```bash
mysqldump -u root -p eduaddis_sms > eduaddis_sms_backup.sql
```

Example restore command:

```bash
mysql -u root -p eduaddis_sms < eduaddis_sms_backup.sql
```

Replace `eduaddis_sms` with the actual database name.

### Maintenance checklist

- Verify MySQL connectivity.
- Keep Python dependencies updated in a controlled environment.
- Test login after changes.
- Test student and staff registration.
- Test academic setup.
- Test PDF and CSV reports.
- Test email delivery when email is enabled.
- Keep a recent database backup.

---

## 18. Online Project Information

**EduAddis website:** https://eduaddis.rf.gd

Use the project website as the online reference point for EduAddis information.

Suggested documentation pages or sections for the website:

- Project introduction.
- System requirements.
- Installation and setup.
- Database configuration.
- Module-by-module user guide.
- Staff and role guidance.
- Report generation.
- Email setup.
- Frequently asked questions.
- Contact and support information.
- Version history and release notes.

**Website verification note:** The website address was supplied for this documentation task, but its pages could not be retrieved during preparation. Therefore, this README does not claim that particular online documentation pages or website features are currently published there. Confirm the live website content before linking to individual pages.

---

## 19. Current Package Notes

This README is based on the supplied `SMSs.zip` source package.

The package contains these 15 Python files:

- `academic.py`
- `admission.py`
- `branch.py`
- `classs.py`
- `dashboard.py`
- `database.py`
- `functions.py`
- `id_management.py`
- `main.py`
- `report.py`
- `role.py`
- `school_setting.py`
- `sql.py`
- `staff.py`
- `student_detail.py`

The supplied ZIP does not include:

- A database `.sql` export or complete schema.
- A `requirements.txt` file.
- Automated test files.
- A separate installation script.
- Website page content or verified deep links.

These items should be added to the project repository when available so that a new installation can be reproduced consistently.

### Suggested files to add in a future release

```text
EduAddis-SMS/
│
├── README.md
├── requirements.txt
├── database/
│   └── eduaddis_sms.sql
├── docs/
│   ├── installation.md
│   ├── database-setup.md
│   ├── user-guide.md
│   └── troubleshooting.md
│
└── [application Python files]
```

### Version information

The supplied source package does not declare a formal application version. Add a version number and release date when publishing a tagged release.

---

## Support

For project information, visit:

**https://eduaddis.rf.gd**

For technical support, use the official contact information published by the project owner.
