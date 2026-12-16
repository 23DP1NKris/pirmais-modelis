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

## 4. Divas svarīgākās kolonnas

Lēmumu koka pazīmju svarīgums (`feature_importances_`, one-hot kolonnas saskaitītas atpakaļ pie sākotnējās kolonnas):

| Kolonna | Svarīgums |
|---|---|
| **Flipper Length (mm)** | **0.527** |
| **Culmen Length (mm)** | **0.371** |
| Culmen Depth (mm) | 0.058 |
| Island | 0.023 |
| Body Mass (g) | 0.022 |
| Clutch Completion | 0.000 |
| Sex | 0.000 |

Divas svarīgākās kolonnas ir **spārna garums** un **knābja garums**, kopā tās dod gandrīz 90% no visa svarīguma.

Vai tas ir loģiski? Jā. Gentoo pingvīni ir krietni lielāki – to vidējais spārna garums ir 217 mm, bet Adelie 190 mm un Chinstrap 196 mm. Tāpēc koka pirmais jautājums ir "vai spārns ir garāks par 207.5 mm?", un tas vienā solī atdala gandrīz visus Gentoo. Adelie un Chinstrap spārni ir līdzīgi, bet atšķiras knābja garums: Adelie vidēji 38.8 mm, Chinstrap 48.8 mm, tāpēc otrais svarīgākais jautājums ir par knābja garumu. Tieši tā arī biologi šīs sugas atšķir – pēc izmēra un knābja formas.

Interesanti, ka knābja dziļums ir tikai trešajā vietā, lai gan Gentoo knābis ir daudz seklāks (vidēji 15.0 mm pret ~18.4 mm pārējām sugām). Tas ir tāpēc, ka Gentoo jau atdalīja spārna garums, un kokam to pašu informāciju vairs nevajadzēja otrreiz. Dzimumam ir svarīgums 0, un tas arī ir loģiski – katrā sugā ir gan tēviņi, gan mātītes, tāpēc dzimums sugu nepasaka. Sala ir maz svarīga, jo ķermeņa mēri jau gandrīz visu izšķir, lai gan datos Chinstrap dzīvo tikai uz Dream salas un uz Torgersen salas ir tikai Adelie.

## 5. Konkrēta rinda, kurā modelis kļūdās

Testa kopā modelis kļūdījās 3 rindās no 84 (divos gadījumos Gentoo nosauca par Adelie, vienā Adelie nosauca par Chinstrap). Izvēlējos šo:

`tirs.csv` rinda ar indeksu **125** (oriģinālajā failā `Sample Number` 132, `Individual ID` N73A2):

| Kolonna | Vērtība |
|---|---|
| Island | Torgersen |
| Clutch Completion | No |
| Culmen Length (mm) | 43.1 |
| Culmen Depth (mm) | 19.2 |
| Flipper Length (mm) | 197 |
| Body Mass (g) | 3500 |
| Sex | MALE |
| Gads / Menesis | 2009 / 11 (olas datums 2009-11-23) |
| **Īstā suga** | **Adelie** |
| **Modeļa prognoze** | **Chinstrap** (varbūtība 1.00) |

Kāpēc modelis kļūdījās tieši šeit? Šis ir neparasts Adelie tēviņš – viņa knābis ir 43.1 mm garš, bet Adelie vidēji ir 38.8 mm, tātad knābis ir garāks nekā gandrīz visiem citiem Adelie un jau tuvu Chinstrap izmēriem. Koks gāja pa šādu ceļu:

1. spārns 197 mm ≤ 207.5 → nav Gentoo;
2. knābja garums 43.1 ≤ 43.35 → drīzāk Adelie, bet
3. knābja garums 43.1 > 42.35 → nonāk šaurā starpzonā;
4. ķermeņa masa 3500 g ≤ 3837.5 → lapa, kurā apmācības kopā bija tikai **3 putni, visi Chinstrap**.

Tātad kļūda radās šaurā robežas zonā (knābis starp 42.35 un 43.35 mm), kur kokam bija ļoti maz piemēru – tikai 7 apmācības putni – un lēmums balstījās uz 3 rindām. Tāpēc arī varbūtība 1.00 ir maldinoša: modelis bija "pilnīgi pārliecināts", lai gan tam bija tikai 3 piemēri. Vislielākais smieklīgums ir tas, ka putns dzīvo uz **Torgersen** salas, kur datos nav neviena Chinstrap pingvīna (tur ir tikai Adelie), bet šajā zarā koks salu vispār nepārbaudīja. Cilvēks, zinot salu, šo putnu uzreiz nosauktu par Adelie. Turklāt šim putnam ligzdā nebija pilna dējuma (`Clutch Completion` = No, oriģinālajā komentārā "Nest never observed with full clutch."), bet tas nav iemesls kļūdai – modelim šī kolonna nav svarīga.

## 6. Kam šo modeli NEDRĪKST izmantot

Modeli nedrīkst izmantot, lai noteiktu sugu **pingvīniem no citām vietām vai citām sugām**, piemēram, ja kāds izmēra imperatorpingvīnu vai karaļpingvīnu un gribētu, lai modelis pasaka, kas tas ir. Modelis zina tikai trīs sugas (Adelie, Chinstrap, Gentoo) un **vienmēr** atbildēs ar vienu no tām, pat ja putns ir pavisam cits – lielu karaļpingvīnu ar garu spārnu tas droši vien nosauktu par Gentoo un vēl ar varbūtību 1.00. Turklāt modelis mācījās tikai uz 333 putniem no trim salām Anversa salas reģionā 2007.–2009. gadā, un daļa tā "zināšanu" ir saistīta ar šīm konkrētajām salām (piem., ka uz Torgersen dzīvo tikai Adelie), kas citur nav spēkā. Tāpēc, piemēram, populāciju uzskaitē vai aizsardzības lēmumos citā kolonijā šī modeļa atbildēm nevar uzticēties – tas nekad nepateiks "nezinu" un nevar atpazīt, ka putns ir ārpus tā, ko tas ir redzējis.

## Pašvērtējums

Vislabāk izdevās datu tīrīšana, jo katru izmesto rindu un kolonnu varu pamatot ar konkrētu problēmu šajos datos, un modelis ar 96.4% precizitāti skaidri pārspēj bāzes līmeni (44.0%). Neizdevās tik labi novērtēt rezultāta stabilitāti, jo pārbaudīju tikai vienu datu sadalījumu ar 84 testa rindām, un tāpēc nezinu, cik ļoti precizitāte mainītos ar citu `random_state`. Nākamreiz es izmantotu krosvalidāciju un salīdzinātu lēmumu koku vēl ar kādu citu modeli, kā arī pārbaudītu, vai izotopu kolonnas (Delta 15 N, Delta 13 C) uzlabo rezultātu.
