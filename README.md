# 3D-Modelle

Sammlung eigener 3D-druckbarer Modelle. Jedes Modell liegt in einem eigenen Unterordner mit
Quelldatei (meist OpenSCAD), fertigen STL-Dateien, Vorschaubildern und einer eigenen README
mit Druckhinweisen, Zukaufteilen und Montage.

## Modelle

| Modell | Beschreibung | Material | Ordner |
|---|---|---|---|
| WLED-Controller-Gehäuse | Feuchtigkeitsgeschütztes Außengehäuse für den GLEDOPTO GL-C-616WL (Elite 2D-EXMU), hochkant an einer Holzwand, mit Membrantüllen, TPU-Dichtung und Deckel mit schwarzer Haus/„9A“-Einlage. Version 2 mit Messing-Gewindeeinsätzen und Zylinderkopfschrauben, Version 1 gedruckt | PETG, TPU | [wled-gehaeuse-gl-c-616wl](wled-gehaeuse-gl-c-616wl/) |
| WLED-Gehäuse SP511E (2 LED-Ausgänge) | Wandgehäuse für den kleinen SP511E mit Kabelraum für JST-Kupplungen, Strom direkt seitlich in die Buchse, beide LED-Kabel unten durch eine Tülle, Deckel weiß mit schwarzer Einlage (Weihnachtsmann-Kopf, 2 Milchkannen-Laternen). Mit dünnem PLA-Probedruck | PETG | [wled-gehaeuse-sp511e-2x-led](wled-gehaeuse-sp511e-2x-led/) |
| Feller-Blindabdeckung „Klingel links“ | Ersatz-Einsatz 60 × 60 mm für eine Feller EDIZIOdue Blindabdeckung, zweifarbig mit „Klingel“, Pfeil, Glocke, „links“ und schwarzer Doppellinie, Schraubensitz für die Original-Schnappschraube, Quelle in CadQuery | PETG | [feller-blindabdeckung-klingel](feller-blindabdeckung-klingel/) |
| E-Ink-Ständer TRMNL 7,5" | Stehendes Gehäuse für das Seeed TRMNL 7.5" (OG) DIY Kit mit drei Tasten vorne ohne Löten, Kabel hinten oder seitlich, Schiebe- und Rastverbindungen statt Schrauben, optionaler Wandhalter, Schiene für das ESP32-Gehäuse. Version 4, gedruckt, Zusammenbau läuft | PLA | [e-ink-staender-trmnl](e-ink-staender-trmnl/) |
| Gehäuse ESP32 D1 Mini | Kleines Klick-Gehäuse ohne Schrauben für den ESP32 D1 Mini (MH-ET LIVE MiniKit) mit Buchsenleisten, nur USB nach aussen, LED schimmert durch den Deckel. Nut unten zum Aufschieben auf den E-Ink-Ständer. Version 4, gedruckt | PLA | [esp32-d1-mini-gehaeuse](esp32-d1-mini-gehaeuse/) |
| Silvesterbrille mit Wechseljahr | Partybrille in drei Versionen (Sekt, Bier, Aperol/Spritz), Jahreszahl ohne Werkzeug austauschbar und für alle Versionen gleich, 2027 und 2028 fertig vorbereitet, Nasenauflage und Bügel mit gedruckten Steckstiften. Version 3, noch nicht gedruckt | PLA | [silvesterbrille-wechseljahr](silvesterbrille-wechseljahr/) |

## Allgemeine Konstruktionsregeln

Diese Regeln haben sich bei den bisherigen Modellen bewährt und gelten als Standard für neue Modelle.
Abweichungen werden in der README des jeweiligen Modells begründet.

1. **Material und Drucker:** PETG auf dem Bambu Lab P2S. Zu jedem Modell gibt es eine Bambu-Studio-Datei
   (`.3mf`) mit einer Druckplatte pro Teil.
2. **Ohne Stützen druckbar:** Überhänge höchstens 45°. Schwebende Teile wie hängende Schraubdome bekommen
   angeformte, schräge Stützrippen.
3. **Wandstärke:** Wände, Boden und Deckel sind 3 mm dick.
4. **Deckelschrauben:** Zylinderkopfschrauben M3 mit Innensechskant (ISO 4762 / DIN 912, Edelstahl), die Länge
   wird pro Modell passend aus dem vorhandenen Sortiment gewählt (6 bis 40 mm). Der Kopf (Ø 5,5 × 3 mm) sitzt
   versenkt in einer zylindrischen Ansenkung im Deckel, Ø 6,5 mm und etwa 3,2 mm tief. Damit darunter genug
   Material bleibt, wird der Deckel an den Schraubstellen lokal verdickt.
5. **Gewinde:** Messing-Gewindeeinsätze M3 (ruthex RX-M3x5.7), mit dem Lötkolben eingeschmolzen. Dafür
   Bohrung Ø 4,0 mm, 7,5 mm tief, in Domen mit Ø 8,5 mm.
6. **Dichtung:** 2-mm-Silikonrundschnur (massiv) in einer umlaufenden Nut zwischen Gehäuse und Deckel.
7. **Kabeldurchführungen:** Membrantüllen 12 mm oder 16 mm; 16 mm, wenn ein Stecker hindurchpassen muss.
   Die Tüllen zeigen möglichst nach unten, damit kein Regen eindringt. Nicht immer benötigte Öffnungen
   werden als Ausbrechöffnungen ausgeführt.
8. **Wandmontage:** mit einer Schraube von innen, sodass sie von außen nicht sichtbar ist.
9. **Ablauf:** zuerst eine 3D-Ansicht oder ein Vorschaubild, dann bei Bedarf ein dünner Probedruck zum
   Prüfen der Maße, erst danach die endgültigen Druckdateien.
10. **Ablage:** jedes Modell in einem eigenen Unterordner (siehe unten).
11. **Versionsnummern der Bambu-Dateien:** jede Bambu-Studio-Datei trägt eine Versionsnummer im Dateinamen,
    z. B. `gehaeuse_deckel_P2S_v4.3mf`. Sobald eine Datei heruntergeladen bzw. gedruckt wurde und danach etwas
    geändert wird, bekommt sie eine neue Nummer, damit nie zwei verschiedene Stände denselben Namen haben. Die
    Versionen werden in der README des Modells kurz beschrieben.

## Aufbau eines Modellordners

```
<modellname>/
├── README.md        Beschreibung, Druckhinweise, Zukaufteile, Montage
├── <modell>.scad    parametrische Quelle (falls vorhanden, sonst cad/)
├── stl/             druckfertige Teile
└── bilder/          Vorschaubilder
```

## Neues Modell hinzufügen

1. Unterordner mit sprechendem Namen in Kleinbuchstaben und Bindestrichen anlegen.
2. Quelle, STL-Dateien und Bilder nach obigem Schema ablegen und eine README dazu schreiben.
3. Das Modell in die Tabelle oben eintragen.

## Drucker

Gedruckt wird auf einem Bambu Lab P2S.
