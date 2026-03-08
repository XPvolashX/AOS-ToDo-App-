import os

# Verilerin kaydedileceği dosya adı
DOSYA_ADI = "gorevler.txt"

def dosyadan_oku():
    """Program başladığında metin dosyasındaki görevleri okur ve bir liste döndürür."""
    gorevler = []
    try:
        # Dosyayı okuma modunda utf-8 kodlamasıyla açıyoruz
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            for satir in dosya:
                # Satır sonundaki boşlukları/yeni satır karakterlerini temizliyoruz
                gorevler.append(satir.strip())
    except FileNotFoundError:
        # Dosya yoksa sorun değil, program ilk kez çalışıyordur
        pass
    except Exception as e:
        print(f"Dosya okunurken beklenmeyen bir hata oluştu: {e}")
    return gorevler

def dosyaya_kaydet(gorevler):
    """Görevler listesindeki verileri metin dosyasına utf-8 formatında kaydeder."""
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            for gorev in gorevler:
                dosya.write(gorev + "\n")
    except Exception as e:
        print(f"Dosya kaydedilirken bir hata oluştu: {e}")

def gorevleri_listele(gorevler):
    """Mevcut görevleri numaralandırarak ekrana yazdırır."""
    print("\n--- Görev Listesi ---")
    if not gorevler:
        print("Şu anda kayıtlı hiçbir görev bulunmamaktadır.")
    else:
        for indeks, gorev in enumerate(gorevler, start=1):
            print(f"{indeks}. {gorev}")
    print("---------------------\n")

def gorev_ekle(gorevler):
    """Kullanıcıdan yeni bir görev alır, listeye ekler ve dosyaya kaydeder."""
    yeni_gorev = input("Eklenecek yeni görevi yazın: ").strip()
    
    if yeni_gorev == "":
        print("Hata: Görev metni boş bırakılamaz!")
    else:
        gorevler.append(yeni_gorev)
        dosyaya_kaydet(gorevler)
        print("Görev başarıyla eklendi.")

def gorev_sil(gorevler):
    """Kullanıcıdan numara alarak ilgili görevi siler ve dosyayı günceller."""
    gorevleri_listele(gorevler)
    
    if not gorevler:
        return # Liste boşsa silme işlemine devam etme
        
    try:
        secim = input("Silmek istediğiniz görevin numarasını girin: ")
        gorev_no = int(secim)
        
        # Girilen numaranın geçerli bir indeks olup olmadığını kontrol ediyoruz
        if 1 <= gorev_no <= len(gorevler):
            silinen_gorev = gorevler.pop(gorev_no - 1)
            dosyaya_kaydet(gorevler)
            print(f"'{silinen_gorev}' başarıyla silindi.")
        else:
            print("Hata: Geçersiz bir görev numarası girdiniz.")
            
    except ValueError:
        print("Hata: Lütfen sadece sayı giriniz (Örn: 1, 2, 3)!")

def gorev_duzenle(gorevler):
    """Kullanıcıdan numara alarak ilgili görevi günceller ve dosyaya kaydeder."""
    gorevleri_listele(gorevler)
    
    if not gorevler:
        return # Liste boşsa düzenleme işlemine devam etme
        
    try:
        secim = input("Düzenlemek istediğiniz görevin numarasını girin: ")
        gorev_no = int(secim)
        
        if 1 <= gorev_no <= len(gorevler):
            yeni_metin = input("Yeni görev metnini girin: ").strip()
            
            if yeni_metin == "":
                print("Hata: Görev metni boş bırakılamaz. Düzenleme iptal edildi.")
            else:
                eski_gorev = gorevler[gorev_no - 1]
                gorevler[gorev_no - 1] = yeni_metin
                dosyaya_kaydet(gorevler)
                print(f"Görev güncellendi: '{eski_gorev}' -> '{yeni_metin}'")
        else:
            print("Hata: Geçersiz bir görev numarası girdiniz.")
            
    except ValueError:
        print("Hata: Lütfen sadece sayı giriniz (Örn: 1, 2, 3)!")

def ana_menu():
    """Programın ana akışını ve menü arayüzünü yöneten ana fonksiyon."""
    # Program başladığında dosyadan mevcut görevleri okuyoruz
    gorevler = dosyadan_oku()
    
    while True:
        print("\n=== YAPILACAKLAR LİSTESİ UYGULAMASI ===")
        print("1. Görevleri Listele")
        print("2. Yeni Görev Ekle")
        print("3. Görev Düzenle")
        print("4. Görev Sil")
        print("5. Çıkış")
        print("=======================================")
        
        secim = input("Lütfen yapmak istediğiniz işlemi seçin (1-5): ").strip()
        
        if secim == '1':
            gorevleri_listele(gorevler)
        elif secim == '2':
            gorev_ekle(gorevler)
        elif secim == '3':
            gorev_duzenle(gorevler)
        elif secim == '4':
            gorev_sil(gorevler)
        elif secim == '5':
            print("Çıkış yapılıyor. İyi günler!")
            break
        else:
            print("Hata: Geçersiz bir seçim yaptınız. Lütfen 1 ile 5 arasında bir numara girin.")

# Programın doğrudan çalıştırıldığından emin oluyoruz
if __name__ == "__main__":
    ana_menu()