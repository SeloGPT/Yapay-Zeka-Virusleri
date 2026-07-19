import ctypes
import os
import random
import subprocess
import threading
import time
import webbrowser
import winsound
import pyautogui

# EKRAN GÜVENLİK ÖNLEMİ (FailSafe)
# Fareyi EN SOL ÜST KÖŞEYE sertçe çekerseniz program anında KAPANIR.
pyautogui.FAILSAFE = True
screen_width, screen_height = pyautogui.size()

# Simülasyonun bitip bitmediğini kontrol eden sinyal
simülasyon_aktif = True


def bip_alarmi(tekrar=3, frekans=1000):
    """Sistem uyarı sesleri verir."""
    for _ in range(tekrar):
        winsound.Beep(frekans, 250)
        time.sleep(0.15)


def arka_plan_fare_kaosu():
    """Ana simülasyon bitene kadar arka planda fareyi sürekli oynatır."""
    global simülasyon_aktif
    print("[Arka Plan] Fare isyanı senkronize edildi.")

    try:
        while simülasyon_aktif:
            # Fareyi rastgele yerlere insansı bir ivmeyle götür
            x = random.randint(200, screen_width - 200)
            y = random.randint(200, screen_height - 200)
            pyautogui.moveTo(x, y, duration=0.4, tween=pyautogui.easeInOutQuad)
            # Arada kullanıcının FailSafe yapabilmesi için küçük nefes alma payı
            time.sleep(0.3)
    except pyautogui.FailSafeException:
        print("[!] Güvenli çıkış tetiklendi! Program kapatılıyor.")
        os._exit(0)  # Tüm programı anında öldür


def asama_1_psikolojik_baski():
    print("[1] Başlangıç: Sessiz panik...")
    time.sleep(3)  # İzleyici beklesin

    ctypes.windll.user32.MessageBoxW(
        0,
        "Kritik Sistem Dosyası Silindi: system32/kernel.dll bulunamadı.\nSistem kararlılığı tehdit altında!",
        "WINDOWS CRITICAL ERROR",
        0x10 | 0x0,  # Kırmızı Çarpı İkonu
    )
    # Bir sonraki aşamaya geçmeden önce 15 saniye bekleme
    print("[+] 15 saniyelik bekleme süresi başladı...")
    time.sleep(15)


def asama_2_canli_not_defteri():
    print("[2] Not Defteri Manipülasyonu...")
    subprocess.Popen("notepad.exe")
    time.sleep(2)  # Açılmasını bekle

    mesaj = (
        "\n\n  Sisteme siber müdahale tespit edildi...\n"
        "  Lütfen klavye ve farenizi bırakın.\n"
        "  İşlem biraz uzun sürebilir... :)\n"
    )
    pyautogui.write(mesaj, interval=0.06)
    
    # Not defteri yazmayı bitirdikten sonra 15 saniye bekleme
    print("[+] 15 saniyelik bekleme süresi başladı...")
    time.sleep(15)


def asama_3_tarayici_patlamasi():
    print("[3] Tarayıcı Kaosu Başlıyor...")
    bip_alarmi(2, 1200)

    siteler = [
        "https://hackertyper.net/",  # Yeşil kodlar
        "https://pranx.com/fake-virus/",  # Sahte virüs ekranı
        "https://updatefaker.com/windows10/index.html",  # Sahte Windows çökme ekranı
    ]

    for site in siteler:
        webbrowser.open_new(site)
        time.sleep(4)  # Sitelerin kendi arasındaki açılış süresini de biraz uzattık

    # Tüm tarayıcı pencereleri açıldıktan sonra 15 saniye bekleme
    print("[+] 15 saniyelik bekleme süresi başladı...")
    time.sleep(15)


def asama_4_windows_araclari_yagmuru():
    print("[4] Windows Araçları Devreye Giriyor...")
    bip_alarmi(3, 800)

    # Hesap makinesi ve Paint pencereleri fırlatarak sistemi kilitlenmiş gibi gösteriyoruz
    for _ in range(2):
        subprocess.Popen("calc.exe")
        time.sleep(2)
        subprocess.Popen("mspaint.exe")
        time.sleep(2)

    # Windows araçları açıldıktan sonra 15 saniye bekleme
    print("[+] 15 saniyelik bekleme süresi başladı...")
    time.sleep(15)


def asama_5_matrix_cmd_yagmuru():
    print("[5] CMD Matrix Şelalesi...")

    for i in range(5):
        # Yazılar aksın ve pencereler 3 saniye sonra kapansın
        sahte_kod = f'start cmd /c "color 0a && title CRITICAL_CORE_{i} && echo WARNING: DOWNLOADING SYSTEM DATA... && tree && timeout /t 3 >nul"'
        subprocess.Popen(sahte_kod, shell=True)
        time.sleep(1.5)  # CMD'ler ekranda daha dramatik aralıklarla belirecek

    # Ekrandaki o kaos dolu görüntünün videoda kalma süresini 15 saniyeye çıkardık
    print("[+] CMD kaosu ekranda 15 saniye boyunca kalacak...")
    time.sleep(15)


def asama_6_final_kapanis():
    global simülasyon_aktif
    print("[6] Final Aşaması...")

    # Büyük bir kırmızı/siyah uyarı ekranı aç
    subprocess.Popen(
        'start cmd /c "color 0c && mode con:cols=80 lines=25 && echo ===================================== && echo       SISTEM IMHA EDILDI. GECMIS OLSUN. && echo ===================================== && timeout /t 5"',
        shell=True,
    )
    time.sleep(5)

    # Tüm pencereleri aşağı indir (Masaüstü şoku)
    pyautogui.hotkey("win", "d")
    time.sleep(2)

    # Fare kaosunu durdur
    simülasyon_aktif = False

    # Karizmatik final mesajı
    ctypes.windll.user32.MessageBoxW(
        0,
        "Yapay Zeka sistemi başarıyla ele geçirdi!\n\nKral video buraya kadardı. Kameraya bakıp şok taklidi yapabilirsin. Kanala abone olmayı unutmayın! 😉",
        "SİBER SİMÜLASYON TAMAMLANDI",
        0x40 | 0x0,  # Bilgi (Mavi i) İkonu
    )


def main():
    print("SİMÜLASYON BAŞLIYOR... 5 SANİYE İÇİNDE BU PENCEREYİ ALTA İNDİRİN!")
    time.sleep(5)

    # FARE KAOSUNU AYRI BİR THREAD OLARAK BAŞLAT (Her şeyle aynı anda çalışsın diye)
    fare_thread = threading.Thread(target=arka_plan_fare_kaosu)
    fare_thread.daemon = True  # Ana program kapanırsa bu da kapansın
    fare_thread.start()

    # Sırasıyla yavaş yavaş çalışan simülasyon adımları
    asama_1_psikolojik_baski()
    asama_2_canli_not_defteri()
    asama_3_tarayici_patlamasi()
    asama_4_windows_araclari_yagmuru()
    asama_5_matrix_cmd_yagmuru()
    asama_6_final_kapanis()


if __name__ == "__main__":
    main()