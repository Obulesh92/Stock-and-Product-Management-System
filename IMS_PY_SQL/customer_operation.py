from decimal import Decimal
product_nos=[]
quantities=[]

class Customer_Operations:
    def __init__(self,conn,current_cust):
        self.cursor=conn.cursor()
        self.customer=current_cust
        
    def add_to_cart(self):
        self.cursor.execute("select * from item_details;")
        print("-"*60)
        print(f"|{"S.No":<4}| {"Item Name":<15}|{"Selling Price":<15}|{"Quntity":<5}|")
        print("-"*60)
        for row in self.cursor:
            print(f"|{row[0]:<4}| {row[1]:<15}|{row[2]:<15}|{row[4]:<5}|")
        print("-"*60)
        number=input("Enter the S.No of the Item : ")
        if not number:
            if not number.isdigit():
                print("Invalid S.No")
        self.cursor.execute("select * from item_details where item_id=%s;",(number,))
        item=self.cursor.fetchone()
        quantity=input("Enter the Quantity : ")
        if not quantity:
            if not quantity.isdigit():
                print("Invalid Quantity")
                item=""
                return
        quantity=int(quantity)
        if quantity<0:
            print("Quantity should be >=0")
        elif quantity>item[4]:
            print("This much of Quantity is Not there.")
            item=""
            return
        self.cursor.execute("update Item_details set stock=%s where item_id=%s;",(item[4]-quantity,number))
        self.cursor.execute("insert into cart(item_id,cust_id,quantity) values (%s,%s,%s);",(item[0],self.customer[0][0],quantity))
        print("\n--Item is Carted Successfully.--")
        
    def remove_cart(self):
        item_no = input("Enter the Item No: ")
        if not item_no or not item_no.isdigit():
            print("Invalid Item_no")
            return
        item_id = int(item_no)
        cust_id = self.customer[0][0]
        self.cursor.execute(
            "SELECT quantity FROM cart WHERE cust_id=%s AND item_id=%s;", 
            (cust_id, item_id)
        )
        cart_record = self.cursor.fetchone()
        if not cart_record:
            print("\n[Error] This item is not in your cart.")
            return
            
        quantity = cart_record[0]
        self.cursor.execute(
            "SELECT stock FROM Item_details WHERE item_id=%s;", 
            (item_id,)
        )
        stock_record = self.cursor.fetchone()
        
        if not stock_record:
            print("\n[Error] Item does not exist in store details.")
            return
            
        current_stock = stock_record[0]
        self.cursor.execute(
            "UPDATE Item_details SET stock=%s WHERE item_id=%s;", 
            (current_stock + quantity, item_id)
        )
        self.cursor.execute(
            "DELETE FROM cart WHERE item_id=%s AND cust_id=%s;", 
            (item_id, cust_id)
        )
        print("\n--Item is removed From Cart successfully.--")
        

    def modify_cart(self):
        old_item_no = input("Enter the Item No currently in your cart to modify: ")
        if not old_item_no or not old_item_no.isdigit():
            print("Invalid Item_no")
            return 
        cust_id = self.customer[0][0]
        self.cursor.execute(
            "SELECT quantity FROM cart WHERE item_id=%s AND cust_id=%s;", 
            (old_item_no, cust_id)
        )
        cart_record = self.cursor.fetchone()
        if not cart_record:
            print("This item is not in your cart.")
            return
        old_cart_quantity = cart_record[0]
        self.cursor.execute("SELECT * FROM item_details;")
        print("-" * 60)
        print(f"|{'S.No':<4}| {'Item Name':<15}|{'Selling Price':<15}|{'Stock':<5}|")
        print("-" * 60)
        for row in self.cursor:
            print(f"|{row[0]:<4}| {row[1]:<15}|{row[2]:<15}|{row[4]:<5}|")
        print("-" * 60)
        new_item_no = input("Enter the updated Item No (S.No): ")
        if not new_item_no or not new_item_no.isdigit():
            print("Invalid S.No")
            return

        self.cursor.execute("SELECT * FROM item_details WHERE item_id=%s;", (new_item_no,))
        item = self.cursor.fetchone()
        if not item:
            print("Item does not exist in store details.")
            return
        quantity_input = input("Enter the New Quantity: ")
        if not quantity_input or not quantity_input.isdigit():
            print("Invalid Quantity")
            return
        new_quantity = int(quantity_input)
        if new_quantity < 0:
            print("Quantity should be >= 0")
            return
        current_store_stock = item[4]
        if old_item_no == new_item_no:
            quantity_diff = new_quantity - old_cart_quantity
            if quantity_diff > current_store_stock:
                print("Not enough stock available in store.")
                return
            self.cursor.execute(
                "UPDATE Item_details SET stock = stock - %s WHERE item_id = %s;", 
                (quantity_diff, new_item_no)
            )
            self.cursor.execute(
                "UPDATE cart SET quantity = %s WHERE item_id = %s AND cust_id = %s;", 
                (new_quantity, old_item_no, cust_id)
            )
        else:
            if new_quantity > current_store_stock:
                print("Not enough stock available for the new item.")
                return
            self.cursor.execute(
                "UPDATE Item_details SET stock = stock + %s WHERE item_id = %s;", 
                (old_cart_quantity, old_item_no)
            )
            self.cursor.execute(
                "UPDATE Item_details SET stock = stock - %s WHERE item_id = %s;", 
                (new_quantity, new_item_no)
            )
            self.cursor.execute(
                "UPDATE cart SET item_id = %s, quantity = %s WHERE item_id = %s AND cust_id = %s;", 
                (new_item_no, new_quantity, old_item_no, cust_id)
            )
        print("\n--Item is Modified successfully.--")


    def view_cart(self):
        self.cursor.execute("select c.Item_id,id.item_name,c.quantity,id.selling_price from cart as c inner join Customer_data as cd on (c.cust_id=cd.cust_id) inner join item_details as id on (c.item_id=id.item_id) where c.cust_id=%s;",(self.customer[0][0],))
        print("-"*67)
        print(f"| {"S.No":<4} | {"Item No":<7} | {"Item Name":<15} | {"Quantity":<10} | {"Price":<15} |")
        j=0
        s=0
        print("-"*67)
        for row in self.cursor:
            j+=1
            print(f"| {j:>4} | {row[0]:<7} | {row[1]:<15} | {row[2]:<10} | {row[3]*row[2]:<15} |")
            s+=(row[3]*row[2])
        print("-"*67)
        print("\t\t\t\t\t","Total Price: ",s)
        print("-"*67)
        print()
        

    def billing(self):
        print("\n=================== BILLING SYSTEM ===================")

        cust_id = self.customer[0][0]

        query = """
            SELECT c.item_id,
                i.item_name,
                i.selling_price,
                c.quantity
            FROM cart AS c
            INNER JOIN item_details AS i
                ON c.item_id = i.item_id
            WHERE c.cust_id = %s;
        """

        self.cursor.execute(query, (cust_id,))
        cart_items = self.cursor.fetchall()

        # Check whether cart is empty
        if not cart_items:
            print("\nYour cart is empty! Add items before checking out.")
            print("=====================================================")
            return

        # Invoice
        print(f"\nInvoice for Customer ID: {cust_id}")
        print("-" * 70)

        print(
            f"| {'Item Name':<18} | "
            f"{'Price':<10} | "
            f"{'Qty':<6} | "
            f"{'Total Price':<14} |"
        )

        print("-" * 70)

        subtotal = 0

        for item in cart_items:

            item_id, item_name, price, quantity = item

            item_total = price * quantity
            subtotal += item_total

            print(
                f"| {item_name:<18} | "
                f"Rs.{price:<7.2f} | "
                f"{quantity:<6} | "
                f"Rs.{item_total:<11.2f} |"
            )

        # Tax
        tax = subtotal * Decimal(0.05)

        # Grand Total
        grand_total = subtotal + tax

        print("-" * 70)
        print(f"{'Subtotal:':<50} Rs.{subtotal:.2f}")
        print(f"{'Tax (5%):':<50} Rs.{tax:.2f}")
        print("-" * 70)
        print(f"{'GRAND TOTAL:':<50} Rs.{grand_total:.2f}")
        print("=" * 70)

        # Confirm checkout
        confirm = input(
            "\nProceed to checkout? (yes/no): "
        ).strip().lower()

        if confirm not in ['yes', 'y']:
            print("\nCheckout cancelled.")
            print("Items are safely saved in your cart.")
            return

        # Save cart items into order_data
        for item in cart_items:

            item_id, item_name, price, quantity = item

            self.cursor.execute(
                """
                INSERT INTO order_data
                (cust_id, item_id, quantity)
                VALUES (%s, %s, %s);
                """,
                (cust_id, item_id, quantity)
            )

        # Delete items from cart
        self.cursor.execute(
            "DELETE FROM cart WHERE cust_id = %s;",
            (cust_id,)
        )

        print("\n⚡ Payment Successful! ⚡")
        print("Thank you for shopping with us.")
        print(f"Total Amount Paid: Rs.{grand_total:.2f}")

        print("=====================================================")


    
    def view_profile(self):
        for i in self.customer:
            print(f"{"Name"}:{i[1].capitalize()}")
            print(f"{"Password"}:{i[2]}")
            print(f"{"Phone No"}:{i[3]}")
        self.cursor.execute(" select id.item_name,id.selling_price,od.quantity from Customer_data as cd inner join order_data as od on (cd.cust_id=od.cust_id) inner join item_details as id on (od.item_id=id.item_id) where cd.cust_id=%s;",(self.customer[0][0],))
        print("\t"*3,"Your Orders")
        print("-"*71)
        s=0
        j=0
        print(f"| {"S.no":>5} | {"Item_Name":>15} | {"Price":>12} | {"Quantity":>11} | {"Total Price":>12} |")
        print("-"*71)
        for i in self.cursor:
            j+=1
            print(f"| {j:>5} | {i[0].capitalize():>15} | {i[1]:>12} | {i[2]:>11} | {i[1]*i[2]:>12} |")
            s+=(i[1]*i[2])
        print("-"*71)
        print("\t\t"*3,"Total price :",s)
        print("-"*71)
        print()


def add_to_cart(conn,current_cust):
    print("--"*5,"Add to Cart","--"*5)
    obj=Customer_Operations(conn,current_cust)
    obj.add_to_cart()
    conn.commit()

def remove_cart(conn,current_cust):
    print("--"*5,"Remove Cart","--"*5)
    obj=Customer_Operations(conn,current_cust)
    obj.remove_cart()
    conn.commit()

def modify_cart(conn,current_cust):
    print("--"*5,"Modify Cart","--"*5)
    obj=Customer_Operations(conn,current_cust)
    obj.modify_cart()
    conn.commit()

def view_cart(conn,current_cust):
    print("--"*5,"View Cart","--"*5)
    obj=Customer_Operations(conn,current_cust)
    obj.view_cart()
    conn.commit()

def billing(conn,current_cust):
    print("--"*5,"Billing","--"*5)
    obj=Customer_Operations(conn,current_cust)
    obj.billing()
    conn.commit()
    
def view_profile(conn,current_cust):
    print("--"*5,"View Profile","--"*5)
    obj=Customer_Operations(conn,current_cust)
    obj.view_profile()
    conn.commit()
