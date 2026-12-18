// ============================================================
//  Aussen-Gehäuse für GLEDOPTO Elite 2D-EXMU (GL-C-616WL)  –  v5 kompakt
//  Parametrisch, OpenSCAD 2021+
//
//  Teile:  part = "box"    -> Unterteil (Rückwand liegt auf dem Druckbett)
//          part = "lid"    -> Deckel (für den Druck umgedreht)
//          part = "lidasm" -> Deckel in Einbaulage (für Vorschau)
//          part = "gasket" -> Dichtrahmen aus TPU (optional, alternativ 2-mm-Rundschnur)
//          part = "assembly" -> Vorschau, Deckel abgehoben
//
//  Montage: lange Seite waagerecht, Rückwand an der Holzwand.
//  Wandschraube von innen UNTER dem Controller (unsichtbar).
//  Durchführungen in den Stirnwänden wie am Gerät, abgedichtet mit Gummitüllen.
//  Controller wird vom Deckel über zwei Rippen locker gehalten (nicht verschraubt).
//  Deckelschrauben (4x M3) in den Innenecken, als kurze Dome oben unter dem Deckel.
//
//  Koordinaten Unterteil: x = Länge (links = Eingangsseite, rechts = LED-Ausgänge),
//  y = Breite (y = 0 unten), z = Tiefe (z = 0 liegt an der Holzwand).
// ============================================================

part = "assembly";

/* ---------- Controller (gemessen 13.12.: 127.5 mm über alles inkl. Befestigungsohren/Klemmen, Gehäusekörper ~113; 50 x 23) ---------- */
ctrl_l   = 127.5;
ctrl_w   = 50;
ctrl_h   = 23;
ctrl_clr = 2.0;   // Spiel je Seite (oben/unten)

/* ---------- Gehäuse ---------- */
wall      = 3.0;
floor_t   = 3.0;
gap_end   = 15;   // Raum an der LED-Seite (Tülle + Kabel)
gap_in    = 25;   // Raum an der Eingangsseite: Hohlstecker-/RJ45-Stecker (20–25 mm starr) passen hinein
standoff  = 3;    // Auflage unter dem Controller
top_room  = 10;   // Raum über dem Controller (Hebel der Klemmen)
corner_r  = 4;

inner_l = ctrl_l + gap_in + gap_end;       // 167
inner_w = ctrl_w + 2*ctrl_clr;             // 54
inner_h = standoff + ctrl_h + top_room;    // 36
L = inner_l + 2*wall;                      // 173
W = inner_w + 2*wall;                      // 60
H = floor_t + inner_h;                     // 39

cx0 = wall + gap_in;           // Controller-Anfang x
cy0 = wall + ctrl_clr;         // Controller-Anfang y
ctop = floor_t + standoff + ctrl_h;   // Oberkante Controller (z)

/* ---------- Deckel / Dichtung ---------- */
tongue_w   = 1.2;
tongue_h   = 1.5;
groove_w   = 2.4;
groove_d   = 3.0;
gasket_w   = 2.2;
gasket_h   = 2.0;
lid_t      = 4.5;
lid_clr    = 0.4;
skirt_t    = 1.6;
skirt_h    = 3;     // Tropfkante
hold_gap   = 0.5;   // Luft zwischen Halterippe im Deckel und Controller
lid_motif     = "house9a"; // "house9a" = Haus + grosse 9A (schwarze Einlage), "house", "text", "none"
// Layout "house9a" in Wandansicht (u = mm von links, v = mm von unten, hochkant hängend, Strom oben)
house_uv  = [30, 139];  house_scale = 0.95;
nine_uv   = [30, 81.5]; nine_size = 52.3;   // Ziffer ~51 mm hoch
a_uv      = [31, 31.5]; a_size    = 28.3;   // Buchstabe ~27 mm hoch
lid_text      = "Breiti 9A";   // bei "house": Text unter dem Haus
lid_text_size = 9;
motif_depth   = 0.6;       // Tiefe der Gravur
motif_scale   = 1.0;
// Montage hochkant: Eingangsseite (x = 0) zeigt nach oben -> Motiv um 90° gedreht

/* ---------- Zugentlastung LED-Kabel: Kabelbinder-Säule hinter jedem LED-Loch ---------- */
strain_relief = true;
sr_cable_d = 6;     // Kabel-Ø: Säulenoberkante = Lochmitte - Kabelradius
sr_x       = 7;     // Säule in Längsrichtung (7 mm: Tunnelwände 1.25 mm, sonst "schwebend" im Slicer)
sr_y       = 9;     // Säule quer (Kabel liegt oben drauf)
sr_gap     = 6;     // Abstand Säule -> Innenseite LED-Wand (Platz für Tüllen-Innenrand)
sr_tie_w   = 4.5;   // Kabelbinder-Tunnel (für Binder bis 3.6 mm breit)
sr_tie_h   = 2.0;

/* ---------- Deckelschrauben (Innenecken) ---------- */
// v2: Messing-Gewindeeinsätze ruthex RX-M3x5.7 (Ø4.6 x 5.7, Bohrung Ø4.0, min. 6.7 tief, Wand min. 1.6)
//     + Zylinderkopfschraube M3 x 8 (ISO 4762 / DIN 912, Kopf Ø5.5 x 3) bündig in zylindrischer Ansenkung
// v1 (gedruckt): boss_d 7.5, gewindeformend direkt in Ø2.6, Deckel ohne Senkung -> use_inserts = false, lid_head = "none"
use_inserts  = true;
boss_d       = 8.5;   // Einsatzbohrung 4.0 -> 2.25 mm Wand (Hersteller min. 1.6)
boss_len     = 9;     // Dom hängt oben in der Ecke, darunter 45°-Stütze (druckbar ohne Support)
boss_pilot   = 2.6;   // nur ohne Einsätze: M3 gewindeformend
insert_hole  = 4.0;   // Bohrung für den Einsatz (Herstellerangabe)
insert_depth = 7.5;   // min. 6.7, etwas Reserve für verdrängtes Material
lid_hole     = 3.4;
lid_head     = "cyl"; // "cyl" = Ansenkung für Zylinderkopf, "cs" = 90°-Senkung für Senkkopf, "none"
lid_cb_d     = 6.2;   // Ansenkung Ø (Kopf Ø5.5)
lid_cb_h     = 3.1;   // Ansenkung tief (Kopf 3.0) -> Kopf bündig, 1.4 mm Deckel unter dem Kopf
lid_cs_d     = 6.9;   // nur "cs": Senkung oben (Kopf max. 6.72)
boss_c     = wall + boss_d/2 - 0.3;
boss_pos   = [[boss_c, boss_c], [L - boss_c, boss_c], [boss_c, W - boss_c], [L - boss_c, W - boss_c]];

/* ---------- Wandschraube unter dem Controller ---------- */
screw_d     = 4.5;   // Holzschraube 4 mm, Senkkopf
screw_head  = 8.5;
screw_boss_d= 14;

/* ---------- Tüllen / Ausbrechöffnungen ---------- */
grommet_panel  = 2.5;  // Wandstärke an der Tülle = Nut D der bestellten Membrantüllen (12/16 mm: D 2.5, Flansch C 17/21)
grommet_pocket = 6;    // innen ausgedünnt: Loch + 6 mm
ko_skin  = 0.8;
ko_slot  = 1.0;
ko_mark  = 0.2;

// [Name, y-Mitte, z-Mitte, Montageloch-Ø, offen?]
// 12 mm Tülle: LED-Kabel bis ca. 7 mm. 16 mm: Hohlstecker, USB-C-Stecker bzw. RJ45-Stecker passen durch.
ports_left = [
  // Lage der Buchsen aus Herstellerzeichnung + Stirnansicht-Foto (ab Klemmen-Kante, Modell-y = 55 − a;
  // Höhe ab Controller-Unterseite, Modell-z = 6 + h):
  //   Klemmen V+/V-: a 3.5–14.5, h 7–20.5   -> y 40.5–51.5, z 13–26.5
  //   Hohlstecker:   a 22.4, h 15.7         -> y 32.6, z 21.7  (oben)
  //   USB-C:         a 22.3, h 6.9          -> y 32.7, z 12.9  (darunter)
  //   RJ45:          a 31.7–46.1, h 6.3–17.2 -> y 16.1, z 17.7
  ["Ethernet",                              13.5, 17.7, 16, false],
  ["Durchgang Hohlstecker / USB-C / Kabel", 35.0, 19.2, 16, true ]
];
ports_right = [
  // Zeichnung: LED 1 (V+/IO16/GND) 7–17 mm ab oben -> y≈43, LED 2 (V+/IO2/GND) 22–31 mm -> y≈28
  ["LED 1 (IO16)",   44.5, 18, 12, false ],
  ["LED 2 (IO2)",    27.0, 18, 12, true]
];

$fn = 64;
eps = 0.01;

/* ============================================================ */
module rr(l, w, r) { translate([r, r]) offset(r = r) square([l - 2*r, w - 2*r]); }
module outline()   { rr(L, W, corner_r); }
module ring2d(o_in, o_out) { difference() { offset(delta = o_out) outline(); offset(delta = o_in) outline(); } }
module midline_ring(width) { ring2d(-wall/2 - width/2, -wall/2 + width/2); }
module lid_shape() { outline(); }

module port_cut(p, dir) {
  y = p[1]; z = p[2]; d = p[3]; open = p[4];
  xo = (dir > 0) ? 0 : L;
  module at(dx) translate([xo + dir*dx, y, z]) rotate([0, dir*90, 0]) children();
  at(grommet_panel) cylinder(d = d + grommet_pocket, h = wall - grommet_panel + eps);
  if (open) at(-1) cylinder(d = d, h = wall + 2);
  else {
    at(ko_skin) difference() { cylinder(d = d, h = wall); translate([0,0,-1]) cylinder(d = d - 2*ko_slot, h = wall + 2); }
    at(-1)      difference() { cylinder(d = d, h = 1 + ko_mark); translate([0,0,-1]) cylinder(d = d - 2*ko_slot, h = 3 + ko_mark); }
  }
}

/* ---------- Unterteil ---------- */
module sr_post(p) {
  top = p[2] - sr_cable_d/2;
  x0  = L - wall - sr_gap - sr_x;
  difference() {
    translate([x0, p[1] - sr_y/2, floor_t - eps]) cube([sr_x, sr_y, top - floor_t + eps]);
    // Tunnel quer durch die Säule, 2 mm unter der Oberkante
    translate([x0 + (sr_x - sr_tie_w)/2, p[1] - sr_y/2 - 1, top - 2 - sr_tie_h]) cube([sr_tie_w, sr_y + 2, sr_tie_h]);
    // Mulde oben, damit das Kabel nicht seitlich wegrutscht
    translate([x0 - 1, p[1], top + sr_cable_d/2 - 1]) rotate([0, 90, 0]) cylinder(d = sr_cable_d, h = sr_x + 2, $fn = 32);
  }
}

module box() {
  difference() {
    union() {
      difference() {
        linear_extrude(H) outline();
        translate([0, 0, floor_t]) linear_extrude(H) offset(delta = -wall) outline();
      }
      translate([0, 0, H - eps]) linear_extrude(tongue_h + eps) midline_ring(tongue_w);
      // Deckelschrauben-Dome in den Innenecken
      for (b = boss_pos) {
        cx = b[0] < L/2 ? wall - 1 : L - wall;
        cy = b[1] < W/2 ? wall - 1 : W - wall;
        hull() {
          translate([b[0], b[1], H - boss_len]) cylinder(d = boss_d, h = boss_len);
          translate([cx, cy, H - boss_len]) cube([1, 1, boss_len]);
        }
        hull() {   // 45°-Stütze zur Ecke
          translate([b[0], b[1], H - boss_len]) cylinder(d = boss_d, h = 0.01);
          translate([cx, cy, H - boss_len - boss_d]) cube([1, 1, 0.01]);
        }
      }
      // Auflageschienen
      for (yy = [cy0 + 4, cy0 + ctrl_w - 8])
        translate([cx0 + 8, yy, floor_t - eps]) cube([ctrl_l - 16, 4, standoff + eps]);
      // Dom der Wandschraube (gleich hoch wie Auflage)
      translate([L/2, W/2, 0]) cylinder(d = screw_boss_d, h = floor_t + standoff);
      // Zugentlastung: Kabel liegt auf der Säule, Kabelbinder durch den Tunnel
      if (strain_relief) for (p = ports_right) sr_post(p);
      // Endanschläge vor den Stirnseiten des Controllers (niedrig, an den Ecken)
      for (ex = [cx0 - ctrl_clr - 2, cx0 + ctrl_l + ctrl_clr], ey = [W - wall - 5])   // nur oben: unten sitzen die Befestigungsohren des Controllers
        translate([ex, ey, floor_t - eps]) cube([2, 5, standoff + 2.5]);
    }
    // Wandschraube
    translate([L/2, W/2, -1]) cylinder(d = screw_d, h = H);
    translate([L/2, W/2, floor_t + standoff - (screw_head - screw_d)/2 + eps])
      cylinder(d1 = screw_d, d2 = screw_head, h = (screw_head - screw_d)/2);
    for (p = ports_left)  port_cut(p, 1);
    for (p = ports_right) port_cut(p, -1);
    for (b = boss_pos) {
      if (use_inserts) translate([b[0], b[1], H - insert_depth]) cylinder(d = insert_hole, h = insert_depth + 5);
      else             translate([b[0], b[1], H - boss_len + 1]) cylinder(d = boss_pilot, h = 20);
    }
  }
}

/* ---------- Deckel (Einbaulage, Unterseite bei z = H) ---------- */
module lid() {
  difference() {
    union() {
      translate([0, 0, H]) linear_extrude(lid_t) offset(delta = lid_clr + skirt_t) lid_shape();
      translate([0, 0, H - skirt_h]) linear_extrude(skirt_h + eps)
        difference() { offset(delta = lid_clr + skirt_t) lid_shape(); offset(delta = lid_clr) lid_shape(); }
      // Halterippen: drücken den Controller locker auf die Auflage
      for (x = [L/2 - 32, L/2 + 32])
        translate([x - 1, cy0 + 6, ctop + hold_gap]) cube([2, ctrl_w - 12, H - ctop - hold_gap + eps]);
    }
    translate([0, 0, H - eps]) linear_extrude(groove_d + eps) midline_ring(groove_w);
    for (b = boss_pos) {
      translate([b[0], b[1], H - 1]) cylinder(d = lid_hole, h = lid_t + 2);
      if (lid_head == "cs") translate([b[0], b[1], H + lid_t - (lid_cs_d - lid_hole)/2])
        cylinder(d1 = lid_hole, d2 = lid_cs_d, h = (lid_cs_d - lid_hole)/2 + eps);
      if (lid_head == "cyl") translate([b[0], b[1], H + lid_t - lid_cb_h]) {
        cylinder(d = lid_cb_d, h = lid_cb_h + 1);
        // Brücken-Trick (Deckel wird kopfüber gedruckt): 1. Lage Schlitz, 2. Lage Quadrat, danach rundes Loch
        translate([-lid_hole/2, -lid_cb_d/2, -0.2]) cube([lid_hole, lid_cb_d, 0.2 + eps]);
        translate([-lid_hole/2, -lid_hole/2, -0.4]) cube([lid_hole, lid_hole, 0.2 + eps]);
      }
    }
    if (lid_motif == "house9a")
      translate([0, 0, H + lid_t - motif_depth]) linear_extrude(1) motif9a();
    if (lid_motif == "house")
      translate([L/2, W/2, H + lid_t - motif_depth]) linear_extrude(1)
        rotate(90) scale(motif_scale) translate([0, 6]) {
          house2d();
          if (lid_text != "") translate([0, -36])
            text(lid_text, size = lid_text_size, halign = "center", valign = "center", font = "Liberation Sans:style=Bold");
        }
    if (lid_motif == "text")
      translate([L/2, W/2, H + lid_t - motif_depth]) linear_extrude(1)
        rotate(90) text(lid_text, size = lid_text_size, halign = "center", valign = "center", font = "Liberation Sans:style=Bold");
  }
}

/* ---------- Motiv "house9a": Wandansicht (u, v) -> Deckel (x = L - v, y = u) ---------- */
module motif9a() {
  translate([L, 0]) rotate(90) {
    translate(house_uv) scale(house_scale) house2d();
    translate(nine_uv) text("9", size = nine_size, halign = "center", valign = "center", font = "Liberation Sans:style=Bold");
    translate(a_uv)    text("A", size = a_size,    halign = "center", valign = "center", font = "Liberation Sans:style=Bold");
  }
}
// schwarze Einlage: füllt die Vertiefung genau (Multi-Material / Filamentwechsel)
module inlay() { translate([0, 0, H + lid_t - motif_depth]) linear_extrude(motif_depth) motif9a(); }

/* ---------- Hausansicht (2D, u = rechts, v = oben, Ursprung = Mitte) ---------- */
module stroke(w = 1.2) { difference() { offset(delta = w/2) children(); offset(delta = -w/2) children(); } }
module box2(u0, v0, u1, v1) { translate([u0, v0]) square([u1 - u0, v1 - v0]); }
module shutter_window(u, v, w = 6, h = 7) {
  stroke(1) box2(u, v, u + w, v + h);                 // Fenster
  translate([u + w/2 - 0.4, v]) square([0.8, h]);     // Fensterkreuz
  box2(u - 3.2, v - 0.3, u - 0.8, v + h + 0.3);       // Fensterläden
  box2(u + w + 0.8, v - 0.3, u + w + 3.2, v + h + 0.3);
}
module house2d() {
  translate([0, -2]) {
    stroke(1.4) box2(-20, -22, 20, 4);                                  // Hauswand
    for (e = [-26, 26]) hull() { translate([e, 2]) circle(d = 2); translate([0, 25]) circle(d = 2); }   // Giebeldach
    translate([0, 24.5]) circle(d = 2.4);                               // Firstziegel
    shutter_window(-12, 6);  shutter_window(5, 6);                      // Obergeschoss
    polygon([[-10, -2], [3, -2], [4.5, -6], [-11.5, -6]]);              // Vordach
    stroke(1) box2(-6, -22, 0, -8);                                     // Haustür
    shutter_window(7, -17);                                             // Fenster mit Läden
    stroke(1) box2(-17, -17, -11, -9);                                  // Fenster mit Gitter
    for (k = [-15, -13]) translate([k, -17]) square([0.6, 8]);
    box2(-23, -23.5, 23, -22.3);                                        // Boden
  }
}

module gasket() { linear_extrude(gasket_h) midline_ring(gasket_w); }

/* ---------- Ausgabe ---------- */
if (part == "box") box();
else if (part == "lid") translate([0, W, H + lid_t]) rotate([180, 0, 0]) lid();
else if (part == "lidasm") lid();
else if (part == "inlay") translate([0, W, H + lid_t]) rotate([180, 0, 0]) inlay();
else if (part == "inlayasm") inlay();
else if (part == "gasket") gasket();
else {
  color("dimgray") box();
  color("lightgray", 0.9) translate([0, 0, 30]) lid();
  color("black") translate([cx0, cy0, floor_t + standoff]) cube([ctrl_l, ctrl_w, ctrl_h]);
}
