# Feller-Blindabdeckung „Klingel links“

Nachbau des Einsatzes einer **Feller EDIZIOdue Blindabdeckung 60 × 60 mm** (Original 751.F.61 bzw. 751.FMI.61,
Rückseite beschriftet M207292) mit zweifarbigem Hinweis: oben „Klingel“, unten „links“, links neben der
Schraube ein Pfeil nach links, rechts eine Glocke, außen eine schwarze Doppellinie. Der Einsatz ersetzt die
vergilbte Original-Platte mit Klebestreifen „← ♪ Klingel links“ und wird mit der **Original-Kunststoffschraube**
im vorhandenen Feller-Rahmen (88 × 88 mm) und der Traverse befestigt.

![Vorder- und Rückseite](bilder/vorschau.png)

## Versionen

| Version | Stand | Hinweis |
|---|---|---|
| **1** | 18.12.2026 | **aktuell, noch nicht gedruckt.** Schraubensitz nach Foto der Original-Schraube, Schnappring rastet hinter der Nabe ein. |

## Eckdaten

| | |
|---|---|
| Einsatz | 59,8 × 59,8 × 2 mm (Feller-Massbild 60 × 60 × 2, 0,2 mm Druckspiel), Ecken R 1, Fase 0,3 an der Sichtkante |
| Nabe hinten | Ø18, Rückseite bei 3,5 mm |
| Zapfen hinten | 4 × Ø2,8 × 3,5 mm bei ±24 mm (wie Original, aus Foto entzerrt) |
| Motiv | 0,4 mm tief bündig eingelegt (2 Lagen), Schrift Inter Bold, Großbuchstaben ca. 8,6 mm hoch |
| Doppellinie | Kante 1,6 mm bis zum Rand, Abstand 1,1 mm, Innenlinie 0,8 mm |

Quellen der Maße: Feller-Massbilder [EDIZIOdue F](https://mam.feller.ch/public/M-1725963583) (Einsatz)
und [EDIZIOdue FMI](https://mam.feller.ch/public/M-1725954962) (Rahmen); Schraube und Zapfen aus Fotos vermessen,
Massstab über eine gedruckte Passprobe abgeglichen.

## Original-Schraube und Schraubensitz

![Schnitt durch den Schraubensitz](bilder/schnitt_schraubensitz.png)

Die Feller-Schraube ist eine hohle Kunststoffschraube mit Schnappring (unverlierbar). Ungefähre Maße (±0,3 mm):

| Abschnitt | Durchmesser | Länge |
|---|---|---|
| Kopfscheibe mit Schlitz | 12,2 | 1,1 |
| Kegel unter dem Kopf | 12,2 → 7,7 | 1,6 |
| Hals | 6,5 | 1,1 |
| Schnappring (geschlitzt, federnd) | 10,3 | 1,1 |
| Gewinde | ca. 8,3, Steigung ca. 1,1 | ca. 9 |

Der Sitz im Einsatz: Vertiefung Ø12,6 × 1,15 mm für die Kopfscheibe, darunter ein Kegel im Winkel der Schraube
bis Ø9,5, dann Durchgang Ø9,5 bis zum Nabenende. Der Kopf liegt ca. 0,15 mm unter der Oberfläche,
der Schnappring rastet mit ca. 0,4 mm Spiel hinter der Nabe ein.

## Teile (Ordner `stl/`)

| Datei | Material | Anzahl | Hinweis |
|---|---|---|---|
| `platte_weiss.stl` | PETG, weiß | 1 | Einsatz mit Schraubensitz und Zapfen |
| `motiv_schwarz.stl` | PETG, schwarz | 1 | 0,4-mm-Einlage, gehört mit `platte_weiss.stl` zu einem Objekt |
| `sitzprobe.stl` | PETG | 1 | optional, 24 × 24 mm, gleicher Schraubensitz zum Testen (ca. 1,5 g) |

## Druckhinweise (Bambu Lab P2S)

- **Fertiges Bambu-Studio-Projekt:** `bambu/blindabdeckung_klingel_P2S.3mf` mit zwei Platten
  (1 Sitzprobe, 2 Klingel). P2S, 0,4-mm-Düse, 0.20mm Standard, Bambu PETG HF, Textured PEI.
  Filament 1 weiß (Platte), Filament 2 schwarz (Motiv). Vor dem Druck den AMS-Fächern zuordnen.
  Das Projekt wurde nach dem Bambu-Studio-Quellcode erzeugt und in PrusaSlicer geprüft, aber noch nicht in Bambu Studio geöffnet.
- **Lage:** Sichtseite unten auf dem Bett, Zapfen zeigen nach oben. Keine Stützen nötig
  (der Kegel im Schraubensitz hat ca. 55°).
- **Zweifarbig nur mit AMS:** Schwarz liegt in den ersten 2 Lagen neben Weiß.
- **Selbst laden:** `platte_weiss.stl` und `motiv_schwarz.stl` gemeinsam importieren und „als ein Objekt laden“ bestätigen.
- **PETG:** auf der glatten Platte Klebestift als Trennschicht; Filament bei Fadenbildung trocknen.
- Zuerst die Sitzprobe drucken und prüfen, ob die Schraube einrastet und der Kopf bündig liegt.

## Montage

1. Sicherung ausschalten. Hinter der Abdeckung kann neben Klingeldraht auch 230 V liegen.
2. Original-Einsatz abschrauben und die Schraube herausnehmen: Kopf nach vorne ziehen und gleichzeitig
   gegen den Uhrzeigersinn drehen.
3. Schraube von vorne in den gedruckten Einsatz stecken und durchdrücken, bis der Schnappring hinten einrastet.
   Geht der Ring zu streng, das Loch mit einem 10-mm-Bohrer aufbohren (die Schraube ist dann nicht mehr unverlierbar).
4. Einsatz mit den Zapfen in den Rahmen setzen und festschrauben.

Hinweis: Ein Druckteil ist nicht auf Brandschutz und Isolation geprüft. Für eine Dose mit 230 V das
Originalteil verwenden. Schutzart wie Original nur IP20, also nicht für Außen ohne Schutz.

## Verworfene Varianten

Weitere Rahmenformen (feine Linie, breiter Rand, nur Ecken) wurden verglichen, gewählt wurde die Doppellinie:

![Rahmenvarianten](bilder/rahmen_varianten.png)

## Anpassen (CadQuery)

`feller_blindabdeckung.py` erzeugt alle drei STL-Dateien neu (`pip install cadquery`, Schrift Inter Bold, Pfad in `FONT`):

```sh
python3 feller_blindabdeckung.py
```

Wichtige Parameter: `REC_R`/`REC_Z` (Vertiefung Kopf), `HOLE_R` (Durchgang, Schnappring), `BOSS_Z` (Nabenende),
`PIN_POS`/`PIN_D`/`PIN_H` (Zapfen), `D` (Tiefe des Motivs), `K` (Größe des Motivs). Texte und Symbole in `motiv()`.
