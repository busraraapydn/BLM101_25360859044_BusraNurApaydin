# Bu dosya ASCII dönüşümü ve Sezar şifreleme fonksiyonlarını içerir


def ascii_tablosu_goster(metin):
    # Girilen metindeki her karakterin onluk ve 8-bit ikilik karşılığını yazar
    print("\nKarakter | Onluk | 8-Bit İkilik")
    print("-" * 35)

    for karakter in metin:
        # Karakterin ASCII sayısal değerini buluyoruz
        ascii_degeri = ord(karakter)

        # Sayıyı ikilik tabana çevirip başındaki '0b' kısmını atıyoruz
        ikilik = bin(ascii_degeri)[2:]
        # Eksik kalan sol basamakları 0 ile 8 bite tamamlıyoruz
        while len(ikilik) < 8:
            ikilik = "0" + ikilik

        # Boşluk görünür olsun diye ekranda 'BOSLUK' yazdırıyoruz
        if karakter == " ":
            gosterilecek = "BOSLUK"
        else:
            gosterilecek = karakter

        print(gosterilecek, "|", ascii_degeri, "|", ikilik)


def metni_sifrele(metin, anahtar):
    # Metindeki harfleri anahtar kadar kaydırır, diğer karakterleri korur
    sifreli = ""
    # Anahtarı 26'ya göre mod alarak büyük sayılarda da taşmayı önlüyoruz
    kaydirma = anahtar % 26

    for karakter in metin:
        if "A" <= karakter <= "Z":
            # Büyük harf ise 0-25 aralığına çekip kaydırıyoruz
            sira = ord(karakter) - ord("A")
            yeni_sira = (sira + kaydirma) % 26
            yeni_harf = chr(ord("A") + yeni_sira)
            sifreli = sifreli + yeni_harf
        elif "a" <= karakter <= "z":
            # Küçük harf ise 0-25 aralığına çekip kaydırıyoruz
            sira = ord(karakter) - ord("a")
            yeni_sira = (sira + kaydirma) % 26
            yeni_harf = chr(ord("a") + yeni_sira)
            sifreli = sifreli + yeni_harf
        else:
            # Boşluk, rakam ve noktalama işaretlerini değiştirmeden ekliyoruz
            sifreli = sifreli + karakter

    return sifreli


def sifreyi_coz(sifreli_metin, anahtar):
    # Şifreli metni geri çözmek için anahtar kadar geri kaydırıyoruz
    cozulmus = ""
    kaydirma = anahtar % 26

    for karakter in sifreli_metin:
        if "A" <= karakter <= "Z":
            sira = ord(karakter) - ord("A")
            # Geri kaydırmada negatif çıkmasın diye +26 ekleyip %26 alıyoruz
            yeni_sira = (sira - kaydirma + 26) % 26
            yeni_harf = chr(ord("A") + yeni_sira)
            cozulmus = cozulmus + yeni_harf
        elif "a" <= karakter <= "z":
            sira = ord(karakter) - ord("a")
            yeni_sira = (sira - kaydirma + 26) % 26
            yeni_harf = chr(ord("a") + yeni_sira)
            cozulmus = cozulmus + yeni_harf
        else:
            # Boşluk ve noktalama işaretleri aynen kalır
            cozulmus = cozulmus + karakter

    return cozulmus
