# Загрузка библиотек
from sqlalchemy import create_engine, Column, Integer, String, Float
# create_engine — создаёт подключение к базе данных
# Column — описывает колонку таблицы
# Integer, String, Float — типы данных колонок
from sqlalchemy.orm import declarative_base, sessionmaker
# declarative_base — даёт базовый класс, от которого наследуются модели
# sessionmaker — фабрика сессий: через неё читаем и пишем в БД

Base = declarative_base()                        # базовый класс моделей

class Record(Base):                              # таблица записей о расчёте удобрений
    __tablename__ = 'records'                    # имя таблицы в базе данных
    id       = Column(Integer, primary_key=True) # первичный ключ
    type     = Column(String)                    # тип удобрения
    year     = Column(Integer)                   # год
    area     = Column(Float)                     # площадь, га
    norm     = Column(Float)                     # норма внесения, кг/га
    increase = Column(Float)                     # прирост урожайности, %
    need     = Column(Float)                     # общая потребность
    cost     = Column(Float)                     # стоимость удобрений

engine  = create_engine('sqlite:///harvest.db')  # подключение к SQLite
Base.metadata.create_all(engine)                 # создать таблицу
session = sessionmaker(bind=engine)()            # общая сессия для вкладок

FERTILIZERS = ['азотные', 'фосфорные', 'калийные']  # справочник удобрений
NORMS = {'азотные': 120, 'фосфорные': 80, 'калийные': 100}  # норма кг/га
PRICES = {'азотные': 45, 'фосфорные': 60, 'калийные': 50}   # цена 1 кг