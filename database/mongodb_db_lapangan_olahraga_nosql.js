db = db.getSiblingDB("db_lapangan_olahraga_nosql");

db.createCollection("reviews");
db.createCollection("activity_logs");
db.createCollection("booking_logs");

db.reviews.createIndex({ booking_id: 1 }, { unique: true });
db.activity_logs.createIndex({ user_id: 1, timestamp: -1 });
db.booking_logs.createIndex({ booking_id: 1, timestamp: 1 });

db.reviews.insertMany([
  {
    booking_id: 1, user_id: 1, venue_id: 1, field_id: 1, rating: 5,
    komentar: "Rumput sintetisnya empuk, pencahayaan malam sangat terang dan tidak silau.",
    aspek_penilaian: { kebersihan: 5, pencahayaan: 5, kualitas_lantai: 5 },
    tags: ["rumput sintetis", "parkir luas", "pencahayaan bagus"],
    balasan_owner: {
      teks: "Terima kasih atas ulasannya, ditunggu jadwal main futsal berikutnya!",
      waktu_balas: new Date("2026-12-06T09:30:00Z")
    },
    verified_transaction: true,
    created_at: new Date("2026-12-06T08:15:00Z")
  },
  {
    booking_id: 2, user_id: 2, venue_id: 1, field_id: 2, rating: 4,
    komentar: "Karpet lapangan badminton bersih dan tidak licin, hanya ruang tunggu agak ramai.",
    tags: ["karpet bagus", "bersih"],
    balasan_owner: {
      teks: "Terima kasih atas masukannya Kak Ayu, area tunggu segera kami perluas.",
      waktu_balas: new Date("2026-12-08T19:20:00Z")
    },
    verified_transaction: true,
    created_at: new Date("2026-12-07T10:00:00Z")
  }
]);

db.activity_logs.insertMany([
  { user_id: 1, aktivitas: "SEARCH_FIELD", detail: { kata_kunci: "futsal jimbaran", filter_olahraga: "Futsal", perangkat: "Mobile Safari" }, timestamp: new Date("2026-12-05T13:10:00Z") },
  { user_id: 2, aktivitas: "VIEW_VENUE", detail: { venue_id: 1, durasi_lihat_detik: 45, perangkat: "Desktop Chrome" }, timestamp: new Date("2026-12-06T09:40:00Z") },
  { user_id: 3, aktivitas: "CREATE_BOOKING", detail: { kode_booking: "BKG-2026-003", metode_pilih_jadwal: "Kalender Harian" }, timestamp: new Date("2026-12-08T11:05:00Z") }
]);

db.booking_logs.insertMany([
  { booking_id: 1, kode_booking: "BKG-2026-001", user_id: 1, status_sebelumnya: "confirmed", status_baru: "completed", diubah_oleh: "admin_venue", catatan: "Sesi bermain futsal selesai tepat waktu.", timestamp: new Date("2026-12-05T21:05:00Z") },
  { booking_id: 2, kode_booking: "BKG-2026-002", user_id: 2, status_sebelumnya: "confirmed", status_baru: "completed", diubah_oleh: "admin_venue", catatan: "Sesi bermain badminton selesai.", timestamp: new Date("2026-12-06T19:05:00Z") },
  { booking_id: 3, kode_booking: "BKG-2026-003", user_id: 3, status_sebelumnya: "pending", status_baru: "confirmed", diubah_oleh: "system_payment", catatan: "Pembayaran E-Wallet terverifikasi.", timestamp: new Date("2026-12-08T11:20:00Z") },
  { booking_id: 4, kode_booking: "BKG-2026-004", user_id: 1, status_sebelumnya: "pending", status_baru: "confirmed", diubah_oleh: "system_payment", catatan: "Pembayaran QRIS terverifikasi setelah pembaruan status.", timestamp: new Date("2026-12-08T19:15:00Z") }
]);