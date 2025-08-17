import sys
import re
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QTextEdit, QComboBox, QMessageBox
)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl
from googleapiclient.discovery import build

API_KEY = "YOUR API KEY"  # Kendi API anahtarını buraya koy
YOUTUBE_API_SERVICE_NAME = "youtube"
YOUTUBE_API_VERSION = "v3"

from tarif_veritabani import tarifleri_yukle
from tarif_filtresi import uygun_tarifleri_bul

class TarifBulucu(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🍽️ Tarif Bulucu")
        self.resize(900, 700)

        self.tarifler = tarifleri_yukle()
        self.kategoriler = sorted({tarif['kategori'].lower() for tarif in self.tarifler.values()})

        self.layout = QVBoxLayout()

        # Video görünümü, yüksekliği ayarlanmış
        self.video_view = QWebEngineView()
        self.video_view.setMinimumHeight(400)
        self.video_view.setMaximumHeight(500)
        self.layout.addWidget(self.video_view, stretch=1)

        self.sonuc_text = QTextEdit()
        self.sonuc_text.setReadOnly(True)
        self.layout.addWidget(self.sonuc_text)

        self.kategori_label = QLabel("Kategori:")
        self.layout.addWidget(self.kategori_label)

        self.kategori_combo = QComboBox()
        self.kategori_combo.addItems(self.kategoriler)
        self.layout.addWidget(self.kategori_combo)

        self.malzeme_label = QLabel("Malzemeleri girin (virgül veya boşlukla ayırabilirsiniz):")
        self.layout.addWidget(self.malzeme_label)

        self.malzeme_text = QTextEdit()
        self.layout.addWidget(self.malzeme_text)

        self.btn_tarif_ara = QPushButton("Tarif Ara")
        self.btn_tarif_ara.clicked.connect(self.tarif_ara)  # Bu doğru, değiştirme
        self.layout.addWidget(self.btn_tarif_ara)

        self.btn_yeni_tarif = QPushButton("Yeni Tarif")
        self.btn_yeni_tarif.clicked.connect(self.yeni_tarif)  # Bu da doğru
        self.layout.addWidget(self.btn_yeni_tarif)

        self.setLayout(self.layout)

    @staticmethod
    def youtube_video_id_bul(arama_sozcugu):
        try:
            youtube = build(YOUTUBE_API_SERVICE_NAME, YOUTUBE_API_VERSION, developerKey=API_KEY)
            request = youtube.search().list(
                part="snippet",
                maxResults=1,
                q=arama_sozcugu + " yemek tarifi",
                type="video",
                videoDuration="medium"
            )
            response = request.execute()
            items = response.get("items")
            if not items:
                return None
            return items[0]["id"]["videoId"]
        except Exception as e:
            print(f"YouTube API hatası: {e}")
            return None

    @staticmethod
    def kelimeleri_ayir(metin, malzeme_listesi):
        metin = metin.lower().replace(" ", "")
        sonuc = []
        i = 0
        while i < len(metin):
            bulunan = False
            for j in range(len(metin), i, -1):
                parca = metin[i:j]
                if parca in malzeme_listesi:
                    sonuc.append(parca)
                    i = j
                    bulunan = True
                    break
            if not bulunan:
                i += 1
        return sonuc

    def tarif_ara(self):
        kategori = self.kategori_combo.currentText().strip().lower()
        if not kategori:
            QMessageBox.warning(self, "Uyarı", "Lütfen kategori seçiniz.")
            return

        malzemeler_text = self.malzeme_text.toPlainText().strip()
        if not malzemeler_text:
            QMessageBox.warning(self, "Uyarı", "Lütfen en az bir malzeme giriniz.")
            return

        malzeme_listesi = set()
        for detay in self.tarifler.values():
            for m in detay["malzemeler"]:
                malzeme_listesi.add(m.lower())

        parcalar = [m.strip().lower() for m in re.split(r"[,\s]+", malzemeler_text) if m.strip()]

        kullanici_malzemeleri = []
        for p in parcalar:
            if p in malzeme_listesi:
                kullanici_malzemeleri.append(p)
            else:
                ayrilmis = self.kelimeleri_ayir(p, malzeme_listesi)
                kullanici_malzemeleri.extend(ayrilmis)

        kullanici_malzemeleri = list(dict.fromkeys(kullanici_malzemeleri))

        uygun = uygun_tarifleri_bul(kullanici_malzemeleri, self.tarifler, kategori)

        self.sonuc_text.clear()
        if not uygun:
            self.sonuc_text.setPlainText("Üzgünüz, uygun tarif bulunamadı.")
            self.video_view.setHtml("<h3>Video bulunamadı</h3>")
        else:
            isim, detay = next(iter(uygun.items()))
            metin = (f"🍲 {isim.capitalize()}\n"
                     f"Kategori: {detay['kategori']}\n"
                     f"✅ Uyum Oranı: %{detay['uyum_orani']}\n"
                     f"🟢 Ortak Malzemeler: {', '.join(detay['ortak_malzemeler'])}\n"
                     f"🔴 Eksik Malzemeler: {', '.join(detay['eksik'])}\n"
                     f"📖 Tarif: {detay['tarif']}\n")
            self.sonuc_text.setPlainText(metin)

            video_id = self.youtube_video_id_bul(isim)
            if video_id:
                url = QUrl(f"https://www.youtube.com/embed/{video_id}?autoplay=1")
                self.video_view.load(url)
            else:
                self.video_view.setHtml("<h3>Video bulunamadı</h3>")

    def yeni_tarif(self):
        cevap = QMessageBox.question(self, "Yeni Tarif", "Yeni bir tarif öğrenmek ister misiniz?",
                                     QMessageBox.Yes | QMessageBox.No)
        if cevap == QMessageBox.Yes:
            self.malzeme_text.clear()
            self.kategori_combo.setCurrentIndex(0)
            self.sonuc_text.clear()
            self.video_view.setHtml("")
        else:
            self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = TarifBulucu()
    pencere.show()
    sys.exit(app.exec_())
