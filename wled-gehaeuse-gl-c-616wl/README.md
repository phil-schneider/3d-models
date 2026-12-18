# Außengehäuse für WLED-Controller GLEDOPTO GL-C-616WL

Feuchtigkeitsgeschütztes Gehäuse für den LED-Controller **GLEDOPTO Elite 2D-EXMU (GL-C-616WL)**
zur Montage im Außenbereich an einer Holzwand. Das Gehäuse hängt **hochkant**: Stromseite oben,
LED-Ausgänge unten. Es wird mit einer einzigen, von außen unsichtbaren Schraube an der Wand
befestigt, der Deckel ist mit einer TPU-Dichtung (oder Silikonschnur) abgedichtet.

![Gesamtansicht](bilder/vorschau.png)

**Interaktive 3D-Ansicht:** https://claude.ai/artifact/4iB4FQ5JqtyUw9cRmHb3H1

## Versionen

| Version | Stand | Git-Tag | Hinweis |
|---|---|---|---|
| **2** | 17.12.2026 | – | **aktuell.** Messing-Gewindeeinsätze M3 (ruthex RX-M3x5.7) in größeren Domen (Ø8,5), Deckel mit zylindrischer Ansenkung für Zylinderkopfschrauben M3 × 8 (Kopf bündig). Sonst wie Version 1. |
| 1 | Dezember 2026 | `v1` | gedruckt (Bambu P2S, PETG weiß + schwarze Einlage, Silikonschnur). Deckel mit 4 × M3 × 10 gewindeformend direkt in die Dome (Ø7,5, Vorbohrung 2,6). |

Dieser Ordner beschreibt Version 2. Der gedruckte Stand von Version 1 liegt im Commit
[`5d0e6b0`](https://github.com/phil-schneider/3d-models/tree/5d0e6b091636c60b51386ef3ce3c8196b2c2acde/wled-gehaeuse-gl-c-616wl)
(Tag `v1`, sobald gesetzt). In `wled_gehaeuse.scad` lässt sich die alte Verschraubung mit
`use_inserts = false; lid_head = "none"; boss_d = 7.5;` wiederherstellen.

## Eckdaten

| | |
|---|---|
| Außenmaße | ca. 173,5 × 60 × 39 mm (+ Deckel 4,5 mm) |
| Controller | 127,5 × 50 × 23 mm über alles (nachgemessen, inkl. Befestigungsohren) |
| Spiel | 2 mm je Seite quer, 25 mm Raum an der Eingangsseite für starre Stecker, 15 mm an der LED-Seite |
| Wandstärke | 3 mm, an den Tüllen auf 2,5 mm ausgedünnt |
| Halterung Controller | lose, nur durch zwei Rippen im Deckel gehalten (0,5 mm Luft), nicht verschraubt |
| Deckel | 4 × M3 Zylinderkopf in Messing-Gewindeeinsätzen (Dome in den Innenecken), Tropfkante, umlaufende Feder auf Dichtung |
| Zugentlastung | je LED-Loch eine Kabelbinder-Säule innen, Kabel liegt in einer Mulde und wird mit Kabelbinder fixiert |

## Teile (Ordner `stl/`)

| Datei | Material | Anzahl | Hinweis |
|---|---|---|---|
| `unterteil.stl` | PETG, weiß | 1 | Rückwand liegt auf dem Druckbett |
| `deckel.stl` | PETG, weiß | 1 | für den Druck umgedreht (Außenseite unten) |
| `deckel_einlage_schwarz.stl` | PETG, schwarz | 1 | 0,6 mm Einlage (Haus + „9A“) für den Deckel, siehe unten |
| `dichtung_tpu.stl` | TPU | 1 | optional, Alternative: 2-mm-Silikonrundschnur |

![Deckel mit Haus und 9A](bilder/deckel_9a_vorschau.png)

## Druckhinweise (Bambu Lab P2S)

- **Material:** PETG für Unterteil und Deckel (UV- und witterungsbeständiger als PLA), TPU für die Dichtung.
- **Ohne Stützen druckbar:** Die Schraubdome für die Deckelschrauben hängen oben in den Ecken und haben eine 45°-Stütze angeformt.
  Die Ansenkungen im Deckel liegen beim Druck auf dem Bett. Der Boden der Ansenkung wird mit dem Brücken-Trick
  (erst ein Schlitz, dann ein Quadrat, dann das runde Loch) ohne Stützen und ohne Nacharbeit gedruckt.
- **Fertige Bambu-Studio-Projekte (Ordner `bambu/`):** `gehaeuse_unterteil_P2S.3mf` und `gehaeuse_deckel_P2S.3mf`
  (P2S, 0,4-mm-Düse, 0.20mm Standard, Bambu PETG HF, Textured PEI, 4 Wände, 20 % Gyroid, keine Stützen).
  Abgedichtet wird mit 2-mm-Silikonrundschnur, die TPU-Dichtung ist deshalb nicht im Projekt (STL bleibt als Alternative).
- **Deckel zweifarbig:** `deckel.stl` und `deckel_einlage_schwarz.stl` gemeinsam als ein Objekt mit zwei Teilen in Bambu Studio laden
  (beim Import „als ein Objekt laden“ bestätigen) und der Einlage schwarzes Filament zuweisen. Die Einlage liegt beim Druck
  ganz unten (Sichtseite). Weiß und Schwarz teilen sich die ersten 3 Lagen, deshalb geht das nur mit AMS
  (ein Filamentwechsel per Pause reicht nicht).
- **Wände:** mindestens 4 Wandlinien empfohlen, damit die Außenwand dicht ist.
- **Ausbrechöffnungen:** Die geschlossenen Löcher (Ethernet, LED 1) sind mit dünner Haut (0,8 mm) gedruckt und lassen sich bei Bedarf
  mit einem Schraubendreher ausbrechen. Die Haut nicht durch zu hohe Flussrate oder „Lücken füllen“ verstärken.

## Zukaufteile

| Teil | Anzahl | Hinweis |
|---|---|---|
| Membrantülle 16 mm (A 14, B 16, C 21, D 2,5 mm) | 2 | Stromseite: Durchgang Hohlstecker/USB-C/Kabel, Ethernet (Ausbruch) |
| Membrantülle 12 mm (A 10, B 12, C 17, D 2,5 mm) | 2 | LED-Seite: LED 2 (offen), LED 1 (Ausbruch) |
| Gewindeeinsatz Messing M3, ruthex RX-M3x5.7 (Ø4,6 × 5,7 mm) | 4 | Deckelschrauben; Bohrung Ø4,0, 7,5 mm tief, Dom Ø8,5 (2,25 mm Wand) |
| Zylinderkopfschraube M3 × 8, Innensechskant, ISO 4762 / DIN 912 | 4 | Deckel; Kopf (Ø5,5 × 3) sitzt bündig in der Ansenkung Ø6,2 × 3,1 |
| Holzschraube 4 mm, Senkkopf | 1 | Wandbefestigung, Länge je nach Wand |
| Silikon-Rundschnur 2 mm, massiv (ca. 1 m) | 1 | nur falls die TPU-Dichtung nicht gedruckt wird |
| Kabelbinder, max. 3,6 mm breit | 2 | Zugentlastung der LED-Kabel |

## Anschlüsse und Durchführungen

| Seite (hochkant) | Öffnung | Tülle | Zustand |
|---|---|---|---|
| oben (Strom) | Durchgang Hohlstecker / USB-C / Kabel | 16 mm | offen |
| oben (Strom) | Ethernet (RJ45) | 16 mm | Ausbrechöffnung |
| unten (LED) | LED 2 (IO2) | 12 mm | offen |
| unten (LED) | LED 1 (IO16) | 12 mm | Ausbrechöffnung |

Die Lage der Löcher stammt aus der Herstellerzeichnung und einem Foto der Eingangsseite
(Abgleich: `bilder/abgleich_eingang.png`).

### Zugentlastung LED-Kabel

Hinter jedem LED-Loch steht innen eine kleine Säule. Das Kabel liegt oben in einer Mulde (für ca. 6 mm Kabel-Ø),
ein Kabelbinder (bis 3,6 mm breit) läuft quer durch den Tunnel in der Säule und wird um das Kabel festgezogen.
So hängt das Gewicht des Kabels nicht an den Klemmen.
Die Säule ist 7 mm lang, damit neben dem 4,5 mm breiten Tunnel noch je 1,25 mm Wand stehen bleibt
(bei 5 mm waren es nur 0,25 mm, die der Slicer nicht drucken kann und als „schwebende Region“ meldet).

![Zugentlastung](bilder/zugentlastung.png)

### Deckelverschraubung (Version 2)

![Schnitt durch einen Dom](bilder/schnitt_dom_v2.png)

Unter dem Schraubenkopf bleiben 1,4 mm Deckel. Die M3 × 8 greift über die ganze Länge des 5,7 mm langen Einsatzes
und endet 0,9 mm vor dem Bohrungsgrund. M3 × 6 ginge auch (4,6 mm Gewinde), M3 × 10 ist zu lang.

## Montage

0. Die 4 Gewindeeinsätze mit dem Lötkolben (ca. 220–240 °C für PETG, passende Spitze) senkrecht in die Dome
   einschmelzen, bis sie bündig oder 0,1–0,2 mm unter der Oberkante sitzen. Nicht schief drücken.
1. Benötigte Ausbrechöffnungen vorsichtig ausbrechen und entgraten.
2. Membrantüllen in die offenen und ausgebrochenen Löcher einsetzen. Nicht benötigte Ausbrechöffnungen bleiben geschlossen.
3. Unterteil hochkant an die Holzwand halten (Stromseite oben) und mit der Holzschraube durch das
   Senkloch in der Mitte des Bodens festschrauben. Die Schraube liegt später unter dem Controller.
4. Kabel durch die Membrantüllen führen (Membran mit einem Cuttermesser kreuzweise oder mittig anstechen,
   dann sitzt sie straff um das Kabel) und am Controller anschließen.
   LED-Kabel vorher auf die Säule hinter dem Loch legen und mit einem Kabelbinder durch den Tunnel festziehen;
   den Kabelmantel erst kurz hinter der Säule enden lassen.
5. Controller einlegen, die Klemmen zeigen zur Deckelseite.
6. TPU-Dichtung bzw. Silikonschnur in die Nut des Unterteils legen.
7. Deckel aufsetzen und mit 4 × M3 × 8 Zylinderkopf in die Einsätze schrauben (nur handfest, die Dichtung soll nicht ganz zerquetscht werden). Die Rippen im Deckel halten den Controller.

**Hinweis:** Bei hochkantiger Montage zeigen die Tüllen der Stromseite nach oben. An einer
regenexponierten Stelle die Tüllen gut abdichten oder eine kleine Regenhaube vorsehen.

## Anpassen (OpenSCAD)

`wled_gehaeuse.scad` ist vollständig parametrisch (OpenSCAD 2021 oder neuer). Teil über die
Variable `part` wählen und als STL exportieren, z. B.:

```sh
openscad -D 'part="box"'    -o stl/unterteil.stl              wled_gehaeuse.scad
openscad -D 'part="lid"'    -o stl/deckel.stl                 wled_gehaeuse.scad
openscad -D 'part="inlay"'  -o stl/deckel_einlage_schwarz.stl wled_gehaeuse.scad
openscad -D 'part="gasket"' -o stl/dichtung_tpu.stl           wled_gehaeuse.scad
```

Wichtige Parameter: `ctrl_l/ctrl_w/ctrl_h` (Controllermaße), `ctrl_clr` (Spiel), `gap_in`/`gap_end`
(Raum an den Stirnseiten), `ports_left`/`ports_right` (Lage, Größe und offen/Ausbruch der Löcher),
`lid_motif` (`"house9a"`, `"house"`, `"text"`, `"none"`) sowie die Lage von Haus, „9“ und „A“,
`strain_relief`/`sr_cable_d` (Zugentlastung an/aus, Kabeldurchmesser).
