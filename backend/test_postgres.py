import psycopg2

try:
    connection = psycopg2.connect(
        host="127.0.0.1",
        port=5432,
        database="ai_osint",
        user="postgres",
        password="ARYAN123@"
    )

    print("PostgreSQL connection successful!")

    connection.close()

except Exception as error:
    print("PostgreSQL connection failed!")
    print(error)