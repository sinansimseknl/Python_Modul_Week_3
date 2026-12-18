import csv
import json
import os


def kutuphane_yukle(dosya_yolu):
    if not os.path.exists(dosya_yolu):
        return []

    try:
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)
            return veri if isinstance(veri, list) else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Uyari: JSON dosyasi bozuk. Bos kutuphane ile devam ediliyor.")
        return []


def kutuphane_kaydet(dosya_yolu, kitaplar):
    klasor = os.path.dirname(dosya_yolu)
    if klasor:
        os.makedirs(klasor, exist_ok=True)

    with open(dosya_yolu, "w", encoding="utf-8") as dosya:
        json.dump(kitaplar, dosya, indent=2, ensure_ascii=False)


def csv_disa_aktar(kitaplar, dosya_yolu):
    klasor = os.path.dirname(dosya_yolu)
    if klasor:
        os.makedirs(klasor, exist_ok=True)

    alanlar = ["baslik", "yazar", "yil", "tur"]
    with open(dosya_yolu, "w", newline="", encoding="utf-8") as dosya:
        yazici = csv.DictWriter(dosya, fieldnames=alanlar)
        yazici.writeheader()
        for kitap in kitaplar:
            yazici.writerow({
                "baslik": kitap.get("baslik", ""),
                "yazar": kitap.get("yazar", ""),
                "yil": kitap.get("yil", ""),
                "tur": kitap.get("tur", ""),
            })
    print(f"Kutuphane CSV dosyasina aktarildi: {dosya_yolu}")


def csv_ice_aktar(dosya_yolu):
    try:
        with open(dosya_yolu, "r", newline="", encoding="utf-8") as dosya:
            okuyucu = csv.DictReader(dosya)
            eklenenler = []
            for satir in okuyucu:
                baslik = (satir.get("baslik") or "").strip()
                yazar = (satir.get("yazar") or "").strip()
                tur = (satir.get("tur") or "").strip()
                yil_metni = (satir.get("yil") or "").strip()
                try:
                    yil = int(yil_metni)
                except ValueError:
                    yil = 0
                if baslik:
                    eklenenler.append({
                        "baslik": baslik,
                        "yazar": yazar,
                        "yil": yil,
                        "tur": tur,
                    })
            return eklenenler
    except FileNotFoundError:
        print(f"Hata: CSV dosyasi bulunamadi: {dosya_yolu}")
        return []