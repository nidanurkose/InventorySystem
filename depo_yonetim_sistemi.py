from collections import deque
from queue import Queue
import tkinter as tk
from tkinter import messagebox

depo_haritasi = []
urunler = []
siparisler = deque()

def depo_haritasi_olustur():
    """Depo haritasını kullanıcıdan dinamik olarak alır."""
    return [[0, 0, 1, 1, 1], [0, 0, 0, 1, 0], [1, 1, 0, 0, 0]]

def depo_haritasi_goster(harita):
    """Depo haritasını görsel olarak terminalde gösterir."""
    print("\nDepo Haritası:")
    for satir in harita:
        print(" ".join(map(str, satir)))
    print()

def urunleri_al():
    """Ürün bilgilerini kullanıcıdan dinamik olarak alır."""
    return [{"id": 1, "ad": "Ürün A", "agirlik": 2.5, "lokasyon": (0, 1)},
            {"id": 2, "ad": "Ürün B", "agirlik": 3.0, "lokasyon": (2, 4)}]

def urunleri_goster(urun_listesi):
    """Ürün listesini terminalde gösterir."""
    print("\nÜrün Listesi:")
    for urun in urun_listesi:
        print(f"ID: {urun['id']}, Ad: {urun['ad']}, Ağırlık: {urun['agirlik']} kg, Lokasyon: {urun['lokasyon']}")
    print()

def en_kisa_yol(harita, baslangic, hedef):
    """BFS kullanarak depo haritasında en kısa yolu bulur."""
    if not (0 <= baslangic[0] < len(harita) and 0 <= baslangic[1] < len(harita[0])):
        return None
    if not (0 <= hedef[0] < len(harita) and 0 <= hedef[1] < len(harita[0])):
        return None
    if harita[hedef[0]][hedef[1]] != 0:
        return None

    satirlar, sutunlar = len(harita), len(harita[0])
    ziyaret_edildi = [[False for _ in range(sutunlar)] for _ in range(satirlar)]
    hareketler = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    kuyruk = Queue()

    kuyruk.put((baslangic, [baslangic]))
    ziyaret_edildi[baslangic[0]][baslangic[1]] = True

    while not kuyruk.empty():
        mevcut, yol = kuyruk.get()
        if mevcut == hedef:
            return yol

        for hareket in hareketler:
            yeni_x, yeni_y = mevcut[0] + hareket[0], mevcut[1] + hareket[1]
            if 0 <= yeni_x < satirlar and 0 <= yeni_y < sutunlar and not ziyaret_edildi[yeni_x][yeni_y] and harita[yeni_x][yeni_y] == 0:
                kuyruk.put(((yeni_x, yeni_y), yol + [(yeni_x, yeni_y)]))
                ziyaret_edildi[yeni_x][yeni_y] = True

    return None

def siparis_ekle(siparis_kuyrugu):
    """Örnek sipariş ekler."""
    siparis_kuyrugu.append({"id": 1, "ad": "Ürün A"})
    messagebox.showinfo("Bilgi", "Sipariş eklendi.")

def urun_topla(urun, yig):
    """Ürünü toplama yığınına ekler."""
    yig.append(urun)

def urun_teslim_et(yig):
    """Yığında bulunan ürünleri teslim eder (LIFO)."""
    teslimat_listesi = []
    while yig:
        teslim_edilen = yig.pop()
        teslimat_listesi.append(f"Teslim Edildi: {teslim_edilen['ad']} (ID: {teslim_edilen['id']})")
    messagebox.showinfo("Teslimat", "\n".join(teslimat_listesi))

def siparislere_gore_islem(siparis_kuyrugu, yig, harita, urunler):
    """Siparişleri işleyerek ürün toplama ve teslimatı gerçekleştirir."""
    baslangic_nokta = (0, 0)
    while siparis_kuyrugu:
        siparis = siparis_kuyrugu.popleft()
        hedef_urun = next((urun for urun in urunler if urun["id"] == siparis["id"]), None)
        if hedef_urun:
            yol = en_kisa_yol(harita, baslangic_nokta, hedef_urun["lokasyon"])
            if yol:
                urun_topla(hedef_urun, yig)
                baslangic_nokta = hedef_urun["lokasyon"]
            else:
                messagebox.showinfo("Bilgi", f"{hedef_urun['ad']} için yol bulunamadı!")
        else:
            messagebox.showinfo("Bilgi", f"Sipariş edilen ürün bulunamadı (ID: {siparis['id']}).")
    urun_teslim_et(yig)

def menu_goster():
    """Kullanıcıya menü seçeneklerini gösterir."""
    print("\nMenü:")
    print("1. Depo Haritası Oluştur")
    print("2. Ürün Bilgilerini Gir")
    print("3. Sipariş Ekle")
    print("4. Siparişleri İşle")
    print("5. Çıkış")

def ana_menu():
    """Ana menü döngüsünü kontrol eder."""
    depo_haritasi = None
    urunler = []
    siparisler = deque()
    toplama_yigini = []

    while True:
        menu_goster()
        secim = input("Seçiminizi yapın: ").strip()

        if secim == "1":
            depo_haritasi = depo_haritasi_olustur()
            depo_haritasi_goster(depo_haritasi)
        elif secim == "2":
            if depo_haritasi is None:
                print("Önce depo haritasını oluşturmalısınız.")
            else:
                urunler = urunleri_al()
                urunleri_goster(urunler)
        elif secim == "3":
            if not urunler:
                print("Önce ürün bilgilerini girmelisiniz.")
            else:
                siparis_ekle(siparisler)
        elif secim == "4":
            if depo_haritasi is None:
                print("Önce depo haritasını oluşturmalısınız.")
            elif not urunler:
                print("Önce ürün bilgilerini girmelisiniz.")
            elif not siparisler:
                print("İşlenecek sipariş yok.")
            else:
                siparislere_gore_islem(siparisler, toplama_yigini, depo_haritasi, urunler)
        elif secim == "5":
            print("Çıkış yapılıyor...")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")

def depo_haritasi_olustur_gui():
    def kaydet():
        try:
            satir = list(map(int, entry.get().split()))
            if depo_haritasi and len(satir) != len(depo_haritasi[0]):
                messagebox.showerror("Hata", f"Satır uzunluğu {len(depo_haritasi[0])} olmalıdır.")
                return
            depo_haritasi.append(satir)
            entry.delete(0, tk.END)
            messagebox.showinfo("Bilgi", "Satır eklendi.")
        except ValueError:
            messagebox.showerror("Hata", "Geçersiz giriş. Lütfen yalnızca 1 ve 0 girin.")

    def tamamla():
        if depo_haritasi:
            messagebox.showinfo("Bilgi", "Depo haritası oluşturuldu.")
            depo_haritasi_guncelle()
            harita_pencere.destroy()
        else:
            messagebox.showerror("Hata", "Harita boş olamaz.")

    def on_key_press(event):
        if event.char not in ('1', '0') and event.keysym != 'BackSpace':
            return "break"
        current_text = entry.get()
        if event.char in ('1', '0'):
            if current_text and current_text[-1] != ' ':
                entry.insert(tk.END, ' ')
            entry.insert(tk.END, event.char)
        return "break"

    harita_pencere = tk.Toplevel()
    harita_pencere.title("Depo Haritası Oluştur")
    harita_pencere.geometry("400x300")
    harita_pencere.configure(bg="#2c3e50")

    tk.Label(harita_pencere, text="Depo Haritası Satırını Girin:", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry = tk.Entry(harita_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry.pack(pady=10)
    entry.bind("<KeyPress>", on_key_press)

    tk.Button(harita_pencere, text="Satır Ekle", command=kaydet, font=("Arial", 12), bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").pack(pady=10)
    tk.Button(harita_pencere, text="Tamamla", command=tamamla, font=("Arial", 12), bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").pack(pady=10)

    harita_pencere.mainloop()

def depo_haritasi_guncelle():
    for widget in harita_frame.winfo_children():
        widget.destroy()

    if not depo_haritasi:
        messagebox.showerror("Hata", "Depo haritası boş.")
        return

    satir_uzunlugu = len(depo_haritasi[0])
    for i, satir in enumerate(depo_haritasi):
        if len(satir) != satir_uzunlugu:
            messagebox.showerror("Hata", f"Tüm satırların uzunluğu {satir_uzunlugu} olmalıdır.")
            return
        for j, deger in enumerate(satir):
            renk = "white" if deger == 0 else "black"
            btn = tk.Button(harita_frame, text=str(deger), bg=renk, width=2, height=1, font=("Arial", 12))
            btn.grid(row=i, column=j, padx=1, pady=1)
            btn.bind("<Button-1>", lambda e, x=i, y=j: urun_bilgisi_goster(x, y))

def urun_bilgisi_goster(x, y):
    for urun in urunler:
        if urun['lokasyon'] == (x, y):
            messagebox.showinfo("Ürün Bilgisi", f"ID: {urun['id']}, Ad: {urun['ad']}, Ağırlık: {urun['agirlik']} kg")
            return
    messagebox.showinfo("Ürün Bilgisi", "Bu lokasyonda ürün yok.")

def urunleri_al_gui():
    def ekle():
        try:
            id_ = int(entry_id.get())
            ad = entry_ad.get()
            agirlik = float(entry_agirlik.get())
            x, y = map(int, entry_lokasyon.get().split(','))

            if x < 0 or y < 0 or x >= len(depo_haritasi) or y >= len(depo_haritasi[0]):
                messagebox.showerror("Hata", "Geçersiz lokasyon. Lütfen geçerli bir lokasyon girin.")
                return

            if depo_haritasi[x][y] == 1:
                messagebox.showerror("Hata", "Bu alan dolu, başka bir lokasyon seçin.")
                return

            urunler.append({"id": id_, "ad": ad, "agirlik": agirlik, "lokasyon": (x, y)})
            depo_haritasi[x][y] = 1
            entry_id.delete(0, tk.END)
            entry_ad.delete(0, tk.END)
            entry_agirlik.delete(0, tk.END)
            entry_lokasyon.delete(0, tk.END)
            messagebox.showinfo("Bilgi", "Ürün başarıyla yerleştirildi.")
            depo_haritasi_guncelle()
        except ValueError:
            messagebox.showerror("Hata", "Geçersiz giriş. Lütfen doğru formatta girin.")

    def tamamla():
        if urunler:
            messagebox.showinfo("Bilgi", "Ürün bilgileri alındı.")
            urun_pencere.destroy()
        else:
            messagebox.showerror("Hata", "Ürün listesi boş olamaz.")

    urun_pencere = tk.Toplevel()
    urun_pencere.title("Ürün Bilgilerini Gir")
    urun_pencere.geometry("400x400")
    urun_pencere.configure(bg="#2c3e50")

    tk.Label(urun_pencere, text="Ürün ID:", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry_id = tk.Entry(urun_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry_id.pack(pady=10)

    tk.Label(urun_pencere, text="Ürün Adı:", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry_ad = tk.Entry(urun_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry_ad.pack(pady=10)

    tk.Label(urun_pencere, text="Ürün Ağırlığı:", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry_agirlik = tk.Entry(urun_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry_agirlik.pack(pady=10)

    tk.Label(urun_pencere, text="Lokasyon (x,y):", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry_lokasyon = tk.Entry(urun_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry_lokasyon.pack(pady=10)

    tk.Button(urun_pencere, text="Ürün Ekle", command=ekle, font=("Arial", 12), bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").pack(pady=10)
    tk.Button(urun_pencere, text="Tamamla", command=tamamla, font=("Arial", 12), bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").pack(pady=10)

    urun_pencere.mainloop()

def siparis_ekle_gui(siparis_kuyrugu):
    def ekle():
        try:
            id_ = int(entry_id.get())
            ad = entry_ad.get()
            for urun in urunler:
                if urun['id'] == id_ and urun['ad'] == ad:
                    siparis_kuyrugu.append(urun)
                    messagebox.showinfo("Bilgi", "Sipariş eklendi.")
                    return
            messagebox.showerror("Hata", "Bu ürün bulunamadı.")
        except ValueError:
            messagebox.showerror("Hata", "Geçersiz giriş. Lütfen doğru formatta girin.")

    siparis_pencere = tk.Toplevel()
    siparis_pencere.title("Sipariş Ekle")
    siparis_pencere.geometry("400x300")
    siparis_pencere.configure(bg="#2c3e50")

    tk.Label(siparis_pencere, text="Sipariş ID:", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry_id = tk.Entry(siparis_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry_id.pack(pady=10)

    tk.Label(siparis_pencere, text="Sipariş Adı:", font=("Arial", 12), bg="#2c3e50").pack(pady=10)
    entry_ad = tk.Entry(siparis_pencere, font=("Arial", 12), bg="#34495e", insertbackground="white")
    entry_ad.pack(pady=10)

    tk.Button(siparis_pencere, text="Sipariş Ekle", command=ekle, font=("Arial", 12), bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").pack(pady=10)

    siparis_pencere.mainloop()

def siparisleri_isle():
    if not depo_haritasi:
        messagebox.showerror("Hata", "Önce depo haritasını oluşturmalısınız.")
        return
    if not urunler:
        messagebox.showerror("Hata", "Önce ürün bilgilerini girmelisiniz.")
        return
    if not siparisler:
        messagebox.showerror("Hata", "İşlenecek sipariş yok.")
        return

    for siparis in list(siparisler):
        for urun in urunler:
            if urun['id'] == siparis['id']:
                x, y = urun['lokasyon']
                depo_haritasi[x][y] = 0
                urunler.remove(urun)
                siparisler.remove(siparis)
                messagebox.showinfo("Bilgi", f"{urun['ad']} siparişe teslim edildi.")
                break

    depo_haritasi_guncelle()

def ana_menu_gui():
    global harita_frame
    root = tk.Tk()
    root.title("Akıllı Depo Yönetim Sistemi")
    root.geometry("900x700")
    root.configure(bg="#2c3e50")

    def urunleri_guncelle():
        urunler_text.delete("1.0", tk.END)
        for urun in urunler:
            urunler_text.insert(tk.END, f"ID: {urun['id']}, Ad: {urun['ad']}, Ağırlık: {urun['agirlik']} kg, Lokasyon: {urun['lokasyon']}\n")

    def siparisleri_guncelle():
        siparisler_text.delete("1.0", tk.END)
        for siparis in siparisler:
            siparisler_text.insert(tk.END, f"ID: {siparis['id']}, Ad: {siparis['ad']}\n")

    tk.Label(root, text="Akıllı Depo Yönetim Sistemi", font=("Arial", 20, "bold"), bg="#2c3e50").pack(pady=20)

    button_frame = tk.Frame(root, bg="#2c3e50")
    button_frame.pack(pady=10)

    tk.Button(button_frame, text="Depo Haritası Oluştur", command=depo_haritasi_olustur_gui, font=("Arial", 12), width=25, bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").grid(row=0, column=0, padx=5, pady=5)
    tk.Button(button_frame, text="Ürün Bilgilerini Gir", command=urunleri_al_gui, font=("Arial", 12), width=25, bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").grid(row=0, column=1, padx=5, pady=5)
    tk.Button(button_frame, text="Sipariş Ekle", command=lambda: siparis_ekle_gui(siparisler), font=("Arial", 12), width=25, bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").grid(row=1, column=0, padx=5, pady=5)
    tk.Button(button_frame, text="Siparişleri İşle", command=siparisleri_isle, font=("Arial", 12), width=25, bg="#3498db", activebackground="#2980b9", highlightbackground="#3498db").grid(row=1, column=1, padx=5, pady=5)
    tk.Button(button_frame, text="Çıkış", command=root.quit, font=("Arial", 12), width=25, bg="#e74c3c", activebackground="#c0392b", highlightbackground="#e74c3c").grid(row=2, column=0, columnspan=2, pady=5)

    tk.Label(root, text="Mevcut Depo Haritası:", font=("Arial", 14), bg="#2c3e50").pack(pady=10)
    harita_frame = tk.Frame(root, bg="#2c3e50")
    harita_frame.pack()

    tk.Label(root, text="Ürünler:", font=("Arial", 14), bg="#2c3e50").pack(pady=10)
    urunler_text = tk.Text(root, height=10, width=50, font=("Arial", 10), bg="#34495e", insertbackground="white")
    urunler_text.pack(pady=10)

    tk.Label(root, text="Siparişler:", font=("Arial", 14), bg="#2c3e50").pack(pady=10)
    siparisler_text = tk.Text(root, height=10, width=50, font=("Arial", 10), bg="#34495e", insertbackground="white")
    siparisler_text.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    print("Akıllı Depo Yönetim Sistemi\n")
    ana_menu_gui()
