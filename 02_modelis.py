import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Fiksēts nejaušības skaitlis, lai sadalījums katru reizi būtu vienāds un rezultātus varētu atkārtot
RANDOM_STATE = 42

# Nolasām iztīrītos datus, ko izveidoja 01_tirisana.py
dati = pd.read_csv("tirs.csv")
print(f"Nolasītas {len(dati)} rindas un {dati.shape[1]} kolonnas no tirs.csv")
print()

# --- Mērķis un pazīmes ---
# Mērķis ir pingvīna suga - to modelim būs jāiemācās paredzēt
MERKIS = "Species"

# Skaitliskās pazīmes - ķermeņa mēri, kas tieši apraksta pašu putnu
skaitliskas = ["Culmen Length (mm)", "Culmen Depth (mm)", "Flipper Length (mm)", "Body Mass (g)"]

# Kategoriskās pazīmes - teksta kolonnas ar dažām vērtībām, kuras vēl jāpārvērš skaitļos
kategoriskas = ["Island", "Sex", "Clutch Completion"]

# "Gads" un "Menesis" neņemam, jo tie apraksta, kad notika novērojums, nevis kāds ir putns, un sugu no tiem paredzēt nebūtu jēgas
pazimes = skaitliskas + kategoriskas

X = dati[pazimes]
y = dati[MERKIS]

print(f"Mērķis: {MERKIS}")
print(f"Izmantotās pazīmes ({len(pazimes)}): {pazimes}")
print()

# --- Kategorisko kolonnu kodēšana ---
# Pārvēršam salas, dzimumu un "Clutch Completion" par 0/1 kolonnām (one-hot), jo scikit-learn modeļi strādā tikai ar skaitļiem
X = pd.get_dummies(X, columns=kategoriskas, drop_first=True, dtype=int)

print(f"Kolonnas pēc kodēšanas ({X.shape[1]}): {list(X.columns)}")
print()

# --- Sadalīšana apmācības un testa daļā ---
# Atstājam 25% datu testam un sadalām stratificēti, lai katrā daļā sugu proporcijas būtu tādas pašas kā visos datos (Chinstrap ir krietni mazāk nekā pārējo)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)

print(f"Apmācības kopa: {len(X_train)} rindas")
print(f"Testa kopa: {len(X_test)} rindas")
print()
print("Sugu skaits katrā kopā:")
print(pd.DataFrame({"Apmācība": y_train.value_counts(), "Tests": y_test.value_counts()}))
print()

# --- Modeļa apmācība ---
# Izvēlamies lēmumu koku ar ierobežotu dziļumu (4), lai tas neiemācītos apmācības datus no galvas un lai to būtu viegli saprast
modelis = DecisionTreeClassifier(max_depth=4, random_state=RANDOM_STATE)

# Apmācām modeli tikai uz apmācības kopas, testa kopu atstājam neaizskartu godīgai pārbaudei
modelis.fit(X_train, y_train)

# --- Novērtēšana uz testa kopas ---
# Paredzam sugu testa rindām un salīdzinām ar īstajām sugām
prognozes = modelis.predict(X_test)
precizitate = accuracy_score(y_test, prognozes)

pareizi = int((prognozes == y_test).sum())
print(f"Modelis: lēmumu koks (max_depth=4)")
print(f"Precizitāte uz testa kopas: {precizitate:.3f} ({pareizi} no {len(y_test)} pareizi)")
