# Bu dosya kullanıcıdan seçim alır ve islemler modülündeki fonksiyonları çalıştırır
import islemler

secim = ""

while secim != "0":
    print("\n--- ASCII ve Sezar Şifreleme Menüsü ---")
    print("1 - Metnin ASCII Değerlerini Göster")
    print("2 - Metni Şifrele")
    print("3 - Şifreli Metni Çöz")
    print("0 - Çıkış")

    secim = input("Seçiminizi girin: ")

    if secim == "1":
        metin = input("Metni girin: ")
        islemler.ascii_tablosu_goster(metin)

    elif secim == "2":
        metin = input("Şifrelenecek metni girin: ")
        anahtar = int(input("Kaydırma anahtarını girin (örnek 3): "))
        sonuc = islemler.metni_sifrele(metin, anahtar)
        print("Şifreli metin:", sonuc)

    elif secim == "3":
        sifreli_metin = input("Çözülecek metni girin: ")
        anahtar = int(input("Kaydırma anahtarını girin (örnek 3): "))
        sonuc = islemler.sifreyi_coz(sifreli_metin, anahtar)
        print("Çözülmüş metin:", sonuc)

    elif secim == "0":
        print("Program kapatılıyor.")

    else:
        print("Hatalı seçim, lütfen 1, 2, 3 veya 0 girin.")
