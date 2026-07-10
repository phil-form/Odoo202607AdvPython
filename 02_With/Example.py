import psycopg

class Example():
    def __enter__(self):
        print("Entering")

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting")


with Example() as e:
    print("Hello")

class DatabaseConnector:
    def __init__(self, connection_str):
        self.__con_str = connection_str

    def connect(self, connection_str):
        self.__con_str = connection_str
        print(f"connect to {connection_str}")
        self.db_conn = psycopg.connect(self.__con_str)
        return self.db_conn

    def close(self):
        print(f"close connection to {self.__con_str}")
        self.db_conn.close()

    def __enter__(self):
        return self.connect(self.__con_str)

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

with DatabaseConnector("....") as db_conn:
    pass