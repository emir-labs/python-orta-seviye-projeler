import math

# --- İŞLEM FONKSİYONLARI (Modüller) ---
def topla(a, b):
    return a + b

def cikar(a, b):
    return a - b

def carp(a, b):
    return a * b

def bol(a, b):
    if b == 0:
        return "Hata: Bir sayı 0'a bölünemez!"
    return a / b

def us_al(taban, us):
    return math.pow(taban, us)

def karekok_al(a):
    if a < 0:
        return "Hata: Negatif sayının reel karekökü olmaz!"
    return math.sqrt(a)

# --- ANA PROGRAM ---
def hesap_makinesi():
    print("🚀 Gelişmiş Hesap Makinesine Hoş Geldiniz!")
    
    while True:
        print("\n" + "="*30)
        print("1. Toplama")
        print("2. Çıkarma")
        print("3. Çarpma")
        print("4. Bölme")
        print("5. Üs Alma")
        print("6. Karekök Bulma")
        print("7. Çıkış")
        print("="*30)
        
        secim = input("Lütfen bir işlem seçin (1-7): ").strip()
        
        if secim == '7':
            print("👋 Hesap makinesi kapatılıyor. İyi çalışmalar!")
            break
            
        if secim not in ['1', '2', '3', '4', '5', '6']:
            print("⚠️ Geçersiz seçim! Lütfen menüdeki numaralardan birini girin.")
            continue
            
        # Kullanıcının harf girmesine karşı hata ayıklama (try-except)
        try:
            # 6. işlem (Karekök) için sadece tek sayı yeterlidir
            if secim == '6':
                sayi = float(input("Karekökü alınacak sayıyı girin: "))
                sonuc = karekok_al(sayi)
                print(f"\nSonuç: √{sayi} = {sonuc}")
                input("\nDevam etmek için Enter'a basın...")
                
            # Diğer tüm işlemler (1, 2, 3, 4, 5) için iki sayı gerekir
            else:
                sayi1 = float(input("Birinci sayıyı girin: "))
                sayi2 = float(input("İkinci sayıyı girin: "))
                
                if secim == '1':
                    print(f"\nSonuç: {sayi1} + {sayi2} = {topla(sayi1, sayi2)}")
                elif secim == '2':
                    print(f"\nSonuç: {sayi1} - {sayi2} = {cikar(sayi1, sayi2)}")
                elif secim == '3':
                    print(f"\nSonuç: {sayi1} * {sayi2} = {carp(sayi1, sayi2)}")
                elif secim == '4':
                    print(f"\nSonuç: {sayi1} / {sayi2} = {bol(sayi1, sayi2)}")
                elif secim == '5':
                    print(f"\nSonuç: {sayi1} ^ {sayi2} = {us_al(sayi1, sayi2)}")
                
                input("\nDevam etmek için Enter'a basın...")
                
        except ValueError:
            print("⚠️ Hata: Lütfen harf veya sembol değil, geçerli bir sayı girin (Örn: 5 veya 3.14)")

if __name__ == "__main__":
    hesap_makinesi()
