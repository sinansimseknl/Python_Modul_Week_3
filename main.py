import os

from library_app.book_operations import (
    kitap_ara,
    kitap_ekle,
    kitap_sil,
    kitaplari_goster,
)
from library_app.file_handler import (
    csv_disa_aktar,
    csv_ice_aktar,
    kutuphane_kaydet,
    kutuphane_yukle,
)

VERI_DOSYASI = os.path.join("data", "library.json")


def ana_menu():
    print("\n===== Personal Library Manager =====")
    print("1. Kitap ekle")
    print("2. Tum kitaplari goster")
    print("3. Kitap ara")
    print("4. Kitap sil")
    print("5. CSV'ye aktar")
    print("6. CSV'den ice aktar")
    print("7. Cikis")
    return input("Seciminiz: ").strip()


def main():
    kitaplar = kutuphane_yukle(VERI_DOSYASI)

    while True:
        secim = ana_menu()

        if secim == "1":
            kitap_ekle(kitaplar)
            kutuphane_kaydet(VERI_DOSYASI, kitaplar)
        elif secim == "2":
            kitaplari_goster(kitaplar)
        elif secim == "3":
            kitap_ara(kitaplar)
        elif secim == "4":
            kitap_sil(kitaplar)
            kutuphane_kaydet(VERI_DOSYASI, kitaplar)
        elif secim == "5":
            csv_yolu = input("CSV dosya yolu (orn: data/library.csv): ").strip()
            csv_disa_aktar(kitaplar, csv_yolu)
        elif secim == "6":
            csv_yolu = input("Ice alinacak CSV yolu: ").strip()
            gelenler = csv_ice_aktar(csv_yolu)
            if gelenler:
                kitaplar.extend(gelenler)
                kutuphane_kaydet(VERI_DOSYASI, kitaplar)
                print(f"{len(gelenler)} kitap eklendi ve kaydedildi.")
        elif secim == "7":
            print("Gorusuruz!")
            break
        else:
            print("Gecersiz secim, 1-7 arasi girin.")


if __name__ == "__main__":
    main()