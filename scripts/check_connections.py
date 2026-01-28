import os
import sqlite3
from pymongo import MongoClient
from dotenv import load_dotenv

# Esto le dice a Python: "Busca el archivo .env una carpeta más arriba"
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path)

def validar_conexiones():
    print("\n--- 🔍 INICIANDO VALIDACIÓN DE ENTORNO QA ---")
    
    # 1. Validar SQLite
    try:
        db_path = os.getenv("SQL_DB_PATH")
        # Forzamos que busque desde la raíz del proyecto
        full_path = os.path.join(os.path.dirname(__file__), '..', db_path)
        
        conn = sqlite3.connect(full_path)
        print("✅ SQL (SQLite): Conexión exitosa.")
        conn.close()
    except Exception as e:
        print(f"❌ SQL (SQLite): Falló. Error: {e}")

    # 2. Validar MongoDB
    try:
        host = os.getenv("DB_HOST")
        port = os.getenv("DB_PORT_MONGO")
        
        client = MongoClient(host, int(port), serverSelectionTimeoutMS=2000)
        client.admin.command('ping')
        print("✅ NoSQL (MongoDB): Conexión exitosa.")
    except Exception as e:
        print(f"❌ NoSQL (MongoDB): Falló. Verifica que Docker/Mongo esté encendido.")

if __name__ == "__main__":
    validar_conexiones()