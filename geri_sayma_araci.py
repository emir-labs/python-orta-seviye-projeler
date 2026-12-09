import time


def sureyi_formatla(toplam_saniye):
    # divmod(a, b) bölümü ve kalanı tek seferde döndürür
    saat, kalan = divmod(toplam_saniye, 3600)
    dakika, saniye = divmod(kalan, 60)
    # :02d -> tek haneli sayının başına 0 koyar (örn: 5 -> 05)
    return f"{saat:02d}:{dakika:02d}:{saniye:02d}"


def geri_say(toplam_saniye):
    print("\n⏳ Geri sayım başladı! (Durdurmak için Ctrl+C)\n")
    try:
        while toplam_saniye > 0:
            zaman_metni = sureyi_formatla(toplam_saniye)
            # end="\r" imleci satır başına alır; sayaç aynı satırda güncellenir
            print(f"⏱️  Kalan Süre: {zaman_metni}", end="\r", flush=True)
            time.sleep(1)
            toplam_saniye -= 1

        print("⏱️  Kalan Süre: 00:00:00")
        print("\n🔔 SÜRE DOLDU! Alarm çalıyor! 🔔")
    except KeyboardInterrupt:
        print("\n\n⏹️ Geri sayım kullanıcı tarafından durduruldu.")


def geri_sayim_uygulamasi():
    print("⏱️ Geri Sayım Sayacına Hoş Geldiniz!")

    while True:
        print("\n" + "=" * 32)
        print("1. Saniye olarak süre gir")
        print("2. Dakika ve saniye olarak gir")
        print("3. Çıkış")
        print("=" * 32)

        secim = input("Seçiminiz (1-3): ").strip()

        if secim == "3":
            print("👋 Program kapatılıyor. İyi çalışmalar!")
            break

        if secim not in ["1", "2"]:
            print("⚠️ Geçersiz seçim! Lütfen 1, 2 veya 3 girin.")
            continue

        try:
            if secim == "1":
                toplam_saniye = int(input("Kaç saniye geri sayılsın?: ").strip())
            else:
                dakika_giris = input("Dakika (boş bırakırsanız 0): ").strip()
                saniye_giris = input("Saniye (boş bırakırsanız 0): ").strip()

                dakika = int(dakika_giris) if dakika_giris else 0
                saniye = int(saniye_giris) if saniye_giris else 0

                if dakika < 0 or saniye < 0:
                    print("⚠️ Dakika ve saniye negatif olamaz!")
                    continue

                toplam_saniye = (dakika * 60) + saniye

            if toplam_saniye <= 0:
                print("⚠️ Lütfen 0'dan büyük bir süre girin!")
                continue

            geri_say(toplam_saniye)
            input("\nMenüye dönmek için Enter'a basın...")

        except ValueError:
            print("⚠️ Hata: Lütfen sadece tam sayı girin!")


if __name__ == "__main__":
    geri_sayim_uygulamasi()
