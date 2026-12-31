# Silvesterbrille mit wechselbarer Jahreszahl

Partybrille in drei Versionen (Sekt, Bier, Aperol/Spritz), bei der sich die Jahreszahl ohne Werkzeug austauschen
lässt. Die Zahl ist eine eigene Platte, gleitet auf zwei Schwalbenschwanz-Schienen von oben in die Front und rastet
mit einer Federzunge ein. Zum Wechseln nach oben herausziehen. Jahreszahlen, Bügel und Stifte sind bei allen drei
Versionen gleich, für ein neues Jahr wird nur eine neue Platte gedruckt.

> **Stand v4: noch nicht gedruckt.** Eine Bier-Brille aus der Fassung davor wurde gedruckt und aufgesetzt, daraus
> stammen Nasenauflage und kürzere Bügel. Sitz und Passung seit v3 sind nur am Modell geprüft, die Bambu-Dateien wurden
> hier noch nicht in Bambu Studio geslict.

| Sekt | Bier | Aperol/Spritz |
|---|---|---|
| ![Sekt](bilder/sekt.png) | ![Bier](bilder/bier.png) | ![Spritz](bilder/spritz.png) |

## Eckdaten

| | |
|---|---|
| Breite, Sternspitze zu Sternspitze | 169,2 mm |
| Abstand der Scharniere (Mitte zu Mitte) | 144 mm, einstellbar |
| Bügellänge | ca. 135,5 mm |
| Nasenauflage | zwei schräge Auflagen, 7 mm hoch, auf mittlerer Höhe 22,8 mm Weite an der Front |
| Dicke der Front / der Jahreszahl | 3,2 mm / 2 mm |
| Farbeinlagen | 0,8 mm tief (4 Schichten) |
| Spiel der Schienen | 0,2 mm je Seite, einstellbar |
| Steckstift | 16,8 mm lang, Schaft 3,6 mm, Haken 4,8 mm, 2,4 mm flach |
| Bohrungen im Scharnier | Front 4,0 mm, Bügel 4,2 mm |

## Dateien

| Datei | Inhalt | Filamentwechsel (berechnet) |
|---|---|---|
| `bambu/silvesterbrille-bier-2027_P2S_v4.3mf` | 2 Bier-Brillen mit 2027, 6 Steckstifte (2 Ersatz) | 8 |
| `bambu/silvesterbrille-sekt-2027_P2S_v4.3mf` | 1 Sekt-Brille mit 2027, 3 Steckstifte (1 Ersatz) | 8 |
| `bambu/silvesterbrille-spritz-2027_P2S_v4.3mf` | 1 Aperol/Spritz-Brille mit 2027, 3 Steckstifte (1 Ersatz) | 12 |
| `bambu/silvesterbrille-bier-2028_P2S_v4.3mf` | 2 Bier-Brillen mit 2028, 6 Steckstifte (2 Ersatz) | 8 |
| `bambu/silvesterbrille-sekt-2028_P2S_v4.3mf` | 1 Sekt-Brille mit 2028, 3 Steckstifte (1 Ersatz) | 8 |
| `bambu/silvesterbrille-spritz-2028_P2S_v4.3mf` | 1 Aperol/Spritz-Brille mit 2028, 3 Steckstifte (1 Ersatz) | 12 |
| `bambu/silvesterbrille-bier-2027-nachdruck_P2S_v3.3mf` | nur 2 Bier-Fronten, 4 Bügel und 4 Steckstifte, um gedruckte v2-Brillen umzurüsten | 8 |
| `bambu/nasenauflage-zum-ankleben_P2S_v3.3mf` | 2 Nasenauflagen zum Ankleben, nur für gedruckte Bier-Fronten ohne Nasenauflage | 0 |
| `bambu/jahreszahl-2027_P2S_v3.3mf` | nur 2 Jahreszahlen 2027, für vorhandene Brillen | 4 |
| `bambu/jahreszahl-2028_P2S_v3.3mf` | nur 2 Jahreszahlen 2028, für vorhandene Brillen | 4 |
| `stl/` | alle Teile, je Farbe eine Datei mit gemeinsamen Koordinaten | |
| `cad/jahreszahl-2028.step` | Jahreszahl 2028 für andere CAD-Programme | |
| `cad/partdown/` | parametrische Quelle (Partdown, das Textformat von Claude 3D Builds) | |

**Für Silvester 2028 mit vorhandener Brille reicht `jahreszahl-2028_P2S_v3.3mf`.**

## Druck

Bambu Lab P2S, 0,4-mm-Düse, 0,2 mm Schichthöhe, PLA Basic, Schauseite nach unten, ohne Stützen. PLA statt PETG,
weil es nur Dekoration für drinnen ist.

| Filament | Farbe |
|---|---|
| 1 | Schwarz |
| 2 | Jade-Weiss |
| 3 | Sonnenblumen-Gelb |
| 4 | Orange (nur Aperol/Spritz) |

- Farbig sind nur die ersten 4 Schichten. Die Zahl der Wechsel hängt nicht davon ab, wie viele Teile auf der Platte
  liegen, mehrere Brillen zusammen sparen also Abfall.
- Datei als Projekt öffnen, AMS-Plätze und Druckplatte (voreingestellt Textured PEI) prüfen, slicen und in der
  Vorschau kontrollieren.
- Zwei Bier-Brillen brauchen rund 80 bis 85 g PLA, dazu Spülabfall und Reinigungsturm.
- Beim ersten Mal am besten eine Front und eine Jahreszahl als Probe drucken. Klemmt die Zahl, `slot_gap` („Spiel der
  Schwalbenschwänze“) in der Front erhöhen.

## Montage

1. Bügel ins Scharnier schieben, bis die Löcher übereinander liegen.
2. Steckstift von oben durchdrücken, bis die beiden Haken unten einrasten. Kein Kleber nötig. Zuerst an einem Bügel
   ausprobieren.
3. Jahreszahl von oben einschieben, bis sie einrastet.

Zum Lösen eines Bügels die Haken unten zusammendrücken und den Stift nach oben herausschieben. Beim Zusammenklappen
zuerst den linken Bügel („PROST NEUJAHR“) einklappen.

## Ältere Bier-Fronten nachrüsten

Fronten bis v2 haben keine Nasenauflage. Entweder die Front neu drucken (Nachdruck-Datei) oder das Klebeteil verwenden:
glatte Seite auf die Gesichtsseite der Front legen, Bogen über den Nasenbogen, rundum etwa 1 mm Abstand zum Rand. Wenig
Sekundenkleber nur auf die glatte Fläche geben und vor dem Aufsetzen vollständig aushärten und auslüften lassen.

## Hinweise

- Für Erwachsene ausgelegt, für schmale Kinderköpfe eher zu breit.
- PLA wird schnell weich und brennt: bei Wunderkerzen und Feuerwerk absetzen.

## Vorbild

Eigene Zeichnung, angeregt durch die
[Silvesterbrille 2027 von FrischbierDruckt](https://makerworld.com/de/models/3894703) auf MakerWorld. Übernommen sind
nur Masse wie Breite und Lage der Nasenauflage, keine Dateien. Das Original steht unter der Standard Digital File License
und liegt hier nicht bei.

## Versionen

- **v4** (31.12.2026): Jahreszahl nur noch 2 statt 3 mm dick, rund 3 g weniger PLA pro Zahl. Schienen und Rastung
  unverändert, dünne und dicke Zahlen passen auf alle Fronten.
- **v3** (31.12.2026): Nasenauflage an allen drei Fronten, Bügel 10 mm kürzer. Jahreszahlen und Steckstifte
  unverändert. Neu dazu: Nachdruck-Datei und Nasenauflage zum Ankleben für vorhandene Bier-Brillen.
- **v2** (28.12.2026): Bügel mit gedruckten Steckstiften statt Filamentstücken und Kleber, Scharniere verstärkt.
  Fronten und Bügel aus v1 haben kleinere Bohrungen und passen nicht zu den Stiften. Jahreszahlen unverändert, sie
  passen zu v1 und v2.
- **v1** (27.12.2026): erste Fassung, Sekt, Bier und Aperol/Spritz, Jahreszahlen 2027 und 2028.
