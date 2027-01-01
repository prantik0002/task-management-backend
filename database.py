from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import os

# old one
# DATABASE_URL = "postgresql+psycopg://prantiksarkar@localhost:5432/taskflow_db"

# using docker
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://prantiksarkar@localhost:5432/taskflow_db"
)

# older one
# engine = create_engine(DATABASE_URL)

connect_args = {}

if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args
)

class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

import models
Base.metadata.create_all(bind=engine)

# old one
# with engine.connect() as connection:
#     result = connection.execute(text("SELECT version()"))
#     print(result.scalar())


# recent one
# with engine.connect() as connection:
#     result = connection.execute(
#         text("""
#             SELECT current_database(),
#                    current_schema(),
#                    current_user,
#                    inet_server_addr()
#         """)
#     )
#     print("DATABASE CONNECTION:", result.fetchone())

