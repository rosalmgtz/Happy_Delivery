import json
import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Cargar configuración desde el .env que está una carpeta arriba
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path)

def cargar_datos_mongo():
    try:
        # Conexión
        client = MongoClient(os.getenv("DB_HOST"), int(os.getenv("DB_PORT_MONGO")))
        db = client['HappyDelivery_QA']
        coleccion = db['usuarios']

        # Leer el JSON
        json_path = os.path.join(os.path.dirname(__file__), '..', os.getenv("JSON_SEED_PATH"))
        with open(json_path, 'r', encoding='utf-8') as f:
            usuarios = json.load(f)

        # Limpiar e insertar
        coleccion.delete_many({}) # Borra usuarios viejos para no duplicar
        coleccion.insert_many(usuarios)
        
        print(f"✅ ÉXITO: Se cargaron {len(usuarios)} usuarios en MongoDB.")
        
    except Exception as e:
        print(f"❌ ERROR al cargar en MongoDB: {e}")

if __name__ == "__main__":
    cargar_datos_mongo()