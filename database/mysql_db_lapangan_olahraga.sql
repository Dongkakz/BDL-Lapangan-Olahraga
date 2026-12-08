CREATE DATABASE IF NOT EXISTS db_lapangan_olahraga
CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE db_lapangan_olahraga;

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    nama_lengkap VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    no_telepon VARCHAR(20) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE owners (
    owner_id INT AUTO_INCREMENT PRIMARY KEY,
    nama_pemilik VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    no_telepon VARCHAR(20) NOT NULL,
    nama_perusahaan VARCHAR(100) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE venues (
    venue_id INT AUTO_INCREMENT PRIMARY KEY,
    owner_id INT NOT NULL,
    nama_venue VARCHAR(100) NOT NULL,
    alamat TEXT NOT NULL,
    kota VARCHAR(50) NOT NULL,
    jam_buka TIME NOT NULL,
    jam_tutup TIME NOT NULL,
    CONSTRAINT fk_venues_owner FOREIGN KEY (owner_id) REFERENCES owners(owner_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE fields (
    field_id INT AUTO_INCREMENT PRIMARY KEY,
    venue_id INT NOT NULL,
    nama_lapangan VARCHAR(100) NOT NULL,
    jenis_olahraga ENUM('Futsal', 'Badminton') NOT NULL,
    jenis_lantai VARCHAR(50) NOT NULL,
    harga_per_jam DECIMAL(10, 2) NOT NULL,
    status_aktif BOOLEAN DEFAULT TRUE,
    CONSTRAINT fk_fields_venue FOREIGN KEY (venue_id) REFERENCES venues(venue_id)
        ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    kode_booking VARCHAR(20) NOT NULL UNIQUE,
    user_id INT NOT NULL,
    field_id INT NOT NULL,
    tanggal_main DATE NOT NULL,
    jam_mulai TIME NOT NULL,
    jam_selesai TIME NOT NULL,
    durasi_jam INT NOT NULL,
    total_harga DECIMAL(10, 2) NOT NULL,
    status_booking ENUM('pending', 'confirmed', 'completed', 'cancelled') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_bookings_user FOREIGN KEY (user_id) REFERENCES users(user_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_bookings_field FOREIGN KEY (field_id) REFERENCES fields(field_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id INT NOT NULL UNIQUE,
    metode_pembayaran ENUM('QRIS', 'Transfer Bank', 'E-Wallet', 'Tunai') NOT NULL,
    jumlah_bayar DECIMAL(10, 2) NOT NULL,
    status_pembayaran ENUM('unpaid', 'paid', 'refunded') DEFAULT 'unpaid',
    waktu_bayar DATETIME NULL,
    CONSTRAINT fk_payments_booking FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
        ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

INSERT INTO users (nama_lengkap, email, no_telepon, password_hash) VALUES
('Made Adi Pratama', 'adi.pratama@email.com', '081234567801', '$2y$10$hashSampleUser001'),
('Ni Putu Ayu Lestari', 'ayu.lestari@email.com', '081234567802', '$2y$10$hashSampleUser002'),
('Komang Bagus Wijaya', 'bagus.wijaya@email.com', '081234567803', '$2y$10$hashSampleUser003'),
('Kadek Dwi Saputra', 'dwi.saputra@email.com', '081234567804', '$2y$10$hashSampleUser004');

INSERT INTO owners (nama_pemilik, email, no_telepon, nama_perusahaan) VALUES
('I Wayan Sudarma', 'wayan.sudarma@sportarena.id', '081338900111', 'PT Bukit Sportindo Jaya'),
('Gede Mahendra Putra', 'gede.mahendra@shuttlehub.id', '081338900222', 'CV Dewata Arena');

INSERT INTO venues (owner_id, nama_venue, alamat, kota, jam_buka, jam_tutup) VALUES
(1, 'GOR Jimbaran Sport Arena', 'Jl. Raya Kampus Unud No. 45, Jimbaran', 'Badung', '08:00:00', '23:00:00'),
(2, 'Denpasar Shuttle & Futsal Center', 'Jl. Teuku Umar Barat No. 118', 'Denpasar', '07:00:00', '23:30:00'),
(1, 'Kuta Indoor Sports Hub', 'Jl. Sunset Road No. 88, Kuta', 'Badung', '08:00:00', '22:00:00');

INSERT INTO fields (venue_id, nama_lapangan, jenis_olahraga, jenis_lantai, harga_per_jam, status_aktif) VALUES
(1, 'Lapangan Futsal A (Sintetis)', 'Futsal', 'Rumput Sintetis', 150000.00, TRUE),
(1, 'Lapangan Badminton Court 1', 'Badminton', 'Karpet Vinyl', 75000.00, TRUE),
(2, 'Lapangan Futsal Utama (Vinyl)', 'Futsal', 'Vinyl Interlock', 175000.00, TRUE),
(2, 'Lapangan Badminton VIP 1', 'Badminton', 'Karpet BWF Standard', 90000.00, TRUE),
(3, 'Lapangan Badminton Court B', 'Badminton', 'Karpet Vinyl', 80000.00, TRUE);

INSERT INTO bookings (kode_booking, user_id, field_id, tanggal_main, jam_mulai, jam_selesai, durasi_jam, total_harga, status_booking) VALUES
('BKG-2026-001', 1, 1, '2026-12-05', '19:00:00', '21:00:00', 2, 300000.00, 'completed'),
('BKG-2026-002', 2, 2, '2026-12-06', '17:00:00', '19:00:00', 2, 150000.00, 'completed'),
('BKG-2026-003', 3, 3, '2026-12-09', '20:00:00', '22:00:00', 2, 350000.00, 'confirmed'),
('BKG-2026-004', 1, 4, '2026-12-10', '18:00:00', '20:00:00', 2, 180000.00, 'confirmed');

INSERT INTO payments (booking_id, metode_pembayaran, jumlah_bayar, status_pembayaran, waktu_bayar) VALUES
(1, 'QRIS', 300000.00, 'paid', '2026-12-05 14:35:00'),
(2, 'Transfer Bank', 150000.00, 'paid', '2026-12-06 10:15:00'),
(3, 'E-Wallet', 350000.00, 'paid', '2026-12-08 11:20:00'),
(4, 'QRIS', 180000.00, 'paid', '2026-12-08 19:15:00');