from datetime import datetime, timezone
from config import get_mysql_connection, get_mongo_database


def run_all_tests():
    print("=" * 75)
    print("EKSEKUSI 11 SKENARIO PENGUJIAN SISTEM POLYGLOT PERSISTENCE")
    print("=" * 75)

    mysql_conn = None
    mongo_client = None
    test_booking_id = None

    try:
        # 1. Uji Koneksi MySQL
        mysql_conn = get_mysql_connection()
        assert mysql_conn.is_connected() is True
        print("[1] Koneksi MySQL                : TERHUBUNG (db_lapangan_olahraga)")

        # 2. Uji Koneksi MongoDB
        mongo_client, mongo_db = get_mongo_database()
        ping_res = mongo_client.admin.command("ping")
        assert ping_res.get("ok") == 1.0
        print("[2] Koneksi MongoDB              : TERHUBUNG (db_lapangan_olahraga_nosql)")

        # 3. Uji Insert Data MySQL
        cursor = mysql_conn.cursor(dictionary=True)
        cursor.execute(
            """
            INSERT INTO bookings (kode_booking, user_id, field_id, tanggal_main, jam_mulai, jam_selesai, durasi_jam, total_harga, status_booking)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            ("BKG-TEST-999", 1, 1, "2026-12-20", "10:00:00", "11:00:00", 1, 150000.00, "pending"),
        )
        mysql_conn.commit()
        test_booking_id = cursor.lastrowid
        assert test_booking_id is not None
        print(f"[3] Insert Data MySQL            : BERHASIL (booking_id={test_booking_id}, kode=BKG-TEST-999)")

        # 4. Uji Insert Data MongoDB
        insert_res = mongo_db["reviews"].insert_one(
            {
                "booking_id": test_booking_id,
                "user_id": 1,
                "venue_id": 1,
                "field_id": 1,
                "rating": 5,
                "komentar": "Ulasan uji coba skenario pengujian otomatis.",
                "tags": ["uji-sistem"],
                "created_at": datetime.now(timezone.utc),
            }
        )
        assert insert_res.acknowledged is True
        print(f"[4] Insert Data MongoDB          : BERHASIL (insertedId={insert_res.inserted_id})")

        # 5. Uji Read Data MySQL
        cursor.execute("SELECT booking_id, kode_booking, status_booking FROM bookings WHERE booking_id = %s", (test_booking_id,))
        row_mysql = cursor.fetchone()
        assert row_mysql is not None and row_mysql["kode_booking"] == "BKG-TEST-999"
        print(f"[5] Read Data MySQL              : DITEMUKAN ({row_mysql})")

        # 6. Uji Read Data MongoDB
        doc_mongo = mongo_db["reviews"].find_one({"booking_id": test_booking_id}, {"_id": 0, "booking_id": 1, "rating": 1, "komentar": 1})
        assert doc_mongo is not None and doc_mongo["rating"] == 5
        print(f"[6] Read Data MongoDB            : DITEMUKAN ({doc_mongo})")

        # 7. Uji Update Data MySQL
        cursor.execute("UPDATE bookings SET status_booking = 'confirmed' WHERE booking_id = %s", (test_booking_id,))
        mysql_conn.commit()
        cursor.execute("SELECT status_booking FROM bookings WHERE booking_id = %s", (test_booking_id,))
        updated_mysql = cursor.fetchone()
        assert updated_mysql["status_booking"] == "confirmed"
        print(f"[7] Update Data MySQL            : DIPERBARUI (status_booking='{updated_mysql['status_booking']}')")

        # 8. Uji Update Data MongoDB
        upd_mongo = mongo_db["reviews"].update_one({"booking_id": test_booking_id}, {"$set": {"rating": 4}})
        assert upd_mongo.modified_count == 1
        print(f"[8] Update Data MongoDB          : DIPERBARUI (modifiedCount={upd_mongo.modified_count}, rating=4)")

        # 9. Uji Penggabungan Data Menggunakan Python
        merged_record = {
            "kode_booking": row_mysql["kode_booking"],
            "status_booking_mysql": updated_mysql["status_booking"],
            "komentar_mongodb": doc_mongo["komentar"],
        }
        assert merged_record["kode_booking"] == "BKG-TEST-999"
        print(f"[9] Penggabungan Data Python     : TERINTEGRASI ({merged_record})")

        # 10. Uji Delete Data MongoDB
        del_mongo = mongo_db["reviews"].delete_one({"booking_id": test_booking_id})
        assert del_mongo.deleted_count == 1
        print(f"[10] Delete Data MongoDB         : TERHAPUS (deletedCount={del_mongo.deleted_count})")

        # 11. Uji Delete Data MySQL
        cursor.execute("DELETE FROM bookings WHERE booking_id = %s", (test_booking_id,))
        mysql_conn.commit()
        assert cursor.rowcount == 1
        print(f"[11] Delete Data MySQL           : TERHAPUS (rowcount={cursor.rowcount})")

        cursor.close()
        print("=" * 75)
        print("SELURUH SKENARIO PENGUJIAN SELESAI DIJALANKAN.")
        print("=" * 75)

    finally:
        if mysql_conn and mysql_conn.is_connected():
            mysql_conn.close()
        if mongo_client:
            mongo_client.close()


if __name__ == "__main__":
    run_all_tests()