import tkinter as tk  # Importē Tkinter bibliotēku grafiskā loga izveidei
from tkinter import messagebox  # Importē ziņojumu logus (brīdinājumiem un kļūdām)
import json  # Importē JSON moduli datu saglabāšanai un nolasīšanai failā
import os  # Importē OS moduli, lai pārbaudītu, vai fails eksistē
import random  # Importē random moduli nejauša CAPTCHA koda un līniju ģenerēšanai
import string  # Importē string moduli, lai ērti dabūtu lielos burtus un ciparus

FAILA_NOSAUKUMS = "katalogs.json"  # Definē faila nosaukumu, kurā glabāsies dati

def parbaudit_captcha():  # Definē funkciju, kas parāda CAPTCHA pārbaudes logu pirms kataloga atvēršanas
    rezultats = {"izdevas": False}  # Saglabā informāciju, vai lietotājs veiksmīgi ievadīja kodu
    pareizais_kods = {"teksts": ""}  # Saglabā pašreizējo ģenerēto CAPTCHA kodu

    captcha_logs = tk.Tk()  # Izveido atsevišķu logu CAPTCHA pārbaudei
    captcha_logs.title("Drošības pārbaude (CAPTCHA)")  # Uzstāda CAPTCHA loga virsrakstu
    captcha_logs.geometry("360x250")  # Uzstāda CAPTCHA loga izmēru
    captcha_logs.configure(bg="#f0f4f8")  # Uzstāda fona krāsu
    captcha_logs.resizable(False, False)  # Aizliedz mainīt loga izmēru

    tk.Label(captcha_logs, text="🤖 Pierādi, ka neesi robots!", font=("Segoe UI", 12, "bold"), bg="#f0f4f8", fg="#1e293b").pack(pady=(12, 8))  # Virsraksts

    audekla_ramis = tk.Frame(captcha_logs, bg="#f0f4f8")  # Rāmis zīmējumam un atjaunošanas pogai
    audekla_ramis.pack(pady=5)  # Novieto rāmi logā

    audekls = tk.Canvas(audekla_ramis, width=200, height=65, bg="#ffffff", highlightthickness=1, highlightbackground="#cbd5e1")  # Izveido zīmēšanas laukumu CAPTCHA kodam
    audekls.pack(side=tk.LEFT, padx=(0, 8))  # Novieto laukumu kreisajā pusē

    def generet_kodu():  # Funkcija, kas uzzīmē jaunu nejaušu CAPTCHA kodu
        audekls.delete("all")  # Notīra iepriekšējo zīmējumu
        simboli = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # Simboli bez viegli sajaucamiem burtiem (O, 0, I, 1)
        kods = "".join(random.choices(simboli, k=5))  # Izvēlas 5 nejaušus simbolus
        pareizais_kods["teksts"] = kods  # Saglabā pareizo atbildi

        # Uzzīmē traucējošas līnijas fonā
        for _ in range(6):  # Cikls 6 līnijām
            x1, y1 = random.randint(0, 200), random.randint(0, 65)  # Sākuma koordinātas
            x2, y2 = random.randint(0, 200), random.randint(0, 65)  # Beigu koordinātas
            krasa = random.choice(["#94a3b8", "#cbd5e1", "#64748b", "#93c5fd"])  # Nejauša gaiša krāsa
            audekls.create_line(x1, y1, x2, y2, fill=krasa, width=2)  # Uzzīmē līniju

        # Uzzīmē katru simbolu nedaudz citā augstumā, leņķī un krāsā
        for i, burts in enumerate(kods):  # Iet cauri katram no 5 simboliem
            x = 25 + i * 36  # Aprēķina horizontālo pozīciju
            y = random.randint(25, 42)  # Nejaušs vertikālais novirzījums
            lenkis = random.randint(-25, 25)  # Nejaušs burta pagrieziena leņķis
            krasa = random.choice(["#0f172a", "#1d4ed8", "#b91c1c", "#047857", "#6d28d9"])  # Tumša teksta krāsa
            audekls.create_text(x, y, text=burts, font=("Courier New", 20, "bold"), fill=krasa, angle=lenkis)  # Uzzīmē simbolu

        # Uzzīmē traucējošus punktus pa virsu
        for _ in range(35):  # Cikls 35 punktiem
            px, py = random.randint(0, 200), random.randint(0, 65)  # Nejaušas punkta koordinātas
            audekls.create_oval(px, py, px+2, py+2, fill="#475569", outline="")  # Uzzīmē mazu punktu

    poga_jauns = tk.Button(audekla_ramis, text="🔄", command=generet_kodu, font=("Segoe UI", 12), bg="#e2e8f0", relief=tk.FLAT, padx=8, pady=12, cursor="hand2")  # Poga koda maiņai
    poga_jauns.pack(side=tk.LEFT)  # Novieto pogu blakus CAPTCHA attēlam

    tk.Label(captcha_logs, text="Ievadi redzamos simbolus:", font=("Segoe UI", 9), bg="#f0f4f8", fg="#475569").pack(pady=(5, 2))  # Instrukcijas teksts
    ievade_captcha = tk.Entry(captcha_logs, width=20, font=("Segoe UI", 12, "bold"), justify="center", relief=tk.SOLID, bd=1)  # Ievades lauks kodam
    ievade_captcha.pack(pady=4)  # Novieto ievades lauku
    ievade_captcha.focus()  # Automātiski ieliek kursoru ievades laukā

    def apstiprinat(event=None):  # Funkcija ievadītā koda pārbaudei (strādā arī ar Enter taustiņu)
        ievaditais = ievade_captcha.get().strip().upper()  # Nolasa tekstu un pārvērš par lielajiem burtiem
        if ievaditais == pareizais_kods["teksts"]:  # Pārbauda, vai sakrīt ar ģenerēto kodu
            rezultats["izdevas"] = True  # Atzīmē, ka pārbaude ir izieta
            captcha_logs.destroy()  # Aizver CAPTCHA logu
        else:  # Ja kods ir nepareizs
            messagebox.showerror("Nepareizs kods", "Simboli nesakrīt! Mēģini vēlreiz.")  # Parāda kļūdu
            ievade_captcha.delete(0, tk.END)  # Notīra ievades lauku
            generet_kodu()  # Uzģenerē jaunu kodu

    captcha_logs.bind("<Return>", apstiprinat)  # Ļauj apstiprināt kodu, nospiežot Enter taustiņu

    poga_turpinat = tk.Button(captcha_logs, text="Turpināt", command=apstiprinat, font=("Segoe UI", 10, "bold"), bg="#3b82f6", fg="white", activebackground="#2563eb", relief=tk.FLAT, padx=20, pady=5, cursor="hand2")  # Apstiprināšanas poga
    poga_turpinat.pack(pady=10)  # Novieto pogu logā

    generet_kodu()  # Uzģenerē pirmo CAPTCHA kodu loga atvēršanas brīdī
    captcha_logs.mainloop()  # Uztur CAPTCHA logu atvērtu, līdz tas tiek aizvērts
    return rezultats["izdevas"]  # Atgriež True (ja izdevās) vai False (ja logs tika aizvērts ar X)

# --- PALAIŽAM CAPTCHA PĀRBAUDI PIRMS PROGRAMMAS ATVĒRŠANAS ---
if not parbaudit_captcha():  # Ja lietotājs aizvēra CAPTCHA logu bez pareiza koda ievades
    raise SystemExit  # Pilnībā aptur programmu un neatver katalogu

# --- TĀLĀK SEKO GALVENĀ KATALOGA PROGRAMMA ---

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
logs.title("Filmu un spēļu katalogs v1.1")  # Uzstāda loga virsrakstu
logs.geometry("540x640")  # Uzstāda loga izmēru, lai pilnībā ietilptu arī apakšējā poga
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