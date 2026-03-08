📝 Gelişmiş Python Görev Yöneticisi (To-Do List)
Bu proje, Python programlama dilini öğrenenler için geliştirilmiş, konsol tabanlı modüler bir görev yönetim uygulamasıdır. Kullanıcıların günlük görevlerini eklemesine, takip etmesine, önceliklendirmesine ve dosyaya kaydederek verilerini kalıcı hale getirmesine olanak tanır.

✨ Özellikler
Görev Yönetimi: Yeni görev ekleme, mevcut görevleri listeleme ve silme.

Durum Takibi: Görevleri "Tamamlandı" [X] veya "Tamamlanmadı" [ ] olarak işaretleyebilme.

Öncelik Seviyeleri: Görevlere Yüksek, Normal veya Düşük öncelik atayabilme.

Son Tarih (Deadline): Görevler için bitiş tarihi belirleyebilme.

Gelişmiş Sıralama: Görevleri son tarihe, öncelik seviyesine veya tamamlanma durumuna göre sıralayabilme.

Kalıcı Veri Depolama: Tüm görevlerin gorevler_gelismis.txt adlı bir metin dosyasına utf-8 formatında kaydedilmesi (program kapatılıp açıldığında veriler kaybolmaz).

Hata Kontrolü: Yanlış girişlere karşı (harf yerine sayı girilmesi vb.) try-except blokları ile güvenli çalışma.

🚀 Nasıl Çalıştırılır?
Projenin çalışması için bilgisayarınızda Python 3.x yüklü olmalıdır.

Proje dosyalarını bilgisayarınıza indirin.

Terminali (veya Komut İstemini) açın.

Proje dosyasının bulunduğu dizine (klasöre) gidin:

Bash
cd projenin_bulundugu_klasor_yolu
Aşağıdaki komutu çalıştırarak uygulamayı başlatın:

Bash
python gorev_yoneticisi.py
🛠️ Kullanılan Teknolojiler ve Öğrenme Hedefleri
Bu proje, aşağıdaki Python konseptlerini pekiştirmek amacıyla tasarlanmıştır:

Temel Veri Yapıları: Listeler ve Sözlükler (Dictionaries) kullanımı.

Kontrol Yapıları: if-else koşul ifadeleri ve while / for döngüleri.

Modülerlik: Programın işlevlerini ayrı fonksiyonlar (def) halinde bölme.

Dosya İşlemleri (File I/O): Metin dosyalarından veri okuma (r), verileri formatlayarak yazma (w) ve split()/join() metotları.

Hata Yönetimi: Beklenmeyen kullanıcı girişlerini try-except blokları ile yakalama.

Sıralama Algoritmaları: Python'ın gömülü sort() metodu ve lambda fonksiyonları ile özel sıralama kuralları oluşturma.

📋 Menü Kullanımı
Program çalıştığında karşınıza aşağıdaki gibi bir arayüz çıkar:

Plaintext
=== GELİŞMİŞ GÖREV YÖNETİCİSİ ===
1. Görevleri Listele
2. Yeni Görev Ekle
3. Görev Sil
4. Görevi Tamamlandı/Tamamlanmadı İşaretle
5. Görevleri Sırala
6. Çıkış
=================================
İşlem seçin (1-6): 
Yapmak istediğiniz işlemin numarasını girerek enter tuşuna basmanız yeterlidir.
