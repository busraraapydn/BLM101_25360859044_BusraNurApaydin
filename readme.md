# BLM101 - ASCII Dönüştürücü ve Sezar Şifreleme Konsolu

## Öğrenci Bilgileri
- **Ad Soyad:** Büşra Nur Apaydın
- **Öğrenci Numarası:** 25360859044
- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
- **Üniversite:** Bursa Teknik Üniversitesi

## Proje Konusu
5. Proje - Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)

## Kurulum ve Çalıştırma
1. Bilgisayarınızda **Python 3.x** sürümünün kurulu olduğundan emin olun.
2. Bu depodaki `kodlar/` klasöründe bulunan `islemler.py` ve `main.py` dosyalarını bilgisayarınıza indirin.
3. Terminali veya Python IDLE'ı açıp `main.py` dosyasını çalıştırın:
   ```bash
   python kodlar/main.py

Proje ve Algoritma Açıklaması
Dosya Yapısı:
kodlar/islemler.py: Karakterlerin ASCII sayısal değerlerini bulma, 8-bit ikilik gösterime çevirme ve Sezar şifreleme/çözme işlemlerini yapan fonksiyonları barındırır.

kodlar/main.py: Kullanıcıya menü sunan, girdileri alan ve islemler.py içindeki fonksiyonları çağırarak sonuçları ekrana yazdıran ana program dosyasıdır.

Çalışma Mantığı ve Fonksiyonlar
ascii_tablosu_goster(metin): Girilen metindeki her karakteri tek tek gezer, ord() fonksiyonu ile onluk ASCII değerini alır, ikilik tabana çevirip başına sıfır ekleyerek 8-bit hale getirir ve tablo halinde ekrana yazdırır. Boşluk karakteri ekranda BOSLUK olarak gösterilir.

metni_sifrele(metin, anahtar): Anahtar değerinin 26 ile modunu alarak kaydırma miktarını belirler. Büyük (A-Z) ve küçük (a-z) harfleri 0-25 aralığına çekip modüler aritmetik (% 26) ile kaydırır ve chr() ile yeni harfe dönüştürür. Boşluk, rakam ve noktalama işaretleri değiştirilmeden korunur.