
# Stock and Product Management System

A Python-based Stock and Product Management System designed to track products, monitor inventory, and manage stock availability using a SQL database.

## Features

- Add new products to inventory.
- View all available products and stock details.
- Update product information and stock quantities.
- Delete product records.
- Track product availability and inventory levels.
- Perform database operations using Python and SQL.
- Maintain accurate and organized inventory records.

## Technology Stack

- **Programming Language:** Python
- **Database:** MySQL
- **Database Connectivity:** mysql-connector-python
- **Interface:** Command-Line / Terminal

## Project Structure

```text
Stock-and-Product-Management-System/
│
├── main.py
├── database.py
├── operations.py
└── README.md
```

## Requirements

- Python 3.x
- MySQL Server
- pip

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Stock-and-Product-Management-System
```

### 3. Install Dependencies

```bash
python -m pip install mysql-connector-python
```

### 4. Create MySQL Database

```sql
CREATE DATABASE stock_management;
```

### 5. Configure Database Connection

Update your MySQL credentials in the database configuration file.

```python
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="YOUR_MYSQL_USERNAME",
    password="YOUR_MYSQL_PASSWORD",
    database="stock_management"
)
```

### 6. Run the Application

```bash
python main.py
```

## CRUD Operations

| Operation | Description |
|---|---|
| Create | Add new product records |
| Read | Retrieve product and stock details |
| Update | Modify product information and quantities |
| Delete | Remove product records |

## Learning Outcomes

- Python and SQL database integration.
- Implementation of CRUD operations.
- Product and inventory management.
- SQL queries and database connectivity.
- Database record handling using Python.

## Future Enhancements

- Add product search functionality.
- Implement low-stock alerts.
- Generate inventory reports.
- Add a graphical user interface.
- Improve input validation and error handling.

## Author

**K. Obuleshu**
