import tkinter as tk
from tkinter import ttk

data_siswa = []

window = tk.Tk()
window.title("Aplikasi Data Peserta Didik A1")
window.geometry("1200x1400")
window.configure(bg="#D1C2B8")

def buka_halaman2():
    halaman2.tkraise()
    tampilkan_data()

def buka_halaman3():
    halaman3.tkraise()

def kembali_ke_halaman1():
    halaman1.tkraise()

def simpan_data():
    nama = entry_nama.get()
    kelas = entry_kelas.get()
    alamat = entry_alamat.get()
    if nama and kelas and alamat:
        data_siswa.append({"nama": nama, "kelas": kelas, "alamat": alamat})
        entry_nama.delete(0, tk.END)
        entry_kelas.delete(0, tk.END)
        entry_alamat.delete(0, tk.END)
        Label_status.config(text="Data Berhasil Disimpan!", foreground="green")
    else:
        Label_status.config(text="Semua kolom harus diisi!", foreground="red")


def cari_data():
    keyword = entry_cari.get().lower()
    for i in tree_cari.get_children():
        tree_cari.delete(i)
    hasil = [s for s in data_siswa if keyword in s["nama"].lower()]
    if hasil:
        for s in hasil:
            tree_cari.insert("", tk.END, values=(s["nama"], s["kelas"], s["alamat"]))
    else:
        tree_cari.insert("", tk.END, values=("Data tidak ditemukan", "-", "-"))


def tampilkan_data():
    for i in treeview.get_children():
        treeview.delete(i)
    if data_siswa:
        for s in data_siswa:
            treeview.insert("", tk.END, values=(s["nama"], s["kelas"], s["alamat"]))
    else:
        treeview.insert("", tk.END, values=("Belum ada data", "-", "-"))

style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="#D1C2B8")
style.configure("TLabel", background="#D1C2B8", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=5)
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#b4464f", foreground="white")
style.configure("Treeview", background="#fafafa", fieldbackground="#fafafa", foreground="black")

halaman1 = ttk.Frame(window)
halaman2 = ttk.Frame(window)
halaman3 = ttk.Frame(window)

for frame in (halaman1, halaman2, halaman3):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)

# halaman 1 (input data)
judul1 = ttk.Label(halaman1, text="Aplikasi Data Peserta Didik A1", font=("Segoe UI", 16, "bold", "italic"))
judul1.pack(pady=20)

ttk.Label(halaman1, text="Nama:", font=("Courier New", 14)).pack(pady=5)
entry_nama = ttk.Entry(halaman1, width=40)
entry_nama.pack()

ttk.Label(halaman1, text="Kelas:", font=("Courier New", 14)).pack(pady=5)
entry_kelas = ttk.Entry(halaman1, width=40)
entry_kelas.pack()

ttk.Label(halaman1, text="Alamat:", font=("Courier New", 14)).pack(pady=5)
entry_alamat = ttk.Entry(halaman1, width=40)
entry_alamat.pack()

ttk.Button(halaman1, text="Simpan Data", command=simpan_data).pack(pady=10)
Label_status = ttk.Label(halaman1, text="", font=("Segoe UI", 10))
Label_status.pack()

frame_tombol = ttk.Frame(halaman1)
frame_tombol.pack()
ttk.Button(frame_tombol, text="Lihat Data", command=buka_halaman2).grid(row=0, column=0, padx=5)
ttk.Button(frame_tombol, text="Cari Data", command=buka_halaman3).grid(row=0, column=1, padx=5)

# halaman 2 (tampilkan data)
judul2 = ttk.Label(halaman2, text="Daftar Data Peserta Didik A1", font=("Segoe UI", 16, "bold", "italic"))
judul2.pack(pady=20)

kolom = ("Nama", "Kelas", "Alamat")
treeview = ttk.Treeview(halaman2, columns=kolom, show="headings", height=10)
for kol in kolom:
    treeview.heading(kol, text=kol)
treeview.pack(pady=5)

ttk.Button(halaman2, text="Kembali", command=kembali_ke_halaman1).pack(pady=10)

# halaman 3 (cari data)
judul3 = ttk.Label(halaman3, text="Cari Data Siswa", font=("Segoe UI", 14, "bold"))
judul3.pack(pady=10)

ttk.Label(halaman3, text="Masukkan Nama:").pack(pady=3)
entry_cari = ttk.Entry(halaman3, width=35)
entry_cari.pack(pady=5)
ttk.Button(halaman3, text="Cari", command=cari_data).pack(pady=5)

kolom_cari = ("Nama", "Kelas", "Alamat")
tree_cari = ttk.Treeview(halaman3, columns=kolom_cari, show="headings", height=8)
for kol in kolom_cari:
    tree_cari.heading(kol, text=kol)
tree_cari.pack(pady=5)

ttk.Button(halaman3, text="Kembali", command=kembali_ke_halaman1).pack(pady=10)

# menampilkan halaman awal
halaman1.tkraise()

window.mainloop()
