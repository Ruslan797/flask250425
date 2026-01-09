from sqlalchemy import create_engine

DB_URL = 'mysql+pymysql://ich1:ich1_password_ilovedbs@ich-edit.edu.itcareerhub.de:3306/social_blogs'
engine = create_engine(DB_URL)

try:
    with engine.connect() as conn:
        print("Успешное подключение к базе данных!")
except Exception as e:
    print("Ошибка подключения:", e)