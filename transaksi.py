from main import*
from simulasi_waktu import*

# --- 1. FUNGSI ANTARA (akun lama tidak diubah, hasilnya akun baru) ---

# jadi_berbayar : Akun, string -> Akun
# {jadi_berbayar(a, nama) = akun a pindah ke paket berbayar 'nama' streak bulan & streak periode diputus jadi 0}
def jadi_berbayar(akun: Akun, nama_paket: str) -> Akun:
    dk = get_dompet_kupon(akun)
    return make_akun(
        get_id_akun(akun),
        make_status_paket(nama_paket, 100, 0),
        0,
        make_dompet_kupon(get_kupon_aktivasi(dk), get_total_aktivasi_dapat(dk),
                          0, get_kupon_reset(dk), 0),
        get_riwayat(akun)
    )

# jadi_gratis : Akun -> Akun
# {jadi_gratis(a) = akun a pindah ke paket Gratis; streak periode diputus jadi 0, streak bulan tidak berubah}
def jadi_gratis(akun: Akun) -> Akun:
    dk = get_dompet_kupon(akun)
    return make_akun(
        get_id_akun(akun),
        make_status_paket("Gratis", kuota_penuh("Gratis"), 0),
        0,
        make_dompet_kupon(get_kupon_aktivasi(dk), get_total_aktivasi_dapat(dk),
                          get_streak_bulan(dk), get_kupon_reset(dk), 0),
        get_riwayat(akun)
    )

# kurangi_kupon_aktivasi : Akun -> Akun
# {kurangi_kupon_aktivasi(a) = akun a dengan kupon aktivasi berkurang 1}
def kurangi_kupon_aktivasi(akun: Akun) -> Akun:
    dk = get_dompet_kupon(akun)
    return set_dompet_kupon(
        akun,
        make_dompet_kupon(get_kupon_aktivasi(dk) - 1, get_total_aktivasi_dapat(dk),
                          get_streak_bulan(dk), get_kupon_reset(dk),
                          get_streak_periode(dk))
    )

# pakai_kupon_reset : Akun -> Akun
# {pakai_kupon_reset(a) = akun a dengan kupon reset berkurang 1, kuota penuh, jam_periode = 0, streak periode diputus jadi 0}
def pakai_kupon_reset(akun: Akun) -> Akun:
    sp = get_status_paket(akun)
    dk = get_dompet_kupon(akun)
    return make_akun(
        get_id_akun(akun),
        make_status_paket(get_nama_paket(sp), kuota_penuh(get_nama_paket(sp)), get_jam_paket(sp)),
        0,
        make_dompet_kupon(get_kupon_aktivasi(dk), get_total_aktivasi_dapat(dk),
                          get_streak_bulan(dk), get_kupon_reset(dk) - 1, 0),
        get_riwayat(akun)
    )

# nama_berbayar_valid : string -> boolean
# {nama_berbayar_valid(s) benar jika s tidak kosong dan bukan "Gratis"}
def nama_berbayar_valid(nama_paket: str) -> bool:
    return nama_paket != "" and nama_paket != "Gratis"


# --- 2. TRANSAKSI PAKET ---

# aktivasi_berbayar : string, string, DatabaseAkun -> HasilOperasi
# {aktivasi_berbayar(id, nama, db) = (db baru, pesan). Ditolak jika nama paket
#  tidak valid, akun tidak ada, atau akun sudah berpaket berbayar}
def aktivasi_berbayar(id_target: str, nama_paket: str, db: DatabaseAkun) -> HasilOperasi:
    if not nama_berbayar_valid(nama_paket):
        return make_hasil(db, "Ditolak: nama paket berbayar tidak valid.")
    elif not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    elif not is_paket_gratis(get_status_paket(cari_akun(id_target, db))):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' masih memakai paket berbayar.")
    else:
        return make_hasil(
            update_akun_rekursif(id_target, lambda a: jadi_berbayar(a, nama_paket), db),
            "Berhasil: Akun '" + id_target + "' sekarang memakai paket " + nama_paket + "."
        )

# pindah_ke_gratis : string, DatabaseAkun -> HasilOperasi
# {pindah_ke_gratis(id, db) = (db baru, pesan). Ditolak jika akun tidak ada
#  atau akun sudah di paket Gratis}
def pindah_ke_gratis(id_target: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    elif is_paket_gratis(get_status_paket(cari_akun(id_target, db))):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' sudah memakai paket Gratis.")
    else:
        return make_hasil(
            update_akun_rekursif(id_target, jadi_gratis, db),
            "Berhasil: Akun '" + id_target + "' pindah ke paket Gratis."
        )


# --- 3. REDEEM KUPON ---

# redeem_kupon_aktivasi : string, string, DatabaseAkun -> HasilOperasi
# {redeem_kupon_aktivasi(id, nama, db) = (db baru, pesan). Ditolak jika nama paket
#  tidak valid, akun tidak ada, akun sudah berbayar, atau kupon aktivasi = 0}
def redeem_kupon_aktivasi(id_target: str, nama_paket: str, db: DatabaseAkun) -> HasilOperasi:
    if not nama_berbayar_valid(nama_paket):
        return make_hasil(db, "Ditolak: nama paket berbayar tidak valid.")
    elif not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    elif not is_paket_gratis(get_status_paket(cari_akun(id_target, db))):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' masih memakai paket berbayar.")
    elif get_kupon_aktivasi(get_dompet_kupon(cari_akun(id_target, db))) <= 0:
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak punya kupon aktivasi.")
    else:
        return make_hasil(
            update_akun_rekursif(
                id_target,
                lambda a: jadi_berbayar(kurangi_kupon_aktivasi(a), nama_paket),
                db),
            "Berhasil: Kupon aktivasi dipakai, akun '" + id_target + "' sekarang memakai paket " + nama_paket + "."
        )

# redeem_kupon_reset : string, DatabaseAkun -> HasilOperasi
# {redeem_kupon_reset(id, db) = (db baru, pesan). Ditolak jika akun tidak ada
#  atau kupon reset = 0}
def redeem_kupon_reset(id_target: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    elif get_kupon_reset(get_dompet_kupon(cari_akun(id_target, db))) <= 0:
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak punya kupon reset.")
    else:
        return make_hasil(
            update_akun_rekursif(id_target, pakai_kupon_reset, db),
            "Berhasil: Kupon reset dipakai, kuota akun '" + id_target + "' dipulihkan penuh."
        )

# --- 4. FUNGSI CEK TOOLS ---

def tampil_akun(id_target: str, db: DatabaseAkun):
    return cari_akun(id_target, db)




DK_UJI = make_dompet_kupon(2, 2, 3, 2, 4)   # 2 kupon aktivasi, streak bulan 3, 2 kupon reset, streak periode 4
G1 = make_akun("A", make_status_paket("Gratis", 300, 50), 3, DK_UJI, [make_pesan_chat("hai", "halo")])
B1 = make_akun("B", make_status_paket("Premium", 500, 100), 2, DK_UJI, [])

DB = [G1, B1]

print("\n=== 2. PENGUJIAN aktivasi_berbayar ===")
h = aktivasi_berbayar("A", "Premium", DB)
print("Tes 2.1 normal :", get_pesan_hasil(h))
print("akun A :", tampil_akun("A", get_db_hasil(h)))
print("akun B tetap? :", tampil_akun("B", get_db_hasil(h)) == B1)
h = aktivasi_berbayar("B", "Premium", DB)
print("Tes 2.2 sudah berbayar :", get_pesan_hasil(h), get_db_hasil(h) == DB)
h = aktivasi_berbayar("Z", "Premium", DB)
print("Tes 2.3 ID tak ada     :", get_pesan_hasil(h), get_db_hasil(h) == DB)
h = aktivasi_berbayar("A", "Gratis", DB)
print("Tes 2.4 nama 'Gratis'  :", get_pesan_hasil(h), get_db_hasil(h) == DB)
h = aktivasi_berbayar("A", "", DB)
print("Tes 2.5 nama kosong    :", get_pesan_hasil(h), get_db_hasil(h) == DB)

print("\n=== 3. PENGUJIAN pindah_ke_gratis ===")
h = pindah_ke_gratis("B", DB)
print("Tes 3.1 normal :", get_pesan_hasil(h))
print("akun B :", tampil_akun("B", get_db_hasil(h)))
print("akun A tetap? :", tampil_akun("A", get_db_hasil(h)) == G1)
h = pindah_ke_gratis("A", DB)
print("Tes 3.2 sudah gratis :", get_pesan_hasil(h), get_db_hasil(h) == DB)
h = pindah_ke_gratis("Z", DB)
print("Tes 3.3 ID tak ada :", get_pesan_hasil(h), get_db_hasil(h) == DB)

print("\n=== 4. PENGUJIAN redeem_kupon_aktivasi ===")
h = redeem_kupon_aktivasi("A", "Premium", DB)
print("Tes 4.1 normal :", get_pesan_hasil(h))
print("akun A :", tampil_akun("A", get_db_hasil(h)))


G_tanpa_Kupon = make_akun("C", make_status_paket("Gratis", 1000, 0), 0, make_dompet_kupon(0, 0, 0, 0, 0), [])
DB_2 = [G_tanpa_Kupon]

h = redeem_kupon_aktivasi("C", "Premium", DB_2)
print("Tes 4.2 kupon habis    :", get_pesan_hasil(h), get_db_hasil(h) == DB_2)
h = redeem_kupon_aktivasi("B", "Premium", DB)
print("Tes 4.3 sudah berbayar :", get_pesan_hasil(h), get_db_hasil(h) == DB)
h = redeem_kupon_aktivasi("Z", "Premium", DB)
print("Tes 4.4 ID tak ada     :", get_pesan_hasil(h), get_db_hasil(h) == DB)
h = redeem_kupon_aktivasi("A", "Gratis", DB)
print("Tes 4.5 nama 'Gratis'  :", get_pesan_hasil(h), get_db_hasil(h) == DB)

print("\n=== 5. PENGUJIAN redeem_kupon_reset ===")
h = redeem_kupon_reset("A", DB)
print("Tes 5.1 normal         :", get_pesan_hasil(h))
print("        akun A         :", tampil_akun("A", get_db_hasil(h)))
h = redeem_kupon_reset("B", DB)
print("Tes 5.2 akun berbayar  :", tampil_akun("B", get_db_hasil(h)))
h = redeem_kupon_reset("C", DB_2)
print("Tes 5.3 kupon habis    :", get_pesan_hasil(h), get_db_hasil(h) == DB_2)
h = redeem_kupon_reset("Z", DB)
print("Tes 5.4 ID tak ada     :", get_pesan_hasil(h), get_db_hasil(h) == DB)

print("\n=== 6. PENGUJIAN PEMUTUSAN STREAK ===")
# akun A: streak_bulan = 3, streak_periode = 4
print("Awal A (streak bln, prd) :", get_streak_bulan(DK_UJI), get_streak_periode(DK_UJI))   # -> 3 4
a = tampil_akun("A", get_db_hasil(aktivasi_berbayar("A", "Premium", DB)))
print("Setelah aktivasi_berbayar :", get_streak_bulan(get_dompet_kupon(a)), get_streak_periode(get_dompet_kupon(a)))  # -> 0 0
a = tampil_akun("B", get_db_hasil(pindah_ke_gratis("B", DB)))
print("Setelah pindah_ke_gratis :", get_streak_bulan(get_dompet_kupon(a)), get_streak_periode(get_dompet_kupon(a)))  # -> 3 0
a = tampil_akun("A", get_db_hasil(redeem_kupon_reset("A", DB)))
print("Setelah redeem_kupon_reset :", get_streak_bulan(get_dompet_kupon(a)), get_streak_periode(get_dompet_kupon(a)))  # -> 3 0
a = tampil_akun("A", get_db_hasil(redeem_kupon_aktivasi("A", "Premium", DB)))
print("Setelah redeem_kupon_aktivasi :", get_streak_bulan(get_dompet_kupon(a)), get_streak_periode(get_dompet_kupon(a)))  # -> 0 0

print("\n=== 7. SKENARIO GABUNGAN ===")
db1 = get_db_hasil(aktivasi_berbayar("A", "Premium", DB))
print("Tes 7.1 A beli Premium :", tampil_akun("A", db1))
db2 = get_db_hasil(majukan_waktu("A", 720, db1))
print("Tes 7.2 720 jam, auto-downgrade :", tampil_akun("A", db2))   # paket kembali Gratis
db3 = get_db_hasil(redeem_kupon_aktivasi("A", "Premium", db2))
print("Tes 7.3 pakai kupon aktivasi lagi :", tampil_akun("A", db3))