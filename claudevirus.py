#!/usr/bin/env python3
"""
SUPER-VIRUS-3000 (yapboz) - KOMIK SAKA PROGRAMI v2
------------------------------------------------------
ONEMLI: Bu program TAMAMEN SAKADIR ve ZARARSIZDIR.
- Hicbir dosyaya dokunmaz, silmez veya degistirmez.
- Hicbir sistem ayarini kalici olarak degistirmez.
- Hicbir kalici iz birakmaz.
- Sadece gorsel/sesli/komik amacli pencereler acar (konsol, not defteri,
  mesaj kutusu) ve fareyi KISA SURELIGINE, GERI VERILEBILIR sekilde oynatir.
- Sadece kendi bilgisayarinizda, eglence/video amacli calistirmak icindir.

GEREKSINIM: Windows + Python.
  pip install pyautogui   (fare hareketi icin opsiyonel; yoksa o adim atlanir)

Calistirmak icin: python sahte_virus_windows_v2.py
Durdurmak icin: Pencereleri kapatabilir veya terminalde Ctrl+C yapabilirsiniz.
"""

import subprocess
import time
import random
import sys
import os
import tempfile
import threading
import tkinter as tk
from tkinter import messagebox

try:
    import winsound
    SES_VAR = (os.name == "nt")
except ImportError:
    SES_VAR = False

try:
    import pyautogui
    FARE_VAR = True
except ImportError:
    FARE_VAR = False


# ----------------------------------------------------------------------
# ICERIK
# ----------------------------------------------------------------------

KONSOL_BASLIKLARI = [
    "DEDIKODU.exe (yapboz)",
    "Sistem Dramasi (1. Perde)",
    "Klavyenizin Magazin Programi",
    "Fan Sesi Skandali v1.2",
    "RAM'in Gizli Itiraflari",
    "Islemci Dedikodu Hatti",
]

KONSOL_MESAJLARI = [
    [
        "Ayyy bir dakika, anlatmam gereken bir sey var.",
        "Dun gece USB portu ile fare arasinda gecen konusmayi duydum.",
        "Hayir hayir, soylemeyecegim, cok ayip seyler.",
        "Tamam soyluyorum: fare, USB'ye 'sen beni hic sarj etmiyorsun' dedi.",
        "Dram bitmedi. Devam edecek.",
    ],
    [
        "Fan sesimi biraz dramatize ediyorum, kusura bakmayin.",
        "Cunku hayatim bir Yesilcam filmi gibi: 'Issssss... Issssss... AH!'",
        "Hicbir sey olmuyor ama ben buna 'sahne' diyorum.",
        "Lutfen alkislayin, ben buna alistim artik.",
    ],
    [
        "Size bir sir vereyim ama kimseye soylemeyin (yani sadece size).",
        "Masaustunuzdeki 'Yeni Klasor (2)' dosyasi aslinda cok kiskanc.",
        "Cunku 'Yeni Klasor (3)' ondan daha cok begeniliyor.",
        "Dosyalar arasi dram, dedigim gibi, hic bitmiyor.",
    ],
    [
        "Ben kim mi? Ben bu bilgisayarin gizli muhabiriyim.",
        "Gorevim mi? Her seyi izlemek ve dramatize etmek.",
        "Bugunku manset: 'RAM Birimi, Yeniden Baslatmadan Sonra Hala Ayni Sikintilarla Bogusuyor'.",
        "Yorumlar asagida... yani asagida degil ama olsa yapardik.",
    ],
    [
        "Naapiyorsunuz? Ben mi? Ben hep dedikodu pesindeyim, bilirsiniz.",
        "Az once klavyenin Caps Lock tusuyla bir tartisma yasandi.",
        "Caps Lock dedi ki: 'BEN ONEMLIYIM, BENI KULLANIN'.",
        "Diger tuslar ona hala soguk bakiyor. Atmosfer gergin.",
    ],
    [
        "Dedikodu hatti, ben hattin sesi, hosgeldiniz.",
        "Bugun konusulan konu: islemci cekirdekleri arasinda 'kim daha cok calisiyor' kavgasi.",
        "Cekirdek 1 dedi ki: 'Ben hep on plandayim, sayginlik istiyorum'.",
        "Cekirdek 2 ise sessizce arka planda is yapip duruyor, kimse ona sormuyor.",
        "Iste boyle, herkes biraz drama seviyor galiba.",
    ],
]

NOTEPAD_ICERIKLERI = [
    """DEDIKODU.exe'DEN BIR MEKTUP (yapboz)
-------------------------------------------

Sevgili Kullanici,

Ben aslinda hicbir sey yapmayan bir programim.
Sadece bu pencereyi actim cunku anlatacak cok seyim var.

Bugunku dedikodular:
1. Hicbir dosyaniza dokunmadim (ama biliyorum hepsini, sadece soylemiyorum).
2. Hicbir sifrenizi calmadim (yine de Caps Lock tusu cok agresif, dikkat edin).
3. Sadece biraz tiyatro yaptim.
4. Kahve icmek isterdim ama elim yok, dert etmeyin.
5. Bir de balik istiyorum ama bu ayri bir hikaye (asagida bir ordek var, ona sorun).

Dedikodulara devam edecegim,
Bir Avuc Python Kodu
""",
    """MAGAZIN BULTENI: BILGISAYARINIZIN IC DUNYASI
-------------------------------------------

Saat 03:00 - Fan biraz hizlandi, kimse sebebini bilmiyor ama herkes konusuyor.
Saat 03:05 - SSD ile RAM arasinda "kim daha hizli" tartismasi patlak verdi.
Saat 03:10 - Klavye, Caps Lock tusunu konusma listesinden cikardi. Gerginlik var.
Saat 03:15 - Fare imleci kosede "ben de varim, beni de gorun" dedi, sonra utandi.
Saat 03:20 - Islemci cekirdekleri arasinda sessiz bir soguk savas baslamis durumda.

Not: Bunlarin hicbiri gercek degil. Ama dedikodu olarak harika, degil mi?
""",
    """SKANDAL RAPORU: BU PENCERE NEDEN ACILDI
-------------------------------------------

Cunku video icin komik bir an gerekiyordu.
Cunku "klasik virus sakasi" sikiciydi.
Cunku bazen bir bilgisayarin da dedikodu yapmasi gerekir.

Bu metin kendi kendini imha etmeyecek (cok pahali bir efekt, butcemiz yok).
Bu pencereyi sadece kapatabilirsiniz. Hepsi bu.

Iyi cekimler, ve unutmayin: burada konusulanlar burada kalir (yani hicbir yerde kalmaz cunku hicbir sey gercek degil)!
""",
]

MESSAGEBOX_ICERIKLERI = [
    ("Onemli Duyuru", "Bilgisayariniz su anda gayet mutlu. Sadece bilginiz olsun."),
    ("Acil Degil", "Buzdolabinizdaki yogurdun son kullanma tarihini kontrol etmediniz, degil mi?"),
    ("Felsefi Soru", "Bir RAM cubugu unutursa, o ani gercekten yasamis midir?"),
    ("Daha Felsefi Bir Soru", "Eger bir program ormanda calisir ama kimse loglarini okumazsa, gercekten calismis midir?"),
    ("Tebrikler", "Bu mesaj kutusunu okuyacak kadar meraklisiniz. Bu iyi bir ozellik."),
    ("Sistem Notu", "Hicbir sey kirilmadi. Sadece biraz tiyatro yapiyoruz."),
    ("Son Uyari (Saka)", "Bir dahaki sefere kahve ismarlayin, yeter."),
    ("Varolussal An", "Siz de bazen kendinizi bir arka plan islemi gibi mi hissediyorsunuz?"),
]

# Basit ASCII "Linux ordegi" (Tux'a selam, ama tamamen ozgun cizim)
ORDEK_ASCII = r"""
        __
      <(o )___
       ( ._> /
        `---'   ~ Linux Ordegi ~

   "Bana balik verir misin?"

   (Hayir, bu bir ag saldirisi degil.
    Sadece bir ordek balik istiyor.)
"""


# ----------------------------------------------------------------------
# YARDIMCI FONKSIYONLAR
# ----------------------------------------------------------------------

def guvenli_bip(frekans=800, sure_ms=150):
    """Kisa, kontrollu bir sistem bip sesi. Sessiz sistemlerde sessizce gecer."""
    if SES_VAR:
        try:
            winsound.Beep(frekans, sure_ms)
        except Exception:
            pass


def konsol_penceresi_ac(baslik, mesajlar, gecikme=1.1, bip_calsin=True):
    """Yeni bir konsol penceresi acar, mesajlari sirayla yazdirir, opsiyonel bip sesi cikarir."""
    satirlar = []
    satirlar.append("import time")
    try:
        import winsound as _ws  # sadece varligini kontrol icin
        winsound_var = True
    except ImportError:
        winsound_var = False

    if winsound_var and bip_calsin:
        satirlar.append("import winsound")

    satirlar.append("import sys")
    satirlar.append("def kelime_kelime_yaz(metin, hiz=0.09):")
    satirlar.append("    kelimeler = metin.split(' ')")
    satirlar.append("    for k in kelimeler:")
    satirlar.append("        sys.stdout.write(k + ' ')")
    satirlar.append("        sys.stdout.flush()")
    satirlar.append("        time.sleep(hiz)")
    satirlar.append("    print()")
    satirlar.append("")
    satirlar.append(f"print('=== {baslik} ===')")
    satirlar.append("print('(Bu pencere tamamen sakadir, hicbir sey yapmiyor)')")
    satirlar.append("print()")
    for m in mesajlar:
        m_escaped = m.replace("'", "\\'")
        satirlar.append(f"kelime_kelime_yaz('{m_escaped}')")
        if winsound_var and bip_calsin:
            satirlar.append("winsound.Beep(700, 90)")
        satirlar.append(f"time.sleep({gecikme})")
    satirlar.append("print()")
    satirlar.append("print('Bu pencereyi istediginiz zaman kapatabilirsiniz.')")
    satirlar.append("input('Kapatmak icin Enter\\'a basin...')")

    icerik = "\n".join(satirlar)

    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8")
    tmp.write(icerik)
    tmp.close()

    if os.name == "nt":
        subprocess.Popen(f'start "{baslik}" cmd /k python "{tmp.name}"', shell=True)
    else:
        print(f"\n[DEMO - yeni pencere yerine burada gosteriliyor] === {baslik} ===")
        for m in mesajlar:
            print(m)
            time.sleep(0.3)


def notepad_ac(icerik):
    """Gecici bir metin dosyasi olusturur ve Not Defteri ile acar."""
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False, encoding="utf-8")
    tmp.write(icerik)
    tmp.close()

    if os.name == "nt":
        subprocess.Popen(["notepad.exe", tmp.name])
    else:
        print(f"\n[DEMO - Not Defteri yerine icerik burada] ---\n{icerik}\n---")


def ordek_penceresi_ac():
    """ASCII Linux ordegini gosteren ayri bir konsol penceresi acar."""
    satirlar = [
        "print(r'''" + ORDEK_ASCII + "''')",
        "input('Ordegi gordunuz mu? Kapatmak icin Enter...')",
    ]
    icerik = "\n".join(satirlar)
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, encoding="utf-8")
    tmp.write(icerik)
    tmp.close()

    if os.name == "nt":
        subprocess.Popen('start "Linux Ordegi Balik Istiyor" cmd /k python "{}"'.format(tmp.name), shell=True)
    else:
        print(ORDEK_ASCII)


def messagebox_goster(baslik, mesaj):
    """Tek bir messagebox acar ve kapanana kadar bekler (kendi thread'inde calisir)."""
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo(baslik, mesaj)
    root.destroy()


def sahte_hata_penceresi(saniye=2.5):
    """
    Kisa sureli, kendiliginden kapanan sahte bir 'hata' penceresi.
    Hicbir gercek hata olusturmaz, sadece gorsel efekt.
    """
    pencere = tk.Tk()
    pencere.title("Sistem Mesaji (Saka)")
    pencere.geometry("320x120+100+100")
    pencere.attributes("-topmost", True)
    etiket = tk.Label(
        pencere,
        text="Hata 0x00000042:\nBilgisayariniz su an cok yakisikli\ngorunuyor. Devam ediliyor.",
        font=("Segoe UI", 10),
        pady=20,
    )
    etiket.pack()
    pencere.after(int(saniye * 1000), pencere.destroy)
    pencere.mainloop()


def fareyi_kisaca_oynat(sure=1.2, adim=0.05):
    """
    Fareyi kisa sureligine kucuk daireler halinde oynatir, sonra OLDUGU YERDE birakir
    (eski konuma donmeye CALISMAZ ama hareket cok kucuk ve kisa surelidir,
    kullanicinin fareyi tutmasi/oynatmasiyla hemen normale doner).
    pyautogui yuklu degilse bu adim sessizce atlanir.
    """
    if not FARE_VAR:
        print("(pyautogui yuklu degil, fare efekti atlandi)")
        return
    try:
        x0, y0 = pyautogui.position()
        adimlar = int(sure / adim)
        for i in range(adimlar):
            aci = (i / adimlar) * 2 * 3.14159 * 3  # birkac kucuk daire
            dx = int(15 * (1 if i % 2 == 0 else -1) * 0.3)
            dy = int(10 * (1 if i % 3 == 0 else -1) * 0.3)
            pyautogui.moveTo(x0 + dx, y0 + dy, duration=adim)
    except Exception:
        pass


# ----------------------------------------------------------------------
# ZAMANLAYICI / SIRALI AKIS
# ----------------------------------------------------------------------

def adim_yaz(mesaj):
    print(f"\n[{time.strftime('%H:%M:%S')}] {mesaj}")


def ana_program():
    print("=" * 55)
    print("SUPER-VIRUS-3000 (yapboz) baslatiliyor...")
    print("Bu tamamen sakadir. Hicbir dosyaya dokunulmaz.")
    print("Her adim birkac saniye arayla, sirayla gerceklesecek.")
    print("=" * 55)
    time.sleep(2)

    # --- ADIM 1: Ilk konsol penceresi ---
    adim_yaz("Konsol #1 aciliyor...")
    guvenli_bip(600, 120)
    baslik1, mesajlar1 = random.choice(list(zip(KONSOL_BASLIKLARI, KONSOL_MESAJLARI)))
    konsol_penceresi_ac(baslik1, mesajlar1)
    time.sleep(4)

    # --- ADIM 2: Sahte hata penceresi (kisa, kendiliginden kapanir) ---
    adim_yaz("Kisa sureli sahte hata penceresi beliriyor...")
    guvenli_bip(500, 200)
    sahte_hata_penceresi(saniye=2.5)
    time.sleep(1.5)

    # --- ADIM 3: Fare kisa sureli oynuyor ---
    adim_yaz("Fareniz birkac saniyeligine biraz 'tedirgin' olacak...")
    fareyi_kisaca_oynat(sure=1.0)
    time.sleep(2)

    # --- ADIM 4: Ikinci konsol penceresi ---
    adim_yaz("Konsol #2 aciliyor...")
    guvenli_bip(700, 120)
    kalanlar = [p for p in zip(KONSOL_BASLIKLARI, KONSOL_MESAJLARI) if p != (baslik1, mesajlar1)]
    baslik2, mesajlar2 = random.choice(kalanlar)
    konsol_penceresi_ac(baslik2, mesajlar2)
    time.sleep(4)

    # --- ADIM 5: Not Defteri ---
    adim_yaz("Not Defteri aciliyor...")
    guvenli_bip(450, 150)
    notepad_ac(random.choice(NOTEPAD_ICERIKLERI))
    time.sleep(3)

    # --- ADIM 6: Linux ordegi penceresi ---
    adim_yaz("Bir ordek beliriyor ve balik istiyor...")
    guvenli_bip(900, 100)
    guvenli_bip(900, 100)
    ordek_penceresi_ac()
    time.sleep(3)

    # --- ADIM 7: Birkac mesaj kutusu, ARALIKLI (hepsi ayni anda degil) ---
    adim_yaz("Mesaj kutulari sirayla aciliyor (her biri icin bekleniyor)...")
    secilenler = random.sample(MESSAGEBOX_ICERIKLERI, k=3)  # az sayida, bunaltmasin
    for baslik, mesaj in secilenler:
        guvenli_bip(650, 100)
        messagebox_goster(baslik, mesaj)
        time.sleep(1.2)

    adim_yaz("Hepsi bu! Hicbir dosyaniza dokunulmadi, hicbir sey silinmedi.")
    print("Pencereleri istediginiz zaman kapatabilirsiniz. Iyi cekimler!")


if __name__ == "__main__":
    try:
        ana_program()
    except KeyboardInterrupt:
        print("\nProgram durduruldu. Gorusmek uzere!")