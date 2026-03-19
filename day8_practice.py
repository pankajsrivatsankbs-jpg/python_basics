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
        price  INT,
        stock  INT
    )
""")
conn.commit()
print("table created")

