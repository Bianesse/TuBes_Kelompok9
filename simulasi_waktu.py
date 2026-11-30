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
# ANGGOTA 3 - SIMULASI WAKTU & PEROLEHAN KUPON
# Letakkan di bawah kode Anggota 1 (memakai primitif, tipe, dan selektornya).
# ==============================================================================
#
# MODEL WAKTU & ASUMSI KELOMPOK
# 1. Waktu = bilangan bulat jam simulasi (tanpa kalender, tanpa menunggu waktu
#    nyata). Waktu hanya bergerak lewat majukan_waktu.
# 2. 1 periode penggunaan = 5 jam, 1 bulan = 720 jam.
# 3. jam_periode (di Akun)       = jam yang sudah berlalu sejak periode berjalan
#                                  dimulai (0..4). Chat TIDAK mengubahnya.
#    jam_paket (di StatusPaket)  = jam yang sudah berlalu sejak paket yang
#                                  sedang aktif dimulai (0..719), berlaku untuk
#                                  paket Gratis maupun berbayar.
# 4. Kontrak untuk Anggota 4: aktivasi_berbayar & pindah_ke_gratis harus mengisi
#    jam_paket = 0, jam_periode = 0, kuota penuh, streak_periode = 0.
#    aktivasi_berbayar juga mengisi streak_bulan = 0 (paket berbayar memutus
#    rangkaian bulan gratis). redeem_kupon_reset mengisi jam_periode = 0,
#    kuota penuh, streak_periode = 0.
# 5. Nama paket selain "Gratis" dianggap paket berbayar.
# 6. Jika akhir periode dan akhir bulan jatuh pada jam yang sama, periode itu
#    dinilai dulu (sudah selesai utuh), baru pergantian bulan diproses.
#    Jika akhir bulan jatuh di tengah periode, periode itu dibatalkan.
# 7. majukan_waktu dengan jam <= 0 ditolak (tidak ada waktu yang dimajukan).
# 8. Waktu dimajukan per KEJADIAN (akhir periode / akhir bulan), bukan per jam,
#    memakai min_tiga. Batas rekursi Python (+-1000) membuat satu pemanggilan
#    aman sampai kira-kira 4.000 jam; untuk lebih lama, panggil berulang.


# --- 4. KONSTANTA ATURAN WAKTU & KUPON ---

# durasi_periode : -> integer
# {durasi_periode() = lama satu periode penggunaan chat (jam)}
def durasi_periode() -> int:
    return 5

# durasi_bulan : -> integer
# {durasi_bulan() = lama satu bulan simulasi (jam)}
def durasi_bulan() -> int:
    return 720

# target_streak_bulan : -> integer
# {target_streak_bulan() = jumlah bulan gratis berturut-turut untuk 1 kupon aktivasi}
def target_streak_bulan() -> int:
    return 5

# target_streak_periode : -> integer
# {target_streak_periode() = jumlah periode berturut-turut (kuota tersisa) untuk 1 kupon reset}
def target_streak_periode() -> int:
    return 5

# batas_pemberian_aktivasi : -> integer
# {batas_pemberian_aktivasi() = maks kupon aktivasi yang berhasil diberikan selama akun ada}
def batas_pemberian_aktivasi() -> int:
    return 5

# batas_kupon_reset : -> integer
# {batas_kupon_reset() = maks kupon reset yang tersimpan}
def batas_kupon_reset() -> int:
    return 5

# kuota_penuh : string -> integer
# {kuota_penuh(nama) = kuota penuh paket: 1000 jika "Gratis", 100000 jika selainnya}
def kuota_penuh(nama_paket: str) -> int:
    if nama_paket == "Gratis":
        return 1000
    else:
        return 100000

# is_paket_gratis : StatusPaket -> boolean
# {is_paket_gratis(sp) benar jika nama paket adalah "Gratis"}
def is_paket_gratis(sp: StatusPaket) -> bool:
    return get_nama_paket(sp) == "Gratis"

# tambah_jika : boolean, integer -> integer
# {tambah_jika(k, n) = n + 1 jika k benar, n jika salah}
def tambah_jika(kondisi: bool, n: int) -> int:
    if kondisi:
        return n + 1
    else:
        return n


# --- 5. FUNGSI ANTARA UNTUK AKUN (data lama tidak diubah, hasilnya data baru) ---

# set_status_paket : Akun, StatusPaket -> Akun
# {set_status_paket(a, sp) = akun baru seperti a dengan status paket sp}
def set_status_paket(akun: Akun, sp: StatusPaket) -> Akun:
    return make_akun(get_id_akun(akun), sp, get_jam_periode(akun),
                     get_dompet_kupon(akun), get_riwayat(akun))

# set_jam_periode : Akun, integer -> Akun
# {set_jam_periode(a, j) = akun baru seperti a dengan jam_periode j}
def set_jam_periode(akun: Akun, jam: int) -> Akun:
    return make_akun(get_id_akun(akun), get_status_paket(akun), jam,
                     get_dompet_kupon(akun), get_riwayat(akun))

# set_dompet_kupon : Akun, DompetKupon -> Akun
# {set_dompet_kupon(a, dk) = akun baru seperti a dengan dompet kupon dk}
def set_dompet_kupon(akun: Akun, dk: DompetKupon) -> Akun:
    return make_akun(get_id_akun(akun), get_status_paket(akun), get_jam_periode(akun),
                     dk, get_riwayat(akun))

# tambah_jam : Akun, integer -> Akun
# {tambah_jam(a, j) = akun baru dengan jam_periode dan jam_paket bertambah j;
#  belum memeriksa akhir periode/bulan}
def tambah_jam(akun: Akun, jam: int) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket(get_nama_paket(get_status_paket(akun)), get_sisa_kuota(get_status_paket(akun)), get_jam_paket(get_status_paket(akun)) + jam),
        get_jam_periode(akun) + jam,
        get_dompet_kupon(akun),
        get_riwayat(akun)
    )

# sisa_jam_periode : Akun -> integer
# {sisa_jam_periode(a) = jam yang tersisa sampai periode berjalan berakhir}
def sisa_jam_periode(akun: Akun) -> int:
    return durasi_periode() - get_jam_periode(akun)

# sisa_jam_bulan : Akun -> integer
# {sisa_jam_bulan(a) = jam yang tersisa sampai bulan paket aktif berakhir}
def sisa_jam_bulan(akun: Akun) -> int:
    return durasi_bulan() - get_jam_paket(get_status_paket(akun))

# langkah_waktu : Akun, integer -> integer
# {langkah_waktu(a, n) = loncatan waktu terbesar yang aman = kejadian terdekat
#  di antara n jam permintaan, akhir periode, dan akhir bulan}
def langkah_waktu(akun: Akun, jam: int) -> int:
    return min_tiga(jam, sisa_jam_periode(akun), sisa_jam_bulan(akun))


# --- 6. PERGANTIAN PERIODE 5-JAM (STREAK KUPON RESET) ---

# capai_lima_periode : integer, boolean -> boolean
# {capai_lima_periode(s, t) benar jika periode yang baru berakhir (kuota tersisa = t)
#  menggenapi rangkaian ke-5}
def capai_lima_periode(streak_prd: int, kuota_tersisa: bool) -> bool:
    return kuota_tersisa and streak_prd + 1 == target_streak_periode()

# streak_periode_baru : integer, boolean -> integer
# {streak_periode_baru(s, t) = 0 jika kuota habis atau rangkaian genap 5 (mulai
#  rangkaian baru), selain itu s + 1}
def streak_periode_baru(streak_prd: int, kuota_tersisa: bool) -> int:
    if not kuota_tersisa:
        return 0
    elif capai_lima_periode(streak_prd, kuota_tersisa):
        return 0
    else:
        return streak_prd + 1

# boleh_tambah_kupon_reset : integer -> boolean
# {boleh_tambah_kupon_reset(k) benar jika kupon reset tersimpan masih di bawah batas}
def boleh_tambah_kupon_reset(kupon_rst: int) -> bool:
    return kupon_rst < batas_kupon_reset()

# ganti_periode : Akun -> Akun
# {ganti_periode(a) = akun saat periode 5-jam berakhir: kuota dipulihkan penuh sesuai
#  paket, jam_periode = 0, streak periode & kupon reset diperbarui}
def ganti_periode(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket(get_nama_paket(get_status_paket(akun)), kuota_penuh(get_nama_paket(get_status_paket(akun))), get_jam_paket(get_status_paket(akun))),
        0,
        make_dompet_kupon(
            get_kupon_aktivasi(get_dompet_kupon(akun)),
            get_total_aktivasi_dapat(get_dompet_kupon(akun)),
            get_streak_bulan(get_dompet_kupon(akun)),
            tambah_jika(capai_lima_periode(get_streak_periode(get_dompet_kupon(akun)), get_sisa_kuota(get_status_paket(akun)) > 0) and boleh_tambah_kupon_reset(get_kupon_reset(get_dompet_kupon(akun))), get_kupon_reset(get_dompet_kupon(akun))),
            streak_periode_baru(get_streak_periode(get_dompet_kupon(akun)), get_sisa_kuota(get_status_paket(akun)) > 0)
        ),
        get_riwayat(akun)
    )

# proses_periode : Akun -> Akun
# {proses_periode(a) = ganti_periode(a) jika jam_periode sudah >= 5, selain itu a}
def proses_periode(akun: Akun) -> Akun:
    if get_jam_periode(akun) >= durasi_periode():
        return ganti_periode(akun)
    else:
        return akun


# --- 7. PERGANTIAN BULAN 720-JAM (STREAK KUPON AKTIVASI & AUTO-DOWNGRADE) ---

# capai_lima_bulan : integer, boolean -> boolean
# {capai_lima_bulan(s, g) benar jika bulan yang baru berakhir adalah bulan gratis
#  (g) ke-5 berturut-turut}
def capai_lima_bulan(streak_bln: int, gratis: bool) -> bool:
    return gratis and streak_bln + 1 == target_streak_bulan()

# streak_bulan_baru : integer, boolean -> integer
# {streak_bulan_baru(s, g) = 0 jika bulan berbayar atau rangkaian genap 5, selain itu s + 1}
def streak_bulan_baru(streak_bln: int, gratis: bool) -> int:
    if not gratis:
        return 0
    elif capai_lima_bulan(streak_bln, gratis):
        return 0
    else:
        return streak_bln + 1

# boleh_tambah_kupon_aktivasi : integer, integer -> boolean
# {boleh_tambah_kupon_aktivasi(k, t) benar jika belum ada kupon tersimpan (k = 0)
#  dan total pemberian t masih di bawah batas}
def boleh_tambah_kupon_aktivasi(kupon_akt: int, total_dapat: int) -> bool:
    return kupon_akt == 0 and total_dapat < batas_pemberian_aktivasi()

# diberi_kupon_aktivasi : integer, boolean, integer, integer -> boolean
# {diberi_kupon_aktivasi(s, g, k, t) benar jika kupon aktivasi benar-benar ditambahkan}
def diberi_kupon_aktivasi(streak_bln: int, gratis: bool, kupon_akt: int, total_dapat: int) -> bool:
    return capai_lima_bulan(streak_bln, gratis) and boleh_tambah_kupon_aktivasi(kupon_akt, total_dapat)

# ganti_bulan : Akun -> Akun
# {ganti_bulan(a) = akun saat 720 jam paket aktif berakhir: kembali/tetap ke paket Gratis
#  berkuota penuh, jam_paket = 0, jam_periode = 0, streak periode diputus (kupon
#  tersimpan tidak disentuh), streak bulan & kupon aktivasi diperbarui. Bulan
#  berbayar tidak dihitung sebagai bulan gratis.}
def ganti_bulan(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket("Gratis", kuota_penuh("Gratis"), 0),
        0,
        make_dompet_kupon(
            tambah_jika(diberi_kupon_aktivasi(get_streak_bulan(get_dompet_kupon(akun)), is_paket_gratis(get_status_paket(akun)), get_kupon_aktivasi(get_dompet_kupon(akun)), get_total_aktivasi_dapat(get_dompet_kupon(akun))), get_kupon_aktivasi(get_dompet_kupon(akun))),
            tambah_jika(diberi_kupon_aktivasi(get_streak_bulan(get_dompet_kupon(akun)), is_paket_gratis(get_status_paket(akun)), get_kupon_aktivasi(get_dompet_kupon(akun)), get_total_aktivasi_dapat(get_dompet_kupon(akun))), get_total_aktivasi_dapat(get_dompet_kupon(akun))),
            streak_bulan_baru(get_streak_bulan(get_dompet_kupon(akun)), is_paket_gratis(get_status_paket(akun))),
            get_kupon_reset(get_dompet_kupon(akun)),
            0
        ),
        get_riwayat(akun)
    )

# proses_bulan : Akun -> Akun
# {proses_bulan(a) = ganti_bulan(a) jika jam_paket sudah >= 720, selain itu a}
def proses_bulan(akun: Akun) -> Akun:
    if get_jam_paket(get_status_paket(akun)) >= durasi_bulan():
        return ganti_bulan(akun)
    else:
        return akun

# proses_batas_waktu : Akun -> Akun
# {proses_batas_waktu(a) = a setelah akhir periode (jika ada) lalu akhir bulan (jika ada) diproses}
def proses_batas_waktu(akun: Akun) -> Akun:
    return proses_bulan(proses_periode(akun))


# --- 8. MAJUKAN WAKTU ---

# majukan_waktu_akun : Akun, integer -> Akun
# {majukan_waktu_akun(a, n) = akun a setelah n jam simulasi berlalu; n <= 0 -> a}
# Rekursif: tiap langkah meloncat ke kejadian terdekat, memprosesnya, lalu
# melanjutkan dengan sisa jam.
def majukan_waktu_akun(akun: Akun, jam: int) -> Akun:
    if jam <= 0:
        return akun
    else:
        langkah = langkah_waktu(akun, jam)
        return majukan_waktu_akun(proses_batas_waktu(tambah_jam(akun, langkah)), jam - langkah)

# int_ke_str : integer -> string
# {int_ke_str(n) = representasi desimal n; prasyarat: n >= 0}
def int_ke_str(n: int) -> str:
    if n < 10:
        return "0123456789"[n]
    else:
        return int_ke_str(n // 10) + "0123456789"[n % 10]

# catatan_paket : Akun, Akun -> string
# {catatan_paket(lama, baru) = catatan jika paket berbayar berakhir selama waktu berjalan}
def catatan_paket(lama: Akun, baru: Akun) -> str:
    if (not is_paket_gratis(get_status_paket(lama))) and is_paket_gratis(get_status_paket(baru)):
        return " Paket berbayar berakhir, akun kembali ke paket Gratis."
    else:
        return ""

# catatan_aktivasi : Akun, Akun -> string
# {catatan_aktivasi(lama, baru) = catatan jika kupon aktivasi bertambah}
def catatan_aktivasi(lama: Akun, baru: Akun) -> str:
    if get_kupon_aktivasi(get_dompet_kupon(baru)) > get_kupon_aktivasi(get_dompet_kupon(lama)):
        return " Mendapat 1 kupon aktivasi."
    else:
        return ""

# catatan_reset : Akun, Akun -> string
# {catatan_reset(lama, baru) = catatan jumlah kupon reset yang bertambah (tersimpan)}
def catatan_reset(lama: Akun, baru: Akun) -> str:
    if get_kupon_reset(get_dompet_kupon(baru)) - get_kupon_reset(get_dompet_kupon(lama)) > 0:
        return " Mendapat " + int_ke_str(get_kupon_reset(get_dompet_kupon(baru)) - get_kupon_reset(get_dompet_kupon(lama))) + " kupon reset."
    else:
        return ""

# pesan_majukan : string, integer, Akun, Akun -> string
# {pesan_majukan(id, n, lama, baru) = pesan sukses beserta kejadian penting}
def pesan_majukan(id_akun: str, jam: int, lama: Akun, baru: Akun) -> str:
    return ("Berhasil: Waktu akun '" + id_akun + "' dimajukan " + int_ke_str(jam) + " jam."
            + catatan_paket(lama, baru)
            + catatan_aktivasi(lama, baru)
            + catatan_reset(lama, baru))

# majukan_waktu : string, integer, DatabaseAkun -> HasilOperasi
# {majukan_waktu(id, n, db) = (db baru, pesan). Ditolak (db tidak berubah) jika n <= 0
#  atau id tidak ada; selain itu akun id dimajukan n jam, akun lain tetap.}
def majukan_waktu(id_target: str, jam: int, db: DatabaseAkun) -> HasilOperasi:
    if jam <= 0:
        return make_hasil(db, "Ditolak: jumlah jam harus lebih dari 0.")
    elif not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        if cari_akun(id_target, db) is None:
            return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
        else:
            akun_baru = majukan_waktu_akun(cari_akun(id_target, db), jam)
            return make_hasil(
                update_akun_rekursif(id_target, lambda a: akun_baru, db),
                pesan_majukan(id_target, jam, cari_akun(id_target, db), akun_baru)
            )

# ==============================================================================
# APLIKASI / PENGUJIAN ANGGOTA 3
# ==============================================================================

# Data uji
DK0 = make_dompet_kupon(0, 0, 0, 0, 0)
AKUN_A = make_akun("A", make_status_paket("Gratis", 1000, 0), 0, DK0, [])
AKUN_B = make_akun("B", make_status_paket("Berbayar", 100000, 0), 0, DK0, [])

# Pembuat akun uji "A": nama paket, sisa kuota, jam_paket, jam_periode, dompet
def ak(nama: str, sisa: int, jam_paket: int, jam_periode: int, dk: DompetKupon) -> Akun:
    return make_akun("A", make_status_paket(nama, sisa, jam_paket), jam_periode, dk, [])


print("=== 1. PENGUJIAN KONSTANTA & FUNGSI BANTU ===")
print("konstanta aturan          :", (durasi_periode(), durasi_bulan(), target_streak_bulan(), target_streak_periode(), batas_pemberian_aktivasi(), batas_kupon_reset()))  # Semua -> (5, 720, 5, 5, 5, 5)
print("kuota_penuh('Gratis')     :", kuota_penuh("Gratis"))       # Normal -> 1000
print("kuota_penuh('Berbayar')   :", kuota_penuh("Berbayar"))     # Normal -> 100000
print("kuota_penuh('Premium')    :", kuota_penuh("Premium"))      # Nama lain = berbayar -> 100000
print("is_paket_gratis(Gratis)   :", is_paket_gratis(make_status_paket("Gratis", 1000, 0)))      # Normal -> True
print("is_paket_gratis(kuota 0)  :", is_paket_gratis(make_status_paket("Gratis", 0, 5)))         # Batas kuota habis -> True
print("is_paket_gratis(Berbayar) :", is_paket_gratis(make_status_paket("Berbayar", 100000, 0)))  # Normal -> False
print("tambah_jika(True, 3)      :", tambah_jika(True, 3))        # Normal -> 4
print("tambah_jika(False, 3)     :", tambah_jika(False, 3))       # Normal -> 3
print("tambah_jika(True, 0)      :", tambah_jika(True, 0))        # Batas 0 -> 1


print("\n=== 2. PENGUJIAN FUNGSI ANTARA AKUN ===")
print("Tes 2.1 set_status_paket (ke berbayar) :", set_status_paket(AKUN_A, make_status_paket("Berbayar", 100000, 10)))  # -> ('A', ('Berbayar', 100000, 10), 0, (0, 0, 0, 0, 0), [])
print("Tes 2.2 set_status_paket (sama)        :", set_status_paket(AKUN_A, make_status_paket("Gratis", 1000, 0)))       # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 2.3 set_status_paket (kuota 0)     :", set_status_paket(AKUN_B, make_status_paket("Berbayar", 0, 0)))        # -> ('B', ('Berbayar', 0, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 2.4 set_jam_periode 3              :", set_jam_periode(AKUN_A, 3))   # -> ('A', ('Gratis', 1000, 0), 3, (0, 0, 0, 0, 0), [])
print("Tes 2.5 set_jam_periode 0 (batas)      :", set_jam_periode(AKUN_A, 0))   # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 2.6 set_jam_periode 4 (batas atas) :", set_jam_periode(AKUN_B, 4))   # -> ('B', ('Berbayar', 100000, 0), 4, (0, 0, 0, 0, 0), [])
print("Tes 2.7 set_dompet_kupon (isi)         :", set_dompet_kupon(AKUN_A, make_dompet_kupon(1, 1, 0, 2, 3)))  # -> ('A', ('Gratis', 1000, 0), 0, (1, 1, 0, 2, 3), [])
print("Tes 2.8 set_dompet_kupon (kosong)      :", set_dompet_kupon(AKUN_A, DK0))                                # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 2.9 set_dompet_kupon (penuh)       :", set_dompet_kupon(AKUN_B, make_dompet_kupon(1, 5, 4, 5, 4)))  # -> ('B', ('Berbayar', 100000, 0), 0, (1, 5, 4, 5, 4), [])
print("Tes 2.10 tambah_jam 3                  :", tambah_jam(AKUN_A, 3))   # -> ('A', ('Gratis', 1000, 3), 3, (0, 0, 0, 0, 0), [])
print("Tes 2.11 tambah_jam 0 (batas)          :", tambah_jam(AKUN_A, 0))   # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 2.12 tambah_jam 4 (berbayar)       :", tambah_jam(AKUN_B, 4))   # -> ('B', ('Berbayar', 100000, 4), 4, (0, 0, 0, 0, 0), [])
print("Tes 2.13 sisa_jam_periode (baru)       :", sisa_jam_periode(AKUN_A))                   # Normal -> 5
print("Tes 2.14 sisa_jam_periode (jam 3)      :", sisa_jam_periode(ak("Gratis", 1000, 0, 3, DK0)))  # Normal -> 2
print("Tes 2.15 sisa_jam_periode (jam 4)      :", sisa_jam_periode(ak("Gratis", 1000, 0, 4, DK0)))  # Batas -> 1
print("Tes 2.16 sisa_jam_bulan (baru)         :", sisa_jam_bulan(AKUN_A))                       # Normal -> 720
print("Tes 2.17 sisa_jam_bulan (jam 700)      :", sisa_jam_bulan(ak("Berbayar", 1, 700, 0, DK0)))   # Normal -> 20
print("Tes 2.18 sisa_jam_bulan (jam 719)      :", sisa_jam_bulan(ak("Gratis", 1, 719, 0, DK0)))     # Batas -> 1
print("Tes 2.19 langkah_waktu (jam kecil)     :", langkah_waktu(AKUN_A, 3))                          # Normal -> 3
print("Tes 2.20 langkah_waktu (batas periode) :", langkah_waktu(AKUN_A, 100))                        # Dibatasi periode -> 5
print("Tes 2.21 langkah_waktu (batas bulan)   :", langkah_waktu(ak("Gratis", 1, 718, 0, DK0), 100)) # Dibatasi bulan -> 2


print("\n=== 3. PENGUJIAN PERGANTIAN PERIODE 5-JAM ===")
print("Tes 3.1 capai_lima_periode (ke-5 tersisa) :", capai_lima_periode(4, True))   # Normal -> True
print("Tes 3.2 capai_lima_periode (ke-5 habis)   :", capai_lima_periode(4, False))  # Kuota habis -> False
print("Tes 3.3 capai_lima_periode (belum ke-5)   :", capai_lima_periode(2, True))   # Belum -> False
print("Tes 3.4 streak_periode_baru (awal)        :", streak_periode_baru(0, True))  # Normal -> 1
print("Tes 3.5 streak_periode_baru (tengah)      :", streak_periode_baru(2, True))  # Normal -> 3
print("Tes 3.6 streak_periode_baru (genap 5)     :", streak_periode_baru(4, True))  # Mulai rangkaian baru -> 0
print("Tes 3.7 streak_periode_baru (kuota habis) :", streak_periode_baru(3, False)) # Memutus -> 0
print("Tes 3.8 boleh_tambah_kupon_reset (0)      :", boleh_tambah_kupon_reset(0))   # Normal -> True
print("Tes 3.9 boleh_tambah_kupon_reset (4)      :", boleh_tambah_kupon_reset(4))   # Batas -> True
print("Tes 3.10 boleh_tambah_kupon_reset (5)     :", boleh_tambah_kupon_reset(5))   # Penuh -> False
print("Tes 3.11 ganti_periode (kuota tersisa)    :", ganti_periode(ak("Gratis", 500, 100, 5, make_dompet_kupon(0, 0, 0, 1, 2))))   # -> ('A', ('Gratis', 1000, 100), 0, (0, 0, 0, 1, 3), [])
print("Tes 3.12 ganti_periode (kuota habis)      :", ganti_periode(ak("Gratis", 0, 100, 5, make_dompet_kupon(0, 0, 0, 1, 3))))     # -> ('A', ('Gratis', 1000, 100), 0, (0, 0, 0, 1, 0), [])
print("Tes 3.13 ganti_periode (ke-5, dapat kupon):", ganti_periode(ak("Gratis", 10, 100, 5, make_dompet_kupon(0, 0, 0, 2, 4))))    # -> ('A', ('Gratis', 1000, 100), 0, (0, 0, 0, 3, 0), [])
print("Tes 3.14 ganti_periode (ke-5, kupon penuh):", ganti_periode(ak("Gratis", 10, 100, 5, make_dompet_kupon(0, 0, 0, 5, 4))))    # -> ('A', ('Gratis', 1000, 100), 0, (0, 0, 0, 5, 0), [])
print("Tes 3.15 ganti_periode (berbayar)         :", ganti_periode(ak("Berbayar", 99990, 50, 5, DK0)))                              # -> ('A', ('Berbayar', 100000, 50), 0, (0, 0, 0, 0, 1), [])
print("Tes 3.16 ganti_periode (riwayat tetap)    :", ganti_periode(make_akun("A", make_status_paket("Gratis", 995, 0), 5, DK0, [make_pesan_chat("a", "bbbb")])))  # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 1), [('a', 'bbbb')])
print("Tes 3.17 proses_periode (jam 3, belum)    :", proses_periode(ak("Gratis", 500, 3, 3, DK0)))   # -> ('A', ('Gratis', 500, 3), 3, (0, 0, 0, 0, 0), [])
print("Tes 3.18 proses_periode (jam 4, batas)    :", proses_periode(ak("Gratis", 500, 4, 4, DK0)))   # -> ('A', ('Gratis', 500, 4), 4, (0, 0, 0, 0, 0), [])
print("Tes 3.19 proses_periode (jam 5, berakhir) :", proses_periode(ak("Gratis", 500, 5, 5, DK0)))   # -> ('A', ('Gratis', 1000, 5), 0, (0, 0, 0, 0, 1), [])


print("\n=== 4. PENGUJIAN PERGANTIAN BULAN 720-JAM ===")
print("Tes 4.1 capai_lima_bulan (ke-5 gratis)    :", capai_lima_bulan(4, True))    # Normal -> True
print("Tes 4.2 capai_lima_bulan (ke-5 berbayar)  :", capai_lima_bulan(4, False))   # Berbayar -> False
print("Tes 4.3 capai_lima_bulan (belum ke-5)     :", capai_lima_bulan(1, True))    # Belum -> False
print("Tes 4.4 streak_bulan_baru (awal)          :", streak_bulan_baru(0, True))   # Normal -> 1
print("Tes 4.5 streak_bulan_baru (genap 5)       :", streak_bulan_baru(4, True))   # Mulai rangkaian baru -> 0
print("Tes 4.6 streak_bulan_baru (berbayar)      :", streak_bulan_baru(3, False))  # Memutus -> 0
print("Tes 4.7 boleh_tambah_kupon_aktivasi (0,0) :", boleh_tambah_kupon_aktivasi(0, 0))  # Normal -> True
print("Tes 4.8 boleh_tambah_kupon_aktivasi (0,4) :", boleh_tambah_kupon_aktivasi(0, 4))  # Batas -> True
print("Tes 4.9 boleh_tambah_kupon_aktivasi (1,1) :", boleh_tambah_kupon_aktivasi(1, 1))  # Kupon masih ada -> False
print("Tes 4.10 boleh_tambah_kupon_aktivasi (0,5):", boleh_tambah_kupon_aktivasi(0, 5))  # Total penuh -> False
print("Tes 4.11 diberi_kupon_aktivasi (normal)   :", diberi_kupon_aktivasi(4, True, 0, 0))   # -> True
print("Tes 4.12 diberi_kupon_aktivasi (ada kupon):", diberi_kupon_aktivasi(4, True, 1, 1))   # -> False
print("Tes 4.13 diberi_kupon_aktivasi (berbayar) :", diberi_kupon_aktivasi(4, False, 0, 0))  # -> False
print("Tes 4.14 diberi_kupon_aktivasi (total 5)  :", diberi_kupon_aktivasi(4, True, 0, 5))   # -> False
print("Tes 4.15 ganti_bulan (gratis, streak naik):", ganti_bulan(ak("Gratis", 300, 720, 2, make_dompet_kupon(0, 0, 0, 2, 3))))   # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 1, 2, 0), [])
print("Tes 4.16 ganti_bulan (ke-5, dapat kupon)  :", ganti_bulan(ak("Gratis", 300, 720, 2, make_dompet_kupon(0, 0, 4, 2, 3))))   # -> ('A', ('Gratis', 1000, 0), 0, (1, 1, 0, 2, 0), [])
print("Tes 4.17 ganti_bulan (ke-5, kupon masih)  :", ganti_bulan(ak("Gratis", 300, 720, 0, make_dompet_kupon(1, 1, 4, 0, 0))))   # -> ('A', ('Gratis', 1000, 0), 0, (1, 1, 0, 0, 0), [])
print("Tes 4.18 ganti_bulan (ke-5, total 5)      :", ganti_bulan(ak("Gratis", 300, 720, 0, make_dompet_kupon(0, 5, 4, 0, 0))))   # -> ('A', ('Gratis', 1000, 0), 0, (0, 5, 0, 0, 0), [])
print("Tes 4.19 ganti_bulan (berbayar -> gratis) :", ganti_bulan(ak("Berbayar", 50, 720, 0, make_dompet_kupon(0, 2, 3, 1, 2))))  # -> ('A', ('Gratis', 1000, 0), 0, (0, 2, 0, 1, 0), [])
print("Tes 4.20 ganti_bulan (riwayat tetap)      :", ganti_bulan(make_akun("A", make_status_paket("Gratis", 10, 720), 1, DK0, [make_pesan_chat("a", "bbbb")])))  # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 1, 0, 0), [('a', 'bbbb')])
print("Tes 4.21 proses_bulan (jam 100, belum)    :", proses_bulan(ak("Gratis", 500, 100, 0, DK0)))     # -> ('A', ('Gratis', 500, 100), 0, (0, 0, 0, 0, 0), [])
print("Tes 4.22 proses_bulan (jam 719, batas)    :", proses_bulan(ak("Gratis", 500, 719, 0, DK0)))     # -> ('A', ('Gratis', 500, 719), 0, (0, 0, 0, 0, 0), [])
print("Tes 4.23 proses_bulan (jam 720, berakhir) :", proses_bulan(ak("Berbayar", 500, 720, 3, DK0)))   # -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 4.24 proses_batas_waktu (tak ada)     :", proses_batas_waktu(ak("Gratis", 500, 3, 3, DK0)))  # -> ('A', ('Gratis', 500, 3), 3, (0, 0, 0, 0, 0), [])
print("Tes 4.25 proses_batas_waktu (periode saja):", proses_batas_waktu(ak("Gratis", 500, 5, 5, DK0)))  # -> ('A', ('Gratis', 1000, 5), 0, (0, 0, 0, 0, 1), [])
print("Tes 4.26 proses_batas_waktu (bulan saja)  :", proses_batas_waktu(ak("Berbayar", 500, 720, 4, make_dompet_kupon(0, 0, 0, 0, 3))))  # Periode dibatalkan -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 4.27 proses_batas_waktu (bersamaan)   :", proses_batas_waktu(ak("Gratis", 10, 720, 5, make_dompet_kupon(0, 0, 4, 0, 4))))  # Periode dinilai dulu -> ('A', ('Gratis', 1000, 0), 0, (1, 1, 0, 1, 0), [])


print("\n=== 5. PENGUJIAN MAJUKAN_WAKTU_AKUN (SKENARIO WAKTU) ===")
print("Tes 5.1 0 jam                        :", majukan_waktu_akun(AKUN_A, 0))    # Batas -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 5.2 jam negatif                  :", majukan_waktu_akun(AKUN_A, -3))   # Tidak valid -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 0, 0, 0), [])
print("Tes 5.3 3 jam (belum ada periode)    :", majukan_waktu_akun(AKUN_A, 3))    # Normal -> ('A', ('Gratis', 1000, 3), 3, (0, 0, 0, 0, 0), [])
print("Tes 5.4 5 jam (1 periode)            :", majukan_waktu_akun(AKUN_A, 5))    # Batas -> ('A', ('Gratis', 1000, 5), 0, (0, 0, 0, 0, 1), [])
print("Tes 5.5 25 jam (5 periode)           :", majukan_waktu_akun(AKUN_A, 25))   # Dapat kupon reset -> ('A', ('Gratis', 1000, 25), 0, (0, 0, 0, 1, 0), [])
print("Tes 5.6 kuota habis memutus rangkaian:", majukan_waktu_akun(ak("Gratis", 0, 0, 0, DK0), 25))  # -> ('A', ('Gratis', 1000, 25), 0, (0, 0, 0, 0, 4), [])
print("Tes 5.7 mulai tengah periode, habis  :", majukan_waktu_akun(ak("Gratis", 0, 0, 3, DK0), 2))   # -> ('A', ('Gratis', 1000, 2), 0, (0, 0, 0, 0, 0), [])
print("Tes 5.8 720 jam (1 bulan gratis)     :", majukan_waktu_akun(AKUN_A, 720))  # Kupon reset penuh 5 -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 1, 5, 0), [])
print("Tes 5.9 3600 jam (5 bulan gratis)    :", majukan_waktu_akun(AKUN_A, 3600)) # Dapat kupon aktivasi -> ('A', ('Gratis', 1000, 0), 0, (1, 1, 0, 5, 0), [])
print("Tes 5.10 berbayar berakhir           :", majukan_waktu_akun(ak("Berbayar", 80000, 700, 0, DK0), 30))   # -> ('A', ('Gratis', 1000, 10), 0, (0, 0, 0, 0, 2), [])
print("Tes 5.11 bulan berbayar tak dihitung :", majukan_waktu_akun(ak("Berbayar", 80000, 700, 0, DK0), 740))  # Hanya 1 bulan gratis -> ('A', ('Gratis', 1000, 0), 0, (0, 0, 1, 5, 0), [])
print("Tes 5.12 bulan berakhir tengah periode:", majukan_waktu_akun(ak("Gratis", 1000, 719, 3, make_dompet_kupon(0, 0, 0, 0, 3)), 2))  # Periode dibatalkan -> ('A', ('Gratis', 1000, 1), 1, (0, 0, 1, 0, 0), [])


print("\n=== 6. PENGUJIAN PESAN (INT_KE_STR, CATATAN, PESAN_MAJUKAN) ===")
print("Tes 6.1 int_ke_str(0)       :", int_ke_str(0))        # Batas -> '0'
print("Tes 6.2 int_ke_str(7)       :", int_ke_str(7))        # Normal -> '7'
print("Tes 6.3 int_ke_str(720)     :", int_ke_str(720))      # Normal -> '720'
print("Tes 6.4 int_ke_str(100000)  :", int_ke_str(100000))   # Besar -> '100000'
print("Tes 6.5 catatan_paket (berbayar->gratis):", catatan_paket(AKUN_B, AKUN_A))  # -> ' Paket berbayar berakhir, akun kembali ke paket Gratis.'
print("Tes 6.6 catatan_paket (gratis->gratis)  :", catatan_paket(AKUN_A, AKUN_A))  # -> ''
print("Tes 6.7 catatan_paket (berbayar->berbayar):", catatan_paket(AKUN_B, AKUN_B))  # -> ''
print("Tes 6.8 catatan_aktivasi (bertambah)    :", catatan_aktivasi(AKUN_A, set_dompet_kupon(AKUN_A, make_dompet_kupon(1, 1, 0, 0, 0))))  # -> ' Mendapat 1 kupon aktivasi.'
print("Tes 6.9 catatan_aktivasi (tetap 0)      :", catatan_aktivasi(AKUN_A, AKUN_A))  # -> ''
print("Tes 6.10 catatan_aktivasi (tetap 1)     :", catatan_aktivasi(set_dompet_kupon(AKUN_A, make_dompet_kupon(1, 1, 0, 0, 0)), set_dompet_kupon(AKUN_A, make_dompet_kupon(1, 1, 2, 0, 0))))  # -> ''
print("Tes 6.11 catatan_reset (0 -> 3)         :", catatan_reset(AKUN_A, set_dompet_kupon(AKUN_A, make_dompet_kupon(0, 0, 0, 3, 0))))  # -> ' Mendapat 3 kupon reset.'
print("Tes 6.12 catatan_reset (tetap)          :", catatan_reset(AKUN_A, AKUN_A))  # -> ''
print("Tes 6.13 catatan_reset (4 -> 5)         :", catatan_reset(set_dompet_kupon(AKUN_A, make_dompet_kupon(0, 0, 0, 4, 0)), set_dompet_kupon(AKUN_A, make_dompet_kupon(0, 0, 0, 5, 0))))  # -> ' Mendapat 1 kupon reset.'
print("Tes 6.14 pesan_majukan (tanpa kejadian) :", pesan_majukan("A", 3, AKUN_A, tambah_jam(AKUN_A, 3)))  # -> "Berhasil: Waktu akun 'A' dimajukan 3 jam."
print("Tes 6.15 pesan_majukan (kupon reset)    :", pesan_majukan("A", 25, AKUN_A, majukan_waktu_akun(AKUN_A, 25)))  # -> "Berhasil: Waktu akun 'A' dimajukan 25 jam. Mendapat 1 kupon reset."
print("Tes 6.16 pesan_majukan (paket berakhir) :", pesan_majukan("A", 30, ak("Berbayar", 1, 700, 0, DK0), majukan_waktu_akun(ak("Berbayar", 1, 700, 0, DK0), 30)))  # -> "Berhasil: Waktu akun 'A' dimajukan 30 jam. Paket berbayar berakhir, akun kembali ke paket Gratis."


print("\n=== 7. PENGUJIAN MAJUKAN_WAKTU PADA DATABASE ===")
dbm0 = []
dbm1 = get_db_hasil(daftar_akun("A", dbm0))
dbm2 = get_db_hasil(daftar_akun("B", dbm1))
dbm3 = update_akun_rekursif("B", lambda a: set_status_paket(a, make_status_paket("Berbayar", 100000, 700)), dbm2)

resm1 = majukan_waktu("A", 0, dbm3)
print("Tes 7.1 (0 jam)         :", get_pesan_hasil(resm1))   # -> 'Ditolak: jumlah jam harus lebih dari 0.'
print("State DB tetap sama?    :", get_db_hasil(resm1) == dbm3)  # -> True

resm2 = majukan_waktu("A", -5, dbm3)
print("Tes 7.2 (jam negatif)   :", get_pesan_hasil(resm2))   # -> 'Ditolak: jumlah jam harus lebih dari 0.'
print("State DB tetap sama?    :", get_db_hasil(resm2) == dbm3)  # -> True

resm3 = majukan_waktu("Z", 10, dbm3)
print("Tes 7.3 (ID tak ada)    :", get_pesan_hasil(resm3))   # -> "Ditolak: akun 'Z' tidak ditemukan."
print("State DB tetap sama?    :", get_db_hasil(resm3) == dbm3)  # -> True

resm4 = majukan_waktu("A", 10, [])
print("Tes 7.4 (DB kosong)     :", get_pesan_hasil(resm4))   # -> "Ditolak: akun 'A' tidak ditemukan."

resm5 = majukan_waktu("A", 25, dbm3)
dbm4 = get_db_hasil(resm5)
print("Tes 7.5 (A 25 jam)      :", get_pesan_hasil(resm5))   # -> "Berhasil: Waktu akun 'A' dimajukan 25 jam. Mendapat 1 kupon reset."
print("Akun A setelahnya       :", cari_akun("A", dbm4))    # -> ('A', ('Gratis', 1000, 25), 0, (0, 0, 0, 1, 0), [])
print("Akun B tidak berubah?   :", cari_akun("B", dbm4) == cari_akun("B", dbm3))  # -> True

resm6 = majukan_waktu("B", 30, dbm4)
dbm5 = get_db_hasil(resm6)
print("Tes 7.6 (B berbayar 30j):", get_pesan_hasil(resm6))  # -> "Berhasil: Waktu akun 'B' dimajukan 30 jam. Paket berbayar berakhir, akun kembali ke paket Gratis."
print("Akun B setelahnya       :", cari_akun("B", dbm5))    # -> ('B', ('Gratis', 1000, 10), 0, (0, 0, 0, 0, 2), [])
print("Akun A tidak berubah?   :", cari_akun("A", dbm5) == cari_akun("A", dbm4))  # -> True