from datetime import datetime

DOSYA_ADI = "gunluk.txt"


def not_ekle():
    yeni_not = input("\nEklemek istediğiniz notu yazın: ").strip()
    if not yeni_not:
        print("⚠️ Boş bir not kaydedilemez!")
        return

    tarih_saat = datetime.now().strftime("%d.%m.%Y %H:%M")
    kayit = f"[{tarih_saat}] {yeni_not}\n"

    # "a" (append) modu mevcut notları silmeden dosyanın en sonuna ekleme yapar
    with open(DOSYA_ADI, "a", encoding="utf-8") as dosya:
        dosya.write(kayit)

    print("✅ Notunuz başarıyla kaydedildi!")


def notlari_getir():
    try:
        # "r" (read) modu dosyayı sadece okuma amaçlı açar
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            # Satır sonundaki \n karakterlerini temizleyip boş olmayan satırları alıyoruz
            return [satir.strip() for satir in dosya if satir.strip()]
    except FileNotFoundError:
        return []


def notlari_goruntule():
    notlar = notlari_getir()
    print("\n--- Kayıtlı Notlarınız ---")

    if not notlar:
        print("📝 Henüz kayıtlı bir not yok.")
        return

    for i, icerik in enumerate(notlar, 1):
        print(f"{i}. {icerik}")


def notlarda_ara():
    notlar = notlari_getir()
    if not notlar:
        print("\n📝 Aranacak kayıtlı not bulunamadı.")
        return

    aranan = input("\nAramak istediğiniz kelimeyi yazın: ").strip().lower()
    if not aranan:
        print("⚠️ Arama yapmak için bir kelime girmelisiniz.")
        return

    eslesenler = [icerik for icerik in notlar if aranan in icerik.lower()]

    print(f"\n--- '{aranan}' İçin Arama Sonuçları ---")
    if not eslesenler:
        print("🔍 Eşleşen bir not bulunamadı.")
    else:
        for i, icerik in enumerate(eslesenler, 1):
            print(f"{i}. {icerik}")


def not_sil():
    notlar = notlari_getir()
    if not notlar:
        print("\n⚠️ Silinecek kayıtlı not yok!")
        return

    print("\n--- Not Sil ---")
    for i, icerik in enumerate(notlar, 1):
        print(f"{i}. {icerik}")

    try:
        secilen_no = int(input("\nSilmek istediğiniz notun numarası (İptal için 0): ").strip())
        if secilen_no == 0:
            print("İşlem iptal edildi.")
            return

        if 1 <= secilen_no <= len(notlar):
            silinen = notlar.pop(secilen_no - 1)

            # "w" (write) modu dosyayı sıfırdan açıp kalan güncel listeyi yazar
            with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
                for icerik in notlar:
                    dosya.write(icerik + "\n")

            print(f"🗑️ Silindi: {silinen}")
        else:
            print("⚠️ Listede böyle bir numara yok!")
    except ValueError:
        print("⚠️ Lütfen sadece numara girin!")


def not_defteri():
    print("📓 Terminal Günlük / Not Defterine Hoş Geldiniz!")

    while True:
        print("\n" + "=" * 34)
        print("1. Yeni Not Ekle")
        print("2. Tüm Notları Görüntüle")
        print("3. Notlarda Ara")
        print("4. Not Sil")
        print("5. Çıkış")
        print("=" * 34)

        secim = input("Seçiminiz (1-5): ").strip()

        if secim == "5":
            print("👋 Not defteri kapatılıyor. Görüşmek üzere!")
            break
        elif secim == "1":
            not_ekle()
            input("\nMenüye dönmek için Enter'a basın...")
        elif secim == "2":
            notlari_goruntule()
            input("\nMenüye dönmek için Enter'a basın...")
        elif secim == "3":
            notlarda_ara()
            input("\nMenüye dönmek için Enter'a basın...")
        elif secim == "4":
            not_sil()
            input("\nMenüye dönmek için Enter'a basın...")
        else:
            print("⚠️ Geçersiz seçim! Lütfen 1 ile 5 arasında bir numara girin.")


if __name__ == "__main__":
    not_defteri()
