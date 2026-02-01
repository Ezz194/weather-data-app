from api_request import *
import psycopg2
def connect_to_db():
	print("Connecting to PostgreSQL")
	try:
	    conn = psycopg2.connect(host='db', port= 5432, dbname= 'db', user= 'db_user',
			password= 'db_password')
	    return conn
	except psycopg2.Error as e :
	    print(f"db connection failed {e}")
	    raise

def create_table(conn):
    print("Creating Table IF not Exist")
    try:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE SCHEMA IF NOT EXISTS dev;
        CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
            id SERIAL PRIMARY KEY,
            city TEXT,
            temperature FLOAT,
            weather_descriptions TEXT,
            wind_speed FLOAT,
            time TIMESTAMP,
            inserted_at TIMESTAMP DEFAULT NOW(),
            utc_offset TEXT
        );
        """)
        conn.commit()
        print("Table was Created")
    except psycopg2.Error as r:
        print(f"Failed to Create Table: {r}")
        raise

#create_table(connect_to_db())
def insert_records(conn, data):
    print("Inserting Weather Data into the db")
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO dev.raw_weather_data(
        city,
        temperature,
        weather_descriptions,
        wind_speed,
        time,
        inserted_at,
        utc_offset
        ) VALUES (%s,%s, %s, %s, %s, NOW(), %s)
        """,(
        location['name'],
        weather['temperature'],
        weather['weather_descriptions'][0],
        weather['wind_speed'],
        location['localtime'],
        location['utc_offset']
        ))
        conn.commit()
    except psycopg2.Error as e :
	    print(f"db insertion failed {e}")
	    raise
    
def main():
    try:
        data = fetch_data()
        conn = connect_to_db()
        create_table(conn)
        insert_records(conn, data)
    except Exception as e:
        print(f"An Error occured during the execution {e}")
        raise
    finally:
        if conn:
            conn.close()
            print('Connection to DB Terminated')
