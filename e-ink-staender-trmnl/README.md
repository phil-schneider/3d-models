# E-Ink-Ständer für das TRMNL 7.5" (OG) DIY Kit

Stehendes Gehäuse für das 7,5-Zoll-E-Ink-Display von Seeed Studio mit XIAO-Displayplatine. Die drei
Tasten sitzen vorne unter dem Bild und drücken über Stössel direkt auf die Knöpfe der Platine, es muss
nichts gelötet werden. Der Strom kommt hinten oder seitlich heraus. Mit dem optionalen Halter lässt sich
derselbe Ständer auch an die Wand hängen.

> **Stand v4: noch nicht gedruckt.** Die Masse von Platine und Akku sind mit dem Messschieber gemessen,
> Passungen und Rastkräfte sind aber nur gerechnet.

![Vorschau](bilder/vorschau.png)

## Aufbau

- **Gehäuse:** Front 178 × 136 mm, 15° geneigt, Fuss 78 mm tief
- **Bodenwanne:** wird von hinten eingeschoben und rastet ein. Zum Öffnen den Taster oben auf dem Fuss
  drücken und die Wanne an der Griffmulde herausziehen. Platine, Akku und USB-Kabel kommen mit.
- **Rückwand:** wird von oben eingeschoben und klickt unten ein
- **Tasten:** zurück, Auswahl, weiter. Reset geht mit einer Büroklammer durch den Schlitz daneben.
- **USB-Buchse:** sitzt in einem kleinen Halter, wahlweise hinten oder rechts. Der Blinddeckel verschliesst
  die andere Öffnung.
- **Antenne:** Zwei Felder für die Klebeantenne sind im Boden eingraviert. Für eine SMA-Stabantenne ist
  oben auf dem Fuss ein Loch vorbereitet (siehe [Antenne](#antenne)).
- **Schiene:** Hinter dem Display sitzt auf dem Fuss eine 2 mm hohe Schwalbenschwanz-Schiene für das separate
  [Gehäuse des ESP32 D1 Mini](../esp32-d1-mini-gehaeuse/). Der Ständer funktioniert auch ohne.
- **Akku:** Das Fach ist vorhanden, der Akku ist bei Betrieb am Kabel nicht nötig.

## Dateien

| Datei | Teil | Farbe | Stützen |
|---|---|---|---|
| `stl/gehaeuse.stl` | Gehäuse | Weiss | nein |
| `stl/wanne.stl` | Bodenwanne | Weiss | nein |
| `stl/rueckwand.stl` | Rückwand | Weiss | nein |
| `stl/buchsenhalter.stl` | Halter für die USB-C-Buchse | Weiss | nein |
| `stl/deckel.stl` | Blinddeckel | Weiss | nein |
| `stl/taste_1.stl`, `stl/taste_3.stl` | äussere Tasten | Grau | ja |
| `stl/taste_2.stl` | mittlere Taste | Eisblau | nein |
| `stl/wandhalter.stl` | Wandhalter, optional | Weiss | nein |

`cad/partdown/` enthält die parametrische Quelle (Partdown, das Textformat von Claude 3D Builds),
`cad/e-ink-staender.step` das ganze Modell zum Weiterbearbeiten in anderen CAD-Programmen.

## Druck

Bambu Lab P2S, 0,2 mm Schichthöhe, 3 Wände, 20 % Füllung, zusammen rund 152 g ohne Wandhalter.

| Bambu-Datei | Inhalt | Filament |
|---|---|---|
| `e-ink-staender_P2S_v4_platte1_weiss.3mf` | Gehäuse, Bodenwanne, Buchsenhalter | PLA Basic Jade-Weiss |
| `e-ink-staender_P2S_v2_platte2_weiss.3mf` | Rückwand, Blinddeckel | PLA Basic Jade-Weiss |
| `e-ink-staender_P2S_v2_platte3_grau.3mf` | äussere Tasten, mit Stützen | PLA Basic Grau |
| `e-ink-staender_P2S_v2_platte4_eisblau.3mf` | mittlere Taste | PLA Matte Eisblau |

Die Platten 2 bis 4 sind seit v2 unverändert. Die Datei von Platte 1 ist ein vollständiges Bambu-Studio-Projekt
(P2S mit 0,4-mm-Düse, PLA Basic, Textured PEI), aber noch nicht in Bambu Studio geöffnet. Bei den Platten 2 bis 4
Drucker, Filament und Druckplatte selbst wählen.

Empfohlene Reihenfolge: zuerst Platten 1, 3 und 4 drucken und mit eingelegter Platine prüfen, ob die Wanne
einrastet und alle drei Tasten klicken. Erst danach Platte 2 drucken und das Display einbauen.

**Abweichungen von den allgemeinen Regeln:** PLA statt PETG und Wände unter 3 mm, weil der Ständer nur im
Innenraum steht und schlank bleiben soll. Schiebe- und Rastverbindungen statt Schrauben, damit er ohne
Werkzeug aufgeht. Die äusseren Tasten brauchen kleine Stützen.

## Zukaufteile

- Seeed Studio TRMNL 7.5" (OG) DIY Kit (Display, Platine, Akku, Flachkabel, Antenne)
- USB-C-Verlängerung, ca. 30 cm, Stecker **seitlich** 90° abgewinkelt, Buchse höchstens 12 × 7 × 22 mm
- Kabelbinder für die Buchse im Halter
- 4 wiederablösbare Haftpads, 10 mm rund, ca. 2,5 mm hoch (gegen Rutschen beim Drücken der Tasten)
- Dünnes Schaumklebeband zwischen Display und Rückwand (Spalt 0,85 mm)
- Für die Wand: 1 Schraube M3 × 6 mm mit Linsenkopf und 2 Schrauben passend zur Wand

## Antenne

Der XIAO ESP32-S3 hat keine eingebaute Antenne, am U.FL-Anschluss muss immer eine angeschlossen sein.

![Bodenwanne mit den Antennenfeldern](bilder/innen.png)

**Klebeantenne** (liegt dem Kit bei):

- **Platz A, im Akkufach** (23 × 43 mm): für den Betrieb nur mit USB. Das Kabel läuft durch die 4 mm breite
  Lücke in der Rippe, nötig sind etwa 4 bis 5 cm.
- **Platz B, hinter der Platine** (36 × 20 mm): für den Betrieb mit Akku. Das Feld liegt teilweise unter der
  Platine, die Antenne muss deshalb vorher hinein. Eine 40 mm lange Antenne steht links etwa 4 mm über.

**Stabantenne** (optional): Das Dach des Fusses hat von vorne gesehen rechts innen eine Vertiefung mit
Mittelpunkt, aussen verschlossen durch eine 0,8 mm dicke Schicht. Wanne herausziehen, von innen mit 6,5 mm
aufbohren und die SMA-Buchse verschrauben (Dachdicke 2 mm). Dazu passt eine 2,4-GHz-Antenne bis etwa 5 cm
Länge und 1 cm Dicke mit Adapterkabel U.FL (IPEX 1, nicht IPEX 4) auf SMA-Einbaubuchse, ca. 15 cm. Antenne
und Kabel müssen beide SMA oder beide RP-SMA sein.

Die Antennenmasse und Kabellängen sind angenommen, nicht gemessen.

## Montage

1. USB und Akku von der Platine abziehen. Klebeantenne auf Platz A oder B kleben.
2. Tasten von innen ins Gehäuse einsetzen.
3. Antennenkabel an der Platine einstecken, Platine in die Wanne legen, Knöpfe nach vorne. Sitzt sie zu streng, die zwei Quetschrippen hinten
   leicht abschleifen.
4. Winkelstecker einstecken, Kabel nach hinten führen, Buchse in den Halter setzen und mit einem
   Kabelbinder sichern. Blinddeckel in die freie Öffnung setzen.
5. Akku einlegen und anschliessen (optional, nur wenn Platz A frei ist).
6. Display einlegen, Flachkabel durchführen und anschliessen. Das Flachkabel ist sehr empfindlich.
7. Schaumklebeband aufkleben, Rückwand einschieben, Wanne einschieben.

Beim Herausziehen der Wanne langsam ziehen: Die Platine hängt noch am Flachkabel des Displays.

## An der Wand

Den Halter an die Wand schrauben, den Ständer gerade auf die beiden Zapfen schieben, bis er klickt, und die
M3-Schraube von unten durch das Loch im Boden eindrehen. Nur handfest anziehen, sie schneidet sich ihr
Gewinde selbst. An der Wand geht nur der seitliche Kabelausgang. Das Display schaut 15° nach oben.

## ESP32-Gehäuse aufschieben

Das ESP32-Gehäuse von hinten auf die Schiene schieben, bis es einrastet, zum Lösen nach hinten abziehen. An der
Wand muss es aufgeschoben werden, bevor der Ständer eingehängt wird, danach fehlt hinten der Platz.

## Gemessene Masse

Platine „XIAO ePaper Display Board Exxx“, V1.0:

| Mass | Wert |
|---|---|
| Platinenbreite | 41,1 mm |
| Knopfmitte über der Platine | 2,0 mm |
| Überstand der Knöpfe | 0,9 mm |
| Kante bis KEY1 | 31,0 mm (im Modell 31,5 mm) |
| Knopfabstand | 9,3 mm |
| Akku (654060) | 60,7 × 39,5 × 6,2 mm |

Die Displaymasse stammen aus der Herstellerzeichnung. Andere Platinenversionen („(A)“, „(B)“) haben andere
Knöpfe und passen möglicherweise nicht.

## Versionen

- **v4:** Schiene für das Gehäuse des ESP32 D1 Mini (nur das Gehäuse geändert)
- **v3:** zwei Felder für die Klebeantenne, vorbereitetes Loch für eine SMA-Stabantenne (nur Platte 1 geändert)
- **v2:** an die gemessene Platine angepasst (Stössel länger, Platinensitz enger)
- **v1:** erste Druckdateien mit Massen aus Fotos, überholt und nicht abgelegt
