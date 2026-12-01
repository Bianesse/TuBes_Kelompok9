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
# ==============================================================================
# MODUL ANGGOTA 2 - tempel DI BAWAH kode Anggota 1 (kode Anggota 1 tidak diubah)
# Tema: Schedule Tracker | Layanan Chat & Manajemen Kuota
# ==============================================================================
# ----------------------------- ANGGOTA 2 --------------------------------------
# Layanan Chat & Manajemen Kuota
#
# Aturan yang dipakai (ubah konstanta/fungsi di bagian 1 jika aturan tugas beda):
#   n         = panjang prompt
#   balasan   = teks sepanjang tepat 4n
#   biaya     = n + 4n = 5n kuota
#   prompt    : 1 sampai MAKS_PROMPT karakter
#   kuota     : harus >= biaya (kuota pas masih lolos), tidak pernah negatif
# --- 1. KONSTANTA ---
TEMPLATE_BALASAN = "Jadwalmu sudah dicatat. "   # panjang 24 (>= 4, jadi 4n selalu terpenuhi)
MAKS_PROMPT = 150                                # menjaga rekursi < batas Python (~1000)
PESAN_PROMPT_INVALID = "Ditolak: prompt harus 1 sampai 150 karakter."
# --- 2. PRIMITIF TAMBAHAN ---
def potong_str(s: str, n: int) -> str:
    """Ambil n karakter pertama dari s."""
    if n <= 0 or s == "":
        return ""
    else:
        return s[0] + potong_str(s[1:], n - 1)

def panjang_list(L: list) -> int:
    if is_empty(L):
        return 0
    else:
        return 1 + panjang_list(tail(L))

# --- 3. GENERATOR BALASAN (4n) ---
def buat_balasan(prompt: str) -> str:
    """Balasan bot dengan panjang tepat 4 x panjang prompt."""
    n = panjang_str(prompt)
    return potong_str(ulang_str(TEMPLATE_BALASAN, n), 4 * n)

# --- 4. MANAJEMEN KUOTA ---
def hitung_biaya(prompt: str) -> int:
    """Biaya chat = n (prompt) + 4n (balasan)."""
    n = panjang_str(prompt)
    return n + 4 * n

def kuota_akun(akun: Akun) -> int:
    return get_sisa_kuota(get_status_paket(akun))

def is_prompt_valid(prompt: str) -> bool:
    n = panjang_str(prompt)
    return n >= 1 and n <= MAKS_PROMPT

def is_kuota_cukup(akun: Akun, prompt: str) -> bool:
    return kuota_akun(akun) >= hitung_biaya(prompt)

def kurangi_kuota(sp: StatusPaket, biaya: int) -> StatusPaket:
    """Kuota baru tidak pernah di bawah 0 (pengaman)."""
    sisa = get_sisa_kuota(sp) - biaya
    if sisa < 0:
        sisa = 0
    return make_status_paket(get_nama_paket(sp), sisa, get_jam_paket(sp))

# --- 5. PENCATATAN RIWAYAT ---
def catat_riwayat(riwayat: list[PesanChat], prompt: str, jawaban: str) -> list[PesanChat]:
    """Chat terbaru di DEPAN (urutan terbaru -> terlama)."""
    return konso(make_pesan_chat(prompt, jawaban), riwayat)

# --- 6. PROSES CHAT UNTUK SATU AKUN (validasi sudah lolos) ---
def proses_chat_akun(akun: Akun, prompt: str) -> Akun:
    jawaban = buat_balasan(prompt)
    return make_akun(
        get_id_akun(akun),
        kurangi_kuota(get_status_paket(akun), hitung_biaya(prompt)),
        get_jam_periode(akun),       # tidak diubah (Anggota 3)
        get_dompet_kupon(akun),      # tidak diubah (Anggota 3 & 4)
        catat_riwayat(get_riwayat(akun), prompt, jawaban)
    )

# --- 7. FUNGSI UTAMA ---
def kirim_chat(id_target: str, prompt: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    elif not is_prompt_valid(prompt):
        return make_hasil(db, PESAN_PROMPT_INVALID)
    elif not is_kuota_cukup(cari_akun(id_target, db), prompt):
        return make_hasil(db, "Ditolak: kuota tidak cukup.")
    else:
        return make_hasil(
            update_akun_rekursif(id_target, lambda a: proses_chat_akun(a, prompt), db),
            buat_balasan(prompt)
        )


# ==============================================================================
# PENGUJIAN ANGGOTA 2  (setiap tes mencetak HASIL dan LULUS/GAGAL)
# ==============================================================================
def cek(nama: str, kondisi: bool):
    if kondisi:
        print("LULUS |", nama)
    else:
        print("GAGAL |", nama)

def set_kuota(db: DatabaseAkun, id_target: str, kuota_baru: int) -> DatabaseAkun:
    return update_akun_rekursif(
        id_target,
        lambda a: make_akun(get_id_akun(a),
                            make_status_paket(get_nama_paket(get_status_paket(a)),
                                              kuota_baru,
                                              get_jam_paket(get_status_paket(a))),
                            get_jam_periode(a), get_dompet_kupon(a), get_riwayat(a)),
        db)

print("=== A. GENERATOR BALASAN ===")
cek("panjang balasan 'Halo' = 16", panjang_str(buat_balasan("Halo")) == 16)
cek("panjang balasan 'A' = 4 (batas 1 char)", panjang_str(buat_balasan("A")) == 4)
cek("panjang balasan '' = 0 (kosong)", panjang_str(buat_balasan("")) == 0)
cek("panjang balasan 150 char = 600", panjang_str(buat_balasan(ulang_str("a", 150))) == 600)
print("contoh balasan 'Halo':", buat_balasan("Halo"))

print("\n=== B. PREDIKAT VALIDASI ===")
cek("prompt '' tidak valid", is_prompt_valid("") == False)
cek("prompt 1 char valid", is_prompt_valid("a") == True)
cek("prompt 150 char valid", is_prompt_valid(ulang_str("a", 150)) == True)
cek("prompt 151 char tidak valid", is_prompt_valid(ulang_str("a", 151)) == False)
cek("biaya 'Halo' = 20", hitung_biaya("Halo") == 20)
cek("biaya '' = 0", hitung_biaya("") == 0)

dbA = get_db_hasil(daftar_akun("user_alpha", []))
dbA = get_db_hasil(daftar_akun("user_beta", dbA))
akA = cari_akun("user_alpha", dbA)
dbPas = set_kuota(dbA, "user_alpha", 10)
dbKurang = set_kuota(dbA, "user_alpha", 9)
cek("kuota 1000 cukup untuk 'Halo'", is_kuota_cukup(akA, "Halo") == True)
cek("kuota 10 pas untuk 'Hi' (biaya 10)", is_kuota_cukup(cari_akun("user_alpha", dbPas), "Hi") == True)
cek("kuota 9 kurang untuk 'Hi' (biaya 10)", is_kuota_cukup(cari_akun("user_alpha", dbKurang), "Hi") == False)

print("\n=== C. KURANGI KUOTA ===")
sp = make_status_paket("Gratis", 100, 0)
cek("100 - 20 = 80", get_sisa_kuota(kurangi_kuota(sp, 20)) == 80)
cek("nama & jam paket tidak berubah",
    get_nama_paket(kurangi_kuota(sp, 20)) == "Gratis" and get_jam_paket(kurangi_kuota(sp, 20)) == 0)
cek("tidak pernah negatif", get_sisa_kuota(kurangi_kuota(sp, 500)) == 0)

print("\n=== D. RIWAYAT ===")
rw0 = []
rw1 = catat_riwayat(rw0, "satu", "bls1")
rw2 = catat_riwayat(rw1, "dua", "bls2")
cek("riwayat bertambah 1 per catat", panjang_list(rw1) == 1 and panjang_list(rw2) == 2)
cek("chat terbaru di depan", get_prompt(first(rw2)) == "dua")
cek("riwayat lama tidak berubah", rw1 == [("satu", "bls1")])

print("\n=== E. KIRIM CHAT ===")
r1 = kirim_chat("user_alpha", "Halo", dbA)
dbB = get_db_hasil(r1)
akB = cari_akun("user_alpha", dbB)
cek("balasan = buat_balasan('Halo')", get_pesan_hasil(r1) == buat_balasan("Halo"))
cek("kuota 1000 -> 980", kuota_akun(akB) == 980)
cek("riwayat 1 entri, isinya benar",
    panjang_list(get_riwayat(akB)) == 1 and get_prompt(first(get_riwayat(akB))) == "Halo"
    and get_jawaban(first(get_riwayat(akB))) == buat_balasan("Halo"))
cek("id, jam_periode, dompet_kupon, nama paket tidak berubah",
    get_id_akun(akB) == "user_alpha" and get_jam_periode(akB) == 0
    and get_dompet_kupon(akB) == (0, 0, 0, 0, 0) and get_nama_paket(get_status_paket(akB)) == "Gratis")
cek("akun lain (user_beta) tidak tersentuh", cari_akun("user_beta", dbB) == cari_akun("user_beta", dbA))
cek("DB asli tidak dimutasi", kuota_akun(akA) == 1000 and get_riwayat(akA) == [])

r2 = kirim_chat("user_alpha", "Jadwal besok", dbB)
akC = cari_akun("user_alpha", get_db_hasil(r2))
cek("chat ke-2: riwayat 2 entri, terbaru di depan",
    panjang_list(get_riwayat(akC)) == 2 and get_prompt(first(get_riwayat(akC))) == "Jadwal besok")
cek("chat ke-2: kuota 980 - 60 = 920", kuota_akun(akC) == 920)

r3 = kirim_chat("user_alpha", "Hi", dbPas)
cek("kuota pas: diterima", get_pesan_hasil(r3) == buat_balasan("Hi"))
cek("kuota pas: sisa 0", kuota_akun(cari_akun("user_alpha", get_db_hasil(r3))) == 0)

r4 = kirim_chat("user_alpha", "Hi", dbKurang)
cek("kuota kurang: ditolak", get_pesan_hasil(r4) == "Ditolak: kuota tidak cukup.")
cek("kuota kurang: DB tidak berubah", get_db_hasil(r4) == dbKurang)

r5 = kirim_chat("user_alpha", "", dbA)
cek("prompt kosong: ditolak & DB sama", get_pesan_hasil(r5) == PESAN_PROMPT_INVALID and get_db_hasil(r5) == dbA)

r6 = kirim_chat("user_alpha", ulang_str("a", 151), dbA)
cek("prompt 151 char: ditolak & DB sama", get_pesan_hasil(r6) == PESAN_PROMPT_INVALID and get_db_hasil(r6) == dbA)

r7 = kirim_chat("user_ghost", "Halo", dbA)
cek("ID tidak ada: ditolak & DB sama",
    get_pesan_hasil(r7) == "Ditolak: akun 'user_ghost' tidak ditemukan." and get_db_hasil(r7) == dbA)

r8 = kirim_chat("user_alpha", "Halo", [])
cek("DB kosong: ditolak", get_db_hasil(r8) == [])

r9 = kirim_chat("user_alpha", ulang_str("a", 150), dbA)
cek("prompt 150 char (batas atas) diterima, kuota 1000 -> 250",
    kuota_akun(cari_akun("user_alpha", get_db_hasil(r9))) == 250)
