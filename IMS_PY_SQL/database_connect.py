import mysql.connector


def data_connect():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Srec@123",
        database="ims_database"
    )
    return conn