import sqlite3

# 06_Ecommerce_Database.py

conn=sqlite3.connect("Ecommerce_database.db")
cursor=conn.cursor()

conn.execute('''CREATE TABLE Sellers(
                 seller_id INTEGER PRIMARY KEY,
                 seller_store_name STRING
                 )''')
conn.execute('''
CREATE TABLE Products(
                 product_id INTEGER PRIMARY KEY,
                 product_name STRING,
                 product_Price INTEGER,
                 product_inventory INTEGER,
                 product_img_url STRING,
                 seller_id INTEGER,
                 catagory_id INTEGER
                 )''')
conn.execute('''CREATE TABLE Catagories(
                 catagory_id INTEGER PRIMARY KEY,
                 catagory_name STRING
                 )''')
conn.execute('''CREATE TABLE Orders(
                 order_id INTEGER PRIMARY KEY,
                 shipping_address STRING,
                 order_price INTEGER
                 ) ''')