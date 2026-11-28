#!/usr/bin/env python3
"""Draw the news image for Saturday 28 November 2026.

Renders a 1024x1024 editorial broadsheet with Pillow (local render only;
the graded entrypoint, main.py, only copies the finished PNG). Every
story below happened, or was first reported, on Saturday 28 November 2026,
checked against live news reporting on the morning of 29 November 2026
(AP / Reuters wire listings and the day's evening briefings):

  * AFGHANISTAN: Blast at a depot storing mining explosives beside a
    middle school in Asadabad, Kunar province, kills 10 people, most of
    them students, and wounds 110 on Saturday morning; officials say
    negligence at the depot appears to be the cause.
  * UKRAINE: Russia's Defence Ministry says its air defences shot down
    1,246 Ukrainian drones overnight, including more than 400 headed
    towards Moscow, a record claim that could not be independently
    verified; Kyiv proposes a Black Sea ceasefire to let food exports
    flow, and Moscow has not replied.
  * TAIWAN: Voters cast ballots in local elections across 22 cities and
    counties, with a referendum on reversing the nuclear-free energy
    policy, as China sends 33 warplanes and eight warships around the
    island.
  * AUSTRALIA: Conservatives win a landslide in Victoria's state
    election, ending 12 years of Labor government; Liberal leader Jess
    Wilson will become the state's first popularly elected female premier.
  * GAZA: An Israeli strike kills two staff of the medical charity
    Medecins Sans Frontieres outside a clinic in Gaza City late on
    Friday; the Israeli army acknowledges the strike, bringing MSF staff
    killed in Gaza to 17.
  * SAUDI ARABIA: Saudi air defences intercept and destroy a Houthi
    cruise missile aimed at Riyadh on Saturday, the third weapon type
    fired at the kingdom in 72 hours.
  * TICKER (all first reported 28 Nov): Germany's Bundestag passes a
    record 556-billion-euro budget for 2027; a Kenyan court finds
    doomsday cult leader Paul Mackenzie guilty of the manslaughter of 123
    followers; a Peruvian Air Force helicopter crashes in the VRAEM
    valley, killing eight; an airstrike on a wedding venue in Myanmar
    kills about 20; US forces disable the Palau-flagged ship Pacific
    Archer in the Gulf of Oman; stocks rebound as AI fears ease, S&P 500
    up 1.6 percent and Shanghai up 3.73 percent; Spain votes Sunday in a
    snap general election; an international tribunal rejects Argentina's
    bid to halt oil drilling off the Falkland Islands.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 242, 232)
INK = (20, 20, 20)
MUTED = (98, 93, 84)
RED = (178, 34, 34)
NAVY = (26, 46, 82)
RULE = (182, 174, 158)
SKY_BLAST = (214, 176, 130)
SKY_NIGHT = (28, 38, 66)
SKY_DAY = (120, 164, 196)
SKY_PARL = (196, 208, 224)
SKY_CLINIC = (226, 224, 210)
SKY_RIYADH = (36, 44, 78)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def put(x, y, s, fnt, fill=INK):
    d.text((x, y), s, font=fnt, fill=fill)


def centre(y, s, fnt, fill=INK):
    d.text(((W - d.textlength(s, font=fnt)) / 2, y), s, font=fnt, fill=fill)


def hline(y, x0=40, x1=W - 40, fill=RULE, width=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(x, y, s, fill=RED):
    put(x, y, s, SANS_B(16), fill)


def headline(x, y, s, fnt, max_w, leading=1.12):
    for line in wrap(s, fnt, max_w):
        put(x, y, line, fnt)
        y += int(fnt.size * leading)
    return y


def body(x, y, s, fnt, max_w, leading=1.3):
    for line in wrap(s, fnt, max_w):
        put(x, y, line, fnt)
        y += int(fnt.size * leading)
    return y


def scene_blast(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_BLAST)
    d.ellipse([x + w * 0.55, y + 4, x + w * 0.95, y + 46], fill=(110, 100, 92))
    d.ellipse([x + w * 0.40, y + 16, x + w * 0.74, y + 54], fill=(140, 128, 116))
    d.ellipse([x + w * 0.62, y + 26, x + w * 0.90, y + 58], fill=(168, 152, 138))
    d.ellipse([x + w * 0.50, y + 40, x + w * 0.68, y + 66], fill=(226, 120, 44))
    d.ellipse([x + w * 0.56, y + 48, x + w * 0.66, y + 64], fill=(250, 200, 90))
    base = y + h
    d.rectangle([x + w * 0.08, base - h * 0.42, x + w * 0.52, base], fill=(96, 84, 72))
    d.polygon([(x + w * 0.06, base - h * 0.42), (x + w * 0.30, base - h * 0.60),
               (x + w * 0.54, base - h * 0.42)], fill=(70, 60, 52))
    for wx in (0.14, 0.26, 0.38):
        d.rectangle([x + w * wx, base - h * 0.34, x + w * wx + 12, base - h * 0.20],
                    fill=(247, 242, 232))
    d.rectangle([x + w * 0.60, base - h * 0.30, x + w * 0.92, base], fill=(120, 106, 90))
    d.rectangle([x + w * 0.66, base - h * 0.22, x + w * 0.86, base - h * 0.08],
                fill=(70, 60, 52))


def scene_drones(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_NIGHT)
    for cx, cy in [(x + 16, y + 10), (x + w - 22, y + 18), (x + w * 0.6, y + 8),
                   (x + 34, y + 30)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(240, 230, 190))
    for dx, dy in [(0.18, 0.30), (0.45, 0.22), (0.72, 0.38), (0.30, 0.55)]:
        cx, cy = x + w * dx, y + h * dy
        d.line([(cx - 12, cy), (cx + 12, cy)], fill=(200, 204, 212), width=3)
        d.line([(cx, cy - 8), (cx, cy + 8)], fill=(200, 204, 212), width=3)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(220, 220, 216))
    fx, fy = x + w * 0.82, y + h * 0.18
    d.ellipse([fx - 14, fy - 14, fx + 14, fy + 14], fill=(250, 170, 60))
    d.ellipse([fx - 7, fy - 7, fx + 7, fy + 7], fill=(250, 220, 120))
    d.line([(fx - 22, fy + 10), (fx - 34, fy + 30)], fill=(250, 170, 60), width=3)
    d.line([(fx + 22, fy + 10), (fx + 34, fy + 30)], fill=(250, 170, 60), width=3)
    d.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 4], fill=(12, 14, 22))


def scene_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_DAY)
    d.ellipse([x + w * 0.70, y + 8, x + w * 0.88, y + 26], fill=(250, 240, 200))
    base = y + h
    d.rectangle([x + w * 0.22, base - h * 0.52, x + w * 0.78, base - h * 0.10],
                fill=(178, 34, 34))
    d.rectangle([x + w * 0.16, base - h * 0.62, x + w * 0.84, base - h * 0.52],
                fill=(26, 46, 82))
    d.rectangle([x + w * 0.44, base - h * 0.58, x + w * 0.56, base - h * 0.54],
                fill=(20, 20, 20))
    d.polygon([(x + w * 0.40, base - h * 0.86), (x + w * 0.46, base - h * 0.62),
               (x + w * 0.54, base - h * 0.62), (x + w * 0.60, base - h * 0.86)],
              fill=(247, 242, 232))
    d.line([(x + w * 0.45, base - h * 0.80), (x + w * 0.55, base - h * 0.80)],
           fill=(26, 46, 82), width=3)
    d.line([(x + w * 0.45, base - h * 0.74), (x + w * 0.53, base - h * 0.74)],
           fill=(26, 46, 82), width=3)
    d.rectangle([x + w * 0.30, base - h * 0.34, x + w * 0.70, base - h * 0.26],
                fill=(247, 242, 232))
    d.text((x + w * 0.34, base - h * 0.33), "VOTE", font=SANS_B(13), fill=RED)


def scene_parliament(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_PARL)
    base = y + h
    d.polygon([(x + w * 0.34, y + 12), (x + w * 0.50, y + 2),
               (x + w * 0.66, y + 12)], fill=(90, 100, 116))
    d.rectangle([x + w * 0.30, y + 12, x + w * 0.70, y + 20], fill=(120, 128, 142))
    for cx in (0.34, 0.44, 0.54, 0.64):
        d.rectangle([x + w * cx, y + 20, x + w * cx + 8, base - 10],
                    fill=(232, 228, 220))
    d.rectangle([x + w * 0.28, base - 12, x + w * 0.72, base - 4],
                fill=(120, 128, 142))
    d.rectangle([x + w * 0.10, base - 8, x + w * 0.90, base], fill=(70, 78, 92))
    for fx in (0.14, 0.82):
        d.line([(x + w * fx, y + 30), (x + w * fx, y + 44)], fill=(60, 66, 80), width=2)
        d.polygon([(x + w * fx - 8, y + 30), (x + w * fx + 8, y + 30),
                   (x + w * fx, y + 22)], fill=(178, 34, 34))


def scene_clinic(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_CLINIC)
    d.ellipse([x + w * 0.68, y + 6, x + w * 0.86, y + 24], fill=(244, 228, 196))
    base = y + h
    d.rectangle([x + w * 0.16, base - h * 0.55, x + w * 0.84, base], fill=(240, 236, 226))
    d.rectangle([x + w * 0.38, base - h * 0.72, x + w * 0.62, base - h * 0.55],
                fill=(240, 236, 226))
    d.rectangle([x + w * 0.47, base - h * 0.68, x + w * 0.53, base - h * 0.58],
                fill=(178, 34, 34))
    d.rectangle([x + w * 0.44, base - h * 0.65, x + w * 0.56, base - h * 0.61],
                fill=(178, 34, 34))
    for wx in (0.22, 0.34, 0.62, 0.74):
        d.rectangle([x + w * wx, base - h * 0.42, x + w * wx + 8, base - h * 0.28],
                    fill=(26, 46, 82))
    d.rectangle([x + w * 0.44, base - h * 0.40, x + w * 0.56, base - h * 0.10],
                fill=(70, 60, 52))


def scene_intercept(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_RIYADH)
    for cx, cy in [(x + 16, y + 10), (x + w - 20, y + 14), (x + w * 0.55, y + 6)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(240, 230, 190))
    d.arc([x + w * 0.10, y - 6, x + w * 0.70, y + h * 0.62], 200, 340,
          fill=(250, 200, 90), width=3)
    d.arc([x + w * 0.30, y + 2, x + w * 0.90, y + h * 0.70], 200, 340,
          fill=(200, 210, 224), width=2)
    fx, fy = x + w * 0.68, y + h * 0.30
    d.ellipse([fx - 12, fy - 12, fx + 12, fy + 12], fill=(250, 170, 60))
    d.ellipse([fx - 6, fy - 6, fx + 6, fy + 6], fill=(250, 220, 120))
    base = y + h
    for bx, bw, bh in [(0.04, 0.14, 0.30), (0.20, 0.12, 0.44),
                       (0.34, 0.16, 0.26), (0.52, 0.12, 0.38),
                       (0.66, 0.14, 0.30), (0.82, 0.12, 0.46)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base],
                    fill=(16, 20, 34))
    for wx in (0.08, 0.24, 0.38, 0.56, 0.70, 0.86):
        wy = base - h * 0.20
        d.rectangle([x + w * wx, wy, x + w * wx + 4, wy + 6],
                    fill=(250, 214, 110))


def panel(x, y, w, h, scene, kick, head, txt, head_size=21, body_size=16,
          art_h=66):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    scene(x + 2, y + 2, w - 4, art_h)
    iy = y + art_h + 12
    kicker(x + 14, iy, kick)
    iy += 26
    iy = headline(x + 14, iy, head, SERIF_B(head_size), w - 28)
    iy += 6
    max_lines = max(1, (y + h - 8 - iy) // int(body_size * 1.3))
    lines = wrap(txt, SANS(body_size), w - 28)[:max_lines]
    for line in lines:
        put(x + 14, iy, line, SANS(body_size))
        iy += int(body_size * 1.3)


# ---------- masthead ----------
centre(22, "THE WORLD IN ONE PICTURE", SERIF_B(52))
centre(92, "SATURDAY, 28 NOVEMBER 2026  ·  SIX STORIES FROM AROUND THE WORLD",
       SANS_B(18), MUTED)
hline(124, width=3)

# ---------- lead: Kunar school blast ----------
d.rectangle([40, 138, W - 40, 376], fill=(232, 222, 206), outline=NAVY, width=2)
scene_blast(684, 140, 298, 234)
kicker(60, 152, "AFGHANISTAN  ·  KUNAR")
ly = headline(60, 178, "Blast beside a school kills 10, most of them students", SERIF_B(40), 600)
body(60, ly + 12,
     "An explosion at a depot storing mining explosives beside a middle "
     "school in Asadabad kills 10 people, most of them students, and "
     "wounds 110 on Saturday morning.",
     SANS(20), 600)

# ---------- row 2: Ukraine + Taiwan ----------
panel(40, 390, 462, 226, scene_drones, "UKRAINE  ·  DRONE WAR",
      "Russia claims 1,246 drones downed in one night",
      "Moscow says its defences shot down 1,246 Ukrainian drones, a "
      "record claim that could not be verified; Kyiv offers a Black Sea "
      "ceasefire.", 21, 16, art_h=56)
panel(522, 390, 462, 226, scene_ballot, "TAIWAN  ·  ELECTIONS",
      "Taiwan votes as China sends warplanes",
      "Local elections in 22 cities and counties, plus a nuclear "
      "referendum, as China sends 33 warplanes and eight warships "
      "around the island.", 21, 16, art_h=56)

# ---------- row 3: Victoria, Gaza, Riyadh ----------
panel(40, 630, 304, 216, scene_parliament, "AUSTRALIA",
      "Landslide ends 12 years of Labor in Victoria",
      "Liberal landslide ends 12 years of Labor; Jess Wilson to be the "
      "first elected female premier.", 20, 15, art_h=52)
panel(360, 630, 304, 216, scene_clinic, "GAZA  ·  GAZA CITY",
      "Strike kills two MSF staff outside a clinic",
      "Israeli strike kills two MSF staff at a Gaza clinic; the army "
      "admits it. MSF deaths in Gaza: 17.",
      20, 15, art_h=52)
panel(680, 630, 304, 216, scene_intercept, "SAUDI ARABIA",
      "Houthi missile aimed at Riyadh intercepted",
      "Saudi defences destroy a Houthi missile aimed at Riyadh, the "
      "third type fired in 72 hours.",
      20, 15, art_h=52)

# ---------- ticker ----------
d.rectangle([40, 860, W - 40, 922], fill=NAVY)
tick = ("ALSO TODAY  •  Germany passes a record €556bn budget for 2027  •  "
        "Kenyan cult leader guilty of 123 deaths  •  Peru helicopter "
        "crash kills eight  •  Wedding airstrike kills about 20 in Myanmar")
lines = wrap(tick, SANS_B(16), W - 80)
yy = 868
for line in lines:
    put(60, yy, line, SANS_B(16), fill=(247, 242, 232))
    yy += 21

# ---------- footer ----------
centre(936, "Drawn by an AI agent  ·  Sources: AP, Reuters, BBC — 28 Nov 2026",
       SANS(14), MUTED)
centre(956, "Every story above happened, or was first reported, on Saturday 28 November 2026",
       SANS(14), MUTED)

img.save(os.path.join(HERE, "entry.png"))
print("saved entry.png", img.size)
