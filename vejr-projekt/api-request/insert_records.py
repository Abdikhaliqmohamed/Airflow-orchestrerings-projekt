from api_request import test_fetch_data
import psycopg2



def connet_db():
    print("forbinder til postgres database")

    try:
       conn = psycopg2.connect(
            host="db",
            port=5432,
            dbname="db",
            user="db_user",
            password="db_password",
       )
       return conn
    except psycopg2.Error as e:
        print(f"database forbindelse fejlede: {e}")
        raise

def create_table(conn):
    print("Skaber tabellen hvis den ikke eksistserer")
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
        print("table er skabt")
    except psycopg2.Error as e:
        print(f"fejlede til at skabe en tabel: {e}")
        raise


def insert_record(conn, data):
    print("indsætter vejr data ind til databasen")

    try:
        weather = data['current']
        location = data['location']
        cursor =conn.cursor()
        cursor.execute("""
         INSERT INTO dev.raw_weather_data(
                city,
                temperature,
                weather_descriptions,
                wind_speed,
                time,
                inserted_at,
                utc_offset
                ) VALUES (%s,%s,%s,%s,%s, NOW(),%s)
        """,( 
            location['name'],
            weather['temperature'],
            weather['weather_descriptions'][0],
            weather['wind_speed'],
            location['localtime'],
            location['utc_offset']
        ))
        conn.commit()
        print("data succesfuld indsættet")

    except psycopg2.Error as e:
        print(f"fejl ved at indsætte data: {e}")
        raise

def main():
    try:
        data = test_fetch_data()
        conn = connet_db()
        create_table(conn) 
        insert_record(conn,data)
    except Exception as e:
        print(f"en fejl opstod under udførelsen: {e}")
    finally:
        if "conn" in locals():
            conn.close()
            print("database forbindelse afslutter")

if __name__ == "__main__":
    main()
