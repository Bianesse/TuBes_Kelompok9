# ==============================================================================
# BAGIAN 1 (ANGGOTA 1: KASABIAN IBRAHIM(24060126130056)): PRIMITIF DASAR, TIPE BENTUKAN, & REGISTRASI AKUN
# ==============================================================================

# --- 1.1 Primitif List, String, dan Matematika ---

# first : List tidak kosong -> elemen
# {first(L) = elemen pertama dari list L}
def first(L: list):
    return L[0]

# tail : List tidak kosong -> List
# {tail(L) = list L tanpa elemen pertamanya}
def tail(L: list) -> list:
    return L[1:]

# konso : elemen, List -> List
# {konso(e, L) = list baru dengan e sebagai elemen pertama diikuti elemen-elemen L}
def konso(e, L: list) -> list:
    return [e] + L

# is_empty : List -> boolean
# {is_empty(L) = True jika list L kosong ([]), False jika tidak}
def is_empty(L: list) -> bool:
    return L == []

# panjang_str : string -> integer
# {panjang_str(s) = jumlah karakter dalam string s secara rekursif}
def panjang_str(s: str) -> int:
    if s == "":
        return 0
    else:
        return 1 + panjang_str(s[1:])

# balik_str : string -> string
# {balik_str(s) = string s dengan urutan karakter terbalik secara rekursif}
def balik_str(s: str) -> str:
    if s == "":
        return ""
    else:
        return balik_str(s[1:]) + s[0]

# ulang_str : string, integer -> string
# {ulang_str(s, n) = penggabungan string s sebanyak n kali secara rekursif ("" jika n <= 0)}
def ulang_str(s: str, n: int) -> str:
    if n <= 0:
        return ""
    else:
        return s + ulang_str(s, n - 1)

# min_dua : integer, integer -> integer
# {min_dua(a, b) = nilai terkecil di antara bilangan bulat a dan b}
def min_dua(a: int, b: int) -> int:
    if a <= b:
        return a
    else:
        return b

# min_tiga : integer, integer, integer -> integer
# {min_tiga(a, b, c) = nilai terkecil di antara bilangan bulat a, b, dan c}
def min_tiga(a: int, b: int, c: int) -> int:
    return min_dua(a, min_dua(b, c))


# --- 1.2 Tipe Bentukan (Konstruktor & Selektor) ---

# type StatusPaket : <nama_paket: string, sisa_kuota: integer, jam_paket: integer>
type StatusPaket = tuple[str, int, int]

# make_status_paket : string, integer, integer -> StatusPaket
# {make_status_paket(nama_paket, sisa_kuota, jam_paket) = membentuk StatusPaket (nama_paket, sisa_kuota, jam_paket)}
def make_status_paket(nama_paket: str, sisa_kuota: int, jam_paket: int) -> StatusPaket:
    return (nama_paket, sisa_kuota, jam_paket)

# get_nama_paket : StatusPaket -> string
# {get_nama_paket(sp) = nama paket aktif pada StatusPaket sp}
def get_nama_paket(sp: StatusPaket) -> str:
    return sp[0]

# get_sisa_kuota : StatusPaket -> integer
# {get_sisa_kuota(sp) = sisa kuota karakter pada StatusPaket sp}
def get_sisa_kuota(sp: StatusPaket) -> int:
    return sp[1]

# get_jam_paket : StatusPaket -> integer
# {get_jam_paket(sp) = durasi berjalan paket dalam satuan jam pada StatusPaket sp}
def get_jam_paket(sp: StatusPaket) -> int:
    return sp[2]


# type DompetKupon : <kupon_akt: integer, total_akt_dapat: integer, streak_bln: integer, kupon_rst: integer, streak_prd: integer>
type DompetKupon = tuple[int, int, int, int, int]

# make_dompet_kupon : integer, integer, integer, integer, integer -> DompetKupon
# {make_dompet_kupon(kupon_akt, total_akt_dapat, streak_bln, kupon_rst, streak_prd) = membentuk DompetKupon}
def make_dompet_kupon(
    kupon_akt: int,
    total_akt_dapat: int,
    streak_bln: int,
    kupon_rst: int,
    streak_prd: int
) -> DompetKupon:
    return (kupon_akt, total_akt_dapat, streak_bln, kupon_rst, streak_prd)

# get_kupon_aktivasi : DompetKupon -> integer
# {get_kupon_aktivasi(dk) = jumlah kupon aktivasi tersimpan pada DompetKupon dk}
def get_kupon_aktivasi(dk: DompetKupon) -> int:
    return dk[0]

# get_total_aktivasi_dapat : DompetKupon -> integer
# {get_total_aktivasi_dapat(dk) = total kupon aktivasi yang pernah diperoleh seumur hidup akun}
def get_total_aktivasi_dapat(dk: DompetKupon) -> int:
    return dk[1]

# get_streak_bulan : DompetKupon -> integer
# {get_streak_bulan(dk) = jumlah bulan gratis berturut-turut pada DompetKupon dk}
def get_streak_bulan(dk: DompetKupon) -> int:
    return dk[2]

# get_kupon_reset : DompetKupon -> integer
# {get_kupon_reset(dk) = jumlah kupon reset tersimpan pada DompetKupon dk}
def get_kupon_reset(dk: DompetKupon) -> int:
    return dk[3]

# get_streak_periode : DompetKupon -> integer
# {get_streak_periode(dk) = jumlah periode 5-jam berturut-turut dengan kuota tersisa pada DompetKupon dk}
def get_streak_periode(dk: DompetKupon) -> int:
    return dk[4]


# type PesanChat : <prompt: string, jawaban: string>
type PesanChat = tuple[str, str]

# make_pesan_chat : string, string -> PesanChat
# {make_pesan_chat(prompt, jawaban) = membentuk PesanChat (prompt, jawaban)}
def make_pesan_chat(prompt: str, jawaban: str) -> PesanChat:
    return (prompt, jawaban)

# get_prompt : PesanChat -> string
# {get_prompt(pc) = teks input prompt pengguna pada PesanChat pc}
def get_prompt(pc: PesanChat) -> str:
    return pc[0]

# get_jawaban : PesanChat -> string
# {get_jawaban(pc) = teks balasan simulasi bot pada PesanChat pc}
def get_jawaban(pc: PesanChat) -> str:
    return pc[1]


# type Akun : <id_akun: string, status_paket: StatusPaket, jam_periode: integer, dompet_kupon: DompetKupon, riwayat: list[PesanChat]>
type Akun = tuple[str, StatusPaket, int, DompetKupon, list[PesanChat]]

# make_akun : string, StatusPaket, integer, DompetKupon, list[PesanChat] -> Akun
# {make_akun(id_akun, status_paket, jam_periode, dompet_kupon, riwayat) = membentuk profil Akun lengkap}
def make_akun(
    id_akun: str,
    status_paket: StatusPaket,
    jam_periode: int,
    dompet_kupon: DompetKupon,
    riwayat: list[PesanChat]
) -> Akun:
    return (id_akun, status_paket, jam_periode, dompet_kupon, riwayat)

# get_id_akun : Akun -> string
# {get_id_akun(akun) = identitas unik akun}
def get_id_akun(akun: Akun) -> str:
    return akun[0]

# get_status_paket : Akun -> StatusPaket
# {get_status_paket(akun) = informasi StatusPaket pada akun}
def get_status_paket(akun: Akun) -> StatusPaket:
    return akun[1]

# get_jam_periode : Akun -> integer
# {get_jam_periode(akun) = jam berjalan dalam siklus periode 5-jam pada akun}
def get_jam_periode(akun: Akun) -> int:
    return akun[2]

# get_dompet_kupon : Akun -> DompetKupon
# {get_dompet_kupon(akun) = informasi DompetKupon pada akun}
def get_dompet_kupon(akun: Akun) -> DompetKupon:
    return akun[3]

# get_riwayat : Akun -> list[PesanChat]
# {get_riwayat(akun) = daftar riwayat percakapan pada akun}
def get_riwayat(akun: Akun) -> list[PesanChat]:
    return akun[4]


# type DatabaseAkun : list[Akun]
# type HasilOperasi : <db_baru: DatabaseAkun, pesan: string>
type DatabaseAkun = list[Akun]
type HasilOperasi = tuple[DatabaseAkun, str]

# make_hasil : DatabaseAkun, string -> HasilOperasi
# {make_hasil(db_baru, pesan) = membentuk HasilOperasi (db_baru, pesan)}
def make_hasil(db_baru: DatabaseAkun, pesan: str) -> HasilOperasi:
    return (db_baru, pesan)

# get_db_hasil : HasilOperasi -> DatabaseAkun
# {get_db_hasil(hasil) = state DatabaseAkun terbaru dari HasilOperasi hasil}
def get_db_hasil(hasil: HasilOperasi) -> DatabaseAkun:
    return hasil[0]

# get_pesan_hasil : HasilOperasi -> string
# {get_pesan_hasil(hasil) = pesan status operasi dari HasilOperasi hasil}
def get_pesan_hasil(hasil: HasilOperasi) -> str:
    return hasil[1]


# --- 1.3 Operasi Database & Pendaftaran Akun ---

# is_id_ada : string, DatabaseAkun -> boolean
# {is_id_ada(id_target, db) = True jika id_target ditemukan di dalam db, False jika tidak}
def is_id_ada(id_target: str, db: DatabaseAkun) -> bool:
    if is_empty(db):
        return False
    elif get_id_akun(first(db)) == id_target:
        return True
    else:
        return is_id_ada(id_target, tail(db))

# cari_akun : string, DatabaseAkun -> Akun | None
# {cari_akun(id_target, db) = objek Akun dengan id_target jika ditemukan di db, None jika tidak}
def cari_akun(id_target: str, db: DatabaseAkun) -> Akun | None:
    if is_empty(db):
        return None
    elif get_id_akun(first(db)) == id_target:
        return first(db)
    else:
        return cari_akun(id_target, tail(db))

# update_akun_rekursif : string, (Akun -> Akun), DatabaseAkun -> DatabaseAkun
# {update_akun_rekursif(id_target, f_ubah, db) = DatabaseAkun baru dengan fungsi f_ubah diterapkan pada akun ber-ID id_target}
def update_akun_rekursif(id_target: str, f_ubah, db: DatabaseAkun) -> DatabaseAkun:
    if is_empty(db):
        return []
    elif get_id_akun(first(db)) == id_target:
        return konso(f_ubah(first(db)), tail(db))
    else:
        return konso(first(db), update_akun_rekursif(id_target, f_ubah, tail(db)))

# daftar_akun : string, DatabaseAkun -> HasilOperasi
# {daftar_akun(id_baru, db) = mendaftarkan akun baru paket Gratis (kuota 1000) ke db jika id_baru valid dan belum terdaftar}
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
# BAGIAN 2 (ANGGOTA 2: M. Gasti Fawwazz Azizi (24060126130079)): LAYANAN CHAT (4n), MANAJEMEN KUOTA (5n), & RIWAYAT
# ==============================================================================

# --- 2.1 Primitif Tambahan ---

# potong_str : string, integer -> string
# {potong_str(s, n) = mengambil n karakter pertama dari string s secara rekursif}
def potong_str(s: str, n: int) -> str:
    if n <= 0 or s == "":
        return ""
    else:
        return s[0] + potong_str(s[1:], n - 1)

# panjang_list : List -> integer
# {panjang_list(L) = jumlah elemen di dalam list L secara rekursif}
def panjang_list(L: list) -> int:
    if is_empty(L):
        return 0
    else:
        return 1 + panjang_list(tail(L))


# --- 2.2 Generator Balasan (4n) & Manajemen Kuota ---

# buat_balasan : string -> string
# {buat_balasan(prompt) = menghasilkan balasan simulasi bot sepanjang tepat 4 * panjang_str(prompt)}
def buat_balasan(prompt: str) -> str:
    return potong_str(
        ulang_str("Jadwalmu sudah dicatat. ", panjang_str(prompt)),
        4 * panjang_str(prompt)
    )

# hitung_biaya : string -> integer
# {hitung_biaya(prompt) = total kuota karakter yang terpakai (5 * panjang_str(prompt))}
def hitung_biaya(prompt: str) -> int:
    return 5 * panjang_str(prompt)

# kuota_akun : Akun -> integer
# {kuota_akun(akun) = sisa kuota karakter pada akun}
def kuota_akun(akun: Akun) -> int:
    return get_sisa_kuota(get_status_paket(akun))

# is_prompt_valid : string -> boolean
# {is_prompt_valid(prompt) = True jika prompt tidak kosong (panjang >= 1), False jika kosong}
def is_prompt_valid(prompt: str) -> bool:
    return panjang_str(prompt) >= 1

# is_kuota_cukup : Akun, string -> boolean
# {is_kuota_cukup(akun, prompt) = True jika sisa kuota akun >= biaya pengiriman prompt}
def is_kuota_cukup(akun: Akun, prompt: str) -> bool:
    return kuota_akun(akun) >= hitung_biaya(prompt)

# kurangi_kuota : StatusPaket, integer -> StatusPaket
# {kurangi_kuota(sp, biaya) = StatusPaket baru dengan sisa kuota berkurang sebesar biaya (minimal 0)}
def kurangi_kuota(sp: StatusPaket, biaya: int) -> StatusPaket:
    if get_sisa_kuota(sp) - biaya < 0:
        return make_status_paket(get_nama_paket(sp), 0, get_jam_paket(sp))
    else:
        return make_status_paket(
            get_nama_paket(sp),
            get_sisa_kuota(sp) - biaya,
            get_jam_paket(sp)
        )


# --- 2.3 Pencatatan Riwayat & Operasi Chat ---

# catat_riwayat : list[PesanChat], string, string -> list[PesanChat]
# {catat_riwayat(riwayat, prompt, jawaban) = menambahkan PesanChat baru di urutan paling depan riwayat}
def catat_riwayat(riwayat: list[PesanChat], prompt: str, jawaban: str) -> list[PesanChat]:
    return konso(make_pesan_chat(prompt, jawaban), riwayat)

# proses_chat_akun : Akun, string -> Akun
# {proses_chat_akun(akun, prompt) = membentuk Akun baru dengan kuota berkurang 5n dan riwayat bertambah}
def proses_chat_akun(akun: Akun, prompt: str) -> Akun:
    return make_akun(
        get_id_akun(akun),
        kurangi_kuota(get_status_paket(akun), hitung_biaya(prompt)),
        get_jam_periode(akun),
        get_dompet_kupon(akun),
        catat_riwayat(get_riwayat(akun), prompt, buat_balasan(prompt))
    )

# proses_kirim_chat_valid : Akun | None, string, DatabaseAkun -> HasilOperasi
# {proses_kirim_chat_valid(akun, prompt, db) = memvalidasi ketersediaan kuota pada akun dan mengeksekusi chat}
def proses_kirim_chat_valid(akun: Akun | None, prompt: str, db: DatabaseAkun) -> HasilOperasi:
    if akun is None:
        return make_hasil(db, "Ditolak: akun tidak ditemukan.")
    elif not is_kuota_cukup(akun, prompt):
        return make_hasil(db, "Ditolak: kuota tidak cukup.")
    else:
        return make_hasil(
            update_akun_rekursif(get_id_akun(akun), lambda a: proses_chat_akun(a, prompt), db),
            buat_balasan(prompt)
        )

# kirim_chat : string, string, DatabaseAkun -> HasilOperasi
# {kirim_chat(id_target, prompt, db) = memproses pengiriman chat oleh akun id_target dan mengembalikan HasilOperasi}
def kirim_chat(id_target: str, prompt: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    elif not is_prompt_valid(prompt):
        return make_hasil(db, "Ditolak: pesan chat tidak boleh kosong.")
    else:
        return proses_kirim_chat_valid(cari_akun(id_target, db), prompt, db)


# ==============================================================================
# BAGIAN 3 (ANGGOTA 3: Habel Brahmantio Calvila (24060126130134)): SIMULASI PERPINDAHAN WAKTU & PEROLEHAN KUPON
# ==============================================================================

# --- 3.1 Konstanta Aturan Waktu & Kupon ---

# durasi_periode : -> integer
# {durasi_periode() = lama satu periode penggunaan chat dalam satuan jam (5 jam)}
def durasi_periode() -> int:
    return 5

# durasi_bulan : -> integer
# {durasi_bulan() = lama satu bulan simulasi dalam satuan jam (30 hari = 720 jam)}
def durasi_bulan() -> int:
    return 720

# target_streak_bulan : -> integer
# {target_streak_bulan() = jumlah bulan gratis berturut-turut untuk memperoleh 1 kupon aktivasi (5 bulan)}
def target_streak_bulan() -> int:
    return 5

# target_streak_periode : -> integer
# {target_streak_periode() = jumlah periode berturut-turut dengan kuota tersisa untuk memperoleh 1 kupon reset (5 periode)}
def target_streak_periode() -> int:
    return 5

# batas_pemberian_aktivasi : -> integer
# {batas_pemberian_aktivasi() = batas maksimal kupon aktivasi yang berhasil diberikan selama kepemilikan akun (5 kupon)}
def batas_pemberian_aktivasi() -> int:
    return 5

# batas_kupon_reset : -> integer
# {batas_kupon_reset() = batas maksimal kupon reset yang dapat tersimpan sekaligus (5 kupon)}
def batas_kupon_reset() -> int:
    return 5

# kuota_penuh : string -> integer
# {kuota_penuh(nama_paket) = kuota maksimal paket: 1000 jika "Gratis", 100000 jika "Berbayar"}
def kuota_penuh(nama_paket: str) -> int:
    if nama_paket == "Gratis":
        return 1000
    else:
        return 100000

# is_paket_gratis : StatusPaket -> boolean
# {is_paket_gratis(sp) = True jika nama paket pada sp adalah "Gratis"}
def is_paket_gratis(sp: StatusPaket) -> bool:
    return get_nama_paket(sp) == "Gratis"

# tambah_jika : boolean, integer -> integer
# {tambah_jika(kondisi, n) = n + 1 jika kondisi bernilai True, n jika False}
def tambah_jika(kondisi: bool, n: int) -> int:
    if kondisi:
        return n + 1
    else:
        return n


# --- 3.2 Fungsi Antara Pergerakan Waktu ---

# set_dompet_kupon : Akun, DompetKupon -> Akun
# {set_dompet_kupon(akun, dk) = membentuk Akun baru dengan DompetKupon diganti menjadi dk}
def set_dompet_kupon(akun: Akun, dk: DompetKupon) -> Akun:
    return make_akun(
        get_id_akun(akun),
        get_status_paket(akun),
        get_jam_periode(akun),
        dk,
        get_riwayat(akun)
    )

# tambah_jam : Akun, integer -> Akun
# {tambah_jam(akun, jam) = membentuk Akun baru dengan jam_periode dan jam_paket bertambah sebesar jam}
def tambah_jam(akun: Akun, jam: int) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket(
            get_nama_paket(get_status_paket(akun)),
            get_sisa_kuota(get_status_paket(akun)),
            get_jam_paket(get_status_paket(akun)) + jam
        ),
        get_jam_periode(akun) + jam,
        get_dompet_kupon(akun),
        get_riwayat(akun)
    )

# sisa_jam_periode : Akun -> integer
# {sisa_jam_periode(akun) = jumlah jam tersisa hingga periode 5-jam berjalan berakhir}
def sisa_jam_periode(akun: Akun) -> int:
    return durasi_periode() - get_jam_periode(akun)

# sisa_jam_bulan : Akun -> integer
# {sisa_jam_bulan(akun) = jumlah jam tersisa hingga bulan paket aktif (720 jam) berakhir}
def sisa_jam_bulan(akun: Akun) -> int:
    return durasi_bulan() - get_jam_paket(get_status_paket(akun))

# langkah_waktu : Akun, integer -> integer
# {langkah_waktu(akun, jam) = loncatan waktu terdekat di antara sisa jam input, akhir periode, dan akhir bulan}
def langkah_waktu(akun: Akun, jam: int) -> int:
    return min_tiga(jam, sisa_jam_periode(akun), sisa_jam_bulan(akun))


# --- 3.3 Pergantian Periode 5-Jam (Streak Kupon Reset) ---

# capai_lima_periode : integer, boolean -> boolean
# {capai_lima_periode(streak_prd, kuota_tersisa) = True jika periode berakhir dengan kuota tersisa dan menggenapi 5 periode berturut-turut}
def capai_lima_periode(streak_prd: int, kuota_tersisa: bool) -> bool:
    return kuota_tersisa and streak_prd + 1 == target_streak_periode()

# streak_periode_baru : integer, boolean -> integer
# {streak_periode_baru(streak_prd, kuota_tersisa) = 0 jika kuota habis atau genap 5 periode, selain itu streak_prd + 1}
def streak_periode_baru(streak_prd: int, kuota_tersisa: bool) -> int:
    if not kuota_tersisa:
        return 0
    elif capai_lima_periode(streak_prd, kuota_tersisa):
        return 0
    else:
        return streak_prd + 1

# boleh_tambah_kupon_reset : integer -> boolean
# {boleh_tambah_kupon_reset(kupon_rst) = True jika kupon reset tersimpan masih kurang dari 5}
def boleh_tambah_kupon_reset(kupon_rst: int) -> bool:
    return kupon_rst < batas_kupon_reset()

# ganti_periode : Akun -> Akun
# {ganti_periode(akun) = memperbarui akun saat periode 5-jam berakhir: kuota kembali penuh, jam_periode = 0, streak & kupon reset diperbarui}
def ganti_periode(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket(
            get_nama_paket(get_status_paket(akun)),
            kuota_penuh(get_nama_paket(get_status_paket(akun))),
            get_jam_paket(get_status_paket(akun))
        ),
        0,
        make_dompet_kupon(
            get_kupon_aktivasi(get_dompet_kupon(akun)),
            get_total_aktivasi_dapat(get_dompet_kupon(akun)),
            get_streak_bulan(get_dompet_kupon(akun)),
            tambah_jika(
                capai_lima_periode(
                    get_streak_periode(get_dompet_kupon(akun)),
                    get_sisa_kuota(get_status_paket(akun)) > 0
                ) and boleh_tambah_kupon_reset(get_kupon_reset(get_dompet_kupon(akun))),
                get_kupon_reset(get_dompet_kupon(akun))
            ),
            streak_periode_baru(
                get_streak_periode(get_dompet_kupon(akun)),
                get_sisa_kuota(get_status_paket(akun)) > 0
            )
        ),
        get_riwayat(akun)
    )

# proses_periode : Akun -> Akun
# {proses_periode(akun) = menjalankan ganti_periode(akun) jika jam_periode >= 5, selain itu mengembalikan akun apa adanya}
def proses_periode(akun: Akun) -> Akun:
    if get_jam_periode(akun) >= durasi_periode():
        return ganti_periode(akun)
    else:
        return akun


# --- 3.4 Pergantian Bulan 720-Jam (Streak Kupon Aktivasi & Auto-Downgrade) ---

# capai_lima_bulan : integer, boolean -> boolean
# {capai_lima_bulan(streak_bln, gratis) = True jika bulan yang berakhir adalah bulan Gratis ke-5 berturut-turut}
def capai_lima_bulan(streak_bln: int, gratis: bool) -> bool:
    return gratis and streak_bln + 1 == target_streak_bulan()

# streak_bulan_baru : integer, boolean -> integer
# {streak_bulan_baru(streak_bln, gratis) = 0 jika bulan Berbayar atau genap 5 bulan Gratis, selain itu streak_bln + 1}
def streak_bulan_baru(streak_bln: int, gratis: bool) -> int:
    if not gratis:
        return 0
    elif capai_lima_bulan(streak_bln, gratis):
        return 0
    else:
        return streak_bln + 1

# boleh_tambah_kupon_aktivasi : integer, integer -> boolean
# {boleh_tambah_kupon_aktivasi(kupon_akt, total_dapat) = True jika slot simpan kosong (0) dan total pemberian < 5}
def boleh_tambah_kupon_aktivasi(kupon_akt: int, total_dapat: int) -> bool:
    return kupon_akt == 0 and total_dapat < batas_pemberian_aktivasi()

# diberi_kupon_aktivasi : integer, boolean, integer, integer -> boolean
# {diberi_kupon_aktivasi(streak_bln, gratis, kupon_akt, total_dapat) = True jika bonus kupon aktivasi berhak ditambahkan}
def diberi_kupon_aktivasi(streak_bln: int, gratis: bool, kupon_akt: int, total_dapat: int) -> bool:
    return capai_lima_bulan(streak_bln, gratis) and boleh_tambah_kupon_aktivasi(kupon_akt, total_dapat)

# ganti_bulan : Akun -> Akun
# {ganti_bulan(akun) = memperbarui akun saat 720 jam berakhir: kembali ke paket Gratis berkuota penuh, streak periode putus, streak bulan & kupon aktivasi diperbarui}
def ganti_bulan(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket("Gratis", kuota_penuh("Gratis"), 0),
        0,
        make_dompet_kupon(
            tambah_jika(
                diberi_kupon_aktivasi(
                    get_streak_bulan(get_dompet_kupon(akun)),
                    is_paket_gratis(get_status_paket(akun)),
                    get_kupon_aktivasi(get_dompet_kupon(akun)),
                    get_total_aktivasi_dapat(get_dompet_kupon(akun))
                ),
                get_kupon_aktivasi(get_dompet_kupon(akun))
            ),
            tambah_jika(
                diberi_kupon_aktivasi(
                    get_streak_bulan(get_dompet_kupon(akun)),
                    is_paket_gratis(get_status_paket(akun)),
                    get_kupon_aktivasi(get_dompet_kupon(akun)),
                    get_total_aktivasi_dapat(get_dompet_kupon(akun))
                ),
                get_total_aktivasi_dapat(get_dompet_kupon(akun))
            ),
            streak_bulan_baru(
                get_streak_bulan(get_dompet_kupon(akun)),
                is_paket_gratis(get_status_paket(akun))
            ),
            get_kupon_reset(get_dompet_kupon(akun)),
            0
        ),
        get_riwayat(akun)
    )

# proses_bulan : Akun -> Akun
# {proses_bulan(akun) = menjalankan ganti_bulan(akun) jika jam_paket >= 720, selain itu mengembalikan akun apa adanya}
def proses_bulan(akun: Akun) -> Akun:
    if get_jam_paket(get_status_paket(akun)) >= durasi_bulan():
        return ganti_bulan(akun)
    else:
        return akun

# proses_batas_waktu : Akun -> Akun
# {proses_batas_waktu(akun) = memproses akhir periode 5-jam terlebih dahulu lalu akhir bulan 720-jam}
def proses_batas_waktu(akun: Akun) -> Akun:
    return proses_bulan(proses_periode(akun))


# --- 3.5 Operasi Utama Majukan Waktu ---

# majukan_waktu_akun : Akun, integer -> Akun
# {majukan_waktu_akun(akun, jam) = memajukan waktu simulasi akun sebesar jam secara rekursif per batas kejadian terdekat}
def majukan_waktu_akun(akun: Akun, jam: int) -> Akun:
    if jam <= 0:
        return akun
    else:
        return majukan_waktu_akun(
            proses_batas_waktu(tambah_jam(akun, langkah_waktu(akun, jam))),
            jam - langkah_waktu(akun, jam)
        )

# int_ke_str : integer -> string
# {int_ke_str(n) = mengonversi bilangan bulat non-negatif n menjadi string desimal secara rekursif}
def int_ke_str(n: int) -> str:
    if n < 10:
        return "0123456789"[n]
    else:
        return int_ke_str(n // 10) + "0123456789"[n % 10]

# catatan_paket : Akun, Akun -> string
# {catatan_paket(lama, baru) = keterangan tambahan jika paket Berbayar berakhir selama simulasi waktu}
def catatan_paket(lama: Akun, baru: Akun) -> str:
    if (not is_paket_gratis(get_status_paket(lama))) and is_paket_gratis(get_status_paket(baru)):
        return " Paket berbayar berakhir, akun kembali ke paket Gratis."
    else:
        return ""

# catatan_aktivasi : Akun, Akun -> string
# {catatan_aktivasi(lama, baru) = keterangan tambahan jika akun memperoleh kupon aktivasi baru}
def catatan_aktivasi(lama: Akun, baru: Akun) -> str:
    if get_kupon_aktivasi(get_dompet_kupon(baru)) > get_kupon_aktivasi(get_dompet_kupon(lama)):
        return " Mendapat 1 kupon aktivasi."
    else:
        return ""

# catatan_reset : Akun, Akun -> string
# {catatan_reset(lama, baru) = keterangan tambahan jika jumlah kupon reset tersimpan bertambah}
def catatan_reset(lama: Akun, baru: Akun) -> str:
    if get_kupon_reset(get_dompet_kupon(baru)) - get_kupon_reset(get_dompet_kupon(lama)) > 0:
        return (
            " Mendapat "
            + int_ke_str(get_kupon_reset(get_dompet_kupon(baru)) - get_kupon_reset(get_dompet_kupon(lama)))
            + " kupon reset."
        )
    else:
        return ""

# pesan_majukan : string, integer, Akun, Akun -> string
# {pesan_majukan(id_akun, jam, lama, baru) = menyusun pesan status lengkap hasil perpindahan waktu}
def pesan_majukan(id_akun: str, jam: int, lama: Akun, baru: Akun) -> str:
    return (
        "Berhasil: Waktu akun '"
        + id_akun
        + "' dimajukan "
        + int_ke_str(jam)
        + " jam."
        + catatan_paket(lama, baru)
        + catatan_aktivasi(lama, baru)
        + catatan_reset(lama, baru)
    )

# buat_hasil_majukan : string, integer, Akun, Akun, DatabaseAkun -> HasilOperasi
# {buat_hasil_majukan(id_target, jam, akun_lama, akun_baru, db) = memperbarui db dengan akun_baru dan menyusun HasilOperasi}
def buat_hasil_majukan(
    id_target: str,
    jam: int,
    akun_lama: Akun,
    akun_baru: Akun,
    db: DatabaseAkun
) -> HasilOperasi:
    return make_hasil(
        update_akun_rekursif(id_target, lambda a: akun_baru, db),
        pesan_majukan(id_target, jam, akun_lama, akun_baru)
    )

# proses_majukan_valid : string, integer, Akun | None, DatabaseAkun -> HasilOperasi
# {proses_majukan_valid(id_target, jam, akun, db) = mengeksekusi majukan_waktu_akun jika akun valid}
def proses_majukan_valid(
    id_target: str,
    jam: int,
    akun: Akun | None,
    db: DatabaseAkun
) -> HasilOperasi:
    if akun is None:
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        return buat_hasil_majukan(
            id_target,
            jam,
            akun,
            majukan_waktu_akun(akun, jam),
            db
        )

# majukan_waktu : string, integer, DatabaseAkun -> HasilOperasi
# {majukan_waktu(id_target, jam, db) = mensimulasikan perpindahan waktu sebesar jam pada akun id_target}
def majukan_waktu(id_target: str, jam: int, db: DatabaseAkun) -> HasilOperasi:
    if jam <= 0:
        return make_hasil(db, "Ditolak: jumlah jam harus lebih dari 0.")
    elif not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        return proses_majukan_valid(id_target, jam, cari_akun(id_target, db), db)


# ==============================================================================
# BAGIAN 4 (ANGGOTA 4: Yazid Abdul Hamid (24060126140152)): TRANSAKSI PAKET, PEMBAYARAN, & REDEEM KUPON
# ==============================================================================

# --- 4.1 Predikat & Fungsi Antara Transaksi Paket / Kupon ---

# is_kuota_penuh : Akun -> boolean
# {is_kuota_penuh(akun) = True jika sisa kuota akun sama dengan kapasitas penuh paket aktifnya}
def is_kuota_penuh(akun: Akun) -> bool:
    return get_sisa_kuota(get_status_paket(akun)) == kuota_penuh(
        get_nama_paket(get_status_paket(akun))
    )

# jadi_berbayar : Akun -> Akun
# {jadi_berbayar(akun) = mengubah akun ke paket Berbayar (kuota 100.000), mereset jam_paket & jam_periode ke 0, dan memutus streak bulan & periode}
def jadi_berbayar(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket("Berbayar", kuota_penuh("Berbayar"), 0),
        0,
        make_dompet_kupon(
            get_kupon_aktivasi(get_dompet_kupon(akun)),
            get_total_aktivasi_dapat(get_dompet_kupon(akun)),
            0,
            get_kupon_reset(get_dompet_kupon(akun)),
            0
        ),
        get_riwayat(akun)
    )

# jadi_gratis : Akun -> Akun
# {jadi_gratis(akun) = mengubah akun ke paket Gratis (kuota 1.000), mereset jam_paket & jam_periode ke 0, dan memutus streak periode}
def jadi_gratis(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket("Gratis", kuota_penuh("Gratis"), 0),
        0,
        make_dompet_kupon(
            get_kupon_aktivasi(get_dompet_kupon(akun)),
            get_total_aktivasi_dapat(get_dompet_kupon(akun)),
            get_streak_bulan(get_dompet_kupon(akun)),
            get_kupon_reset(get_dompet_kupon(akun)),
            0
        ),
        get_riwayat(akun)
    )

# kurangi_kupon_aktivasi : Akun -> Akun
# {kurangi_kupon_aktivasi(akun) = membentuk Akun baru dengan jumlah kupon aktivasi berkurang 1}
def kurangi_kupon_aktivasi(akun: Akun) -> Akun:
    return set_dompet_kupon(
        akun,
        make_dompet_kupon(
            get_kupon_aktivasi(get_dompet_kupon(akun)) - 1,
            get_total_aktivasi_dapat(get_dompet_kupon(akun)),
            get_streak_bulan(get_dompet_kupon(akun)),
            get_kupon_reset(get_dompet_kupon(akun)),
            get_streak_periode(get_dompet_kupon(akun))
        )
    )

# pakai_kupon_reset : Akun -> Akun
# {pakai_kupon_reset(akun) = mengurangi kupon reset 1, memulihkan kuota penuh, membatalkan periode berjalan (0), dan memutus streak periode}
def pakai_kupon_reset(akun: Akun) -> Akun:
    return make_akun(
        get_id_akun(akun),
        make_status_paket(
            get_nama_paket(get_status_paket(akun)),
            kuota_penuh(get_nama_paket(get_status_paket(akun))),
            get_jam_paket(get_status_paket(akun))
        ),
        0,
        make_dompet_kupon(
            get_kupon_aktivasi(get_dompet_kupon(akun)),
            get_total_aktivasi_dapat(get_dompet_kupon(akun)),
            get_streak_bulan(get_dompet_kupon(akun)),
            get_kupon_reset(get_dompet_kupon(akun)) - 1,
            0
        ),
        get_riwayat(akun)
    )


# --- 4.2 Fungsi Antara Validasi Transaksi ---

# proses_aktivasi_valid : Akun | None, integer, string, DatabaseAkun -> HasilOperasi
# {proses_aktivasi_valid(akun, nominal, status_bayar, db) = memvalidasi status paket dan pembayaran Rp500.000 lalu mengaktifkan paket Berbayar}
def proses_aktivasi_valid(
    akun: Akun | None,
    nominal: int,
    status_bayar: str,
    db: DatabaseAkun
) -> HasilOperasi:
    if akun is None:
        return make_hasil(db, "Ditolak: akun tidak ditemukan.")
    elif not is_paket_gratis(get_status_paket(akun)):
        return make_hasil(db, "Ditolak: akun '" + get_id_akun(akun) + "' masih memakai paket Berbayar.")
    elif nominal != 500000:
        return make_hasil(db, "Ditolak: nominal pembayaran harus tepat Rp500.000.")
    elif status_bayar != "Berhasil":
        return make_hasil(db, "Ditolak: status pembayaran tidak berhasil.")
    else:
        return make_hasil(
            update_akun_rekursif(get_id_akun(akun), lambda a: jadi_berbayar(a), db),
            "Berhasil: Akun '" + get_id_akun(akun) + "' sekarang memakai paket Berbayar selama 1 bulan."
        )

# proses_pindah_gratis_valid : Akun | None, DatabaseAkun -> HasilOperasi
# {proses_pindah_gratis_valid(akun, db) = memvalidasi paket aktif dan menurunkan akun ke paket Gratis tanpa pengembalian uang}
def proses_pindah_gratis_valid(akun: Akun | None, db: DatabaseAkun) -> HasilOperasi:
    if akun is None:
        return make_hasil(db, "Ditolak: akun tidak ditemukan.")
    elif is_paket_gratis(get_status_paket(akun)):
        return make_hasil(db, "Ditolak: akun '" + get_id_akun(akun) + "' sudah memakai paket Gratis.")
    else:
        return make_hasil(
            update_akun_rekursif(get_id_akun(akun), lambda a: jadi_gratis(a), db),
            "Berhasil: Akun '" + get_id_akun(akun) + "' pindah ke paket Gratis tanpa pengembalian uang."
        )

# proses_redeem_aktivasi_valid : Akun | None, DatabaseAkun -> HasilOperasi
# {proses_redeem_aktivasi_valid(akun, db) = memvalidasi syarat redeem kupon aktivasi pada paket Gratis}
def proses_redeem_aktivasi_valid(akun: Akun | None, db: DatabaseAkun) -> HasilOperasi:
    if akun is None:
        return make_hasil(db, "Ditolak: akun tidak ditemukan.")
    elif not is_paket_gratis(get_status_paket(akun)):
        return make_hasil(db, "Ditolak: redeem kupon aktivasi hanya diperbolehkan saat paket Gratis.")
    elif get_kupon_aktivasi(get_dompet_kupon(akun)) <= 0:
        return make_hasil(db, "Ditolak: akun '" + get_id_akun(akun) + "' tidak punya kupon aktivasi.")
    else:
        return make_hasil(
            update_akun_rekursif(
                get_id_akun(akun),
                lambda a: jadi_berbayar(kurangi_kupon_aktivasi(a)),
                db
            ),
            "Berhasil: Kupon aktivasi dipakai, akun '" + get_id_akun(akun) + "' sekarang memakai paket Berbayar."
        )

# proses_redeem_reset_valid : Akun | None, DatabaseAkun -> HasilOperasi
# {proses_redeem_reset_valid(akun, db) = memvalidasi ketersediaan kupon reset dan kondisi kuota belum penuh}
def proses_redeem_reset_valid(akun: Akun | None, db: DatabaseAkun) -> HasilOperasi:
    if akun is None:
        return make_hasil(db, "Ditolak: akun tidak ditemukan.")
    elif get_kupon_reset(get_dompet_kupon(akun)) <= 0:
        return make_hasil(db, "Ditolak: akun '" + get_id_akun(akun) + "' tidak punya kupon reset.")
    elif is_kuota_penuh(akun):
        return make_hasil(db, "Ditolak: kuota sudah penuh, kupon reset tidak dapat digunakan.")
    else:
        return make_hasil(
            update_akun_rekursif(get_id_akun(akun), lambda a: pakai_kupon_reset(a), db),
            "Berhasil: Kupon reset dipakai, kuota akun '" + get_id_akun(akun) + "' dipulihkan penuh."
        )


# --- 4.3 Operasi Utama Paket, Pembayaran, & Redeem Kupon ---

# aktivasi_berbayar : string, integer, string, DatabaseAkun -> HasilOperasi
# {aktivasi_berbayar(id_target, nominal, status_bayar, db) = memproses pembayaran Rp500.000 untuk aktivasi paket Berbayar selama 1 bulan}
def aktivasi_berbayar(
    id_target: str,
    nominal: int,
    status_bayar: str,
    db: DatabaseAkun
) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        return proses_aktivasi_valid(cari_akun(id_target, db), nominal, status_bayar, db)

# pindah_ke_gratis : string, DatabaseAkun -> HasilOperasi
# {pindah_ke_gratis(id_target, db) = mengubah paket akun id_target dari Berbayar ke Gratis sebelum masa aktif berakhir}
def pindah_ke_gratis(id_target: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        return proses_pindah_gratis_valid(cari_akun(id_target, db), db)

# redeem_kupon_aktivasi : string, DatabaseAkun -> HasilOperasi
# {redeem_kupon_aktivasi(id_target, db) = menggunakan 1 kupon aktivasi pada paket Gratis untuk mengaktifkan paket Berbayar selama 1 bulan}
def redeem_kupon_aktivasi(id_target: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        return proses_redeem_aktivasi_valid(cari_akun(id_target, db), db)

# redeem_kupon_reset : string, DatabaseAkun -> HasilOperasi
# {redeem_kupon_reset(id_target, db) = menggunakan 1 kupon reset untuk memulihkan kuota penuh dan membatalkan periode berjalan}
def redeem_kupon_reset(id_target: str, db: DatabaseAkun) -> HasilOperasi:
    if not is_id_ada(id_target, db):
        return make_hasil(db, "Ditolak: akun '" + id_target + "' tidak ditemukan.")
    else:
        return proses_redeem_reset_valid(cari_akun(id_target, db), db)


# --- 4.4 Fungsi Cek Status Akun ---

# tampil_akun : string, DatabaseAkun -> Akun | None
# {tampil_akun(id_target, db) = menampilkan keadaan lengkap objek Akun dengan identitas id_target dari db}
def tampil_akun(id_target: str, db: DatabaseAkun) -> Akun | None:
    return cari_akun(id_target, db)

# ==============================================================================
# APLIKASI
# ==============================================================================

print("==========================================================================")
print("TAHAP 1: PRIMITIF DASAR & PENDAFTARAN AKUN")
print("==========================================================================")
print("Uji Primitif -> panjang_str('Halo'):", panjang_str("Halo"),
      "| balik_str('Halo'):", balik_str("Halo"),
      "| min_tiga(9, 4, 7):", min_tiga(9, 4, 7))

db0 = []

# 1.1 Normal: Daftar akun utama
res1 = daftar_akun("user_utama", db0)
db1 = get_db_hasil(res1)
print("1.1 [Normal] Daftar 'user_utama' :", get_pesan_hasil(res1))

# 1.2 Batas: Daftar akun dengan ID minimal (1 karakter)
res2 = daftar_akun("u", db1)
db2 = get_db_hasil(res2)
print("1.2 [Batas]  Daftar ID 1 char 'u' :", get_pesan_hasil(res2))

# 1.3 Tidak Valid: Daftar dengan ID duplikat & ID kosong (state db harus tetap)
res3 = daftar_akun("user_utama", db2)
db3 = get_db_hasil(res3)
res4 = daftar_akun("", db3)
db4 = get_db_hasil(res4)
print("1.3 [Invalid] Duplikat ID         :", get_pesan_hasil(res3), "| DB tetap?", db3 == db2)
print("1.4 [Invalid] ID Kosong           :", get_pesan_hasil(res4), "| DB tetap?", db4 == db3)
print("1.5 [Cek DB]  Cari 'user_utama'   :", get_id_akun(tampil_akun("user_utama", db4)))
print("1.6 [Cek DB]  Cari 'anonim'       :", tampil_akun("anonim", db4))


print("\n==========================================================================")
print("TAHAP 2: LAYANAN CHAT (4n) & MANAJEMEN KUOTA (5n)")
print("==========================================================================")

# 2.1 Normal: 'user_utama' mengirim chat 10 karakter ("Halo dunia" -> biaya 50, balasan 40)
res5 = kirim_chat("user_utama", "Halo dunia", db4)
db5 = get_db_hasil(res5)
akun_t2_a = tampil_akun("user_utama", db5)
print("2.1 [Normal] Chat 'Halo dunia'    : Panjang Balasan =", panjang_str(get_pesan_hasil(res5)))
print("    -> Balasan Bot              :", get_pesan_hasil(res5))
print("    -> Sisa Kuota 'user_utama'    :", get_sisa_kuota(get_status_paket(akun_t2_a)),
      "| Jumlah Riwayat:", panjang_list(get_riwayat(akun_t2_a)))

# 2.2 Batas: 'u' mengirim chat tepat sebesar sisa kuota (200 char * 5 = 1000 kuota -> sisa 0)
res6 = kirim_chat("u", ulang_str("a", 200), db5)
db6 = get_db_hasil(res6)
akun_t2_b = tampil_akun("u", db6)
print("2.2 [Batas]  Chat Pas Kuota 'u'   : Sisa Kuota =", get_sisa_kuota(get_status_paket(akun_t2_b)))

# 2.3 Tidak Valid: Chat saat kuota 0, chat string kosong, dan akun tidak terdaftar
res7 = kirim_chat("u", "tes", db6)
db7 = get_db_hasil(res7)
res8 = kirim_chat("user_utama", "", db7)
db8 = get_db_hasil(res8)
res9 = kirim_chat("anonim", "hai", db8)
db9 = get_db_hasil(res9)
print("2.3 [Invalid] Chat Saat Kuota 0   :", get_pesan_hasil(res7))
print("2.4 [Invalid] Chat Input Kosong   :", get_pesan_hasil(res8))
print("2.5 [Invalid] Akun Tidak Ada      :", get_pesan_hasil(res9))


print("\n==========================================================================")
print("TAHAP 3: SIMULASI PERPINDAHAN WAKTU & PEROLEHAN KUPON")
print("==========================================================================")

# 3.1 Normal: Majukan waktu 'user_utama' 3 jam (belum 1 periode -> kuota tetap 950, jam_periode = 3)
res10 = majukan_waktu("user_utama", 3, db9)
db10 = get_db_hasil(res10)
akun_t3_a = tampil_akun("user_utama", db10)
print("3.1 [Normal] Maju +3 Jam          : Kuota =", get_sisa_kuota(get_status_paket(akun_t3_a)),
      "| Jam Periode =", get_jam_periode(akun_t3_a))

# 3.2 Normal: Majukan waktu 'user_utama' +2 jam lagi (genap 5 jam -> kuota pulih 1000, streak_prd = 1)
res11 = majukan_waktu("user_utama", 2, db10)
db11 = get_db_hasil(res11)
akun_t3_b = tampil_akun("user_utama", db11)
print("3.2 [Normal] Maju +2 Jam (5 Jam)  :", get_pesan_hasil(res11))
print("    -> Kuota Pulih              :", get_sisa_kuota(get_status_paket(akun_t3_b)),
      "| Streak Periode =", get_streak_periode(get_dompet_kupon(akun_t3_b)))

# 3.3 Batas (Pemutus Streak): Akun 'u' (kuota 0) maju 5 jam -> kuota pulih 1000, streak_prd putus (0)
res12 = majukan_waktu("u", 5, db11)
db12 = get_db_hasil(res12)
akun_t3_c = tampil_akun("u", db12)
print("3.3 [Batas]  'u' Kuota 0 +5 Jam   : Kuota =", get_sisa_kuota(get_status_paket(akun_t3_c)),
      "| Streak Periode =", get_streak_periode(get_dompet_kupon(akun_t3_c)))

# 3.4 Batas (Kupon Reset): 'user_utama' maju +20 jam (genap 5 periode sisa > 0 -> dapat 1 kupon reset)
res13 = majukan_waktu("user_utama", 20, db12)
db13 = get_db_hasil(res13)
akun_t3_d = tampil_akun("user_utama", db13)
print("3.4 [Batas]  Maju +20 Jam (5 Prd) :", get_pesan_hasil(res13))
print("    -> Kupon Reset =", get_kupon_reset(get_dompet_kupon(akun_t3_d)),
      "| Streak Periode =", get_streak_periode(get_dompet_kupon(akun_t3_d)))

# 3.5 Batas (Kupon Aktivasi): 'user_utama' maju +3575 jam (genap 5 bulan gratis = 3600 jam)
#     -> Dapat 1 kupon aktivasi & kupon reset mencapai batas maksimal 5
res14 = majukan_waktu("user_utama", 3575, db13)
db14 = get_db_hasil(res14)
akun_t3_e = tampil_akun("user_utama", db14)
print("3.5 [Batas]  Genap 5 Bulan Gratis :", get_pesan_hasil(res14))
print("    -> Kupon Aktivasi =", get_kupon_aktivasi(get_dompet_kupon(akun_t3_e)),
      "| Total Akt Dapat =", get_total_aktivasi_dapat(get_dompet_kupon(akun_t3_e)),
      "| Kupon Reset (Maks 5) =", get_kupon_reset(get_dompet_kupon(akun_t3_e)))

# 3.6 Tidak Valid: Majukan waktu 0 jam
res15 = majukan_waktu("user_utama", 0, db14)
db15 = get_db_hasil(res15)
print("3.6 [Invalid] Majukan 0 Jam       :", get_pesan_hasil(res15))


print("\n==========================================================================")
print("TAHAP 4: TRANSAKSI PAKET, PEMBAYARAN, & REDEEM KUPON")
print("==========================================================================")

# 4.1 Normal: Redeem kupon aktivasi saat paket Gratis -> naik ke Berbayar (100.000 kuota)
res16 = redeem_kupon_aktivasi("user_utama", db15)
db16 = get_db_hasil(res16)
akun_t4_a = tampil_akun("user_utama", db16)
print("4.1 [Normal] Redeem Kupon Akt     :", get_pesan_hasil(res16))
print("    -> Paket =", get_nama_paket(get_status_paket(akun_t4_a)),
      "| Kuota =", get_sisa_kuota(get_status_paket(akun_t4_a)),
      "| Sisa Kupon Akt =", get_kupon_aktivasi(get_dompet_kupon(akun_t4_a)))

# 4.2 Tidak Valid: Redeem kupon aktivasi saat Berbayar & redeem kupon reset saat kuota penuh
res17 = redeem_kupon_aktivasi("user_utama", db16)
db17 = get_db_hasil(res17)
res18 = redeem_kupon_reset("user_utama", db17)
db18 = get_db_hasil(res18)
print("4.2 [Invalid] Redeem Akt Berbayar :", get_pesan_hasil(res17))
print("4.3 [Invalid] Redeem Rst Penuh    :", get_pesan_hasil(res18))

# 4.4 Normal: Chat di paket Berbayar (biaya 115), maju 2 jam, lalu redeem kupon reset
db19 = get_db_hasil(kirim_chat("user_utama", "Uji coba paket berbayar", db18))
db20 = get_db_hasil(majukan_waktu("user_utama", 2, db19))
res21 = redeem_kupon_reset("user_utama", db20)
db21 = get_db_hasil(res21)
akun_t4_b = tampil_akun("user_utama", db21)
print("4.4 [Normal] Redeem Kupon Reset   :", get_pesan_hasil(res21))
print("    -> Kuota Pulih =", get_sisa_kuota(get_status_paket(akun_t4_b)),
      "| Jam Periode (Batal=0) =", get_jam_periode(akun_t4_b),
      "| Jam Paket (Tetap=2) =", get_jam_paket(get_status_paket(akun_t4_b)),
      "| Sisa Kupon Rst =", get_kupon_reset(get_dompet_kupon(akun_t4_b)))

# 4.5 Normal & Tidak Valid: Downgrade manual ke Gratis & coba redeem kupon aktivasi saat kosong
res22 = pindah_ke_gratis("user_utama", db21)
db22 = get_db_hasil(res22)
res23 = pindah_ke_gratis("user_utama", db22)
db23 = get_db_hasil(res23)
res24 = redeem_kupon_aktivasi("user_utama", db23)
db24 = get_db_hasil(res24)
print("4.5 [Normal]  Pindah ke Gratis    :", get_pesan_hasil(res22))
print("4.6 [Invalid] Pindah Gratis Lagi  :", get_pesan_hasil(res23))
print("4.7 [Invalid] Redeem Akt Kosong   :", get_pesan_hasil(res24))

# 4.8 Batas: Redeem kupon reset di paket Gratis (pakai 5 kuota -> sisa 995, lalu pulihkan ke 1000)
db25 = get_db_hasil(kirim_chat("user_utama", "a", db24))
res26 = redeem_kupon_reset("user_utama", db25)
db26 = get_db_hasil(res26)
akun_t4_c = tampil_akun("user_utama", db26)
print("4.8 [Batas]   Redeem Rst Gratis   : Kuota =", get_sisa_kuota(get_status_paket(akun_t4_c)),
      "| Sisa Kupon Rst =", get_kupon_reset(get_dompet_kupon(akun_t4_c)))

# 4.9 Tidak Valid, Normal, & Batas: Pembayaran Rp500.000 & berakhirnya 1 bulan Berbayar
res27 = aktivasi_berbayar("user_utama", 450000, "Berhasil", db26)
db27 = get_db_hasil(res27)
res28 = aktivasi_berbayar("user_utama", 500000, "Gagal", db27)
db28 = get_db_hasil(res28)
res29 = aktivasi_berbayar("user_utama", 500000, "Berhasil", db28)
db29 = get_db_hasil(res29)
res30 = aktivasi_berbayar("user_utama", 500000, "Berhasil", db29)
db30 = get_db_hasil(res30)
print("4.9 [Invalid] Bayar Nominal Salah :", get_pesan_hasil(res27))
print("4.10[Invalid] Bayar Status Gagal  :", get_pesan_hasil(res28))
print("4.11[Normal]  Bayar Rp500k Sukses :", get_pesan_hasil(res29))
print("4.12[Invalid] Aktivasi Ulang      :", get_pesan_hasil(res30))

# 4.13 Batas: Majukan waktu tepat 1 bulan (720 jam) pada paket Berbayar -> otomatis turun ke Gratis
res31 = majukan_waktu("user_utama", 720, db30)
db31 = get_db_hasil(res31)
akun_final = tampil_akun("user_utama", db31)
print("4.13[Batas]   Akhir 1 Bln Bayar   :", get_pesan_hasil(res31))
print("    -> State Akhir 'user_utama' : Paket =", get_nama_paket(get_status_paket(akun_final)),
      "| Kuota =", get_sisa_kuota(get_status_paket(akun_final)),
      "| Streak Bln (Tetap 0) =", get_streak_bulan(get_dompet_kupon(akun_final)),
      "| Kupon Rst (Maks 5) =", get_kupon_reset(get_dompet_kupon(akun_final)))