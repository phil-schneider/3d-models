# E-Ink-Ständer für das TRMNL 7.5" (OG) DIY Kit

Stehendes Gehäuse für das 7,5-Zoll-E-Ink-Display von Seeed Studio mit XIAO-Displayplatine. Die drei
Tasten sitzen vorne unter dem Bild und drücken über Stössel direkt auf die Knöpfe der Platine, es muss
nichts gelötet werden. Der Strom kommt hinten oder seitlich heraus. Mit dem optionalen Halter lässt sich
derselbe Ständer auch an die Wand hängen.

> **Stand v4: gedruckt, Zusammenbau läuft.** Die Masse von Platine und Akku sind mit dem Messschieber gemessen,
> Passungen und Rastkräfte sind aber nur gerechnet. Offene Punkte siehe [Bekannte Probleme](#bekannte-probleme).

![Vorschau](bilder/vorschau.png)

## Bekannte Probleme

- **Rippe stösst ans USB-Kabel:** Unter dem Dach des Fusses hängt von vorne gesehen links, etwa 4 cm neben der
  Mitte, eine schmale Rippe (19 mm lang, 6,5 mm hoch). Beim Einschieben der Wanne trifft sie im Modell auf das
  USB-Kabel neben dem Winkelstecker. Abhilfe: mit dem Seitenschneider auf höchstens 2 mm kürzen, am besten erst,
  wenn das echte Kabel eingelegt ist und wirklich anstösst. In den Druckdateien ist die Rippe noch drin.
- **Tasten möglicherweise zu kurz:** Beim ersten Zusammenbau wirkten sie rund 4 mm zu kurz, im Modell beträgt die
  Lücke nur 0,4 mm. Zuerst prüfen, ob die Wanne ganz eingerastet ist und die Platine vorne am Anschlag liegt. Die
  längeren Tasten sind ein Test. Sind sie zu lang, drücken sie dauernd auf die Knöpfe; dann hinten kürzen.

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
| `stl/taste_1_4mm_laenger.stl`, `stl/taste_3_4mm_laenger.stl` | äussere Tasten, Stössel 4 mm länger (Test) | Grau | ja |
| `stl/taste_2_4mm_laenger.stl` | mittlere Taste, Stössel 4 mm länger (Test) | Eisblau | nein |
| `stl/wandhalter.stl` | Wandhalter, optional | Weiss | nein |

`cad/partdown/` enthält die parametrische Quelle (Partdown, das Textformat von Claude 3D Builds),
`cad/e-ink-staender.step` das ganze Modell zum Weiterbearbeiten in anderen CAD-Programmen.

## Druck

Bambu Lab P2S, 0,2 mm Schichthöhe, 3 Wände, 20 % Füllung, zusammen rund 152 g ohne Wandhalter.

| Bambu-Datei | Inhalt | Filament |
|---|---|---|
| **`e-ink-staender_P2S_v4_alle_platten.3mf`** | alle vier Platten in einem Projekt, ohne Wandhalter | alle drei |
| `e-ink-staender_P2S_tasten_4mm_laenger.3mf` | drei Tasten, Stössel 4 mm länger (Test) | PLA Basic Grau, PLA Matte Eisblau |
| `e-ink-staender_P2S_v4_platte1_weiss.3mf` | Gehäuse, Bodenwanne, Buchsenhalter | PLA Basic Jade-Weiss |
| `e-ink-staender_P2S_v2_platte2_weiss.3mf` | Rückwand, Blinddeckel | PLA Basic Jade-Weiss |
| `e-ink-staender_P2S_v2_platte3_grau.3mf` | äussere Tasten, mit Stützen | PLA Basic Grau |
| `e-ink-staender_P2S_v2_platte4_eisblau.3mf` | mittlere Taste | PLA Matte Eisblau |

Die Gesamtdatei, die Tastendatei und Platte 1 sind vollständige Bambu-Studio-Projekte (P2S mit 0,4-mm-Düse, PLA,
Textured PEI). Gesamtdatei und Tasten wurden in Bambu Studio 2.4 testweise gesliced, dafür musste der Druckercode an
diese ältere Version angepasst werden. Am besten mit einem aktuellen Bambu Studio öffnen. Die einzelnen Platten 2 bis 4
sind seit v2 unverändert, dort Drucker, Filament und Druckplatte selbst wählen.

Die Tastendatei druckt **nach Objekt** (zuerst beide grauen, dann die eisblaue), damit nur ein Farbwechsel nötig ist.
Die Tasten nicht zusammenschieben, sonst kann der Druckkopf an eine fertige Taste stossen.

Empfohlene Reihenfolge: zuerst Platten 1, 3 und 4 drucken und mit eingelegter Platine prüfen, ob die Wanne
einrastet und alle drei Tasten klicken. Erst danach Platte 2 drucken und das Display einbauen.

**Abweichungen von den allgemeinen Regeln:** PLA statt PETG und Wände unter 3 mm, weil der Ständer nur im
Innenraum steht und schlank bleiben soll. Schiebe- und Rastverbindungen statt Schrauben, damit er ohne
Werkzeug aufgeht. Die äusseren Tasten brauchen kleine Stützen.

## Zukaufteile

- Seeed Studio TRMNL 7.5" (OG) DIY Kit (Display, Platine, Akku, Flachkabel, Antenne)
- USB-C-Verlängerung, ca. 30 cm (20 cm ist zu kurz), höchstens 4 mm dick und biegsam, Stecker **seitlich** 90°
  abgewinkelt und höchstens 7 mm dick, Buchse höchstens 12 × 7 × 22 mm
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

![Zusammenbau in 18 Schritten](bilder/zusammenbau.png)

Links und rechts gelten von vorne gesehen. Zuerst USB und Akku von der Platine abziehen.

**Gehäuse**

1. Gehäuse mit der Front auf ein weiches Tuch legen.
2. Kleine Rippe links im Fuss kürzen, falls das USB-Kabel daran anstösst (siehe [Bekannte Probleme](#bekannte-probleme)).
3. Die drei Tasten von innen einsetzen, Kappe zuerst. Von vorne Malerband darüberkleben, bis die Wanne drin ist,
   hält sie sonst nichts.
4. Oranges Displaykabel durch den Spalt in den Fuss führen, Unterkante des Displays einsetzen und oben nach vorne
   kippen. Das Kabel nicht knicken und nicht daran ziehen, ist es beschädigt, funktioniert das Display nicht mehr.
5. 3 bis 4 Stücke dünnes Schaumklebeband (höchstens 1 mm) hinten aufs Display kleben, Rückwand von oben einschieben,
   bis beide Zungen klicken.

**Bodenwanne**

6. Klebeantenne auf Platz A kleben, mit Akku auf Platz B.
7. USB-Buchse von oben in den Buchsenhalter legen und mit einem schmalen Kabelbinder sichern.
8. Buchsenhalter hinten rechts in den Rahmen stellen, Buchse zum Fenster.
9. USB-Kabel in die Wanne legen, **bevor** die Platine hineinkommt (siehe Bild unten).
10. Platine über das Kabel legen, Knöpfe nach vorne. Sitzt sie zu streng, die zwei Quetschrippen hinten leicht
    abschleifen.
11. Winkelstecker von vorne in die Platine stecken, das Kabel geht nach links weg.
12. Antennenkabel über das USB-Kabel und durch die Lücke in der Rippe führen und am XIAO anstecken.
13. Blinddeckel von aussen auf das freie Fenster klicken.
14. Weisse Verlängerung in den kleineren der zwei Stecker der Platine stecken: schwarzen Riegel hochklappen,
    Metallseite nach oben, Riegel schliessen.

**Zusammenfügen**

15. Wanne höchstens etwa 6 cm hinter das Gehäuse stellen. Am Verbinder den schwarzen Riegel 1 bis 2 mm herausziehen,
    oranges Kabel einschieben, Riegel zudrücken. Goldene Kontakte und weisse Fläche zeigen zur selben Seite.
    **Jetzt mit USB testen, ob ein neues Bild erscheint,** danach USB wieder abziehen.
16. Verbinder flach über die Mitte der Platine legen und die Wanne langsam einschieben, bis der Taster oben klickt.
    Klemmt etwas, zurückziehen und die Kabel flacher legen. Dann das Malerband abziehen.
17. Vier Haftfüsse unten aufkleben.
18. Aufstellen und USB-Kabel hinten einstecken.

Beim Herausziehen der Wanne langsam ziehen: Die Platine hängt noch am Flachkabel des Displays.

![Weg des USB-Kabels in der Bodenwanne](bilder/usb-kabelweg.png)

Der Kabelweg gilt für den Betrieb ohne Akku mit Ausgang hinten. Mit Akku oder seitlichem Ausgang ist er nicht geprüft.
Kabel, Antenne und Verbinder sind im Modell nur schematisch, ihre Masse sind geschätzt.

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

- **29.12.2026:** Tasten mit 4 mm längerem Stössel als Test, alle Platten in einer Datei, Anleitung neu
- **v4:** Schiene für das Gehäuse des ESP32 D1 Mini (nur das Gehäuse geändert)
- **v3:** zwei Felder für die Klebeantenne, vorbereitetes Loch für eine SMA-Stabantenne (nur Platte 1 geändert)
- **v2:** an die gemessene Platine angepasst (Stössel länger, Platinensitz enger)
- **v1:** erste Druckdateien mit Massen aus Fotos, überholt und nicht abgelegt
