class DataBuku:
    def __init__(self, judul, penulis, tahun, stok):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
        self.stok = stok


class ProsesBuku:
    def validasi_tahun(self, tahun):
        if tahun < 1000 or tahun > 2026:
            raise ValueError("Tahun terbit tidak valid")

    def validasi_stok(self, stok):
        if stok < 0:
            raise ValueError("Stok tidak boleh negatif")


class ViewBuku:
    def __init__(self):
        self.data_buku = []
        self.proses = ProsesBuku()

    def input_buku(self):
        try:
            judul = input("Masukkan judul buku : ")
            penulis = input("Masukkan penulis    : ")
            tahun = int(input("Masukkan tahun terbit: "))
            stok = int(input("Masukkan stok buku  : "))

            self.proses.validasi_tahun(tahun)
            self.proses.validasi_stok(stok)

            buku = DataBuku(judul, penulis, tahun, stok)
            self.data_buku.append(buku)

            print("Data buku berhasil ditambahkan\n")

        except ValueError as e:
            print("Error:", e)
        except:
            print("Input tidak valid")

    def tampilkan_buku(self):
        if not self.data_buku:
            print("Data buku masih kosong")
            return

        print("\nDAFTAR BUKU PERPUSTAKAAN")
        print("-" * 70)
        print(f"{'No':<5}{'Judul':<20}{'Penulis':<20}{'Tahun':<10}{'Stok'}")
        print("-" * 70)

        for i, buku in enumerate(self.data_buku, start=1):
            print(f"{i:<5}{buku.judul:<20}{buku.penulis:<20}{buku.tahun:<10}{buku.stok}")

        print("-" * 70)


# MAIN PROGRAM
def main():
    view = ViewBuku()

    while True:
        print("\nMENU PERPUSTAKAAN")
        print("1. Tambah Data Buku")
        print("2. Tampilkan Data Buku")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ")

        if pilihan == "1":
            view.input_buku()
        elif pilihan == "2":
            view.tampilkan_buku()
        elif pilihan == "3":
            print("Program selesai")
            break
        else:
            print("Pilihan tidak valid")


main()
