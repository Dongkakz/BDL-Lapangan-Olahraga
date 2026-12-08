from config import get_mysql_connection, get_mongo_database


def fetch_bookings_from_mysql(mysql_conn):
    """Mengambil data pemesanan terstruktur dari MySQL menggunakan JOIN."""
    cursor = mysql_conn.cursor(dictionary=True)
    query = """
        SELECT
            b.booking_id,
            b.kode_booking,
            b.user_id,
            u.nama_lengkap AS nama_penyewa,
            u.email AS email_penyewa,
            v.nama_venue,
            v.kota,
            f.nama_lapangan,
            f.jenis_olahraga,
            b.tanggal_main,
            b.jam_mulai,
            b.jam_selesai,
            b.durasi_jam,
            b.total_harga,
            b.status_booking,
            COALESCE(p.metode_pembayaran, '-') AS metode_pembayaran,
            COALESCE(p.status_pembayaran, 'unpaid') AS status_pembayaran
        FROM bookings b
        INNER JOIN users u ON b.user_id = u.user_id
        INNER JOIN fields f ON b.field_id = f.field_id
        INNER JOIN venues v ON f.venue_id = v.venue_id
        LEFT JOIN payments p ON b.booking_id = p.booking_id
        ORDER BY b.booking_id ASC;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    return results


def fetch_nosql_data_from_mongodb(mongo_db):
    """Mengambil data ulasan, log status booking, dan log aktivitas dari MongoDB."""
    reviews_list = list(mongo_db["reviews"].find({}, {"_id": 0}))
    booking_logs_list = list(mongo_db["booking_logs"].find({}, {"_id": 0}))
    activity_logs_list = list(mongo_db["activity_logs"].find({}, {"_id": 0}))

    # Indeks ulang berdasarkan booking_id dan user_id untuk pencocokan cepat (O(1))
    reviews_by_booking = {doc["booking_id"]: doc for doc in reviews_list}

    logs_by_booking = {}
    for log in booking_logs_list:
        b_id = log["booking_id"]
        logs_by_booking.setdefault(b_id, []).append(log)

    activities_by_user = {}
    for act in activity_logs_list:
        u_id = act["user_id"]
        activities_by_user.setdefault(u_id, []).append(act)

    return reviews_by_booking, logs_by_booking, activities_by_user


def integrate_and_display():
    """Menggabungkan data MySQL dan MongoDB serta menampilkannya dalam satu output."""
    mysql_conn = None
    mongo_client = None

    try:
        print("=" * 78)
        print("SISTEM INFORMASI PEMESANAN LAPANGAN OLAHRAGA (POLYGLOT PERSISTENCE)")
        print("Integrasi Data Relasional (MySQL) & Non-Relasional (MongoDB)")
        print("=" * 78)

        # 1. Membuka koneksi ke kedua basis data
        mysql_conn = get_mysql_connection()
        print("[OK] Berhasil terhubung ke MySQL  : db_lapangan_olahraga")

        mongo_client, mongo_db = get_mongo_database()
        print("[OK] Berhasil terhubung ke MongoDB: db_lapangan_olahraga_nosql")
        print("-" * 78)

        # 2. Mengambil data dari masing-masing basis data
        mysql_bookings = fetch_bookings_from_mysql(mysql_conn)
        reviews_map, booking_logs_map, user_activities_map = fetch_nosql_data_from_mongodb(mongo_db)

        print(f"Total transaksi aktif ditemukan di MySQL : {len(mysql_bookings)} pemesanan")
        print(f"Total ulasan pelanggan ditemukan di MongoDB: {len(reviews_map)} ulasan")
        print("=" * 78)

        # 3. Penggabungan data (Application-Level Join) berdasarkan booking_id & user_id
        for item in mysql_bookings:
            b_id = item["booking_id"]
            u_id = item["user_id"]

            review = reviews_map.get(b_id)
            b_logs = booking_logs_map.get(b_id, [])
            u_acts = user_activities_map.get(u_id, [])

            print(f"\n[KODE BOOKING: {item['kode_booking']} | ID Referensi: {b_id}]")
            print(f"  Penyewa        : {item['nama_penyewa']} ({item['email_penyewa']})")
            print(f"  Tempat & Kota  : {item['nama_venue']} - {item['kota']}")
            print(f"  Lapangan       : {item['nama_lapangan']} [{item['jenis_olahraga']}]")
            print(f"  Jadwal Main    : {item['tanggal_main']} ({item['jam_mulai']} - {item['jam_selesai']} | {item['durasi_jam']} jam)")
            print(f"  Biaya & Bayar  : Rp {item['total_harga']:,.2f} | Metode: {item['metode_pembayaran']} ({item['status_pembayaran'].upper()})")
            print(f"  Status Booking : {item['status_booking'].upper()} (Sumber: MySQL)")

            # Menampilkan data gabungan dari collection booking_logs (MongoDB)
            if b_logs:
                latest_log = b_logs[-1]
                print(f"  Riwayat Status : {latest_log['status_sebelumnya']} -> {latest_log['status_baru']} "
                      f"oleh '{latest_log['diubah_oleh']}' | Catatan: {latest_log['catatan']} (Sumber: MongoDB)")
            else:
                print("  Riwayat Status : Belum ada catatan perubahan status (Sumber: MongoDB)")

            # Menampilkan data gabungan dari collection reviews (MongoDB)
            if review:
                tags_str = ", ".join(review.get("tags", [])) or "-"
                print(f"  Ulasan & Rating: {'*' * review['rating']} ({review['rating']}/5) - \"{review['komentar']}\"")
                print(f"  Tag Fasilitas  : [{tags_str}]")
                if "balasan_owner" in review:
                    print(f"  Balasan Owner  : \"{review['balasan_owner']['teks']}\"")
            else:
                print("  Ulasan & Rating: Belum ada ulasan pelanggan untuk pemesanan ini (Sumber: MongoDB)")

            # Menampilkan ringkasan aktivitas pengguna dari collection activity_logs (MongoDB)
            if u_acts:
                daftar_aksi = ", ".join([act["aktivitas"] for act in u_acts])
                print(f"  Aktivitas User : {len(u_acts)} aktivitas tercatat ({daftar_aksi}) (Sumber: MongoDB)")
            else:
                print("  Aktivitas User : Tidak ada log aktivitas tambahan (Sumber: MongoDB)")

            print("-" * 78)

    finally:
        # 4. Menutup koneksi secara aman setelah eksekusi selesai
        if mysql_conn and mysql_conn.is_connected():
            mysql_conn.close()
        if mongo_client:
            mongo_client.close()
        print("\n[SELESAI] Koneksi MySQL dan MongoDB telah ditutup dengan aman.")


if __name__ == "__main__":
    integrate_and_display()