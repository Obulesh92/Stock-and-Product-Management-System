print(">>> __init__.py started")

from .database_connect import data_connect
from .database_structure import table_structure
from .owner import *
from .customer import*
 
conn=data_connect()

current_cust=[]
 
current_owner=[]

table_structure(conn)

s=0

while True:
    if s==0:    
        print("=="*25)
        print("\t  INVENTORY MANAGEMENT SYSTEM")
        print("=="*25)
        s+=1
    print("\n1.Admin Login","  2.Customer","  3.Exit")
    choice = input("Enter your choice (1/2/3) : ")
    if choice.isdigit():
        if int(choice)==1:
            print()
            Owner_login(conn,current_owner)
        elif int(choice)==2:
            print()
            customer_login_register(conn,current_cust) 
            current_cust.clear()
        elif int(choice)==3:
            print()
            print("Exiting...")
            (conn.cursor()).close()
            exit()
            break
        else:
            print("--Please Enter valid Input !!!--")
    else:
        print("Please Enter valid Input !!!")
    