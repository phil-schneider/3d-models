# Gehäuse für ESP32 D1 Mini

Kleines, schlichtes Klick-Gehäuse für den **ESP32 D1 Mini** (Bauart „MH-ET LIVE MiniKit“: ESP-WROOM-32, USB-Chip
CP2104, Micro-USB) mit aufgelöteten Buchsenleisten. Zwei weisse Schalen, keine Schrauben. Nach aussen führt nur
der USB-Anschluss, die rote Betriebs-LED soll durch den Deckel schimmern.

Das Gehäuse funktioniert für sich allein. Unten hat es eine Schwalbenschwanz-Nut, mit der es sich auf eine Schiene
hinter dem Display des [E-Ink-Ständers](../e-ink-staender-trmnl/) schieben lässt.

> **Stand v4: noch nicht gedruckt.** Das Spiel der Schiene hat im Probedruck gepasst, die Rastung ist danach verstärkt. Nur die Gesamthöhe der Platine ist mit dem Messschieber gemessen. Passungen
> und Rastkräfte sind gerechnet.

![Vorschau](bilder/vorschau.png)

## Eckdaten

| | |
|---|---|
| Aussenmasse | 37,1 × 44,6 × 18,4 mm |
| Platine | 39 × 31,5 mm (Datenblatt, nicht nachgemessen) |
| Gesamthöhe der Platine | 11,48 mm, von den Lötspitzen bis Oberkante Buchsen (gemessen) |
| Platz in der Höhe | 12,8 mm |
| Buchsenleisten | höchstens 9 mm hoch (angenommen 8,5 mm) |
| Lötspitzen unten | höchstens 2,2 mm lang (angenommen 1,4 mm) |
| Wandstärke | 2,4 mm |

## Dateien

| Datei | Inhalt | Stützen |
|---|---|---|
| `bambu/esp32-d1-mini-gehaeuse_P2S_v4.3mf` | Bambu-Studio-Projekt mit beiden Schalen | nein |
| `probedruck/passprobe_schiene_P2S_v4.3mf` | Passprobe, nur Schiene und Nut | nein |
| `stl/schale.stl` | Unterschale | nein |
| `stl/deckel.stl` | Oberschale | nein |
| `cad/esp32-d1-mini-gehaeuse.step` | ganzes Modell für andere CAD-Programme | |
| `cad/partdown/` | parametrische Quelle (Partdown, das Textformat von Claude 3D Builds) | |

`platine`, `leisten` und `modul` in der Quelle bilden die ESP32-Platine nach und werden nicht gedruckt.

## Druck

Bambu Lab P2S, 0,2 mm Schichthöhe, PLA Basic Jade-Weiss, zusammen rund 13 g. Beide Schalen liegen mit der
Aussenfläche auf dem Druckbett. Das Projekt enthält Drucker (0,4-mm-Düse), Filament, Platte (Textured PEI),
3 Wände und 20 % Füllung. Die Decke der Nut ist eine rund 18 mm breite Brücke, Stützen sind dort nicht vorgesehen.
Das Projekt ist aus den offiziellen Bambu-Profilen erzeugt und noch nicht in Bambu Studio geöffnet. Für einen warmen oder sonnigen Platz ist PETG besser, denn das Gehäuse hat keine
Lüftungsschlitze.

Soll das Gehäuse auf den E-Ink-Ständer, zuerst die Passprobe drucken (etwa 3 g, die Schiene steht hochkant, der
Brim ist eingestellt). Klemmt oder wackelt sie, in `schale.part` die Werte `rail_gap` (Spiel, 0,25 mm pro Seite) und
`grip` (Rastung, 0,85 mm) anpassen.

**Abweichungen von den allgemeinen Regeln:** PLA statt PETG und Wände unter 3 mm, weil das Gehäuse nur im
Innenraum steht und klein bleiben soll. Rastverschluss statt Schrauben, keine Dichtung.

## Montage

1. USB-Kabel abziehen.
2. Platine mit den Buchsenleisten nach oben in die Unterschale legen, USB-Anschluss zur Öffnung. Nicht drücken,
   wenn sie klemmt.
3. Oberschale aufsetzen und an beiden langen Seiten gleichmässig drücken, bis es klickt.
4. USB-Kabel einstecken. Zeigt der USB-Anschluss zu dir, sitzt die LED vorne rechts.

Zum Öffnen hinten in der Kerbe anheben. Die Reset-Taste ist nur bei offenem Gehäuse erreichbar.

## Auf dem E-Ink-Ständer

Von hinten auf die Schiene schieben, bis das Gehäuse einrastet. Zum Lösen nach hinten abziehen. Der USB-Anschluss
zeigt zur Mitte des Ständers. An der Wand muss das Gehäuse vor dem Einhängen des Ständers aufgeschoben werden.

Die Schiene gehört zu einer neueren Fassung des Ständergehäuses. Version 3 des Ständers in diesem Repo hat sie
**noch nicht**.

## Versionen

- **v4:** Rastnase greift tiefer und auf mehr Höhe, weil die Passprobe nicht klickte; 0,4 mm höher
- **v3:** vollständiges Bambu-Studio-Projekt statt reiner Geometrie; Decke der Nut über dem Federarm geschlossen, weil
  sie beim Druck nur einseitig abgestützt war
- **v2:** Nut und Rastfeder für die Schiene des E-Ink-Ständers, 2 mm höher
- **v1:** erste Fassung ohne Nut, überholt und nicht abgelegt
