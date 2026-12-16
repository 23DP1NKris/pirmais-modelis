# Rezultāti

## 1. Kas ir dati un no kurienes tie ir

Izmantoju Palmer Penguins datu kopas neapstrādāto versiju (`dati/penguins_raw.csv`). Tajā ir 344 rindas un 17 kolonnas – katra rinda ir viens pingvīns, kas novērots Palmera stacijā Antarktīdā (Anversa salas reģionā) 2007.–2009. gadā. Datus savāca Dr. Kristena Gormena (Palmer Station Antarctica LTER), un tie aprakstīti rakstā Gorman, Williams, Fraser (2014), PLoS ONE 9(3):e90081.

Failu lejupielādēju no repozitorija https://github.com/allisonhorst/palmerpenguins (fails `inst/extdata/penguins_raw.csv`), licence ir CC0 1.0 (publiskais domēns). Sīkāk viss ir ierakstīts `dati/AVOTS.txt`. Oriģinālo failu nemainu – `01_tirisana.py` to tikai nolasa un iztīrītos datus saglabā atsevišķā failā `tirs.csv`.

Datos ir trīs sugas: Adelie (152), Gentoo (124) un Chinstrap (68). Katram putnam ir sala (Biscoe, Dream, Torgersen), knābja garums un dziļums, spārna garums, ķermeņa masa, dzimums, olas dēšanas datums, asins izotopu mērījumi (Delta 15 N, Delta 13 C) un vēl dažas tehniskas kolonnas.

## 2. Kas bija nepareizi un ko es izdarīju

Sākumā bija **344 rindas**, beigās palika **333 rindas**, tātad izmestas **11 rindas**.

Izmestās rindas pēc iemesla:

| Iemesls | Izmestas rindas |
|---|---|
| Nav ķermeņa mēru (knābja garums/dziļums, spārna garums, masa) | 2 |
| Nav dzimuma (Sex) | 9 |
| Pilnīgi vienādas rindas (dublikāti) | 0 |
| **Kopā** | **11** |

Dzimums trūka 11 rindās, bet 2 no tām ir tie paši putni, kuriem nav arī ķermeņa mēru (viens Adelie un viens Gentoo), tāpēc tās jau bija izmestas pirmajā solī un dzimuma dēļ izmetu vēl tikai 9. Dublikātus pārbaudīju, bet to nebija.

Problēmas ar kolonnām (šeit izmetu kolonnas, nevis rindas):

- **Konstantas kolonnas** – `Region` visās 344 rindās ir "Anvers", `Stage` visās rindās ir "Adult, 1 Egg Stage". Tās neko neatšķir, tāpēc izmetu.
- **`studyName`** – tas ir tikai ekspedīcijas sezonas kods (PAL0708 u.c.), kas apraksta pētījumu, nevis putnu, tāpēc izmetu.
- **ID kolonnas** – `Sample Number` (kārtas numurs) un `Individual ID` (putna identifikators, 190 dažādas vērtības). Tās nedrīkst būt pazīmes, jo modelis tad iegaumētu numurus, nevis mācītos sugu, tāpēc izmetu.
- **`Comments`** – brīvs teksts, kas aizpildīts tikai 54 rindās (290 tukšas) un apraksta parauga problēmas, nevis putna īpašības, tāpēc izmetu.
- **Izotopu kolonnas** `Delta 15 N` (trūka 14 vērtības) un `Delta 13 C` (trūka 13) – izmetu kolonnas, nevis rindas. Pēc pārējās tīrīšanas tās vēl trūka 9 rindās, un šīs 9 rindas tādējādi saglabāju, jo sugu labi var noteikt arī pēc ķermeņa mēriem.

Citas izmaiņas:

- **`Date Egg`** bija saglabāts kā teksts (piem. "2007-11-11"). Pārvērtu to par datumu un izvilku gadu (`Gads`) un mēnesi (`Menesis`), pašu datuma kolonnu izmetu.
- **Sugu nosaukumi** bija gari un ar dažādiem lielajiem burtiem (piem. "Adelie Penguin (Pygoscelis adeliae)", "Gentoo penguin (Pygoscelis papua)"). Saīsināju līdz pirmajam vārdam: Adelie, Gentoo, Chinstrap.
- `Body Mass (g)` un `Flipper Length (mm)` trūkstošo vērtību dēļ bija nolasītas kā daļskaitļi – pēc tīrīšanas tās pārvērtu atpakaļ par veseliem skaitļiem.

Gala failā `tirs.csv` ir 333 rindas un 10 kolonnas, trūkstošo vērtību vairs nav (0). Sugu sadalījums: Adelie 146, Gentoo 119, Chinstrap 68.

## 3. Ko modelis paredz un cik labi

Modelis paredz pingvīna **sugu** (`Species`: Adelie, Gentoo vai Chinstrap) pēc 7 pazīmēm: knābja garuma un dziļuma, spārna garuma, ķermeņa masas, salas, dzimuma un `Clutch Completion`. Izmantoju lēmumu koku (`DecisionTreeClassifier`, `max_depth=4`).

Datus sadalīju stratificēti 75%/25% ar `random_state=42`: apmācībai 249 rindas, testam 84 rindas (37 Adelie, 30 Gentoo, 17 Chinstrap).

| | Precizitāte uz testa kopas | Pareizi |
|---|---|---|
| Modelis (lēmumu koks) | **0.964** (96.4%) | 81 no 84 |
| Bāzes līmenis (vienmēr minēt "Adelie") | 0.440 (44.0%) | 37 no 84 |

Modelis pārspēj bāzes līmeni par **52.4 procentpunktiem**. Bāzes līmenis vienmēr min biežāko sugu apmācības kopā (Adelie), un tas trāpa tikai 37 reizes no 84, bet modelis kļūdās tikai 3 reizes.

Vai starpība ir nozīmīga? Jā. Testa kopa nav liela (84 rindas, viena rinda ir apmēram 1.2 procentpunkti), tāpēc precīzais skaitlis 96.4% citā sadalījumā varētu būt par dažiem procentiem citāds. Bet starpība ir 44 pareizi uzminētas rindas vairāk (81 pret 37), un tik lielu atšķirību nevar izskaidrot ar nejaušību vai veiksmīgu sadalījumu – modelis tiešām ir iemācījies atšķirt sugas pēc mēriem.
