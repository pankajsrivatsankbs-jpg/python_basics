import psycopg2
conn= psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="postgres123"
)

cur= conn.cursor()
print("connected successfully")

cur.execute("DROP TABLE IF EXISTS users")
cur.execute("""
    CREATE TABLE users (
        id  SERIAL PRIMARY KEY,
        name    VARCHAR(100),
        email   VARCHAR(150),
        age     INT      
            
    )
""")
conn.commit()
print("table created!")


cur.execute("""
    INSERT INTO users(name, email, age)
    VALUES (%s, %s, %s)
 """, ('john','john@gmail.com',25))

users=[
    ('sara', 'sara@gmail.com', 23),
    ('mike','mike@gmail.com',24)
]
cur.executemany("""
    INSERT INTO users (name, email, age)
    VALUES (%s, %s, %s)
""", users)
conn.commit()
print("data inserted!")

cur.execute("""
    UPDATE users SET age = %s WHERE name= %s
""", (30, 'john'))
conn.commit()
print("updated!")

cur.execute("SELECT * FROM users WHERE name =%s", ('john',))
print("john after update:", cur.fetchone())

cur.execute("DELETE FROM users WHERE name= %s",('sara',))
conn.commit()
print("deleted!")

cur.execute("SELECT * FROM users")
print("\nall users after delete:")
for row in cur.fetchall():
    print(row)

cur.close()
conn.close()


