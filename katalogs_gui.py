import tkinter as tk
from tkinter import messagebox
import json
import os

FAILA_NOSAUKUMS = "katalogs.json"

# Sākotnējie dati, ja JSON fails vēl neeksistē
sakuma_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def saglabat_datus():
    """Saglabā aktuālo kataloga sarakstu JSON failā."""
    try:
        with open(FAILA_NOSAUKUMS, "w", encoding="utf-8") as fails:
            json.dump(katalogs, fails, ensure_ascii=False, indent=4)
    except Exception as e:
        messagebox.showerror("Saglabāšanas kļūda", f"Neizdevās saglabāt datus: {e}")

def ieladet_datus():
    """Nolasa datus no JSON faila vai atgriež sākuma datus, ja faila nav."""
    if os.path.exists(FAILA_NOSAUKUMS):
        try:
            with open(FAILA_NOSAUKUMS, "r", encoding="utf-8") as fails:
                return json.load(fails)
        except Exception as e:
            messagebox.showerror("Ielādes kļūda", f"Bojāts datu fails, ielādēti sākuma dati.\nKļūda: {e}")
            return sakuma_dati.copy()
    else:
        return sakuma_dati.copy()

# Ielādējam datus pirms loga izveides
katalogs = ieladet_datus()
# Ja fails vēl neeksistēja, uzreiz izveidojam to ar sākuma datiem
if not os.path.exists(FAILA_NOSAUKUMS):
    saglabat_datus()

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    s = ievade_statuss.get().strip()

    if not n or not z:
        messagebox.showwarning("Brīdinājums", "Lūdzu, aizpildi nosaukumu un žanru!")
        return

    try:
        v = int(ievade_vertejums.get())
        if v < 0 or v > 10:
            messagebox.showerror("Kļūda", "Vērtējumam jābūt no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumā jāievada vesels skaitlis!")
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s if s else "Plānots"
    })

    # Saglabājam izmaiņas failā!
    saglabat_datus()

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("450x500")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)

tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
tips_var = tk.StringVar(value="Filma")
izvelne = tk.OptionMenu(logs, tips_var, "Filma", "Spēle")
izvelne.pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(logs)
ievade_statuss.pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()