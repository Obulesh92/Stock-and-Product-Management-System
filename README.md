# Inventory Management System (Python + MySQL)

A command-line Inventory Management System built with **Python** and
**MySQL**. The application supports two types of users: store owners
(admin) and customers. Owners can manage inventory and view sales
reports, while customers can browse available items, manage a cart, and
complete checkout.

## Features

### Owner / Admin

-   Owner login
-   Add new items to inventory
-   Remove items from inventory
-   Update item details, prices, and stock
-   View the complete inventory
-   View customer order details
-   View item-wise sales and profit reports
-   View revenue and itemized profit information

### Customer

-   Customer registration and login
-   Add items to cart
-   Remove items from cart
-   Modify cart items and quantities
-   View cart and order total
-   Checkout with a 5% tax calculation
-   View customer profile and previous orders

## Technology Stack

-   **Language:** Python
-   **Database:** MySQL
-   **Database driver:** `mysql-connector-python`
-   **Interface:** Command-line / terminal

## Project Structure

``` text
Inventory-Management-System/
│
├── index.py
└── IMS_PY_SQL/
    ├── __init__.py
    ├── database_connect.py
    ├── database_structure.py
    ├── owner.py
    ├── owner_operation.py
    ├── customer.py
    └── customer_operation.py
```

-   `index.py` --- starts the application by importing the project
    package.
-   `__init__.py` --- connects to MySQL, creates the required tables,
    and displays the main menu.
-   `database_connect.py` --- contains the MySQL connection
    configuration.
-   `database_structure.py` --- creates the database tables if they do
    not already exist.
-   `owner.py` and `owner_operation.py` --- owner login, dashboard, and
    inventory/report operations.
-   `customer.py` and `customer_operation.py` --- customer registration,
    login, cart, billing, and profile operations.

## Database Design

Create a MySQL database named `ims_database`. The application creates
these tables automatically when it starts:

  -----------------------------------------------------------------------
  Table                               Purpose
  ----------------------------------- -----------------------------------
  `Owner_data`                        Stores owner login details

  `Customer_data`                     Stores customer details

  `Item_details`                      Stores item names, selling prices,
                                      cost prices, and stock

  `Order_data`                        Stores completed order items

  `cart`                              Stores customers' cart items
  -----------------------------------------------------------------------

`Order_data` and `cart` reference `Customer_data` and `Item_details`
through foreign keys.

## Requirements

-   Python 3.12 or later recommended
-   MySQL Server
-   pip

Install the Python dependency:

``` bash
python -m pip install mysql-connector-python
```

## Setup and Run

### 1. Clone or download the project

Extract the project files to a folder on your computer and open that
folder in a terminal.

### 2. Create the database

Start MySQL and run:

``` sql
CREATE DATABASE ims_database;
```

### 3. Configure the MySQL connection

Open `IMS_PY_SQL/database_connect.py` and update the connection values
to match your local MySQL setup:

``` python
import mysql.connector

def data_connect():
    conn = mysql.connector.connect(
        host="localhost",
        user="YOUR_MYSQL_USERNAME",
        password="YOUR_MYSQL_PASSWORD",
        database="ims_database"
    )
    return conn
```

Do not commit real database passwords to a public repository. For a
production application, use environment variables or a secrets manager.

### 4. Start the application

Run this command from the project root directory:

``` bash
python index.py
```

The application connects to MySQL and creates the required tables if
they do not exist.

## Using the Application

When the program starts, the main menu provides:

``` text
1. Admin Login
2. Customer
3. Exit
```

-   Choose **Admin Login** to access owner inventory and reporting
    features. An owner record must exist in `Owner_data`.
-   Choose **Customer** to register a new customer or log in with an
    existing account.
-   Choose **Exit** to close the application.

To create an initial owner account, insert one directly into MySQL:

``` sql
INSERT INTO Owner_data (owner_name, owner_password)
VALUES ('admin', 'change_this_password');
```

Use your own secure password and do not reuse the example password.

## Important Notes

-   This is a learning/demo project with a terminal-based interface.
-   The current implementation stores passwords as plain text. This is
    **not secure for real-world use**. A production version should hash
    passwords using a suitable password-hashing library.
-   Keep database credentials private.
-   Test inventory, cart, and checkout operations with sample data
    before using the application with important records.
-   The checkout flow records order items and calculates a 5% tax; it
    does not integrate with a real payment gateway.

## Future Improvements

-   Add password hashing and stronger authentication.
-   Move database credentials to environment variables.
-   Add input validation and more robust error handling.
-   Use database transactions for cart and checkout operations.
-   Add product search and category management.
-   Build a web interface using Django/React or a desktop interface.
-   Add automated tests and logging.

## Author

** K Obuleshu **
