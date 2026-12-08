import os
import mysql.connector
from mysql.connector import Error as MySQLError
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

# Memuat variabel lingkungan dari file .env
load_dotenv()


def get_mysql_connection():
    """Membuka dan mengembalikan objek koneksi ke database MySQL."""
    try:
        connection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            port=int(os.getenv("MYSQL_PORT", 3306)),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            database=os.getenv("MYSQL_DATABASE", "db_lapangan_olahraga"),
        )
        if connection.is_connected():
            return connection
    except MySQLError as err:
        print(f"[ERROR MySQL] Gagal terhubung ke MySQL: {err}")
        raise


def get_mongo_database():
    """Membuka koneksi MongoClient dan mengembalikan objek database MongoDB."""
    try:
        mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        db_name = os.getenv("MONGO_DATABASE", "db_lapangan_olahraga_nosql")

        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)
        # Menguji koneksi aktif ke server MongoDB
        client.admin.command("ping")
        return client, client[db_name]
    except PyMongoError as err:
        print(f"[ERROR MongoDB] Gagal terhubung ke MongoDB: {err}")
        raise