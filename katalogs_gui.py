import tkinter as tk  # Importē Tkinter bibliotēku grafiskā loga izveidei
from tkinter import messagebox  # Importē ziņojumu logus (brīdinājumiem un kļūdām)
import json  # Importē JSON moduli datu saglabāšanai un nolasīšanai failā
import os  # Importē OS moduli, lai pārbaudītu, vai fails eksistē

FAILA_NOSAUKUMS = "katalogs.json"  # Definē faila nosaukumu, kurā glabāsies dati

# Izveido sākotnējo sarakstu, ko izmantot, ja datu fails vēl neeksistē
sakuma_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def saglabat_datus():  # Definē funkciju datu saglabāšanai failā
    try:  # Sāk kļūdu pārtveršanas bloku
        with open(FAILA_NOSAUKUMS, "w", encoding="utf-8") as fails:  # Atver failu rakstīšanas režīmā ar latviešu burtu atbalstu
            json.dump(katalogs, fails, ensure_ascii=False, indent=4)  # Ieraksta sarakstu JSON formātā ar atkāpēm
    except Exception as e:  # Ja saglabāšanas laikā rodas kļūda
        messagebox.showerror("Saglabāšanas kļūda", f"Neizdevās saglabāt datus: {e}")  # Parāda kļūdas paziņojumu

def ieladet_datus():  # Definē funkciju datu ielādei no faila
    if os.path.exists(FAILA_NOSAUKUMS) and os.path.getsize(FAILA_NOSAUKUMS) > 0:  # Pārbauda, vai fails eksistē un nav tukšs
        try:  # Sāk kļūdu pārtveršanas bloku
            with open(FAILA_NOSAUKUMS, "r", encoding="utf-8") as fails:  # Atver failu lasīšanas režīmā
                return json.load(fails)  # Nolasa un atgriež JSON datus kā Python sarakstu
        except Exception as e:  # Ja fails ir bojāts
            messagebox.showerror("Ielādes kļūda", f"Bojāts datu fails, ielādēti sākuma dati.\nKļūda: {e}")  # Parāda kļūdas logu
            return sakuma_dati.copy()  # Atgriež sākuma datu kopiju
    else:  # Ja faila vēl nav vai tas ir tukšs
        return sakuma_dati.copy()  # Atgriež sākuma datu kopiju

katalogs = ieladet_datus()  # Ielādē datus mainīgajā 'katalogs'
if not os.path.exists(FAILA_NOSAUKUMS) or os.path.getsize(FAILA_NOSAUKUMS) == 0:  # Pārbauda, vai fails jāizveido no jauna
    saglabat_datus()  # Izveido failu un saglabā tajā sākuma datus

def atjaunot_sarakstu():  # Definē funkciju saraksta vizuālai atjaunošanai logā
    saraksta_logs.delete(0, tk.END)  # Izdzēš visus esošos ierakstus no saraksta loga
    for ieraksts in katalogs:  # Cikls, kas iet cauri katram ierakstam katalogā
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']} | {ieraksts['zanrs']}) — {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"  # Noformē rindiņas tekstu
        saraksta_logs.insert(tk.END, teksts)  # Ievieto noformēto tekstu saraksta loga beigās

def pievienot_ierakstu():  # Definē funkciju jauna ieraksta pievienošanai
    n = ievade_nosaukums.get().strip()  # Nolasa nosaukumu un noņem liekās atstarpes
    t = tips_var.get()  # Nolasa izvēlēto tipu (Filma/Spēle) no izvēlnes
    z = ievade_zanrs.get().strip()  # Nolasa žanru un noņem liekās atstarpes
    s = statuss_var.get()  # Nolasa izvēlēto statusu (Plānots/Pabeigts) no izvēlnes

    if not n or not z:  # Pārbauda, vai nosaukums vai žanrs nav atstāts tukšs
        messagebox.showwarning("Brīdinājums", "Lūdzu, aizpildi gan nosaukumu, gan žanru!")  # Parāda brīdinājumu
        return  # Pārtrauc funkcijas izpildi

    try:  # Sāk pārbaudi, vai vērtējums ir derīgs skaitlis
        v = int(ievade_vertejums.get())  # Pārvērš ievadīto tekstu par veselu skaitli
        if v < 0 or v > 10:  # Pārbauda, vai skaitlis ir robežās no 0 līdz 10
            messagebox.showerror("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")  # Parāda kļūdu, ja ārpus robežām
            return  # Pārtrauc funkcijas izpildi
    except ValueError:  # Ja ievadīti burti vai lauks ir tukšs
        messagebox.showerror("Kļūda", "Vērtējumā jāievada vesels skaitlis!")  # Parāda kļūdu
        return  # Pārtrauc funkcijas izpildi

    katalogs.append({  # Pievieno jaunu vārdnīcu (ierakstu) kataloga sarakstam
        "nosaukums": n,  # Saglabā nosaukumu
        "tips": t,  # Saglabā tipu
        "zanrs": z,  # Saglabā žanru
        "vertejums": v,  # Saglabā vērtējumu
        "statuss": s  # Saglabā statusu
    })

    saglabat_datus()  # Saglabā atjaunoto sarakstu JSON failā

    ievade_nosaukums.delete(0, tk.END)  # Notīra nosaukuma ievades lauku
    tips_var.set("Filma")  # Atgriež tipa izvēlni uz noklusējumu "Filma"
    ievade_zanrs.delete(0, tk.END)  # Notīra žanra ievades lauku
    ievade_vertejums.delete(0, tk.END)  # Notīra vērtējuma ievades lauku
    statuss_var.set("Plānots")  # Atgriež statusa izvēlni uz noklusējumu "Plānots"
    atjaunot_sarakstu()  # Atjauno redzamo sarakstu logā

def dzest_ierakstu():  # Definē funkciju izvēlētā ieraksta dzēšanai
    izveletais = saraksta_logs.curselection()  # Iegūst sarakstā ieklikšķinātās rindas indeksu
    if not izveletais:  # Pārbauda, vai lietotājs ir kaut ko izvēlējies
        messagebox.showwarning("Brīdinājums", "Vispirms uzspied uz filmas vai spēles sarakstā!")  # Brīdina, ja nekas nav izvēlēts
        return  # Pārtrauc funkcijas izpildi

    indekss = izveletais[0]  # Paņem pirmo izvēlēto rindas numuru
    nosaukums = katalogs[indekss]["nosaukums"]  # Atrod izvēlētā ieraksta nosaukumu paziņojumam

    if messagebox.askyesno("Apstiprināt dzēšanu", f"Vai tiešām vēlies dzēst '{nosaukums}'?"):  # Prasa lietotājam apstiprinājumu
        katalogs.pop(indekss)  # Izdzēš ierakstu no saraksta pēc tā indeksa
        saglabat_datus()  # Saglabā izmaiņas JSON failā
        atjaunot_sarakstu()  # Atjauno redzamo sarakstu logā

# --- LOGA UN VIZUĀLĀ NOFORMĒJUMA IZVEIDE ---

logs = tk.Tk()  # Izveido galveno programmas logu
logs.title("Filmu un spēļu katalogs v1.0")  # Uzstāda loga virsrakstu
logs.geometry("540x640")  # Palielina loga augstumu, lai poga apakšā būtu pilnībā redzama
logs.configure(bg="#f0f4f8")  # Uzstāda gaiši zilganpelēku fona krāsu logam
logs.resizable(False, False)  # Aizliedz mainīt loga izmēru, lai nesabojātu izkārtojumu

virsraksts = tk.Label(logs, text="🎬 Mans filmu un spēļu katalogs", font=("Segoe UI", 16, "bold"), bg="#f0f4f8", fg="#1e293b")  # Izveido galveno virsrakstu
virsraksts.pack(pady=(15, 10))  # Novieto virsrakstu logā ar atstarpēm augšā un apakšā

saraksta_ramis = tk.Frame(logs, bg="#f0f4f8")  # Izveido rāmi sarakstam un tā ritjoslai
saraksta_ramis.pack(pady=5, padx=20)  # Novieto rāmi logā

ritjosla = tk.Scrollbar(saraksta_ramis)  # Izveido vertikālo ritjoslu (scrollbar)
ritjosla.pack(side=tk.RIGHT, fill=tk.Y)  # Novieto ritjoslu rāmja labajā pusē

saraksta_logs = tk.Listbox(saraksta_ramis, width=62, height=10, font=("Segoe UI", 10), bg="#ffffff", fg="#0f172a", selectbackground="#3b82f6", yscrollcommand=ritjosla.set)  # Izveido saraksta logu un piesaista ritjoslu
saraksta_logs.pack(side=tk.LEFT)  # Novieto saraksta logu rāmja kreisajā pusē
ritjosla.config(command=saraksta_logs.yview)  # Savieno ritjoslas kustību ar saraksta ritināšanu

poga_dzest = tk.Button(logs, text="🗑️ Dzēst izvēlēto", command=dzest_ierakstu, font=("Segoe UI", 10, "bold"), bg="#ef4444", fg="white", activebackground="#dc2626", relief=tk.FLAT, padx=12, pady=4, cursor="hand2")  # Izveido sarkanu dzēšanas pogu
poga_dzest.pack(pady=(5, 15))  # Novieto dzēšanas pogu zem saraksta

ievades_ramis = tk.LabelFrame(logs, text=" Pievienot jaunu ierakstu ", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#334155", padx=20, pady=15)  # Izveido baltu rāmi ar virsrakstu ievades laukiem
ievades_ramis.pack(padx=20, fill="x")  # Novieto ievades rāmi logā un izstiepj pa visu platumu

tk.Label(ievades_ramis, text="Nosaukums:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=0, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Nosaukums:" 0. rindā
ievade_nosaukums = tk.Entry(ievades_ramis, width=32, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1)  # Izveido ievades lauku nosaukumam
ievade_nosaukums.grid(row=0, column=1, pady=5, padx=(10, 0))  # Novieto nosaukuma lauku blakus uzrakstam

tk.Label(ievades_ramis, text="Tips:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=1, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Tips:" 1. rindā
tips_var = tk.StringVar(value="Filma")  # Izveido mainīgo tipa izvēlnei ar sākuma vērtību "Filma"
izvelne_tips = tk.OptionMenu(ievades_ramis, tips_var, "Filma", "Spēle")  # Izveido nolaižamo izvēlni (OptionMenu) tipam
izvelne_tips.config(width=27, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1, highlightthickness=0)  # Noformē tipa izvēlnes izskatu
izvelne_tips.grid(row=1, column=1, pady=5, padx=(10, 0), sticky="w")  # Novieto tipa izvēlni 1. rindā

tk.Label(ievades_ramis, text="Žanrs:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=2, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Žanrs:" 2. rindā
ievade_zanrs = tk.Entry(ievades_ramis, width=32, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1)  # Izveido ievades lauku žanram
ievade_zanrs.grid(row=2, column=1, pady=5, padx=(10, 0))  # Novieto žanra lauku 2. rindā

tk.Label(ievades_ramis, text="Vērtējums (0-10):", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=3, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Vērtējums:" 3. rindā
ievade_vertejums = tk.Entry(ievades_ramis, width=32, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1)  # Izveido ievades lauku vērtējumam
ievade_vertejums.grid(row=3, column=1, pady=5, padx=(10, 0))  # Novieto vērtējuma lauku 3. rindā

tk.Label(ievades_ramis, text="Statuss:", font=("Segoe UI", 10), bg="#ffffff", fg="#334155").grid(row=4, column=0, sticky="w", pady=5)  # Izveido uzrakstu "Statuss:" 4. rindā
statuss_var = tk.StringVar(value="Plānots")  # Izveido mainīgo statusa izvēlnei ar sākuma vērtību "Plānots"
izvelne_statuss = tk.OptionMenu(ievades_ramis, statuss_var, "Plānots", "Pabeigts")  # Izveido nolaižamo izvēlni (OptionMenu) statusam
izvelne_statuss.config(width=27, font=("Segoe UI", 10), bg="#f8fafc", relief=tk.SOLID, bd=1, highlightthickness=0)  # Noformē statusa izvēlnes izskatu
izvelne_statuss.grid(row=4, column=1, pady=5, padx=(10, 0), sticky="w")  # Novieto statusa izvēlni 4. rindā

poga_pievienot = tk.Button(logs, text="➕ Pievienot katalogam", command=pievienot_ierakstu, font=("Segoe UI", 11, "bold"), bg="#10b981", fg="white", activebackground="#059669", relief=tk.FLAT, padx=20, pady=8, cursor="hand2")  # Izveido zaļu pievienošanas pogu
poga_pievienot.pack(pady=15)  # Novieto pievienošanas pogu loga apakšā

atjaunot_sarakstu()  # Pirmo reizi aizpilda saraksta logu ar ielādētajiem datiem
logs.mainloop()  # Palaiž Tkinter galveno ciklu, kas uztur logu atvērtu