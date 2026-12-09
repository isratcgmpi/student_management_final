from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_management"
DATABASE_URL = "postgresql+psycopg2://students_management_3in3_user:NUw5BDX0DQe6jJKM0XVBmmSFuLe31Gtc@dpg-dcce2igae00c739dv9mg-a.oregon-postgres.render.com/students_management_3in3"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)
Base = declarative_base()