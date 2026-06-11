import sqlite3

"""Initialize a database and fill it with sample data"""

def get_connection(path: str) -> sqlite3.Connection:
    con = sqlite3.connect(path)
    con.execute('PRAGMA foreign_keys = ON')
    return con

def add_tables(conn: sqlite3.Connection) -> None:
    statements = [
        '''CREATE TABLE IF NOT EXISTS rekeningen (
                nummer          INTEGER PRIMARY KEY,
                naam            TEXT NOT NULL,
                soort           TEXT CHECK(soort in ('Balans', 'Winst/Verlies')) DEFAULT 'Winst/Verlies',
                hoofdrekening   INTEGER
            );''',
        '''CREATE TABLE IF NOT EXISTS transacties (
                id              INTEGER PRIMARY KEY,
                van             INTEGER REFERENCES rekeningen(nummer),
                naar            INTEGER REFERENCES rekeningen(nummer),
                datum           INTEGER,
                bedrag          REAL,
                omschrijving    TEXT
        );'''
    ]

    cursor = conn.cursor()
    for state in statements:
        cursor.execute(state)
    conn.commit()

def insert_sample_rekeningen(conn: sqlite3.Connection) -> int | None:
    sql = '''INSERT INTO rekeningen(nummer, naam, soort, hoofdrekening)
                VALUES(?,?,?,?)'''
    
    sample = [
        (1000, 'Betaalrekening' , 'Balans'          , 1000),
        (8100, 'Salaris'        , 'Winst/Verlies'   , 8100),
        (4100, 'Vaste lasten'   , 'Winst/Verlies'   , 4100), 
        (4110, 'Huur'           , 'Winst/Verlies'   , 4100),
        (4120, 'Sportschool'    , 'Winst/Verlies'   , 4100)
    ]

    cur = conn.cursor()
    for rekening in sample:
        cur.execute(sql, rekening)
    conn.commit()

    return cur.lastrowid

def add_transactie(conn: sqlite3.Connection, transactie: tuple) -> int | None:
    sql = '''INSERT INTO transacties(van, naar, datum, bedrag, omschrijving)
                VALUES(?,?,?,?,?)'''
    
    cur = conn.cursor()
    cur.execute(sql, transactie)
    conn.commit()

    return cur.lastrowid

def add_sample_transacties(conn: sqlite3.Connection) -> None:
    sample = [
        # transacties(van, naar, datum, bedrag, omschrijving)
        (1000, 4110, 1748528160, 690, 'Huur DUWO'),
        (8100, 1000, 1748528160, 1960, 'Loon bouAd'),
    ]

    for trans in sample:
        trans_id = add_transactie(conn, trans)
        print(f"Added transaction {trans_id} with succes")


def sample(conn: sqlite3.Connection) -> None:
    # print(conn.execute('PRAGMA foreign_keys').fetchone()[0])
        add_tables(conn)
        try:
            insert_sample_rekeningen(conn)
        except sqlite3.IntegrityError:
            print("Sample al toegevoegd")

        add_sample_transacties(conn)

def main():
    with get_connection('sample.db') as conn:
        cur = conn.cursor()
        
            
            

if __name__ == "__main__":
    main()