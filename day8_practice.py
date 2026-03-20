import psycopg2
conn=psycopg2.connect(
    host='localhost',
    database='postgres',
    user='postgres',
    password='postgres123'
    
    
)
cur=conn.cursor()
print("connected!")

cur.execute("DROP TABLE IF EXISTS products")
cur.execute("""
    CREATE TABLE products(
        id    SERIAL PRIMARY KEY,
        name  VARCHAR(100),
        category  VARCHAR(150),
        price  NUMERIC,
        stock  INT
    )
""")
conn.commit()
print("table created")

products=[
    ('apple','fruit',1.50,100),
    ('banana','fruit',0.75,200),
    ('carrot', 'vegetable', 0.90, 150),
    ('mango',  'fruit',     2.50,  60)
]
cur.executemany("""
    INSERT INTO products(name,category,price,stock )
    VALUES (%s,%s,%s,%s)
    """,products)
conn.commit()
print("data inserted")
print(products)

cur.execute("""SELECT * FROM products WHERE category=%s
""",('fruit',))
rows=cur.fetchall()
print("\nfruits onlY:")
for row in rows:
    print(row)


cur.execute("""
UPDATE products SET price=%s WHERE name=%s
""", (30,'mango'))
conn.commit()
print("updated!")

cur.execute("DELETE FROM products WHERE name=%s", ('banana',))
conn.commit()
print("deleted!")

cur.execute("SELECT * FROM products")
print("\nall users after changes:")
for row in cur.fetchall():
    print(row)

cur.close()
conn.close()
