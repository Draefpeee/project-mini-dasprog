NAMA_FILE = "pengeluaran_2026.txt"
TAHUN_INI = 2026


def cek_tanggal_valid(tanggal, bulan):
    """Mengecek apa tanggal dan bulan ada di kalender TAHUN_INI
    
    Kontrak: cek_tanggal_valid(int) -> bool
    Prasyarat: tanggal dan bulan berupa bilangan bulat.
    Hasil: True jika valid, False jika tidak"""

    if bulan < 1 or bulan > 12 or tanggal < 1:
        return False

    # Bulan dengan 31 hari: Jan, Mar, Mei, Jul, Agu, Okt, Des
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return tanggal <= 31

    # Bulan dengan 30 hari: Apr, Jun, Sep, Nov
    elif bulan in [4, 6, 9, 11]:
        return tanggal <= 30

    # Bulan Februari (cek kabisat juga agar bisa dipakai di tahun lain)
    #Prompt : Jika saya membuat percabangan pada validasi tanggal di setiap bulan dengan python, bagaimana cara saya memvalidasi tanggal pada bulan 2? Karena ada tanggal 28 dan 29

    elif bulan == 2:
        kabisat = (TAHUN_INI % 4 == 0 and TAHUN_INI % 100 != 0) or (TAHUN_INI % 400 == 0)
        if kabisat:
            return tanggal <= 29
        else:
            return tanggal <= 28

def buat_catatan(tanggal, bulan, kategori, keterangan, jumlah):
    """Menyusun satu catatan pengeluaran menjadi dictionary.

    Kontrak: (int, int, str, str, int) -> dict
    Hasil: dict berisi tahun, tanggal, bulan, kategori, keterangan, jumlah."""
    return {
        "tahun": TAHUN_INI,
        "tanggal": tanggal,
        "bulan": bulan,
        "kategori": kategori,
        "keterangan": keterangan,
        "jumlah": jumlah,
    }

#Prompt : Tolong buatkan fungsi python dengan nama simpan_ke_file, yang isinya catatan. Nanti catatannya disimpan ke file, tiap catatan jadi satu baris baru,
#         jangan menimpa yang lama. Isinya tahun, bulan, tanggal, kategori, keterangan, sama jumlah, dipisahin pake tanda |     
def simpan_ke_file(catatan):
    """Menambahkan satu catatan ke baris baru di akhir file.

    Kontrak: (dict) -> bool
    Hasil: True jika berhasil disimpan, False jika gagal."""
    baris = (
        f"{catatan['tahun']}|{catatan['bulan']}|{catatan['tanggal']}|"
        f"{catatan['kategori']}|{catatan['keterangan']}|{catatan['jumlah']}\n"
    )
    with open(NAMA_FILE, mode="a", encoding="utf-8") as file:
        file.write(baris)

def muat_semua_catatan():
    """Membaca semua catatan dari file.

    Kontrak: () -> list[dict]
    Hasil: list catatan; [] jika file tidak ada atau kosong. Baris rusak dilewati."""
    daftar = []
    try:
        with open(NAMA_FILE, mode="r", encoding="utf-8") as file:
            for baris in file:
                kolom = baris.strip().split("|")
                if len(kolom) == 6:
                    catatan = {
                        "tahun": int(kolom[0]),
                        "bulan": int(kolom[1]),
                        "tanggal": int(kolom[2]),
                        "kategori": kolom[3],
                        "keterangan": kolom[4],
                        "jumlah": int(kolom[5]),
                    }
                    daftar.append(catatan)
    except FileNotFoundError:
        pass
    return daftar

def ambil_pengeluaran_bulan(daftar_catatan, bulan_target):
    """Memilih catatan yang bulannya sama dengan bulan_target.

    Kontrak: (list[dict], int) -> list[dict]
    Hasil: list hasil pilihan; [] jika tidak ada yang cocok."""
    hasil = []
    for item in daftar_catatan:
        if item["bulan"] == bulan_target:
            hasil.append(item)
    return hasil

def hitung_total(daftar_catatan):
    """Menjumlahkan seluruh nilai 'jumlah' dari daftar catatan.

    Kontrak: hitung_total(list[dict]) -> int
    Prasyarat: setiap item punya kunci 'jumlah' bertipe int.
    Hasil: total pengeluaran; 0 jika daftar kosong."""
    
    total = 0
    for item in daftar_catatan:
        total = total + item["jumlah"]
    return total

# --- Program Utama ---
while True:
    print(f"\n=== CATATAN PENGELUARAN TAHUN {TAHUN_INI} ===")
    print("1. Tambah Pengeluaran")
    print("2. Lihat Pengeluaran per Bulan")
    print("3. Keluar")
    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        while True:
            try:
                bulan = int(input("Masukkan bulan (1-12): "))
                tanggal = int(input("Masukkan tanggal: "))
            except ValueError:
                print("Tolong Masukkan Angka Gess!!")
                continue
            
            if cek_tanggal_valid(tanggal, bulan):
                break
            print("Gagal: Masukkan Tidak Tersedia!")

        #Prompt : Mengapa program saya masih tetap bisa berjalan meskipun input kosong? (114-130) 
        while True:
            kategori = input("Kategori (Makan/Hiburan/Transport/dll): ").replace("|", "-").strip()
            if kategori == "":
                print("Masukkan Tidak Boleh Kosong")
            elif any(angka in kategori for angka in "0123456789"):
                print("Masukkan Tidak Boleh Angka!!")
            else:
                break

        while True:
            keterangan = input("Detailnya apa (misal: Makan ayam geprek / Ke pantai): ").replace("|", "-").strip()
            if keterangan == "":
                print("Masukkan Tidak Boleh Kosong")
            if any(angka in keterangan for angka in "0123456789"):
                print("Masukkan Tidak Boleh Angka!!")
            else:
                break

        while True:
            try:
                jumlah = int(input("Jumlah pengeluaran (angka saja): "))
            except ValueError:
                print("Masukkan Angka Boskuhh!!")
                continue

            if jumlah < 500:
                print("Jumlah Tidak Diterima")
            else:
                catatan_baru = buat_catatan(tanggal, bulan, kategori, keterangan, jumlah)
                simpan_ke_file(catatan_baru)
                print("Berhasil dicatat!")       
                break

    elif pilihan == "2":
        while True:
            try:
                bulan_cari = int(input("Lihat bulan ke berapa (1-12)? "))
            except ValueError:
                print("Masukkan Angka Boskuhh!!")
                continue

            if 1 <= bulan_cari <= 12:
                semua_data = muat_semua_catatan()
                data_bulan = ambil_pengeluaran_bulan(semua_data, bulan_cari)
                total_bulan = hitung_total(data_bulan)

                print(f"\n--- Rincian Bulan {bulan_cari}/{TAHUN_INI} ---")
                if len(data_bulan) == 0:
                    print("Belum ada catatan di bulan ini.")
                else:
                    for item in data_bulan:
                        print(
                            f"Tgl {item['tanggal']}/{item['bulan']}/{item['tahun']} "
                            f"| [{item['kategori']}] {item['keterangan']} : Rp{item['jumlah']}"
                        )
                    print(f"Total Pengeluaran Bulan {bulan_cari}: Rp{total_bulan}")
                break    
            else:
                print("Bulan tidak valid (harus 1-12).")

    elif pilihan == "3":
        print("Program selesai. Data tetap tersimpan.")
        break
    else:
        print("Menu tidak tersedia.")