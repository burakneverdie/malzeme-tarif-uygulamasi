# 🍽️ Malzemeye Göre Tarif Bulucu

Bu proje, elinizdeki malzemelere göre yemek tariflerini bulmanızı sağlayan bir Python uygulamasıdır.  
Hem **PyQt5 tabanlı GUI arayüzü** hem de **terminal üzerinden çalışan versiyonu** mevcuttur.  
YouTube API entegrasyonu ile tariflerin video içeriklerini de görüntüleyebilirsiniz.
Not:Bu proje deneysel amaçlı olarak API Key kullanarak veri çekmek için örnek bir proje olarak tasarlanmıştır.
⚠️API anahtarınızı yalnızca test amaçlı kullanın ve aşırı istek göndermekten kaçının.

---

## **Özellikler**

- Malzemelere göre uygun tarifleri bulma
- Tarifleri kategoriye göre filtreleme
- GUI arayüzü ile kolay kullanım
- Terminal versiyonu ile hızlı kullanım
- YouTube API ile güncel tarif videolarını arayüz içerisinde görüntüleme

---

## **Kurulum**

1. Python 3.8+ kurulu olmalıdır.  
2. Gerekli kütüphaneleri yükleyin:

```bash
pip install PyQt5 PyQtWebEngine google-api-python-client
```

3. **YouTube API Key almak için adımlar:**

   - [Google Cloud Console](https://console.cloud.google.com/) sitesine gidin ve Google hesabınızla giriş yapın.
   - Yeni bir proje oluşturun (veya mevcut projeyi seçin).
   - Sol menüden **APIs & Services → Library** sekmesine gidin.
   - **YouTube Data API v3**’ü bulun ve **Enable** (Etkinleştir) butonuna tıklayın.
   - Sol menüden **APIs & Services → Credentials** sekmesine gidin.
   - **Create Credentials → API Key** seçeneğini tıklayın.
   - Oluşan API Key’i kopyalayın ve `arayüz.py` dosyasında `API_KEY` değişkeninin yerine yapıştırın:

```python
API_KEY = "BURAYA_KENDI_API_KEYINIZI_YAPISTIRIN"
```

4. Artık uygulamayı çalıştırabilirsiniz.

---

## **Kullanım**

### GUI versiyonu

```bash
python arayüz.py
```

- Kategori seçin  
- Elinizdeki malzemeleri girin  
- “Tarif Ara” butonuna tıklayın  
- Uygun tarif ve video görüntülenecektir  

### Terminal versiyonu

```bash
python main.py
```

- Kategori seçin  
- Elinizdeki malzemeleri virgülle ayırarak girin  
- Program size uygun tarifleri ve uyum oranlarını gösterecektir  

---

## **Dosya Yapısı**

```
malzeme_tarif_uygulamasi/
│
├─ arayüz.py           # PyQt5 GUI arayüzü
├─ main.py             # Terminal versiyonu
├─ tarif_filtresi.py   # Malzemelere göre tarifleri filtreleyen fonksiyonlar
├─ tarif_veritabani.py # Tarifleri yükleyen veri tabanı fonksiyonu
├─ ornek_tarifler.json # Örnek tarif verileri
└─ .gitignore          # Gereksiz dosyaların GitHub'a yüklenmesini engeller
```
