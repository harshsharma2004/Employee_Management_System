# Employee Management System

A clean, user-friendly web application built with **Python** and **Flask** to manage employer records. It offers complete **CRUD (Create, Read, Update, Delete)** operations through a responsive interface.

![demo](https://github.com/bharathkukka/Employer-Management-System/blob/91a9d71f0305d402c307e49b6787affbb67ae43b/Data/dashboard.png)
---

## 🚀 Key Features

* **Dashboard Overview**
  View all employee records in a centralized, organized table.

* **Add Employers**
  Quickly add new employee with essential details: name, company, email, and contact information.
  
![add](https://github.com/bharathkukka/Employer-Management-System/blob/91a9d71f0305d402c307e49b6787affbb67ae43b/Data/addemployee.png)

* **Edit Records**
  Seamlessly update existing employee information.

* **Delete Employers**
  Remove records with a built-in confirmation step to prevent mistakes.

![demo](https://github.com/bharathkukka/Employer-Management-System/blob/91a9d71f0305d402c307e49b6787affbb67ae43b/Data/employeeadded.png)
  
* **Dynamic Search**
  Instantly filter employers by name, company, or email.

![search](https://github.com/bharathkukka/Employer-Management-System/blob/91a9d71f0305d402c307e49b6787affbb67ae43b/Data/search.png)  

* **Flash Notifications**
  Receive instant feedback after creating, updating, or deleting records.

* **Responsive Design**
  Built with **Bootstrap 5**, the UI works smoothly across desktops, tablets, and smartphones.

---

## 🛠 Technology Stack

* **Backend:** Python 3
* **Framework:** Flask
* **Database:** SQLite
* **ORM:** Flask-SQLAlchemy
* **Templating:** Jinja2
* **Frontend:** HTML, CSS, Bootstrap 5

---

## 📁 Project Structure

```
Employee-Management-System/
├── instance/
│   └── employers.db         # Auto-generated SQLite database
├── templates/
│   ├── base.html            # Main layout with navigation
│   ├── index.html           # Dashboard view
│   ├── add.html             # Form to add a new employer
│   └── edit.html            # Form to update employer details
├── venv/                    # Python virtual environment
├── app.py                   # Core Flask application
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

---

## ⚙️ Getting Started

### 1. Prerequisites

Ensure Python 3 is installed. Download it from [python.org](https://www.python.org/).

### 2. Clone the Repository

```bash
git clone [your-repository-url]
cd Employer-Management-System
```

### 3. Create and Activate Virtual Environment

**On macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**

```bash
python -m venv venv
.\venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your browser to start using the system.

---

## 🧭 How to Use

* **View Records:** The homepage displays all employers in a table.
* **Add Employer:** Click **“Add New Employer”**, complete the form, and submit.
* **Edit Employer:** Click **“Edit”** next to any record, modify, and save.
* **Delete Employer:** Click **“Delete”** and confirm to remove a record.
* **Search:** Use the search bar to filter employers in real-time.

---

## 🗄️ Database

This application uses **SQLite**, a lightweight embedded database. The `employers.db` file is created automatically inside the `instance/` folder upon first run. No manual setup needed.

---

## 🌟 Future Improvements

* **User Authentication:** Add admin login and access control.
* **Pagination:** Handle large data sets more efficiently.
* **Export Options:** Export records to CSV or PDF files.
* **Docker Support:** Add Dockerfile for containerized deployment.
* **PostgreSQL Integration:** Upgrade to PostgreSQL for production environments.

---
