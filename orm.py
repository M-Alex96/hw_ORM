import sqlalchemy
from sqlalchemy.orm import sessionmaker 
import json
from models import create_tables, Publisher, Book, Shop, Stock, Sale

DSN = 'postgresql://postgres:postgres@localhost:5432/book_sales'
engine = sqlalchemy.create_engine(DSN)

create_tables(engine)
Session = sessionmaker (bind=engine)
session = Session()
with open('fixtures/tests_data.json', 'r', encoding='utf-8')as file:
    content = json.load(file)

for c in content:
    if c['model'] == 'publisher':
        if not session.query(Publisher).filter(Publisher.id == c['pk']).first():
            session.add(Publisher(id=c['pk'], name=c['fields']['name'].replace('\u2019', "'")))
    elif c['model'] == 'book':
        if not session.query(Book).filter(Book.id == c['pk']).first():
            session.add(Book(id=c['pk'], title=c['fields']['title'], id_publisher=c['fields']['id_publisher']))
    elif c['model'] == 'shop':
        if not session.query(Shop).filter(Shop.id == c['pk']).first():
            session.add(Shop(id=c['pk'], name=c['fields']['name']))
    elif c['model'] == 'stock':
        if not session.query(Stock).filter(Stock.id == c['pk']).first():
            session.add(Stock(id=c['pk'], id_shop=c['fields']['id_shop'], id_book=c['fields']['id_book'], count=c['fields']['count']))
    elif c['model'] == 'sale':
        if not session.query(Sale).filter(Sale.id == c['pk']).first():
            session.add(Sale(id=c['pk'], price=c['fields']['price'], date_sale=c['fields']['date_sale'], id_stock=c['fields']['id_stock'], count=c['fields']['count']))

session.commit()

publisher_name = input("Введите имя издателя: ")

publisher = session.query(Publisher).filter(Publisher.name == publisher_name).first()

if publisher:
    for book in publisher.books:
        for stock in book.stocks:
            for sale in stock.sales:
                print(f"{book.title} | {stock.shop.name} | {sale.price} | {sale.date_sale}")
else:
    print("Такой издатель не найден")


session.close()