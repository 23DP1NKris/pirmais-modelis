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
print()

# --- Bāzes līmenis (baseline) ---
# Atrodam apmācības kopā biežāko sugu, jo "muļķīgākais" modelis vienmēr minētu tieši to
biezaka_suga = y_train.value_counts().idxmax()

# Aprēķinām, cik precīzs būtu šāds minējums uz testa kopas, lai būtu ar ko salīdzināt īsto modeli
bazes_precizitate = (y_test == biezaka_suga).mean()
bazes_pareizi = int((y_test == biezaka_suga).sum())

print("Salīdzinājums ar bāzes līmeni:")
print(f"{'':<40}{'Precizitāte':>12}{'Pareizi':>12}")
print(f"{'Modelis (lēmumu koks)':<40}{precizitate:>12.3f}{f'{pareizi}/{len(y_test)}':>12}")
print(f"{'Bāzes līmenis (vienmēr ' + biezaka_suga + ')':<40}{bazes_precizitate:>12.3f}{f'{bazes_pareizi}/{len(y_test)}':>12}")
print()

starpiba = precizitate - bazes_precizitate
if starpiba > 0:
    print(f"Modelis pārspēj bāzes līmeni par {starpiba * 100:.1f} procentpunktiem "
          f"({precizitate * 100:.1f}% pret {bazes_precizitate * 100:.1f}%).")
else:
    print(f"Modelis NEPĀRSPĒJ bāzes līmeni: tā precizitāte ir {precizitate * 100:.1f}%, "
          f"bet vienmēr minot '{biezaka_suga}' sanāk {bazes_precizitate * 100:.1f}% "
          f"(starpība {starpiba * 100:.1f} procentpunkti), tātad modelis nav noderīgs.")
print()

# --- Svarīgākās kolonnas ---
# Lēmumu koks katrai pazīmei dod svaru (feature_importances_), kas parāda, cik ļoti tā palīdzēja atdalīt sugas
svari = pd.Series(modelis.feature_importances_, index=X.columns)

# One-hot kodēšana vienu kolonnu (piem. "Island") sadalīja vairākās ("Island_Dream", "Island_Torgersen"), tāpēc to svarus saskaitām atpakaļ pie sākotnējās kolonnas
def sakotneja_kolonna(nosaukums):
    for kolonna in kategoriskas:
        if nosaukums.startswith(kolonna + "_"):
            return kolonna
    return nosaukums

svari_pa_kolonnam = svari.groupby(sakotneja_kolonna).sum().sort_values(ascending=False)

print("Pazīmju svarīgums (sākotnējās kolonnas):")
for kolonna, svars in svari_pa_kolonnam.items():
    print(f"  {kolonna:<25}{svars:.3f}")
print()
print(f"Divas svarīgākās kolonnas: {svari_pa_kolonnam.index[0]} un {svari_pa_kolonnam.index[1]}")
print()

# --- Kļūdainās prognozes ---
# Apskatām konkrētas testa rindas, kurās modelis kļūdījās, lai saprastu, kur tas jūk
kludas = X_test[prognozes != y_test].copy()

if len(kludas) > 0:
    print(f"Testa rindas, kurās modelis kļūdījās ({len(kludas)}):")
    # Rādām sākotnējās (nekodētās) vērtības no tirs.csv, jo tās ir vieglāk lasīt nekā 0/1 kolonnas
    tabula = dati.loc[kludas.index, pazimes].copy()
    tabula["Īstā suga"] = y_test[kludas.index]
    tabula["Prognozētā suga"] = prognozes[prognozes != y_test]
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        print(tabula)
else:
    # Ja kļūdu nav, meklējam pareizo prognozi, kurā modelis bija visnedrošākais (mazākā varbūtība īstajai sugai)
    varbutibas = modelis.predict_proba(X_test)
    klases = list(modelis.classes_)
    ista_varbutiba = [varbutibas[i, klases.index(s)] for i, s in enumerate(y_test)]
    poz = int(pd.Series(ista_varbutiba).idxmin())
    idx = X_test.index[poz]
    print("Modelis testa kopā nekļūdījās nevienā rindā.")
    print(f"Visnedrošākā pareizā prognoze (rinda {idx}, varbūtība īstajai sugai {ista_varbutiba[poz]:.3f}):")
    print(dati.loc[idx, pazimes + [MERKIS]])
