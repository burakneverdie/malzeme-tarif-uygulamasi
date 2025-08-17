def uygun_tarifleri_bul(kullanici_malzemeleri, tarifler, kategori_secimi):
    eslesenler = {}

    for isim, detay in tarifler.items():
        # Kategori kontrolü
        if detay["kategori"].strip().lower() != kategori_secimi.strip().lower():
            continue

        # Küçük harfe çevir
        tarif_malzemeleri = [m.lower() for m in detay["malzemeler"]]
        kullanici_malzemeleri = [m.lower() for m in kullanici_malzemeleri]

        ortak = [m for m in tarif_malzemeleri if m in kullanici_malzemeleri]

        if not ortak:
            continue

        oran = len(ortak) / len(tarif_malzemeleri)
        if oran >= 0.6:  # %60 eşleşme şartı
            eslesenler[isim] = {
                "kategori": detay["kategori"],
                "tarif": detay["tarif"],
                "video": detay["video"],
                "uyum_orani": round(oran * 100),
                "ortak_malzemeler": ortak,
                "eksik": [m for m in tarif_malzemeleri if m not in kullanici_malzemeleri]
            }

    return dict(sorted(eslesenler.items(), key=lambda x: x[1]["uyum_orani"], reverse=True))
