# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi

 1. Öğrenci Bilgileri
* **Ad Soyad:** Ömer Konaçoğlu
* **Öğrenci Numarası:** 25360859050
* **Üniversite / Bölüm:** Bursa Teknik Üniversitesi – Bilgisayar Mühendisliği (1. Sınıf)

 2. Proje Konusu ve Amacı
* **Proje Grubu:** 1. Grup – Sayısal Mantık ve Aritmetik Devreler
* **Proje Başlığı:** Sanal Mantık Kapıları ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü
* **Amaç:** Python'ın hazır `+` aritmetik operatörü ve ikilik dönüşüm fonksiyonları kullanılmadan; temel mantık kapıları (`AND`, `OR`, `NOT`, `XOR`) yazılım düzeyinde modellenerek donanımdaki 4-bitlik **Ripple-Carry Adder** (elde aktarımlı toplayıcı) devresinin çalışma mantığını simüle etmektir.

 3. Depo (Repository) Yapısı

BLM101_25360859050_OmerKonacoglu/
├── src/
│   └── full_adder.py   # Sanal mantık kapıları ve 4-bit tam toplayıcı simülatör kodu
├── sunum.pdf           # Teorik altyapı ve devre mimarisi sunumu
└── README.md           # Proje dokümantasyonu

4. Kurulum ve Çalıştırma
Gereksinimler: Python 3.x (Python 3.14 sürümü üzerinde geliştirilmiş ve test edilmiştir. Standart kütüphane dışında harici bir paket gerektirmez.)

Çalıştırma Adımları:

Depoyu bilgisayarınıza indirin veya klonlayın:

Bash
git clone [https://github.com/omerkonacoglu/BLM101_25360859050_OmerKonacoglu.git](https://github.com/omerkonacoglu/BLM101_25360859050_OmerKonacoglu.git)
cd BLM101_25360859050_OmerKonacoglu
Ana dizindeyken terminali açıp programı çalıştırın:

Bash
python src/full_adder.py

5. Proje Mimarisi ve Algoritma Açıklaması
Simülatör, donanımdaki soyutlama katmanlarına uygun olarak 4 aşamalı modüler bir yapıda tasarlanmıştır:

A. Temel Mantık Kapıları
AND(a, b): İki giriş biti de 1 olduğunda 1, diğer tüm durumlarda 0 döndürür. Yarı toplayıcıda elde bitini hesaplamak için kullanılır.

OR(a, b): Girişlerden en az biri 1 olduğunda 1 döndürür. Tam toplayıcıda iki ara eldeden birinin aktif olup olmadığını belirler.

NOT(a): Tek girişli evirici kapıdır; 0 girişini 1'e, 1 girişini 0'a dönüştürür.

XOR(a, b): Giriş bitleri birbirinden farklıysa 1, aynıysa 0 üretir. İkilik toplamada basamak toplamını (Sum) verir.

B. Toplayıcı Devre Fonksiyonları
half_adder(a, b): İki tek bitlik sayıyı toplar. toplam = XOR(a, b) ve elde = AND(a, b) işlemlerini yaparak (toplam, elde) ikilisini döndürür. Önceki basamaktan gelen eldeyi hesaba katmadığı için tek başına çok bitli toplama yapamaz.

full_adder(a, b, cin): İki giriş bitine (a, b) ek olarak sağ basamaktan gelen eldeyi (cin) toplar. İçerisinde iki adet half_adder ve bir adet OR kapısı barındırır:

İlk half_adder(a, b) ile ara toplam (s1) ve ilk elde (c1) bulunur.

İkinci half_adder(s1, cin) ile nihai basamak toplamı (toplam) ve ikinci elde (c2) elde edilir.

cout = OR(c1, c2) işlemi ile bir sonraki sol basamağa aktarılacak çıkış eldesi hesaplanır.

C. Girdi Doğrulama ve 4-Bit Ripple-Carry Döngüsü
Girdi Kontrolü: Kullanıcıdan alınan sayi1 ve sayi2 değerlerinin baştaki sıfırlarını kaybetmemek için veriler metin (str) olarak okunur. while True döngüsü ve onay bayrağı ile girdilerin tam 4 haneli olduğu ve yalnızca '0' ile '1' karakterlerinden oluştuğu denetlenir.

Sağdan Sola İşlem (range(3, -1, -1)): İkilik toplama en anlamsız bitten (LSB, indeks 3) en anlamlı bite (MSB, indeks 0) doğru ilerler. Başlangıçta cin = 0 atanır; her adımda hesaplanan cout değeri bir sonraki basamağın cin girişine aktarılır.

Taşma (Overflow) Kontrolü: En soldaki 3. basamaktan sonra cin == 1 kalırsa 4-bitlik sınır aşılmış demektir ve sonuç 5-bitlik taşma dahil haliyle de ekrana yazdırılır.

6. Örnek Çalışma Çıktısı
Girdi olarak 1011 (onluk 11) ve 0110 (onluk 6) verildiğinde konsol çıktısı aşağıdaki gibidir:

Plaintext
Birinci 4-bit ikilik sayi sisteminden sayi giriniz:1011
İkinci 4-bit ikilik sayi sisteminden sayi giriniz:0110


-----4-BIT Toplama Islemi Uygulamasi-----
Basamak 0 (İndeks 3): 1 + 0 (Gelen Elde: 0) -> Toplam: 1, Çıkan Elde: 0
Basamak 1 (İndeks 2): 1 + 1 (Gelen Elde: 0) -> Toplam: 0, Çıkan Elde: 1
Basamak 2 (İndeks 1): 0 + 1 (Gelen Elde: 1) -> Toplam: 0, Çıkan Elde: 1
Basamak 3 (İndeks 0): 1 + 0 (Gelen Elde: 1) -> Toplam: 0, Çıkan Elde: 1

--- Sonuc ---
4-Bit Toplam Sonucu : 0001
Nihai Elde (Taşma)  : 1
Taşma Dahil 5-Bit   : 10001
7. Kaynakça
Brookshear, J. G., & Brylow, D. Computer Science: An Overview (12. Baskı), Chapter 2: Data Manipulation (2.1 Computer Architecture – Gates and Circuits).
