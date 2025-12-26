import tkinter
from tkinter import messagebox
from cryptography.fernet import Fernet
import os
KEY_FİLE="key.key"
dosya="secret.txt"
if os.path.exists(KEY_FİLE):
    with open (KEY_FİLE, "rb") as f:
        key=f.read()
else:
    key=Fernet.generate_key()
    with open(KEY_FİLE, "wb") as f:
        f.write(key)
cipher = Fernet(key)
window = tkinter.Tk()
window.title("Gizli Dosya")
window.geometry("500x600")
my_label1 = tkinter.Label(window, text="Gizli Dosya")
my_label1.pack(pady=20)
my_label2 = tkinter.Label(window, text="enter your title")
my_label2.pack(pady=10)
my_entry = tkinter.Entry(window)
my_entry.pack(pady=10)
my_label3= tkinter.Label(window, text="Enter your secret")
my_label3.pack(pady=10)
my_text = tkinter.Text(window,height=10,width=30)
my_text.pack(pady=10)
my_label4 = tkinter.Label(window, text="Enter password")
my_label4.pack(pady=10)
my_entry2 = tkinter.Entry(window,width=20,show="*")
my_entry2.pack(pady=10)
def kriptola_buton():

    mesaj=my_entry.get().strip()
    kriptolu_mesaj=cipher.encrypt(mesaj.encode("utf-8"))
    sifre=my_entry2.get().strip()
    if not os.path.exists(dosya):
        mod="wb"
    else:
        mod="ab"
    if sifre == "1234":
        with open(dosya, mod) as s:
            s.write(kriptolu_mesaj+b"\n")
            s.close()
    else:
        messagebox.showerror("Error","Please enter your password")
    my_entry.delete(0, "end")
    my_entry2.delete(0, "end")

my_button = tkinter.Button(window,text="kriptola",command=kriptola_buton,width=15)
my_button.pack(pady=10)
def button_cevir():
    my_text.delete("1.0","end")
    sifre=my_entry2.get().strip()
    if sifre == "1234":
        with open(dosya, "rb") as f:
            for satir in f:
                    if satir.strip():
                        cozulmus_mesaj=cipher.decrypt(satir.strip()).decode("utf-8")
                        my_text.insert("end", cozulmus_mesaj+"\n")
                    else:
                        messagebox.showerror("Error","Please enter your true password")
    else:
        messagebox.showerror("Error","Please enter your password")
my_button2 = tkinter.Button(window,text="cevir",command=button_cevir,width=10)
my_button2.pack(pady=10)

window.mainloop()