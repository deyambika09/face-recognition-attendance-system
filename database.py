import mysql.connector


def connect():

    con=mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="face_attendance"
    )

    return con
