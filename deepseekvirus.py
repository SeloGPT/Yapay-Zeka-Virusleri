#!/usr/bin/env python3
"""
SarcasticWorm v6.9 - Ultimate Chaos Edition
CMD, Not Defteri, MessageBox kaosu!
"""

import os
import random
import time
import webbrowser
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys

class SarcasticWorm:
    def __init__(self):
        self.name = "Şakacı Solucan v6.9"
        self.root = tk.Tk()
        self.root.withdraw()
        self.root.attributes('-topmost', True)
        
    def open_cmd_spam(self, message, duration=4):
        """CMD penceresi açıp sahte loglar göster"""
        cmd_commands = [
            f'echo {message} && echo. && echo Islem devam ediyor... && timeout /t {duration} >nul',
            f'echo {message} && echo. && echo Sistem taranıyor... && ping localhost -n {duration+1} >nul',
            f'echo {message} && echo. && echo Lutfen bekleyin... && timeout /t {duration} >nul && echo Basarisiz!'
        ]
        
        try:
            subprocess.Popen(
                f'start cmd /k "{random.choice(cmd_commands)}"',
                shell=True
            )
        except:
            pass
    
    def open_notepad_spam(self, content):
        """Not defteri açıp komik içerik yaz"""
        try:
            temp_file = os.path.join(os.environ['TEMP'], f'virus_log_{random.randint(1000,9999)}.txt')
            with open(temp_file, 'w', encoding='utf-8') as f:
                f.write(content)
            subprocess.Popen(['notepad.exe', temp_file])
            return True
        except:
            return False
    
    def show_system_notification(self, title, message, duration=4):
        """Sahte Windows bildirimi göster"""
        notif_window = tk.Toplevel(self.root)
        notif_window.title(title)
        notif_window.geometry("350x150+{}+{}".format(
            self.root.winfo_screenwidth() - 370,
            self.root.winfo_screenheight() - 200
        ))
        notif_window.attributes('-topmost', True)
        notif_window.configure(bg='#1a1a2e')
        
        # Başlık
        tk.Label(notif_window, text=title, 
                bg='#16213e', fg='#e94560',
                font=('Arial', 10, 'bold')).pack(fill='x')
        
        # Mesaj
        tk.Label(notif_window, text=message,
                bg='#1a1a2e', fg='#00ff00',
                font=('Courier', 9),
                wraplength=330).pack(pady=10)
        
        notif_window.after(duration * 1000, notif_window.destroy)
        
    def show_epic_popup(self, title, message, style="warning"):
        """Daha gösterişli popup"""
        styles = {
            "warning": messagebox.showwarning,
            "error": messagebox.showerror,
            "info": messagebox.showinfo
        }
        return styles.get(style, messagebox.showwarning)(title, message)
    
    def stage1_hack_init(self):
        """Aşama 1: Hack başlangıcı - çoklu CMD ve not defteri"""
        
        # CMD pencereleri açılsın
        cmd_messages = [
            "SISTEM TARANIYOR... IP: 192.168.1.1",
            "GUVENLIK DUVARI ASILIYOR... %34",
            "KULLANICI VERILERI TOPLANIYOR...",
            "KEDI FOTOGRAFLARI INDIRILIYOR... %67"
        ]
        
        for msg in cmd_messages:
            self.open_cmd_spam(msg, duration=5)
            time.sleep(2.5)
        
        # Not defterinde sahte log
        fake_log = """
╔══════════════════════════════════════════╗
║     SarcasticWorm v6.9 - SIZMA RAPORU   ║
╠══════════════════════════════════════════╣
║ Hedef: {}                      
║ IP: 192.168.1.{}                        
║ Isletim Sistemi: Windows 95 (umarim)     
║ Antivirus: Yok (ya da işe yaramaz)       
║ Browser Gecmisi: Cok utanç verici        
║ Favori Renk: Muhtemelen mavi (bsod'dan)  
║                                           
║ Sızma Durumu: BAŞARILI                   
║ Komedi Seviyesi: 9000+                   
║ Ciddiyet: 0                               
╚══════════════════════════════════════════╝
        """.format(
            os.environ.get('USERNAME', 'KURBAN'),
            random.randint(100, 999)
        )
        
        self.open_notepad_spam(fake_log)
        time.sleep(3)
        
        self.show_epic_popup(
            "SIZMA BAŞARILI!",
            "Sisteme sızıldı!\n\nAma panik yapma, bu virüs sadece eğlenmek istiyor.\nAntivirüsün varsa bile çalışmıyor demektir 😏"
        )
    
    def stage2_file_chaos(self):
        """Aşama 2: Dosya kaosu"""
        
        # Masaüstüne komik notlar
        funny_notes = [
            ("SISTEM_MESAJİ.txt", """DİKKAT! Bilgisayarın hacklendi.
            
Ama iyi haber: Bu hacker çok tembel.
Sadece bu notu bırakıp gidecek.
Dosyaların güvende, sadece biraz gururun kırıldı."""),
            
            ("FİDYE_TALEBİ.txt", """FİDYE TALEBİ!

Tüm dosyaların şifrelendi (yalan).
Şifreyi çözmek için:
1. Günde 3 kere gülümse
2. Komik kedi videoları izle
3. Bu notu sil (işe yaramaz ama dene)"""),
            
            ("ÖNEMLİ_GÜVENLİK.txt", """GÜVENLİK İHLALİ!

Sisteminde ciddi bir açık tespit edildi.
Açıklama: Çok fazla ciddiye alıyorsun.
Çözüm: Biraz gülümse, hayat kısa."""),
            
            ("HAZİNE_HARİTASİ.txt", """KAYIP HAZİNE HARİTASI!

X işaretli noktaya git.
X = Buzdolabı
Hazine = Dondurma (muhtemelen erimiştir)
İyi avlar! 🏴‍☠️""")
        ]
        
        desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
        
        for filename, content in funny_notes[:3]:  # 3 tane bırak
            try:
                filepath = os.path.join(desktop, filename)
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                time.sleep(1.5)
            except:
                pass
        
        self.show_epic_popup(
            "DOSYA SİSTEMİ",
            "Masaüstüne bazı 'önemli' dosyalar bırakıldı!\n\nMerak etme, hepsi komik.\nAcil durum: Yok, sadece eğleniyoruz 😄"
        )
    
    def stage3_browser_invasion(self):
        """Aşama 3: Tarayıcı istilası"""
        
        # CMD ile sahte tarayıcı hack'i
        self.open_cmd_spam("TARAYICI ELE GECIRILIYOR... CHROME/FIREFOX/EDGE HEPSI", duration=5)
        time.sleep(4)
        
        # Not defterinde sahte şifreler
        fake_passwords = """
╔═══════════════════════════════════╗
║   ÇALINAN ŞİFRELER (tamamen uydurma) ║
╠═══════════════════════════════════╣
║ Instagram: *********** (çok gizli)   
║ Facebook:  asdf1234 (ciddi misin?)  
║ Twitter:   password123 (yaratıcı)   
║ Netflix:   bedavaizleme (keşke)     
║ Banka:     paradoluhesap (hayal)     
║ Email:     sifremiunuttum (klasik)   
║                                         
║ Not: Bunların hiçbiri gerçek değil    
║ Ama komik olduklarını kabul et       
╚═══════════════════════════════════╝
        """
        
        self.open_notepad_spam(fake_passwords)
        time.sleep(4)
        
        # Tarayıcıyı aç
        response = messagebox.askyesno(
            "TARAYICI GÜNCELLEMESİ",
            "Tarayıcınızda kritik bir komedi güncellemesi var.\nYüklensin mi?\n\n(Evet dersen sürpriz var, Hayır dersen de sürpriz var 😈)"
        )
        
        time.sleep(3)
        
        funny_sites = [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Rick Roll
        ]
        
        if response:
            self.show_system_notification("Güncelleme", "Komik içerik yükleniyor...", duration=5)
            time.sleep(3)
        
        webbrowser.open(random.choice(funny_sites))
        time.sleep(2)
        
        self.show_epic_popup(
            "BAŞARILI!",
            "Tarayıcı güncellendi!\n\nYeni özellik: Otomatik komik video açma\nDurum: Aktif\nKapatma: Mümkün değil (şaka, sayfayı kapat gitsin 😅)"
        )
    
    def stage4_ransomware_drama(self):
        """Aşama 4: Fidye yazılımı draması"""
        
        # CMD'de sahte şifreleme
        self.open_cmd_spam("DOSYALAR SIFRELENIYOR... %25... %50... %75... %99...", duration=6)
        time.sleep(5)
        
        # Not defterinde fidye mesajı
        ransom_note = """
╔═══════════════════════════════════════╗
║        FİDYE YAZILIMI AKTİF!         ║
╠═══════════════════════════════════════╣
║                                        ║
║  TÜM DOSYALARIN ŞİFRELENDİ!           ║
║                                        ║
║  KURTULUŞ BEDELİ:                     ║
║  1 Adet Çikolatalı Kurabiye           ║
║  2 Dilim Pizza                        ║
║  Sonsuz Gülümseme                     ║
║                                        ║
║  SON ÖDEME TARİHİ: Dün               ║
║  (biraz geciktin)                     ║
║                                        ║
║  ÖDEME YÖNTEMİ:                       ║
║  Buzdolabına bırak, alırım            ║
║                                        ║
╚═══════════════════════════════════════╝
        """
        
        self.open_notepad_spam(ransom_note)
        time.sleep(4)
        
        self.show_epic_popup(
            "⚠ FİDYE YAZILIMI ⚠",
            "DOSYALARIN ŞİFRELENDİ!\n\nFidye: Çikolatalı kurabiye\nSüre: Zaten doldu\nKurtuluş: İmkansız (şaka, hiçbir şey şifrelenmedi)"
        )
        
        time.sleep(4)
        
        messagebox.showinfo(
            "SİSTEM HATASI!",
            "Fidye yazılımı çöktü!\n\nSebep: Çok komik olması\nHata kodu: 0x0000LOL\nÇözüm: Gülümse ve devam et"
        )
    
    def stage5_system_meltdown(self):
        """Aşama 5: Sistem çöküşü simülasyonu"""
        
        # CMD'ler açılsın
        meltdown_messages = [
            "SYSTEM32 SILINIYOR...",
            "REGEDIT YANLISLIKLA SILINDI...",
            "ISLEMCI ERIMEYE BASLADI...",
            "RAM HAFIZA KAYBI...",
            "HDD FORMATLANIYOR..."
        ]
        
        for msg in meltdown_messages[:3]:
            self.open_cmd_spam(msg, duration=5)
            time.sleep(3)
        
        # Sahte mavi ekran (küçük pencere)
        bsod = tk.Toplevel(self.root)
        bsod.title("SYSTEM ERROR")
        bsod.geometry("600x300")
        bsod.configure(bg='#0000AA')
        bsod.attributes('-topmost', True)
        
        bsod_text = """
╔══════════════════════════════════════════════════╗
║              SİSTEM HATASI                       ║
║                                                  ║
║  Windows bir sorunla karşılaştı ve düzgün        ║
║  çalışmıyor. Ama aslında çalışıyor, sadece       ║
║  dramatik bir etki yaratmaya çalışıyoruz.        ║
║                                                  ║
║  HATA KODU: 0x00000404_NOT_FOUND                 ║
║  AÇIKLAMA: VIRUS_COMEDI_OVERLOAD                 ║
║                                                  ║
║  TEKNİK DETAYLAR:                                ║
║  *** STOP: 0x00000024 (0x001902FE, 0xF73120AE)   ║
║  *** NTFS.SYS - Address F73120AE base at          ║
║      F72F7000, DateStamp 3d6dd67c                 ║
║                                                  ║
║  YENİDEN BAŞLATMAK İÇİN:                         ║
║  Bu mesajı kapat ve hayatına devam et            ║
║                                                  ║
║  İLERLEME: %99 (sonsuza kadar sürecek)           ║
╚══════════════════════════════════════════════════╝
        """
        
        label = tk.Label(bsod, text=bsod_text, 
                        bg='#0000AA', fg='white',
                        font=('Courier', 9),
                        justify='left')
        label.pack(padx=20, pady=20)
        
        bsod.after(8000, bsod.destroy)  # Mavi ekran 8 saniye kalsın
        
        self.show_system_notification(
            "KRİTİK HATA",
            "Sistem çöküşü başladı! (ama değil)",
            duration=6
        )
        
        time.sleep(6)
        bsod.wait_window()
    
    def stage6_self_destruct(self):
        """Aşama 6: Kendini imha (dramatik)"""
        
        self.show_epic_popup(
            "KENDİNİ İMHA",
            "Virüs kendini imha etmeye karar verdi!\n\nSebep: Fazla komik olması\nSonuç: Dramatik çıkış"
        )
        
        time.sleep(3)
        
        destruction_sequence = [
            ("İMHA BAŞLADI", "Sistem dosyaları temizleniyor... (şaka)"),
            ("%50 TAMAMLANDI", "Virüs pişmanlık duyuyor..."),
            ("%99 TAMAMLANDI", "Son bir komik şey söyle..."),
            ("İMHA İPTAL!", "Çok tembelim, vazgeçtim 😴"),
        ]
        
        for title, msg in destruction_sequence:
            self.show_system_notification(title, msg, duration=5)
            time.sleep(3)
        
        messagebox.showinfo(
            "SON DURUM",
            "Virüs hala hayatta!\n\nSebep: Silinemeyecek kadar komik\nAkıbet: Sadece uyuyor\n\nŞimdi gerçekten gidecek... belki..."
        )
    
    def run(self):
        """Ana akış - tam gaz kaos! (ama yavaş)"""
        
        # Başlangıç
        self.show_system_notification(
            "UYARI",
            "Sistemde komik bir virüs tespit edildi!",
            duration=5
        )
        time.sleep(4)
        
        # Tüm aşamalar (her aşama arası daha uzun bekleme)
        self.stage1_hack_init()      # CMD'ler + not defteri + popup
        time.sleep(5)
        
        self.stage2_file_chaos()     # Dosya bırakma
        time.sleep(4)
        
        self.stage3_browser_invasion()  # Tarayıcı + şifreler
        time.sleep(4)
        
        self.stage4_ransomware_drama()  # Fidye draması
        time.sleep(4)
        
        self.stage5_system_meltdown()   # Sistem çöküşü + mavi ekran
        time.sleep(4)
        
        self.stage6_self_destruct()     # Dramatik final
        
        # Kapanış
        messagebox.showinfo(
            "GÖREV TAMAMLANDI",
            "Virüs başarıyla çalıştı!\n\nToplam zarar: 0 TL\nToplam komedi: Paha biçilemez\n\nŞimdi gerçekten gidiyor... hadi bye 👋"
        )

if __name__ == "__main__":
    worm = SarcasticWorm()
    worm.run()