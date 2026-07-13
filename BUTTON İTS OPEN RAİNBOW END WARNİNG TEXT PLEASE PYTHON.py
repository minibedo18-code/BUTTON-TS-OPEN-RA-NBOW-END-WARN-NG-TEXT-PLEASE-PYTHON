import tkinter as tk
from tkinter import messagebox
import random

# Butonlara basılınca çalışacak ana fonksiyon
def tus_aksiyonu(buton_id):
    target_btn = butonlar[buton_id]
    
    # 1. Tuşun ismini 'R' yap
    target_btn.config(text="R")
    
    # 2. Tuşu rengarenk yap (Rastgele canlı bir renk seçer)
    canli_renkler = ["#FF0000", "#FF7F00", "#FFFF00", "#00FF00", "#0000FF", "#4B0082", "#9400D3", "#FF69B4", "#00FFFF"]
    yeni_renk = random.choice(canli_renkler)
    target_btn.config(bg=yeni_renk, fg="white" if yeni_renk != "#FFFF00" else "black")

    # 3. Klasik hata mesajını göster
    yazi = giris_kutusu.get() # Kutudaki yazıyı alır
    if not yazi: # Eğer boş bırakılırsa varsayılan mesaj yazar
        yazi = "Kritik Sistem Hatası!"
    
    messagebox.showerror(
        f"HATA - Tuş {buton_id + 1}", 
        f"Sistem uyarısı:\n\n{yazi}"
    )

# Ana pencere kurulumu
root = tk.Tk()
root.title("Renkli R Tuşları Paneli")
root.geometry("650x300")
root.eval('tk::PlaceWindow . center')
root.configure(bg="#f0f0f0") # Hafif gri arka plan

# Üst Bilgilendirme Etiketi
etiket = tk.Label(root, text="Hata mesajını girin ve bir tuşa basın:", font=("Arial", 12, "bold"), bg="#f0f0f0")
etiket.pack(pady=20)

# Kullanıcının yazı yazacağı giriş alanı
giris_kutusu = tk.Entry(root, font=("Arial", 13), width=45, justify="center", bd=2, relief="groove")
giris_kutusu.insert(0, "Sistem dosyaları okunamıyor!") # Varsayılan yazı
giris_kutusu.pack(pady=10)

# Butonları yan yana düzgünce sıralamak için çerçeve (Frame)
buton_cercevesi = tk.Frame(root, bg="#f0f0f0")
buton_cercevesi.pack(pady=30)

# Butonları depolamak için bir liste
butonlar = []

# Varsayılan başlangıç renkleri (Mavi tonları)
baslangic_renkleri = ["#4a90e2", "#4a90e2", "#4a90e2", "#4a90e2", "#4a90e2"]

# 5 tane butonu döngü ile oluşturuyoruz
for i in range(5):
    btn = tk.Button(
        buton_cercevesi, 
        text=f"Tuş {i+1}", 
        # lambda kullanarak fonksiyona o anki butonun indeksini gönderiyoruz
        command=lambda idx=i: tus_aksiyonu(idx), 
        bg=baslangic_renkleri[i],
        fg="white",
        font=("Segoe UI", 12, "bold"),
        width=10, 
        height=2,
        relief="raised",
        bd=3
    )
    # side=tk.LEFT sayesinde butonlar soldan sağa doğru dizilir
    btn.pack(side=tk.LEFT, padx=10)
    butonlar.append(btn) # Butonu listeye ekle ki sonra erişebilelim

# Program döngüsü
root.mainloop()