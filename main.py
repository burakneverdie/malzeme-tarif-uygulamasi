from tarif_veritabani import tarifleri_yukle
from tarif_filtresi import uygun_tarifleri_bul

def kategori_secimi_al(kategoriler):
    while True:
        kategori = input(f"Hangi kategoriye ait tarif istiyorsunuz? {kategoriler}: ").strip().lower()
        if kategori in kategoriler:
            return kategori
        else:
            print("⚠️ Geçersiz kategori girdiniz. Lütfen listeden birini seçin.")

def tekrar_sor():
    while True:
        cevap = input("Başka tarif öğrenmek ister misiniz? (e/h): ").strip().lower()
        if cevap in ('e', 'h'):
            return cevap
        print("Lütfen sadece 'e' (evet) veya 'h' (hayır) giriniz.")

def main():
    print("🍽️ MALZEMEYE GÖRE TARİF BULUCU\n")

    tarifler = tarifleri_yukle()
    kategoriler = sorted(set([detay["kategori"].lower() for detay in tarifler.values()]))

    while True:
        kategori = kategori_secimi_al(kategoriler)

        giris = input("Elinizde hangi malzemeler var? (virgülle ayırın): ")
        kullanici_malzemeleri = [m.strip().lower() for m in giris.split(",")]

        uygunlar = uygun_tarifleri_bul(kullanici_malzemeleri, tarifler, kategori)

        if not uygunlar:
            print("\n❌ Uygun tarif bulunamadı. Daha fazla veya farklı malzeme deneyin.\n")
            continue

        en_iyi_tarif_adi, en_iyi_tarif = next(iter(uygunlar.items()))

        if 60 <= en_iyi_tarif["uyum_orani"] < 70:
            print(f"\n⚠️ Uyarı: En iyi tarifin uyum oranı %{en_iyi_tarif['uyum_orani']} ile düşük sayılır. İsterseniz aşağıdaki tarifi deneyebilirsiniz.\n")

        print("\n📋 Uygun Tarifler:\n")
        for isim, detay in uygunlar.items():
            print(f"🍲 {isim.capitalize()}")
            print(f"Kategori: {detay['kategori']}")
            print(f"Tarif: {detay['tarif']}")
            print(f"Video: {detay['video']}")
            print(f"✅ Uyum Oranı: %{detay['uyum_orani']}")
            print(f"🟢 Ortak Malzemeler: {', '.join(detay['ortak_malzemeler'])}")
            print(f"🔴 Eksik Malzemeler: {', '.join(detay['eksik'])}\n")

        cevap = tekrar_sor()
        if cevap == 'h':
            print("\nProgram sonlandırıldı. Afiyet olsun! 🍽️")
            break

if __name__ == "__main__":
    main()
