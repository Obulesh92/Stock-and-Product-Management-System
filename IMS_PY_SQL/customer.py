from .customer_operation import *
User_Module=[
"Add to Cart",
"Remove Cart",
"Modify Cart",
"View Cart",
"Billing",
"View Profile",
"Exit"]
c=0
def customer_dashboard(conn,current_cust):
    print()
    global c
    if c==0:
        print("\t","--"*15)
        print("\t\tCustomer Dashboard")
        print("\t","--"*15)
        c+=1
    for i, module in enumerate(User_Module):
        print(f"{i + 1}. {module}")
    cust_choice = input("Enter your choice: ")
    if cust_choice.isdigit():
        if int(cust_choice)==1:
            print()
            add_to_cart(conn,current_cust)
            customer_dashboard(conn,current_cust)
        elif int(cust_choice)==2:
            print()
            remove_cart(conn,current_cust)
            customer_dashboard(conn,current_cust)
        elif int(cust_choice)==3:
            print()
            modify_cart(conn,current_cust)
            customer_dashboard(conn,current_cust)
        elif int(cust_choice)==4:
            print()
            view_cart(conn,current_cust)
            customer_dashboard(conn,current_cust)
        elif int(cust_choice)==5:
            print()
            billing(conn,current_cust)
            customer_dashboard(conn,current_cust)        
        elif int(cust_choice)==6:
            print()
            view_profile(conn,current_cust)
            customer_dashboard(conn,current_cust)        
        elif int(cust_choice)==7:
            print()
            print("--Exiting Customer DashBoard ...--")
        else:
            print("\n--Invalid Option--")
    else:
        print("\n--Choice Should be a Number--")
        

def customer_login(conn,current_cust):
    print("\t","--"*10)
    print("\t    Customer Login")
    print("\t","--"*10)
    cursor= conn.cursor()
    cust_name=input("Enter the User Name : ").strip().capitalize()
    cust_password=input("Enter the Password : ").strip()
    cursor.execute("SELECT * FROM Customer_data WHERE cust_name = %s AND cust_password = %s",(cust_name, cust_password))
    owner = cursor.fetchone()
    if owner:
        current_cust.append(owner)
        customer_dashboard(conn, current_cust)
    else:
        print("\n--Invalid Credentials--\n")


def customer_Reg(conn, current_cust):
    print("\t", "--" * 10)
    print("\t  Customer Register")
    print("\t", "--" * 10)
    cursor = conn.cursor()
    cust_name = input("Enter the User Name : ").strip().capitalize()
    cust_password = input("Enter the Password : ").strip()
    cust_phone = input("Enter the Phone no : ").strip()
    if cust_name == "" or cust_password == "":
        print("\nPlease enter valid details...\n")
        customer_login_register(conn, current_cust)
        return
    if not cust_phone.isdigit() or len(cust_phone) != 10:
        print("\nPhone number must contain exactly 10 digits...\n")
        customer_login_register(conn, current_cust)
        return
    cursor.execute(
        "SELECT cust_id FROM Customer_data WHERE cust_phone_no = %s",
        (cust_phone,)
    )
    if cursor.fetchone():
        print("\nPhone number already exists...\n")
        customer_login_register(conn, current_cust)
        return
    cursor.execute(
        "SELECT COALESCE(MAX(cust_id), 100) + 1 FROM Customer_data"
    )
    cust_id = cursor.fetchone()[0]
    # Insert customer
    cursor.execute(
        """
        INSERT INTO Customer_data
        (cust_id, cust_name, cust_password, cust_phone_no)
        VALUES (%s, %s, %s, %s)
        """,
        (cust_id, cust_name, cust_password, cust_phone)
    )
    conn.commit()
    print("\nCustomer Registered Successfully!")
    print("Customer ID :", cust_id)
    customer_login_register(conn, current_cust)
    cursor.close()


def customer_login_register(conn,current_cust):
    print("\t","--"*15)
    print("\t   Customer Login & Register")
    print("\t","--"*15)
    print("\n1.Customer Login","  2.Customer Register","  3.Back to home")
    ch=input("Enter Your Choice (1/2/3) : ")
    if ch.isdigit():
        if int(ch)==1:
            print()
            customer_login(conn,current_cust)
        elif int(ch)==2:
            print()
            customer_Reg(conn,current_cust)
        elif int(ch)==3:
            print()
            print("<--Back to the Home\n")
        else:
            print("--Please Enter Valid Choice !!!--\n")
    else:
        print("--Please Enter Valid Choice like 1 or 2 or 3 --\n")