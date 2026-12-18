# 3D-Modelle

Sammlung eigener 3D-druckbarer Modelle. Jedes Modell liegt in einem eigenen Unterordner mit
Quelldatei (meist OpenSCAD), fertigen STL-Dateien, Vorschaubildern und einer eigenen README
mit Druckhinweisen, Zukaufteilen und Montage.

## Modelle

| Modell | Beschreibung | Material | Ordner |
|---|---|---|---|
| WLED-Controller-Gehäuse | Feuchtigkeitsgeschütztes Außengehäuse für den GLEDOPTO GL-C-616WL (Elite 2D-EXMU), hochkant an einer Holzwand, mit Membrantüllen, TPU-Dichtung und Deckel mit schwarzer Haus/„9A“-Einlage. Version 2 mit Messing-Gewindeeinsätzen, Version 1 gedruckt | PETG, TPU | [wled-gehaeuse-gl-c-616wl](wled-gehaeuse-gl-c-616wl/) |
| Feller-Blindabdeckung „Klingel links“ | Ersatz-Einsatz 60 × 60 mm für eine Feller EDIZIOdue Blindabdeckung, zweifarbig mit „Klingel“, Pfeil, Glocke, „links“ und schwarzer Doppellinie, Schraubensitz für die Original-Schnappschraube, Quelle in CadQuery | PETG | [feller-blindabdeckung-klingel](feller-blindabdeckung-klingel/) |

## Aufbau eines Modellordners

```
<modellname>/
├── README.md        Beschreibung, Druckhinweise, Zukaufteile, Montage
├── <modell>.scad    parametrische Quelle (falls vorhanden)
├── stl/             druckfertige Teile
└── bilder/          Vorschaubilder
```

## Neues Modell hinzufügen

1. Unterordner mit sprechendem Namen in Kleinbuchstaben und Bindestrichen anlegen.
2. Quelle, STL-Dateien und Bilder nach obigem Schema ablegen und eine README dazu schreiben.
3. Das Modell in die Tabelle oben eintragen.

## Drucker

Gedruckt wird auf einem Bambu Lab P2S.
