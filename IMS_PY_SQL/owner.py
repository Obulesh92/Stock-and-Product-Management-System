from .owner_operation import *
Owner_Module=["Add Items to Inventory",
"Remove Item",
"Update Item",
"View Inventory",
"View User Details",
"View Report",
"Total Revenue & Itemized Profit",
"View profile",
"Exit"] 
c=0 
def Owner_dashboard(conn,current_owner):
    print()
    global c
    if c==0:
        print("\t","--"*15)
        print("\t\tOwner Dashboard")
        print("\t","--"*15)
        c+=1
    for i, module in enumerate(Owner_Module):
            print(f"{i + 1}. {module}")
    owner_choice = int(input("Enter your choice: "))
    if owner_choice == 1:
        print()
        add_inventory(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==2:
        print()
        remove_item(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==3:
        print()
        update_item(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==4:
        print()
        view_inventory(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==5:
        print()
        view_user_details(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==6:
        print()
        view_report(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==7:
        print()
        Total_revenue_Itemized_profit(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==8:
        print()
        view_profile(conn,current_owner)
        Owner_dashboard(conn,current_owner)
    elif owner_choice==9:
        print()
        current_owner.clear()
        print("--Exiting Owner DashBoard ...--")
        return
    else:
        print("--Invalid Choice--")
        Owner_dashboard(conn,current_owner)
    

def Owner_login(conn,current_owner):
    print("\t","--"*10)
    print("\t    Owner Login")
    print("\t","--"*10)
    cursor= conn.cursor()
    owner_name=input("Enter the User Name : ")
    owner_password=input("Enter the Password : ")
    cursor.execute(
    "SELECT * FROM Owner_data WHERE owner_name = %s AND owner_password = %s",
    (owner_name, owner_password))

    owner = cursor.fetchone()

    if owner:
        current_owner.append(owner)
        Owner_dashboard(conn, current_owner)
    else:
        print("\n--Invalid Credentials--\n")