def AND(a,b):             # Bu fonksiyon AND kapisini simule eder. AND kapisi her iki girişin de 1 olduğunda 1 cikarir, aksi takdirde 0 cikarir.
    if a==1 and b==1:
        return 1
    else:
        return 0
    
def OR(a,b):              # Bu fonksiyon OR kapisini simule eder. OR kapisi her iki girişten en az biri 1 olduğunda 1 cikarir, aksi takdirde 0 cikarir.
    if a==1 or b==1:
        return 1
    else:
        return 0
    
def NOT(a):               # Bu fonksiyon NOT kapisini simule eder. NOT kapisina girilen girisi 0 sa 1 e, 1 se 0 a dondurur.
    if a==0:
        return 1
    else:
        return 0 
    
def XOR(a,b):             # Bu fonksiyon XOR kapisini simule eder. XOR kapisina girilen girisler ikiside ayniysa 0 ı, ikisi farkliysa 1 i cikarir.
    if a == b:
        return 0
    else:
        return 1
    
def half_adder(a,b):      # Iki biti toplar.Elde ve toplam bitine dondurur.
    toplam = XOR(a,b)
    elde = AND(a,b)
    return toplam,elde

def full_adder(a,b,cin):  # Iki bit ve onceki basamaktan gelen eldeyi toplar. (cin=carry in)
    s1 , c1 = half_adder(a,b)
    toplam, c2 = half_adder(s1,cin)
    cout = OR(c1,c2)
    return toplam,cout

# Kullanicidan gecerli iki adet sayi almak icin gereken kodlar:
while True:
    sayi1 = input("Birinci 4-bit ikilik sayi sisteminden sayi giriniz:")
    sayi2 = input("İkinci 4-bit ikilik sayi sisteminden sayi giriniz:")
#Girilen degerlerin 0 ve 1 lerden olusup olusmadigini kontrol etmeliyiz. 4 haneli olup olmadigi hemde.
    onay = True
    if len(sayi1) != 4 or len(sayi2) != 4:
            onay =False
    else:
            for bit in sayi1:
                if bit != "0" and bit !="1":
                    onay=False
            for bit in sayi2:
                 if bit != "0" and bit !="1":
                    onay=False
    if onay:
            break
    else:
            print("Hatali giris! Lutfen sadece 4 haneli ve 0,1lerden olusan sayi giriniz!\n")
#Rastgele sayi vermesin diye cin'e 0 verdim. sonuc'u da bos baslattik.
cin=0
sonuc=""
print("\n\n-----4-BIT Toplama Islemi Uygulamasi-----")
# En sagdaki bitten (indeks 3) en soldaki bite (indeks 0) dogru dongu
for i in range(3, -1, -1):
    bit1 = int(sayi1[i])
    bit2 = int(sayi2[i])
    # Tam toplayıcı fonksiyonu ile o basamagin toplamini ve yeni eldeyi hesaplayalim

    toplam, cout = full_adder(bit1, bit2, cin)

    # Her adimdaki basamak islemini konsola yazdir
    print(f"Basamak {3 - i} (Indeks {i}): {bit1} + {bit2} (Gelen Elde: {cin}) -> Toplam: {toplam}, Cikan Elde: {cout}")

    # Bulunan toplam bitini sonucun soluna ekle ve eldeyi bir sonraki basamaga aktar
    sonuc = str(toplam) + sonuc
    cin = cout

    #4-bitlik sonucu ve varsa taşma (overflow) bitini ekrana yazdır
print("\n--- Sonuç ---")
print(f"4-Bit Toplam Sonucu : {sonuc}")
print(f"Nihai Elde (Taşma)  : {cin}")
if cin == 1:
    print(f"Taşma Dahil 5-Bit   : {cin}{sonuc}")
