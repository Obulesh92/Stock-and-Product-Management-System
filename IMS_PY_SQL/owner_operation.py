class Owner_Operations:
    def __init__(self,conn,current_owner):
        self.cursor=conn.cursor()
        self.owner=current_owner
     
    # Adding Items
    def add_inventory(self):
        item_name=input("Enter the Item Name : ").strip().capitalize()
        item_price=input("Enter the Item Selling Price : ").strip()
        item_cost_price=input("Enter the Item Cost Price : ").strip()
        item_stock=input("Enter the Item Stock : ").strip()
        if (item_name!="" and item_stock!="" and item_price!="" and item_cost_price!="") and(item_price.isdigit() and item_stock.isdigit() and item_cost_price.isdigit()):
            if(int(item_stock)>=0 and int(item_price)>=0):
                self.cursor.execute("insert into item_details (item_name,selling_price,cost_price,stock)  values  (%s,%s,%s,%s);",(item_name,item_price,item_cost_price,item_stock))
                print(f"\nItem {item_name} Added successfully.") 
            else:
                print("\nItem Stock and Item Price Should be > 0.")
        else:
            print("\nItem Stock and Item Price Should be Number.")
    
    # Removing Items
    def remove_item(self):
        item_id=input("Enter the Item Id : ").strip()
        if item_id.isdigit() and item_id!="":
            self.cursor.execute("delete from item_details where item_id=(%s);",(int(item_id),))
            print(f"\nItem {item_id} successfully removed.") 
        else:
            print("\n--Invalid Id--")
        
    # Updating items
    def update_item(self):
        item_id=input("Enter the Item Id : ").strip()
        if item_id.isdigit() and item_id!="":
            item_name=input(f"Enter the {item_id} Item name : ").strip().capitalize()
            item_price=input(f"Enter the {item_id} Item Selling price : ").strip()
            item_cost_price=input(f"Enter the {item_id} Item Cost price : ").strip()
            item_stock=input(f"Enter the {item_id} Item stock : ").strip()
            if (item_name!="" and item_price!="" and item_stock!="" and item_cost_price!="") and (item_stock.isdigit() and item_price.isdigit() and item_cost_price.isdigit()):
                self.cursor.execute("update item_details set item_name=%s,selling_price=%s,cost_price=%s,stock=%s where item_id=%s;",(item_name,int(item_price),int(item_cost_price),int(item_stock),int(item_id)))
                print(f"\nItem {item_id} Successfully Updated.") 
            else:
                print("\n--Invalid Item Details--")
        else:
            print("\n--Invalid Id--")
        
    # View All Items
    def view_inventory(self):
        self.cursor.execute("select * from item_details;")
        print("-"*60)
        print(f"|{"S.No":<4}| {"Item Name":<15}|{"Selling Price":<15}|{"Cost Price":<15}|{"Stock":<5}|")
        print("-"*60)
        for row in self.cursor:
            print(f"|{row[0]:<4}| {row[1]:<15}|{row[2]:<15}|{row[3]:<15}|{row[4]:<5}|")
        print("-"*60)
    
    # View Users details
    def view_user_details(self):
        self.cursor.execute("select o.ord_id,c.cust_name,i.item_name,o.quantity,o.quantity*i.selling_price as total_price from customer_data as c inner join order_data as o on (c.cust_id=o.cust_id) inner join Item_details as i on (o.item_id=i.item_id);")
        l=[]
        s=0
        for row in self.cursor:
            if row[1] not in l:
                if s!=0:
                    print("\t\t  ","-"*20)
                    print(f"\t\t    Total Price:{s}")
                    s=0
                print("-"*42)
                l.append(row[1])
                print(f"\nCustomer Name:{(row[1]).capitalize():<15}")
                print("-"*13,"-"*len(row[1]))
                print(f"{"s.no":<5} {"Item Name":<15} {"Quantity":<10} {"Price":<11}")
            print(f"{row[0]:<5} {row[2]:<15} {row[3]:<10} {row[4]:<11}")
            s+=row[4]
        print("\t\t  ","-"*20)
        print(f"\t\t    Total Price:{s}")
        s=0
        print("-"*42)
        l.clear()
        
    # View Report
    def view_report(self):
        self.cursor.execute(" SELECT id.item_name,SUM(od.quantity) AS total_quantity, id.selling_price,id.cost_price,SUM(od.quantity * (id.selling_price - id.cost_price)) AS profit,COUNT(DISTINCT od.cust_id) AS buyers FROM order_data AS od INNER JOIN item_details AS id ON od.item_id = id.item_id GROUP BY id.item_id,id.item_name,id.selling_price,id.cost_price;")
        print("-"*85)
        print(f"| {"Item_Name":>15} | {"Quantity":>10} | {"Selling Price":>12} | {"Cost Price":>11} | {"Profit":>11} | {"Buyers":>7} |")
        print("-"*85)
        for i in self.cursor:
            print(f"| {i[0]:>15} | {i[1]:>10} |  {i[2]:>12} | {i[3]:>11} | {i[4]:>11} | {i[5]:>7} |")
        else:
            print("\t\t\tItems are Not yet Bought")
        print("-"*85)
                 
    # Total Revenue & Itemized profit
    def Total_revenue_Itemized_profit(self):
        item_name=input("Enter the Item name : ").strip().capitalize()
        self.cursor.execute(" SELECT id.item_name,SUM(od.quantity) AS total_quantity, id.selling_price,id.cost_price,SUM(od.quantity * (id.selling_price - id.cost_price)) AS profit,COUNT(DISTINCT od.cust_id) AS buyers FROM order_data AS od INNER JOIN item_details AS id ON od.item_id = id.item_id GROUP BY id.item_id,id.item_name,id.selling_price,id.cost_price;")
        print()
        print("-"*85)
        print(f"| {"Item_Name":>15} | {"Quantity":>10} | {"Selling Price":>12} | {"Cost Price":>11} | {"Profit":>11} | {"Buyers":>7} |")
        print("-"*85)
        if item_name!="":
            for i in self.cursor:
                if i[0]==item_name:
                    print(f"| {i[0]:>15} | {i[1]:>10} |  {i[2]:>12} | {i[3]:>11} | {i[4]:>11} | {i[5]:>7} |")
            print("-"*85)
        else:
            print("--Invalid Item Name (Please Check the Inventory)--")       

    # View Profile
    def view_profile(self):
        for i in self.owner:
            print(f"{"Name"}:{i[1].capitalize()}")
            print(f"{"Password"}:{i[2]}")
        print("--"*20)
            
 

def add_inventory(conn,current_owner):
    print("--"*5,"Add Inventory","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.add_inventory()
    conn.commit()
    
def remove_item(conn,current_owner):
    print("--"*5,"Remove Item","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.remove_item() 
    conn.commit()

def update_item(conn,current_owner):
    print("--"*5,"Update Item","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.update_item()
    conn.commit()
     
def view_inventory(conn,current_owner):
    print("--"*5,"View Inventory","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.view_inventory()
    conn.commit()

def view_user_details(conn,current_owner):
    print("--"*5,"View User Details","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.view_user_details()
    conn.commit()

def view_report(conn,current_owner):
    print("--"*7,"View Report","--"*7)
    obj=Owner_Operations(conn,current_owner)
    obj.view_report()
    conn.commit()

def Total_revenue_Itemized_profit(conn,current_owner):
    print("--"*5,"Total Revenue & Itemized profit","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.Total_revenue_Itemized_profit()
    conn.commit()
    

def view_profile(conn,current_owner):
    print("--"*5,"View Profile","--"*5)
    obj=Owner_Operations(conn,current_owner)
    obj.view_profile()
    conn.commit()