# Außengehäuse für WLED-Controller SP511E (2 LED-Ausgänge)

**Version: V4** (18.12.2026)

Feuchtigkeitsgeschütztes Wandgehäuse für den kleinen LED-Controller **SP511E** (60 × 30 × 14 mm, mit WLED)
mit zwei LED-Ausgängen. Das Gehäuse hängt **hochkant** an der Wand: Controller unten, darüber ein Kabelraum
für die ab Werk nach oben gebogenen JST-Kabel, die beiden JST-Kupplungen und etwas Reserve der LED-Leitungen.
Der Deckel ist weiß mit einer schwarzen Einlage: **Weihnachtsmann-Kopf** und zwei **Milchkannen-Laternen** (Fenster mit Bergen und Hütte).

![Gesamtansicht](bilder/vorschau.png)

**Interaktive 3D-Ansicht:** https://claude.ai/artifact/18R7bquhYyqNWNSYzy2vPo

## Eckdaten

| | |
|---|---|
| Außenmaße | 100 × 110 × 35 mm (Unterteil 32 mm + Deckel 3 mm), Deckel mit Tropfkante 104 × 114 mm |
| Wände | Wände, Boden und Deckel 3 mm, an den Tüllen innen auf 2,5 mm ausgedünnt |
| Controller | unten links in zwei federnden Clips auf 3-mm-Auflagestegen, Hohlbuchse zur linken Wand |
| Strom | Tülle in der linken Wand direkt vor der Hohlbuchse: der gerade Hohlstecker steckt durch die Tülle in der Buchse |
| LED 1 + 2 | beide Leitungen gemeinsam durch eine Tülle unten rechts (Tülle zeigt nach unten, Regen tropft ab) |
| Kabelraum | oben ca. 60 mm hoch: Halter für zwei JST-Kupplungen an der rechten Wand (13-mm-Schlitz), zwei Wickelstege Ø 8 mm mit Kragen, Clip für den IR-Empfänger |
| Wandmontage | eine Holzschraube 4 mm mit Senkkopf in der Gehäusemitte (zwischen Controller und Kabelraum) |
| Deckel | 4 × M3 × 8 Zylinderkopf (ISO 4762, Innensechskant) bündig in Ansenkung Ø 6,2 × 3,2 mm, in Messing-Gewindeeinsätzen (ruthex RX-M3x5.7) in Domen Ø 8,5 mm mit 45°-Stützen; Deckel unter den Schrauben 6 mm stark |
| Dichtung | 2-mm-Silikonrundschnur in einer Nut auf dem Rand (Rand innen oben auf 5 mm verbreitert), Deckel mit Feder und Tropfkante |

![Innenansicht](bilder/innen.png)

## Teile (Ordner `stl/`)

| Datei | Material | Hinweis |
|---|---|---|
| `unterteil.stl` | PETG weiß | Rückwand liegt auf dem Druckbett |
| `deckel.stl` | PETG weiß | schon umgedreht: Außenseite mit Motiv liegt unten |
| `deckel_einlage_schwarz.stl` | PETG schwarz | 0,6 mm Einlage (Weihnachtsmann-Kopf, 2 Laternen) |

![Deckelmotiv](bilder/deckel_motiv.png)

## Druckhinweise (Bambu Lab P2S)

- **Bambu-Studio-Projekt (Ordner `bambu/`):** `sp511e_gehaeuse_v4_P2S.3mf` (V4) mit 2 Platten (Platte 1 Deckel weiß + schwarz, Platte 2 Unterteil weiß)
  (P2S, 0,4-mm-Düse, 0.20mm Standard, Bambu PETG HF, Textured PEI, 4 Wände, 20 % Gyroid, keine Stützen).
- **Deckel zweifarbig:** Filament 1 weiß, 2 schwarz. Die Einlagen liegen ganz unten (Sichtseite) und teilen sich die
  ersten 3 Lagen mit dem Deckel, deshalb nur mit AMS druckbar.
- **Ohne Stützen:** Dome mit 45°-Stützen bis an die Wände, Innenkante oben mit 45°-Treppe, Ansenkungen liegen beim Deckeldruck auf dem Bett.

## Zukaufteile

| Teil | Anzahl |
|---|---|
| Membrantülle 16 mm (Loch 16, Flansch 21, Nut 2,5) | 2 |
| Gewindeeinsatz M3 ruthex RX-M3x5.7 (Bohrung 4,0 mm) | 4 |
| Zylinderkopfschraube M3 × 8 ISO 4762 (M3 × 10 passt auch) | 4 |
| Silikonrundschnur 2 mm massiv | ca. 40 cm |
| Holzschraube 4 mm Senkkopf | 1 |

## Montage

1. Gewindeeinsätze mit dem Lötkolben in die vier Dome einschmelzen.
2. Membrantüllen einsetzen und mittig vorsichtig aufschneiden.
3. Gehäuse mit der Holzschraube in der Mitte an die Wand schrauben.
4. Controller in die Clips drücken, Hohlstecker von außen durch die linke Tülle in die Buchse stecken.
5. JST-Kabel nach oben führen, Kupplungen in den Halter an der rechten Wand stecken, LED-Leitungen um die Stege legen
   und gemeinsam durch die untere Tülle nach außen führen. IR-Empfänger in den Clip.
6. Silikonschnur in die Nut legen, Deckel aufsetzen und mit 4 × M3 verschrauben.

## Probedruck (Ordner `probedruck/`)

Dünne Passprobe in PLA (Boden 0,4 mm, Rand 1 mm × 2 mm, Halter 3 mm hoch, an beiden Ausgängen ein kleines Wandstück mit
dem unteren Lochbogen), um Lage von Controller, Clips, Buchse und Tüllen zu prüfen: `probedruck.stl`, `probedruck_P2S_PLA.3mf`.

## Quelle (Ordner `cad/`)

Das Modell ist in Python mit [manifold3d](https://pypi.org/project/manifold3d/) beschrieben (alle Maße oben in `gehaeuse.py`):

```
pip install manifold3d numpy
python cad/gehaeuse.py stl
```

`santa_kopf.py` (Weihnachtsmann-Kopf) und `laterne.py` (Milchkannen-Laterne) enthalten das Deckelmotiv (eigene Zeichnungen), `santa.py` die gemeinsamen Zeichenhilfen.

## Offene Punkte

- Lage der Hohlbuchse am Controller ist mittig angenommen (Mitte 13 mm über der Wand); mit dem Probedruck prüfen.
- Länge der weißen JST-Kabel mit ca. 15 cm angenommen.
