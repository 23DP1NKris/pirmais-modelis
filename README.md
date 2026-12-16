# Pirmais modelis no nulles

Patstāvīgais darbs: pilns ceļš no neapstrādātiem datiem līdz mašīnmācīšanās modelim un secinājumiem.

Projektā tiek izmantota Palmer Penguins datu kopa (344 pingvīni no Antarktīdas, licence CC0). Vispirms neapstrādātie dati tiek iztīrīti, pēc tam ar scikit-learn tiek apmācīts lēmumu koks, kas pēc pingvīna mēriem (knābja garums un dziļums, spārna garums, svars, sala, dzimums) nosaka tā **sugu** (`Species`): Adelie, Chinstrap vai Gentoo. Modeļa precizitāte tiek salīdzināta ar bāzes līmeni, kas vienmēr min biežāko sugu.

## Repozitorija struktūra

```
dati/
  penguins_raw.csv   - oriģinālie, neapstrādātie dati (netiek mainīti)
  AVOTS.txt          - datu avots un licence
01_tirisana.py       - datu tīrīšana, izveido tirs.csv
02_modelis.py        - modeļa apmācība, novērtēšana un salīdzinājums ar bāzes līmeni
tirs.csv             - iztīrītie dati (01_tirisana.py rezultāts)
rezultati.md         - rezultāti, kļūdu analīze un secinājumi
requirements.txt     - vajadzīgās Python bibliotēkas
README.md            - šis fails
```

## Vajadzīgās bibliotēkas

- Python 3
- pandas
- scikit-learn

Tās ir norādītas failā `requirements.txt`.

## Kā palaist

```
pip install -r requirements.txt
python 01_tirisana.py
python 02_modelis.py
```

1. `01_tirisana.py` nolasa `dati/penguins_raw.csv`, izmet nevajadzīgās kolonnas (ID, konstantās kolonnas, komentārus), apstrādā trūkstošās vērtības, saīsina sugu nosaukumus un saglabā rezultātu `tirs.csv`. Oriģinālais fails netiek mainīts.
2. `02_modelis.py` nolasa `tirs.csv`, sadala datus apmācības un testa kopā (stratificēti, fiksēts `random_state`), apmāca lēmumu koku un izdrukā precizitāti, bāzes līmeni, divas svarīgākās kolonnas un rindas, kurās modelis kļūdījās.

Skripti jāpalaiž no repozitorija saknes mapes.

## Izvades piemērs

`01_tirisana.py` (saīsināti):

```
===== KOPSAVILKUMS =====
Rindu skaits sākumā: 344
Izmestās rindas pēc iemesla:
  Trūkst ķermeņa mēru (knābis, spārns, svars): 2
  Trūkst dzimuma (Sex): 9
  Pilnīgi vienādas rindas (dublikāti): 0
Kopā izmestas rindas: 11
Rindu skaits beigās: 333
Iztīrītie dati saglabāti failā tirs.csv
```

`02_modelis.py` (saīsināti):

```
Modelis: lēmumu koks (max_depth=4)
Precizitāte uz testa kopas: 0.964 (81 no 84 pareizi)

Salīdzinājums ar bāzes līmeni:
                                         Precizitāte     Pareizi
Modelis (lēmumu koks)                          0.964       81/84
Bāzes līmenis (vienmēr Adelie)                 0.440       37/84

Modelis pārspēj bāzes līmeni par 52.4 procentpunktiem (96.4% pret 44.0%).

Divas svarīgākās kolonnas: Flipper Length (mm) un Culmen Length (mm)
```

Sīkāka analīze un secinājumi ir failā [rezultati.md](rezultati.md).

## Datu avots

Palmer Penguins dati (Dr. Kristen Gorman, Palmer Station LTER), licence CC0. Sīkāk failā `dati/AVOTS.txt`.
