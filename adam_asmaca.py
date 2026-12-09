import random

# Hata sayısına göre çizilecek Adam Asmaca aşamaları (0'dan 6'ya toplam 7 aşama)
ASAMALAR = [
    r"""
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |   /
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |   / \
       |
    --------
    """
]

KELIMELER = [
    "python", "algoritma", "bilgisayar", "klavye", "yazılım",
    "değişken", "fonksiyon", "veritabanı", "sunucu", "internet"
]


def turkce_kucult(metin):
    # Python'ın standart .lower() metodu büyük 'I' ve 'İ' harflerinde sorun çıkarır.
    # Önce bunları Türkçe kuralına göre düzeltip sonra küçültüyoruz.
    return metin.replace("I", "ı").replace("İ", "i").lower()


def oyunu_baslat():
    gizli_kelime = random.choice(KELIMELER)
    gorunen_kelime = ["_"] * len(gizli_kelime)
    kalan_can = len(ASAMALAR) - 1  # 6 can hakkı
    tahmin_edilenler = []

    print("\n🎯 Adam Asmaca Oyununa Hoş Geldiniz!")

    while kalan_can > 0 and "_" in gorunen_kelime:
        yapilan_hata = (len(ASAMALAR) - 1) - kalan_can
        print(ASAMALAR[yapilan_hata])
        print("Kelime: " + " ".join(gorunen_kelime))
        print(f"Kalan Can: {kalan_can}")

        if tahmin_edilenler:
            print("Denenen Harfler: " + ", ".join(tahmin_edilenler))

        tahmin = turkce_kucult(input("\nBir harf tahmin edin: ").strip())

        # Geçerlilik kontrolleri
        if len(tahmin) != 1 or not tahmin.isalpha():
            print("⚠️ Lütfen sadece tek bir harf girin!")
            continue

        if tahmin in tahmin_edilenler:
            print(f"⚠️ '{tahmin}' harfini zaten denediniz, başka bir harf seçin.")
            continue

        tahmin_edilenler.append(tahmin)

        # Harf kontrolü ve boşlukları doldurma
        if tahmin in gizli_kelime:
            for i, harf in enumerate(gizli_kelime):
                if harf == tahmin:
                    gorunen_kelime[i] = tahmin
            print(f"✅ Süper! '{tahmin}' harfi kelimede var.")
        else:
            kalan_can -= 1
            print(f"❌ Maalesef '{tahmin}' harfi kelimede yok.")

    # Oyun sonu kontrolü
    if "_" not in gorunen_kelime:
        print("\n🎉 TEBRİKLER! Kelimeyi doğru bildiniz:", gizli_kelime.upper())
    else:
        print(ASAMALAR[-1])
        print(f"💀 Canınız kalmadı! Doğru kelime: {gizli_kelime.upper()}")


def adam_asmaca():
    while True:
        oyunu_baslat()
        tekrar = turkce_kucult(input("\nTekrar oynamak ister misiniz? (e/h): ").strip())
        if tekrar != "e":
            print("👋 Oynadığınız için teşekkürler!")
            break


if __name__ == "__main__":
    adam_asmaca()
