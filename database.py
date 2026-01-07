import sqlite3
from sqlite3 import Error

DB_FILE = "delivery_system.db"

def create_connection():
    """ create a database connection to the SQLite database
        specified by DB_FILE
    :return: Connection object or None
    """
    conn = None
    try:
        conn = sqlite3.connect(DB_FILE)
        return conn
    except Error as e:
        print(e)
    return conn

def create_table(conn, create_table_sql):
    """ create a table from the create_table_sql statement
    :param conn: Connection object
    :param create_table_sql: a CREATE TABLE statement
    :return:
    """
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except Error as e:
        print(e)

def init_db():
    database = DB_FILE

    sql_create_delivery_boys_table = """
    CREATE TABLE IF NOT EXISTS delivery_boys (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL UNIQUE,
        status TEXT NOT NULL DEFAULT 'Available'
    );
    """

    sql_create_orders_table = """
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        details TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Pending',
        assigned_to INTEGER,
        FOREIGN KEY (assigned_to) REFERENCES delivery_boys (id)
    );
    """

    conn = create_connection()

    if conn is not None:
        create_table(conn, sql_create_delivery_boys_table)
        create_table(conn, sql_create_orders_table)
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    init_db()
