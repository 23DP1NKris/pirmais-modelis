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
