import sqlite3
import streamlit as st
import requests

# 02_Backend_prototype.py

# -----------Opening a Database connection----------

conn=sqlite3.connect("Ecommerce_database.db",check_same_thread=False)
cursor=conn.cursor()

st.title("Python's Ecommerce store")

# -----------Defining the functions---------

def adding_product():

# -----This function is use to add an entry in the "Products" table in the database-----

    with st.form("Add a Product"):
        product_name=st.text_input("Enter Product name: ").lower()
        product_price=st.number_input("Enter product selling price: ")
        product_inventory=st.number_input("Enter amount of products in the inventory: ")
        product_catagory=st.number_input("Enter Product's catagory id: ")
        product_seller=st.number_input("Enter seller's store id:")
        product_image=st.text_input("Enter image url of this product")
        if st.form_submit_button("Submit"):
            if product_catagory and product_name and product_price and product_inventory and product_seller and product_image:
                done=cursor.execute("INSERT INTO Products(product_name,product_Price,product_inventory,product_img_url,seller_id,catagory_id) VALUES(?,?,?,?,?,?)",(product_name,product_price,product_inventory,product_image,product_seller,product_catagory))
                conn.commit()
                if done:
                    st.success("Product added")
            else:
                st.error("Empty fields in FORM!")

def search_by_product():

# ------This function is to search a product from the database through product name------

    query_name=st.text_input("Enter the product name").lower()
    if query_name:
        cursor.execute("SELECT * FROM Products as p INNER JOIN Sellers as s on p.seller_id=s.seller_id WHERE product_name=?",(query_name,))
        The_product=cursor.fetchall()
        for i in The_product:
            st.write(i[1].title(),"\nPrice=",i[2],"\nQuantity =",i[3],"Sold by",i[8])
            url=str(i[4])
            st.write(url)
            try:
                st.image(url,caption="Product Image",width=200)
            except:
                st.error("Image not found!")
               
def sellers():

# -----This function is to add the Seller stores in the "Sellers" Table in the Database------

    seller_name=st.text_input("Enter seller's store name: ")
    if seller_name:
        cursor.execute("INSERT INTO Sellers (seller_store_name) VALUES(?)",(seller_name,))
        conn.commit()
        st.success("Seller added successfully")
        cursor.execute("SELECT seller_id FROM Sellers WHERE seller_store_name =?",(seller_name,))
        seller_id=cursor.fetchall()
        for j in seller_id:
            st.subheader(f"Your store id is: {j[0]}\nSave this for later use, You will need it while listing a product")

def search_by_sellers():

# ------This function is to search a product from the database through seller store id------

    with st.form("Seller's information"):
        seller_name=st.text_input("Enter seller's store name: ")
        seller_id=st.number_input("Enter seller's store id: ")
        submitted=st.form_submit_button("Search")
    if submitted:
            cursor.execute("SELECT * FROM Products WHERE seller_id=?",(seller_id,))
            all_products=cursor.fetchall()
            for i in all_products:
                st.write(i[1].title(),"Price=",i[2],"Quantity =",i[3])
                

def catagory():
    with st.form("Catagory"):
        catagory_name=st.text_input("Enter product's catagory name: ").lower()
        if st.form_submit_button("Submit"):
            cursor.execute("SELECT catagory_name FROM Catagories")
            names=[]
            tuple_of_catagories=cursor.fetchall()
            for m in tuple_of_catagories:
                names.append(m[0])
            if catagory_name in names:
                st.error("Catagory already Exists!")
            else:
                cursor.execute("INSERT INTO Catagories(catagory_name) VALUES(?)",(catagory_name,))
                conn.commit()
                st.success("Product's Catagory successfully added!")
                cursor.execute("SELECT catagory_id FROM Catagories WHERE catagory_name=? ",(catagory_name,))
                catagory_id=cursor.fetchall()
                for j in catagory_id:
                    st.subheader(f"This product's catagory id is: {j[0]}\nSave this for later use, You will need it while listing a product")
                
def search_by_catagory():

# ------This function is to search a product from the database through catagory id------

    with st.form("Searching Products by Catagory"):
        catagory_name=st.text_input("Enter Catagory: ")
        catagory_id=st.number_input("Enter Catagory id: ")
        submitted=st.form_submit_button("Search")
    if submitted:
            if catagory_id:
                cursor.execute("SELECT * FROM Products as p INNER JOIN Sellers as s on p.seller_id=s.seller_id INNER JOIN Catagories as c on c.catagory_id=p.catagory_id WHERE p.catagory_id=?",(catagory_id,))
                catagory_products=cursor.fetchall()
                for anything in catagory_products:
                    st.write("Catagory",anything[10],anything[1].title(),"Price=",anything[2],"Quantity =",anything[3],"Sold by",anything[8])
                    

def adding_a_new_product():

# ---------This function combines all the funcions necessary for Adding a new product in the database----------

    st.subheader('''To add a new product, You must follow the following instructions:
                1. You must have a seller store, if you dont have one,
                 create that first and get your store id.
                2. You must have a Catagory id, if you dont have one,
                 create the catagory first and get the catagory key.
                3. Now you can add the product by filling the FORM.''')
    will=st.selectbox("Choose function",["Create a catagory","create a seller store","Add a product"])
    if will=="Create a catagory":
        catagory()
    if will=="create a seller store":
        sellers()
    if will=="Add a product":
        adding_product()

def searching_a_product():

# ---------This function is used to search a product from the databse through different ways----------

    wish=st.selectbox("Choose a search option",["Search by Product Name","Search by Catagory","Search by Seller"])
    if wish=="Search by Product Name":
        search_by_product()
    if wish=="Search by Catagory":
        search_by_catagory()
    if wish=="Search by Seller":
        search_by_sellers()
                
#--------This is the user intereacton area--------

st.sidebar.title("Menu")
choice=st.sidebar.radio("Choose",["Search a Product","Add a product"])
if choice=="Add a product":
    adding_a_new_product()
if choice=="Search a Product":
    searching_a_product()

