import psycopg

host = 'localhost'
port = 5432
user = 'postgres'
password = 'postgres'


def main():
    try:
    # with psycopg.connect(host=host, port=port, user=user, password=password, dbname='client_service') as conn:
        with psycopg.connect(host=host, port=port, user=user, password=password, dbname='postgres') as conn:
            with conn.cursor() as cur:
                cur.execute('SELECT * FROM users WHERE id > 1')
                rows = cur.fetchall()
                for row in rows:
                    print(row)
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()
