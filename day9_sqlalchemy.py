from sqlalchemy import create_engine, text

#connection string formats:
#postgresql://username:password@host/database
engine=create_engine(
    "postgresql://postgres:postgres123@localhost/postgres"

)
with engine.connect() as conn:
    result= conn.execute(text("SELECT 1"))
    print("connected!", result.fetchone())

from sqlalchemy import create_engine, String, Integer, Numeric
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

engine=create_engine(
    "postgresql://postgres:postgres123@localhost/postgres"
)

#base class-all models inherit form this
class Base(DeclarativeBase):
    pass

#product class= products table
class Product(Base):
    __tablename__= "products"

    id      : Mapped[int]   =mapped_column(Integer,primary_key=True)
    name    : Mapped[str]   = mapped_column(String(100))
    category: Mapped[str]   = mapped_column(String(50))
    price   : Mapped[float] =mapped_column(Numeric)
    stock   : Mapped[int]   =mapped_column(Integer)

    def __repr__(self):
        return f"Product(name={self.name}, category={self.category},price={self.price})"
    
# drop and recreate fresh every run
Base.metadata.drop_all(engine)

    
#create table in database
Base.metadata.create_all(engine)
print("table created!")

with Session(engine) as session:
    #create product objects
    p1=Product(name='apple', category='fruit',price=1.50,stock=150)
    p2=Product(name='banana',category='fruit',price=.75,stock=70)
    p3=Product(name='carrot',category='vegetable',price=0.90,stock=100)
    p4=Product(name='mango',category='fruit',price=2.50,stock=50)

with Session(engine) as session:
    #add to session
    session.add_all([p1, p2,p3, p4])
    session.commit()
    print("inserted!") 


    # get ALL products
    products = session.query(Product).all()
    print("\nall products:")
    for p in products:
        print(p)

    # get ONE product by id
    product = session.query(Product).filter(Product.id == 1).first()
    print("\nproduct with id 1:")
    print(product)

    # filter by category
    fruits = session.query(Product).filter(Product.category == 'fruit').all()
    print("\nfruits only:")
    for f in fruits:
        print(f)

    # filter by price
    expensive = session.query(Product).filter(Product.price > 1.00).all()
    print("\nexpensive products:")
    for e in expensive:
        print(e)

    # UPDATE -- change mango price
    mango = session.query(Product).filter(Product.name == 'mango').first()
    mango.price = 3.00
    session.commit()
    print("\nupdated mango price!")
    print(mango)

    # DELETE -- remove banana
    banana = session.query(Product).filter(Product.name == 'banana').first()
    session.delete(banana)
    session.commit()
    print("deleted banana!")

    # verify
    print("\nall products after changes:")
    for p in session.query(Product).all():
        print(p)
    
 

  
