import pandas as pd

# Neapstrādāto datu fails - to tikai lasām, oriģinālu nekad nemainām
AVOTS = "dati/penguins_raw.csv"

# Nolasām datus tieši tādus, kādi tie tika lejupielādēti
dati = pd.read_csv(AVOTS)

sakuma_rindas = len(dati)
print(f"Rindu skaits sākumā: {sakuma_rindas}")
print(f"Kolonnu skaits: {dati.shape[1]}")
print()

# Apskatām kolonnu datu tipus, lai redzētu, kas ir nolasīts kā teksts, bet būtu jābūt skaitlim vai datumam
print("Kolonnu datu tipi:")
print(dati.dtypes)
print()

# Saskaitām trūkstošās vērtības katrā kolonnā, lai zinātu, ar ko būs jātiek galā tīrīšanā
print("Trūkstošās vērtības katrā kolonnā:")
print(dati.isna().sum())
print()

# --- Kolonnas, kuras nedrīkst izmantot kā pazīmes ---
kolonnas_sakuma = dati.shape[1]

# Izmetam "Region", jo visās 344 rindās tur ir viena un tā pati vērtība "Anvers", tātad tā neko neatšķir starp sugām
dati = dati.drop(columns=["Region"])

# Izmetam "Stage", jo visās rindās tur ir "Adult, 1 Egg Stage" un konstanta kolonna modelim neko nedod
dati = dati.drop(columns=["Stage"])

# Izmetam "studyName", jo tas ir tikai ekspedīcijas sezonas kods (PAL0708 u.c.), kas raksturo pētījuma organizāciju, nevis pašu pingvīnu
dati = dati.drop(columns=["studyName"])

# Izmetam "Sample Number", jo tas ir tikai parauga kārtas numurs tabulā, un modelis no tā varētu "iemācīties" numerāciju, nevis sugu
dati = dati.drop(columns=["Sample Number"])

# Izmetam "Individual ID", jo tas ir katra putna identifikators (190 dažādas vērtības), kas pats par sevi nav īpašība un tikai ļautu modelim iegaumēt putnus
dati = dati.drop(columns=["Individual ID"])

# Izmetam "Comments", jo tas ir brīvs pētnieku teksts, kas aizpildīts tikai 54 rindās no 344 un apraksta parauga problēmas, nevis putna pazīmes
dati = dati.drop(columns=["Comments"])

print(f"Izmestas {kolonnas_sakuma - dati.shape[1]} kolonnas, kuras nav derīgas kā pazīmes")
print(f"Atlikušās kolonnas ({dati.shape[1]}): {list(dati.columns)}")
print(f"Rindu skaits pēc kolonnu izmešanas (rindas vēl netiek mestas ārā): {len(dati)}")
print()

# --- Trūkstošās vērtības ---
# Šeit glabāsim, cik rindas izmestas un kāpēc, lai beigās varētu izdrukāt katru iemeslu atsevišķi
izmestas = {}

# Izmetam rindas bez ķermeņa mēriem, jo 2 putniem (pa vienam Adelie un Gentoo) nav izmērīts neviens no četriem mēriem un tieši tie ir galvenās pazīmes sugas noteikšanai
meri = ["Culmen Length (mm)", "Culmen Depth (mm)", "Flipper Length (mm)", "Body Mass (g)"]
pirms = len(dati)
dati = dati.dropna(subset=meri)
izmestas["Trūkst ķermeņa mēru (knābis, spārns, svars)"] = pirms - len(dati)

# Izmetam rindas bez dzimuma, nevis aizpildām tās, jo tādu ir tikai dažas un uzminēts dzimums būtu izdomāti dati, bet pārējās rindās dzimums ir noderīga pazīme (tēviņi ir lielāki)
pirms = len(dati)
dati = dati.dropna(subset=["Sex"])
izmestas["Trūkst dzimuma (Sex)"] = pirms - len(dati)

# Izmetam abas izotopu kolonnas, nevis rindas, jo asins analīzes nav veiktas visiem putniem un rindu mešana mums atņemtu vēl vairāk pingvīnu, bet sugu labi atšķir jau ķermeņa mēri
trukst_izotopu = int(dati[["Delta 15 N (o/oo)", "Delta 13 C (o/oo)"]].isna().any(axis=1).sum())
dati = dati.drop(columns=["Delta 15 N (o/oo)", "Delta 13 C (o/oo)"])
print(f"Izmestas izotopu kolonnas Delta 15 N un Delta 13 C (tās trūka {trukst_izotopu} rindās, kuras tādējādi saglabājām)")

print("Izmestās rindas pēc iemesla:")
for iemesls, skaits in izmestas.items():
    print(f"  {iemesls}: {skaits}")
print(f"Kopā izmestas rindas: {sakuma_rindas - len(dati)}")
print(f"Atlikušās rindas: {len(dati)}")
print(f"Vēl palikušās trūkstošās vērtības: {int(dati.isna().sum().sum())}")
