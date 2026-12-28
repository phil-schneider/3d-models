# Silvesterbrille mit wechselbarer Jahreszahl

Partybrille in drei Versionen (Sekt, Bier, Aperol/Spritz), bei der sich die Jahreszahl ohne Werkzeug austauschen
lässt. Die Zahl ist eine eigene Platte, gleitet auf zwei Schwalbenschwanz-Schienen von oben in die Front und rastet
mit einer Federzunge ein. Zum Wechseln nach oben herausziehen. Jahreszahlen, Bügel und Stifte sind bei allen drei
Versionen gleich, für ein neues Jahr wird nur eine neue Platte gedruckt.

> **Stand v2: noch nicht gedruckt.** Klick, Steckstifte und Passung sind nur am Modell geprüft, die Bambu-Dateien wurden noch
> nicht in Bambu Studio geslict.

| Sekt | Bier | Aperol/Spritz |
|---|---|---|
| ![Sekt](bilder/sekt.png) | ![Bier](bilder/bier.png) | ![Spritz](bilder/spritz.png) |

## Eckdaten

| | |
|---|---|
| Breite, Sternspitze zu Sternspitze | 169,2 mm |
| Abstand der Scharniere (Mitte zu Mitte) | 144 mm, einstellbar |
| Bügellänge | ca. 145,5 mm |
| Dicke der Front / der Jahreszahl | 3,2 mm / 3 mm |
| Farbeinlagen | 0,8 mm tief (4 Schichten) |
| Spiel der Schienen | 0,2 mm je Seite, einstellbar |
| Steckstift | 16,8 mm lang, Schaft 3,6 mm, Haken 4,8 mm, 2,4 mm flach |
| Bohrungen im Scharnier | Front 4,0 mm, Bügel 4,2 mm |

## Dateien

| Datei | Inhalt | Filamentwechsel (berechnet) |
|---|---|---|
| `bambu/silvesterbrille-bier-2027_P2S_v2.3mf` | 2 Bier-Brillen mit 2027, 6 Steckstifte (2 Ersatz) | 8 |
| `bambu/silvesterbrille-sekt-2027_P2S_v2.3mf` | 1 Sekt-Brille mit 2027, 3 Steckstifte (1 Ersatz) | 8 |
| `bambu/silvesterbrille-spritz-2027_P2S_v2.3mf` | 1 Aperol/Spritz-Brille mit 2027, 3 Steckstifte (1 Ersatz) | 12 |
| `bambu/silvesterbrille-bier-2028_P2S_v2.3mf` | 2 Bier-Brillen mit 2028, 6 Steckstifte (2 Ersatz) | 8 |
| `bambu/silvesterbrille-sekt-2028_P2S_v2.3mf` | 1 Sekt-Brille mit 2028, 3 Steckstifte (1 Ersatz) | 8 |
| `bambu/silvesterbrille-spritz-2028_P2S_v2.3mf` | 1 Aperol/Spritz-Brille mit 2028, 3 Steckstifte (1 Ersatz) | 12 |
| `bambu/jahreszahl-2028_P2S_v2.3mf` | nur 2 Jahreszahlen 2028, für vorhandene Brillen | 4 |
| `stl/` | alle Teile, je Farbe eine Datei mit gemeinsamen Koordinaten | |
| `cad/jahreszahl-2028.step` | Jahreszahl 2028 für andere CAD-Programme | |
| `cad/partdown/` | parametrische Quelle (Partdown, das Textformat von Claude 3D Builds) | |

**Für Silvester 2028 mit vorhandener Brille reicht `jahreszahl-2028_P2S_v2.3mf`.**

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
- Zwei Bier-Brillen brauchen rund 90 g PLA, dazu Spülabfall und Reinigungsturm.
- Beim ersten Mal am besten eine Front und eine Jahreszahl als Probe drucken. Klemmt die Zahl, `slot_gap` („Spiel der
  Schwalbenschwänze“) in der Front erhöhen.

## Montage

1. Bügel ins Scharnier schieben, bis die Löcher übereinander liegen.
2. Steckstift von oben durchdrücken, bis die beiden Haken unten einrasten. Kein Kleber nötig. Zuerst an einem Bügel
   ausprobieren.
3. Jahreszahl von oben einschieben, bis sie einrastet.

Zum Lösen eines Bügels die Haken unten zusammendrücken und den Stift nach oben herausschieben. Beim Zusammenklappen
zuerst den linken Bügel („PROST NEUJAHR“) einklappen.

## Hinweise

- Für Erwachsene ausgelegt, für schmale Kinderköpfe eher zu breit.
- PLA wird schnell weich und brennt: bei Wunderkerzen und Feuerwerk absetzen.

## Vorbild

Eigene Zeichnung, angeregt durch die
[Silvesterbrille 2027 von FrischbierDruckt](https://makerworld.com/de/models/3894703) auf MakerWorld. Übernommen sind
nur Hauptmasse wie Breite und Bügellänge, keine Dateien. Das Original steht unter der Standard Digital File License
und liegt hier nicht bei.

## Versionen

- **v2** (28.12.2026): Bügel mit gedruckten Steckstiften statt Filamentstücken und Kleber, Scharniere verstärkt.
  Fronten und Bügel aus v1 haben kleinere Bohrungen und passen nicht zu den Stiften. Jahreszahlen unverändert, sie
  passen zu v1 und v2.
- **v1** (27.12.2026): erste Fassung, Sekt, Bier und Aperol/Spritz, Jahreszahlen 2027 und 2028.
