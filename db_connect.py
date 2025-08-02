import psycopg2
from psycopg2.extras import RealDictCursor
import sys

def connect_db():
    try:
        conn = psycopg2.connect(
            "postgresql://neondb_owner:npg_X3cU1FHVgwYx@ep-billowing-heart-afnvsul2-pooler.c-2.us-west-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
        )
        print("Successfully connected to Neon PostgreSQL database!")
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        sys.exit(1)

def show_tables(conn):
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            # Get list of tables
            cur.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)
            tables = cur.fetchall()
            print("\nAvailable tables:")
            for table in tables:
                print(f"- {table['table_name']}")
                
                # Get column information for each table
                cur.execute(f"""
                    SELECT column_name, data_type, is_nullable
                    FROM information_schema.columns
                    WHERE table_schema = 'public'
                    AND table_name = '{table['table_name']}'
                """)
                columns = cur.fetchall()
                print("  Columns:")
                for col in columns:
                    nullable = "NULL" if col['is_nullable'] == 'YES' else 'NOT NULL'
                    print(f"    - {col['column_name']}: {col['data_type']} {nullable}")
                print()
                
                # Get row count for each table
                cur.execute(f"SELECT COUNT(*) as count FROM {table['table_name']}")
                count = cur.fetchone()
                print(f"  Total rows: {count['count']}\n")
    except Exception as e:
        print(f"Error getting table information: {e}")

def main():
    conn = connect_db()
    show_tables(conn)
    conn.close()

if __name__ == "__main__":
    main()
