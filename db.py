import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="exams_db",
        user="postgres",
        password="imen",     
        host="localhost",
        port="5432"
    )