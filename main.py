# --- 1. PRIMITIF LIST, STRING, DAN MATEMATIKA ---
def first(L: list):
    return L[0]

def tail(L: list) -> list:
    return L[1:]

def konso(e, L: list) -> list:
    return [e] + L

def is_empty(L: list) -> bool:
    return L == []

def panjang_str(s: str) -> int:
    if s == "":
        return 0
    else:
        return 1 + panjang_str(s[1:])

def balik_str(s: str) -> str:
    if s == "":
        return ""
    else:
        return balik_str(s[1:]) + s[0]

def ulang_str(s: str, n: int) -> str:
    if n <= 0:
        return ""
    else:
        return s + ulang_str(s, n - 1)

def min_dua(a: int, b: int) -> int:
    if a <= b:
        return a
    else:
        return b

def min_tiga(a: int, b: int, c: int) -> int:
    return min_dua(a, min_dua(b, c))


# --- 2. TIPE BENTUKAN (KONSTRUKTOR & SELEKTOR) ---

# Tipe StatusPaket: (nama_paket, sisa_kuota, jam_paket)
type StatusPaket = tuple[str, int, int]

def make_status_paket(nama_paket: str, sisa_kuota: int, jam_paket: int) -> StatusPaket:
    return (nama_paket, sisa_kuota, jam_paket)

def get_nama_paket(sp: StatusPaket) -> str:
    return sp[0]

def get_sisa_kuota(sp: StatusPaket) -> int:
    return sp[1]

def get_jam_paket(sp: StatusPaket) -> int:
    return sp[2]


# Tipe DompetKupon: (kupon_akt, total_akt_dapat, streak_bln, kupon_rst, streak_prd)
type DompetKupon = tuple[int, int, int, int, int]

def make_dompet_kupon(
    kupon_akt: int,
    total_akt_dapat: int,
    streak_bln: int,
    kupon_rst: int,
    streak_prd: int
) -> DompetKupon:
    return (kupon_akt, total_akt_dapat, streak_bln, kupon_rst, streak_prd)

def get_kupon_aktivasi(dk: DompetKupon) -> int:
    return dk[0]

def get_total_aktivasi_dapat(dk: DompetKupon) -> int:
    return dk[1]

def get_streak_bulan(dk: DompetKupon) -> int:
    return dk[2]

def get_kupon_reset(dk: DompetKupon) -> int:
    return dk[3]

def get_streak_periode(dk: DompetKupon) -> int:
    return dk[4]


# Tipe PesanChat: (prompt, jawaban)
type PesanChat = tuple[str, str]

def make_pesan_chat(prompt: str, jawaban: str) -> PesanChat:
    return (prompt, jawaban)

def get_prompt(pc: PesanChat) -> str:
    return pc[0]

def get_jawaban(pc: PesanChat) -> str:
    return pc[1]


# Tipe Akun: (id_akun, status_paket, jam_periode, dompet_kupon, riwayat)
type Akun = tuple[str, StatusPaket, int, DompetKupon, list[PesanChat]]

def make_akun(
    id_akun: str,
    status_paket: StatusPaket,
    jam_periode: int,
    dompet_kupon: DompetKupon,
    riwayat: list[PesanChat]
) -> Akun:
    return (id_akun, status_paket, jam_periode, dompet_kupon, riwayat)

def get_id_akun(akun: Akun) -> str:
    return akun[0]

def get_status_paket(akun: Akun) -> StatusPaket:
    return akun[1]

def get_jam_periode(akun: Akun) -> int:
    return akun[2]

def get_dompet_kupon(akun: Akun) -> DompetKupon:
    return akun[3]

def get_riwayat(akun: Akun) -> list[PesanChat]:
    return akun[4]


# Tipe DatabaseAkun & HasilOperasi
type DatabaseAkun = list[Akun]
type HasilOperasi = tuple[DatabaseAkun, str]

def make_hasil(db_baru: DatabaseAkun, pesan: str) -> HasilOperasi:
    return (db_baru, pesan)

def get_db_hasil(hasil: HasilOperasi) -> DatabaseAkun:
    return hasil[0]

def get_pesan_hasil(hasil: HasilOperasi) -> str:
    return hasil[1]


# --- 3. OPERASI DATABASE & PENDAFTARAN AKUN ---

def is_id_ada(id_target: str, db: DatabaseAkun) -> bool:
    if is_empty(db):
        return False
    elif get_id_akun(first(db)) == id_target:
        return True
    else:
        return is_id_ada(id_target, tail(db))

def cari_akun(id_target: str, db: DatabaseAkun) -> Akun | None:
    if is_empty(db):
        return None
    elif get_id_akun(first(db)) == id_target:
        return first(db)
    else:
        return cari_akun(id_target, tail(db))

def update_akun_rekursif(id_target: str, f_ubah, db: DatabaseAkun) -> DatabaseAkun:
    if is_empty(db):
        return []
    elif get_id_akun(first(db)) == id_target:
        return konso(f_ubah(first(db)), tail(db))
    else:
        return konso(first(db), update_akun_rekursif(id_target, f_ubah, tail(db)))

def daftar_akun(id_baru: str, db: DatabaseAkun) -> HasilOperasi:
    if id_baru == "":
        return make_hasil(db, "Ditolak: ID akun tidak boleh kosong.")
    elif is_id_ada(id_baru, db):
        return make_hasil(db, "Ditolak: ID akun '" + id_baru + "' sudah digunakan.")
    else:
        return make_hasil(
            konso(
                make_akun(
                    id_baru,
                    make_status_paket("Gratis", 1000, 0),
                    0,
                    make_dompet_kupon(0, 0, 0, 0, 0),
                    []
                ),
                db
            ),
            "Berhasil: Akun '" + id_baru + "' terdaftar pada paket Gratis."
        )
        
# ==============================================================================
# PENGUJIAN MODUL ANGGOTA 1 (NORMAL, BATAS, TIDAK VALID)
# ==============================================================================

print("=== 1. PENGUJIAN PRIMITIF STRING & MATEMATIKA ===")
print("panjang_str('Halo') :", panjang_str("Halo"))          # Normal -> 4
print("panjang_str('A')    :", panjang_str("A"))             # Batas 1 char -> 1
print("panjang_str('')     :", panjang_str(""))              # Batas kosong -> 0
print("balik_str('Halo')   :", balik_str("Halo"))            # Normal -> olaH
print("ulang_str('.', 4)   :", ulang_str(".", 4))            # Normal -> ....
print("ulang_str('.', 0)   :", ulang_str(".", 0))            # Batas 0 -> ""
print("min_tiga(10, 5, 8)  :", min_tiga(10, 5, 8))           # Normal -> 5


print("\n=== 2. PENGUJIAN DAFTAR AKUN ===")
db0 = []

res1 = daftar_akun("user_alpha", db0)
db1 = get_db_hasil(res1)
print("Tes 2.1 (Normal)      :", get_pesan_hasil(res1))

res2 = daftar_akun("x", db1)
db2 = get_db_hasil(res2)
print("Tes 2.2 (Batas 1 char):", get_pesan_hasil(res2))

res3 = daftar_akun("user_alpha", db2)
db3 = get_db_hasil(res3)
print("Tes 2.3 (Duplikat)    :", get_pesan_hasil(res3))
print("State DB tetap sama?  :", db3 == db2)

res4 = daftar_akun("", db3)
db4 = get_db_hasil(res4)
print("Tes 2.4 (ID Kosong)   :", get_pesan_hasil(res4))


print("\n=== 3. PENGUJIAN CARI AKUN & IS_ID_ADA ===")
akun_awal = cari_akun("x", db4)
akun_akhir = cari_akun("user_alpha", db4)
print("Tes 3.1 (Normal Awal) :", get_id_akun(akun_awal) if akun_awal is not None else None)
print("Tes 3.2 (Batas Akhir) :", get_id_akun(akun_akhir) if akun_akhir is not None else None)
print("Tes 3.3 (Tidak Ada)   :", cari_akun("user_ghost", db4))
print("Tes 3.4 (DB Kosong)   :", is_id_ada("user_alpha", []))


print("\n=== 4. PENGUJIAN UPDATE_AKUN_REKURSIF DENGAN LAMBDA ===")
db5 = update_akun_rekursif(
    "user_alpha",
    lambda a: make_akun(
        get_id_akun(a),
        make_status_paket(get_nama_paket(get_status_paket(a)), 750, get_jam_paket(get_status_paket(a))),
        get_jam_periode(a),
        get_dompet_kupon(a),
        get_riwayat(a)
    ),
    db4
)
akun_cek = cari_akun("user_alpha", db5)
print("Tes 4.1 (Kuota Baru)  :", get_sisa_kuota(get_status_paket(akun_cek)) if akun_cek is not None else None)

db6 = update_akun_rekursif("user_ghost", lambda a: a, db5)
print("Tes 4.2 (ID Tak Ada)  :", db6 == db5)