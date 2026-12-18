import requests


def kitap_ara_api(baslik):
    try:
        cevap = requests.get(
            "https://openlibrary.org/search.json",
            params={"title": baslik},
            timeout=8,
        )
        cevap.raise_for_status()
        veri = cevap.json()
        kayitlar = veri.get("docs", [])
        if not kayitlar:
            return None

        ilk = kayitlar[0]
        yazarlar = ilk.get("author_name") or []
        yazar = yazarlar[0] if yazarlar else "Bilinmiyor"
        yil = ilk.get("first_publish_year")
        return {"yazar": yazar, "yil": yil}
    except (requests.RequestException, ValueError):
        return None