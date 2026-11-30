
def table_structure(conn):
    cursor=conn.cursor()
    
    cursor.execute("CREATE TABLE IF NOT EXISTS Owner_data ( owner_id INT PRIMARY KEY auto_increment, owner_name VARCHAR(30), owner_password VARCHAR(20));")
    
    cursor.execute("CREATE TABLE IF NOT EXISTS Customer_data (cust_id INT PRIMARY KEY auto_increment,cust_name VARCHAR(30),cust_password VARCHAR(30),cust_phone_no VARCHAR(20));")
    
    cursor.execute("CREATE TABLE IF NOT EXISTS Item_details (item_id INT PRIMARY KEY auto_increment,item_name VARCHAR(30),selling_price DECIMAL(10,2),cost_price DECIMAL(10,2),stock INT);")
    
    cursor.execute("CREATE TABLE IF NOT EXISTS Order_data (ord_id INT PRIMARY KEY auto_increment,cust_id INT,item_id INT,quantity INT,FOREIGN KEY (cust_id) REFERENCES Customer_data(cust_id),FOREIGN KEY (item_id)REFERENCES Item_details(item_id) );")
    
    cursor.execute("create table IF NOT EXISTS cart(cart_id int primary key auto_increment,item_id int, cust_id int,quantity int,FOREIGN KEY (cust_id) REFERENCES Customer_data(cust_id),FOREIGN KEY (item_id) REFERENCES Item_details(item_id));")
    
    conn.commit()