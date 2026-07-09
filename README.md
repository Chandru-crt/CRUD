# Inventory Management System

A minimalistic full-stack Inventory Management System built with **Flask**, **MySQL**, and vanilla **HTML/CSS/JavaScript**. This project implements core CRUD (Create, Read, Update, Delete) operations with a clean, professional UI.

> **Project Status:** ~60–70% complete — focuses on essential features, leaving room for future enhancements.

---

## Features

- **Admin Login/Logout** — Simple session-based authentication
- **Dashboard** — Summary cards showing total products, categories, and low stock items
- **Product Management** — Full CRUD operations (Add, View, Edit, Delete)
- **Search** — Search products by name or category
- **Form Validation** — Client-side and server-side validation
- **Responsive Design** — Works on desktop and mobile devices

---

## Tech Stack

| Layer      | Technology           |
|------------|----------------------|
| Frontend   | HTML, CSS, JavaScript |
| Backend    | Python Flask          |
| Database   | MySQL                 |
| API Style  | RESTful Routes        |

---

## Folder Structure

```
Inventory-Management/
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── products.html
│   ├── add_product.html
│   └── edit_product.html
│
├── app.py              # Main Flask application
├── models.py           # Database initialization & helpers
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## Database Schema

### Products Table

| Column        | Type           | Description          |
|---------------|----------------|----------------------|
| id            | INT (PK, AI)   | Unique identifier    |
| product_name  | VARCHAR(255)   | Name of the product  |
| category      | VARCHAR(100)   | Product category     |
| quantity       | INT            | Stock quantity        |
| price         | DECIMAL(10,2)  | Product price        |
| supplier      | VARCHAR(255)   | Supplier name        |
| created_at    | TIMESTAMP      | Record creation time |

---

## Setup Instructions

### Prerequisites

- Python 3.8+
- MySQL Server (running on localhost)
- pip (Python package manager)

### Installation

1. **Clone or download** this project.

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure MySQL credentials** in `config.py`:
   ```python
   MYSQL_HOST = 'localhost'
   MYSQL_USER = 'root'
   MYSQL_PASSWORD = 'your_password'  # Set your MySQL password
   MYSQL_DB = 'inventory_db'
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open in browser:**
   ```
   http://localhost:5000
   ```

### Default Login Credentials

| Field    | Value      |
|----------|------------|
| Username | `admin`    |
| Password | `admin123` |

---

## Future Enhancements

- User Registration & Multiple Roles
- Purchase & Sales Management
- Reports and Charts
- Export to Excel/PDF
- Pagination
- Audit Logs & Activity History
- Supplier CRUD Module
- JWT Authentication

---

## License

This project is for educational purposes (college mini-project).
