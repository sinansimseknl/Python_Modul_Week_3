from library_app.api_lookup import kitap_ara_api


def _yil_sor():
    while True:
        girilen = input("Yil: ").strip()
        try:
            return int(girilen)
        except ValueError:
            print("Hata: Yil icin sayi girin.")


def kitap_ekle(kitaplar):
    baslik = input("Kitap adi: ").strip()
    if not baslik:
        print("Baslik bos olamaz.")
        return

    bilgi = kitap_ara_api(baslik)
    if bilgi:
        yazar = bilgi["yazar"]
        yil = bilgi["yil"] if isinstance(bilgi["yil"], int) else _yil_sor()
        print(f"API'den bulundu -> Yazar: {yazar}, Yil: {yil}")
    else:
        yazar = input("Yazar: ").strip()
        yil = _yil_sor()

    tur = input("Tur: ").strip()

    kitaplar.append({
        "baslik": baslik,
        "yazar": yazar,
        "yil": yil,
        "tur": tur,
    })
    print("Kitap eklendi.")


def kitaplari_goster(kitaplar):
    if not kitaplar:
        print("Kutuphane bos.")
        return

    print(f"\n--- Kutuphane ({len(kitaplar)} kitap) ---")
    for sira, kitap in enumerate(kitaplar, start=1):
        print(
            f"{sira}. {kitap.get('baslik', '')} | "
            f"{kitap.get('yazar', '')} | "
            f"{kitap.get('yil', '')} | "
            f"{kitap.get('tur', '')}"
        )


def kitap_ara(kitaplar):
    kelime = input("Arama (baslik veya yazar): ").strip().lower()
    eslesenler = [
        k for k in kitaplar
        if kelime in k.get("baslik", "").lower() or kelime in k.get("yazar", "").lower()
    ]

    if not eslesenler:
        print("Eslesen kitap bulunamadi.")
        return

    for k in eslesenler:
        print(f"- {k.get('baslik')} ({k.get('yazar')}, {k.get('yil')}) [{k.get('tur')}]")


def kitap_sil(kitaplar):
    baslik = input("Silinecek kitabin basligi: ").strip().lower()
    for i, k in enumerate(kitaplar):
        if k.get("baslik", "").lower() == baslik:
            silinen = kitaplar.pop(i)
            print(f"Silindi: {silinen.get('baslik')}")
            return
    print("Kutuphanede bu baslikta kitap bulunamadi.")