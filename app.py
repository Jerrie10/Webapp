from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

import sqlite3


app = FastAPI()
database = 'sample.db'

def initialize_db(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Rekeningen (
                   Nummer INTEGER PRIMARY KEY,
                   Naam text NOT NULL,
                   Soort text NOT NULL,
                   Hoofdrekening INTEGER
                   );"""
    )
    conn.commit()

# Serve static files (CSS, JS, images, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("templates/index.html")

@app.get("/about")
def about():
    return FileResponse("templates/about.html")

@app.get("/dashboard")
def dashboard():
    return FileResponse("templates/dashboard.html")

@app.get("/api/data")
def get_data():
    try: 
        with sqlite3.connect(database) as conn:
            message = f"Opened SQLite database with version {sqlite3.sqlite_version} successfully."
            initialize_db(conn)
        
    except sqlite3.OperationalError as e:
        message = "Failed to open database:", e
    return {"message": message}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("__main__:app", host="0.0.0.0", port=8000, reload=True)

    
