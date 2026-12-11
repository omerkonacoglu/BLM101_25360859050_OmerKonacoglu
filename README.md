# Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü

## Öğrenci Bilgileri

| Bilgi | Değer |
|---|---|
| Ad Soyad | Ömer Konaçoğlu |
| Öğrenci Numarası | 25360859050 |
| Kurum | Bursa Teknik Üniversitesi, Bilgisayar Mühendisliği |
| Ders | BLM101 Bilgisayar Mühendisliğine Giriş |

## Proje Konusu

**1. Proje: Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)**
Proje adı: *Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü*

Ders kitabı referansı: J. Glenn Brookshear, *Computer Science: An Overview*, Chapter 2 (2.1 Computer Architecture – Gates and Circuits).

## Projenin Amacı

Bu program, Python'ın hazır `+` operatörünü kullanmadan iki adet 4-bit ikilik (binary) sayıyı toplar. Toplama işlemi yalnızca temel mantık kapılarını temsil eden Python fonksiyonlarıyla yapılır. Kapılar önce Yarı Toplayıcıya (Half Adder), sonra Tam Toplayıcıya (Full Adder) dönüştürülür. Dört basamak sağdan sola işlenerek gerçek bir **Ripple-Carry** toplayıcının çalışma mantığı taklit edilir.

## Repo İçeriği

```
BLM101_25360859050_OmerKonacoglu/
├── src/
│   └── full_adder.py     # Python kaynak kodu
├── sunum.pdf             # Konu anlatım sunumu
└── README.md             # Bu dosya
```

## Kurulum ve Çalıştırma

- **Gereken Python sürümü:** Python 3.6 veya üzeri (kodda f-string kullanılmıştır).
- Harici bir kütüphane gerekmez; yalnızca Python'ın standart özellikleri kullanılır.

Çalıştırmak için repo ana dizininde terminali açıp şu komutu girin:

```bash
python src/full_adder.py
```

Bazı sistemlerde komut `python3 src/full_adder.py` şeklindedir.

Program iki adet 4 haneli ikilik sayı ister (örnek: `1011` ve `0110`). Girişin 4 haneli olması ve yalnızca `0` ile `1` rakamlarından oluşması gerekir. Geçersiz girişte program hata mesajı verir ve sayıları yeniden ister.

## Örnek Çalışma

```
Birinci 4-bit ikilik sayi sisteminden sayi giriniz:1011
İkinci 4-bit ikilik sayi sisteminden sayi giriniz:0110


-----4-BIT Toplama Islemi Uygulamasi-----
Basamak 0 (Indeks 3): 1 + 0 (Gelen Elde: 0) -> Toplam: 1, Cikan Elde: 0
Basamak 1 (Indeks 2): 1 + 1 (Gelen Elde: 0) -> Toplam: 0, Cikan Elde: 1
Basamak 2 (Indeks 1): 0 + 1 (Gelen Elde: 1) -> Toplam: 0, Cikan Elde: 1
Basamak 3 (Indeks 0): 1 + 0 (Gelen Elde: 1) -> Toplam: 0, Cikan Elde: 1

--- Sonuç ---
4-Bit Toplam Sonucu : 0001
Nihai Elde (Taşma)  : 1
Taşma Dahil 5-Bit   : 10001
```

Kontrol: `1011` (onluk 11) + `0110` (onluk 6) = `10001` (onluk 17). Sonuç 4 bite sığmadığı için nihai elde (taşma) bitinin 1 olması beklenen durumdur.

## Algoritma ve Kod Mimarisi

Kod dört katmandan oluşur. Her katman bir üsttekinin yapı taşıdır.

```
Katman 1: AND, OR, NOT, XOR  (temel kapı fonksiyonları)
      ↓
Katman 2: half_adder(a, b)
      ↓
Katman 3: full_adder(a, b, cin)
      ↓
Katman 4: Girdi doğrulama + sağdan sola döngü (Ripple-Carry)
```

### Katman 1: Mantık Kapıları

| Fonksiyon | Görevi | Çıkış 1 olma koşulu |
|---|---|---|
| `AND(a, b)` | Ve kapısı | İki giriş de 1 ise |
| `OR(a, b)` | Veya kapısı | Girişlerden en az biri 1 ise |
| `NOT(a)` | Değil kapısı (evirici) | Giriş 0 ise |
| `XOR(a, b)` | Özel veya kapısı | Girişler birbirinden farklıysa |

Her kapı, `if / else` yapısıyla ilgili doğruluk tablosunu uygular. Aritmetik işlem içermez.

### Katman 2: `half_adder(a, b)`

İki biti toplar ve iki değer döndürür: `toplam` ve `elde`.

- `toplam = XOR(a, b)`
- `elde = AND(a, b)`

| A | B | Toplam | Elde |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Half Adder, önceki basamaktan gelen eldeyi alamaz. Bu yüzden çok basamaklı toplamada tek başına yetmez.

### Katman 3: `full_adder(a, b, cin)`

İki biti ve önceki basamaktan gelen eldeyi (`cin`, carry-in) toplar. İki Half Adder ve bir OR kapısıyla kurulur:

1. `s1, c1 = half_adder(a, b)`: A ve B toplanır.
2. `toplam, c2 = half_adder(s1, cin)`: ara toplam ile gelen elde toplanır.
3. `cout = OR(c1, c2)`: iki elde birleştirilerek çıkan elde bulunur.

| A | B | Cin | Toplam | Cout |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

### Katman 4: Girdi Doğrulama ve Ripple-Carry Döngüsü

**Girdi doğrulama:** `while True` döngüsü içinde iki sayı istenir. Her sayının uzunluğu 4 olmalı ve her karakteri `"0"` veya `"1"` olmalıdır. Koşullar sağlanmazsa `onay` değişkeni `False` olur, hata mesajı yazdırılır ve giriş tekrar istenir.

**Toplama döngüsü:**

- `cin` başlangıçta `0` kabul edilir, `sonuc` boş metin olarak başlatılır.
- `for i in range(3, -1, -1)` döngüsü, en sağdaki bitten (indeks 3, en anlamsız bit) en soldaki bite (indeks 0) doğru ilerler.
- Her adımda ilgili bitler tamsayıya çevrilir ve `full_adder(bit1, bit2, cin)` çağrılır.
- Çıkan `toplam` biti `sonuc` metninin soluna eklenir.
- Çıkan `cout` değeri bir sonraki basamağın `cin` değeri olur. Elde bu şekilde basamaktan basamağa aktarılır.
- Döngü bitince son `cin` değeri nihai elde (taşma) bitidir. Değeri 1 ise 5 bitlik tam sonuç da yazdırılır.

## Notlar

- Sayıların toplanması için `+` operatörü kullanılmaz. Toplama yalnızca `XOR`, `AND` ve `OR` fonksiyonlarıyla yapılır.
- Kodda `+` işareti sadece metin birleştirmek için (`str(toplam) + sonuc`) kullanılmıştır. Bu bir aritmetik toplama değildir.
- `NOT` kapısı fonksiyon olarak tanımlıdır ancak toplayıcı devresinde kullanılmaz. Mantık kapıları kümesini tamamlamak için eklenmiştir.
- Sunum dosyası (`sunum.pdf`) bu projenin teorik arka planını anlatır: kapılar, doğruluk tabloları, Half Adder, Full Adder ve Ripple-Carry mimarisi.

## Kaynakça

Brookshear, J. G., *Computer Science: An Overview*, Chapter 2.1 – Gates and Circuits.
