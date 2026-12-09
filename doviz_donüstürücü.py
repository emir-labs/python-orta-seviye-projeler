# 1 birim para biriminin TL (TRY) karşılığı — örnek sabit kurlar
# İstersen program içindeki "Kur Güncelle" menüsünden anlık değiştirebilirsin.
KURLAR = {
    "TRY": {"ad": "Türk Lirası", "deger": 1.0},
    "USD": {"ad": "ABD Doları", "deger": 51.14},
    "EUR": {"ad": "Euro", "deger": 55.56},
    "GBP": {"ad": "İngiliz Sterlini", "deger": 66.72},
}


def kurlari_goster(kurlar):
    print("\n--- Tanımlı Kurlar (1 Birim = TL) ---")
    for kod, bilgi in kurlar.items():
        print(f"• {kod} ({bilgi['ad']}): {bilgi['deger']:.2f} TRY")


def doviz_cevir(miktar, kaynak, hedef, kurlar):
    # Önce kaynak para birimini ana birim olan TRY'ye çeviriyoruz,
    # sonra hedef para biriminin değerine bölerek çapraz dönüşümü buluyoruz.
    tl_karsiligi = miktar * kurlar[kaynak]["deger"]
    sonuc = tl_karsiligi / kurlar[hedef]["deger"]
    return sonuc


def kur_guncelle(kurlar):
    kurlari_goster(kurlar)
    kod = input("\nGüncellemek istediğiniz para birimi kodu (USD/EUR/GBP): ").strip().upper()

    if kod == "TRY":
        print("⚠️ TRY ana para birimidir, değeri her zaman 1.00 olarak kalır.")
        return

    if kod not in kurlar:
        print(f"⚠️ '{kod}' adında bir para birimi tanımlı değil!")
        return

    try:
        yeni_kur = float(input(f"1 {kod} için yeni TL değerini girin: ").strip().replace(",", "."))
        if yeni_kur <= 0:
            print("⚠️ Kur değeri 0'dan büyük olmalıdır!")
            return

        kurlar[kod]["deger"] = yeni_kur
        print(f"✅ {kod} kuru {yeni_kur:.2f} TRY olarak güncellendi!")
    except ValueError:
        print("⚠️ Hata: Lütfen geçerli bir sayı girin (Örn: 36.45).")


def doviz_cevirici():
    print("💱 Döviz Çevirici Uygulamasına Hoş Geldiniz!")

    while True:
        print("\n" + "=" * 32)
        print("1. Döviz Çevir")
        print("2. Tanımlı Kurları Görüntüle")
        print("3. Kur Güncelle")
        print("4. Çıkış")
        print("=" * 32)

        secim = input("Seçiminiz (1-4): ").strip()

        if secim == "4":
            print("👋 Program kapatılıyor. İyi çalışmalar!")
            break

        elif secim == "1":
            kurlari_goster(KURLAR)
            kaynak = input("\nÇevrilecek para birimi (örn: USD): ").strip().upper()
            hedef = input("Hedef para birimi (örn: EUR): ").strip().upper()

            if kaynak not in KURLAR or hedef not in KURLAR:
                print("⚠️ Geçersiz para birimi kodu! Lütfen listedeki kodlardan birini girin.")
                continue

            if kaynak == hedef:
                print("⚠️ Kaynak ve hedef para birimi aynı olamaz!")
                continue

            try:
                miktar_metin = input(f"Çevrilecek {kaynak} miktarını girin: ").strip().replace(",", ".")
                miktar = float(miktar_metin)

                if miktar <= 0:
                    print("⚠️ Miktar 0'dan büyük olmalıdır!")
                    continue

                sonuc = doviz_cevir(miktar, kaynak, hedef, KURLAR)
                print(f"\n✅ Sonuç: {miktar:,.2f} {kaynak} = {sonuc:,.2f} {hedef}")
            except ValueError:
                print("⚠️ Hata: Lütfen geçerli bir sayı girin (Örn: 100 veya 250.50).")

            input("\nMenüye dönmek için Enter'a basın...")

        elif secim == "2":
            kurlari_goster(KURLAR)
            input("\nMenüye dönmek için Enter'a basın...")

        elif secim == "3":
            kur_guncelle(KURLAR)
            input("\nMenüye dönmek için Enter'a basın...")

        else:
            print("⚠️ Geçersiz seçim! Lütfen 1 ile 4 arasında bir numara girin.")


if __name__ == "__main__":
    doviz_cevirici()
