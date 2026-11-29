
from sqlalchemy import text
from database import engine

try:
    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT DATABASE(), VERSION()")
        )

        database_name, mysql_version = result.fetchone()

        print("Database connected successfully!")
        print("Database:", database_name)
        print("MySQL Version:", mysql_version)

except Exception as error:
    print("Database connection failed!")
    print(error)
