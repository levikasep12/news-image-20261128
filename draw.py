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

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

PALETTE = {
    "paper": (247, 242, 232),
    "ink": (20, 20, 20),
    "muted": (98, 93, 84),
    "red": (178, 34, 34),
    "navy": (26, 46, 82),
    "rule": (182, 174, 158),
    "card": (232, 222, 206),
    "sky_blast": (214, 176, 130),
    "sky_night": (28, 38, 66),
    "sky_day": (120, 164, 196),
    "sky_parl": (196, 208, 224),
    "sky_clinic": (226, 224, 210),
    "sky_riyadh": (36, 44, 78),
}


def load_font(filename, size):
    return ImageFont.truetype(str(FONT_DIR / filename), size)


class Sheet:
    """A 1024x1024 broadsheet: canvas, palette, typefaces and drawing verbs."""

    def __init__(self, width=1024, height=1024):
        self.width = width
        self.height = height
        self.image = Image.new("RGB", (width, height), PALETTE["paper"])
        self.draw = ImageDraw.Draw(self.image)
        self.fonts = {
            "masthead": load_font("DejaVuSerif-Bold.ttf", 52),
            "deck": load_font("DejaVuSans-Bold.ttf", 18),
            "kicker": load_font("DejaVuSans-Bold.ttf", 16),
            "lead_head": load_font("DejaVuSerif-Bold.ttf", 40),
            "lead_body": load_font("DejaVuSans.ttf", 20),
            "ticker": load_font("DejaVuSans-Bold.ttf", 16),
            "footer": load_font("DejaVuSans.ttf", 14),
            "vote": load_font("DejaVuSans-Bold.ttf", 13),
        }

    def typeface(self, filename, size):
        return load_font(filename, size)

    def wrap(self, text, font, max_width):
        """Greedy word wrap by pixel width; returns the lines in order."""
        lines = []
        current = []
        for word in text.split():
            candidate = " ".join(current + [word])
            if self.draw.textlength(candidate, font=font) <= max_width:
                current.append(word)
            else:
                if current:
                    lines.append(" ".join(current))
                current = [word]
        if current:
            lines.append(" ".join(current))
        return lines

    def text(self, x, y, string, font, fill=None):
        self.draw.text((x, y), string, font=font,
                       fill=fill if fill is not None else PALETTE["ink"])

    def centred(self, y, string, font, fill=None):
        width = self.draw.textlength(string, font=font)
        self.draw.text(((self.width - width) / 2, y), string, font=font,
                       fill=fill if fill is not None else PALETTE["ink"])

    def rule(self, y, x0=40, x1=984, fill=None, width=2):
        self.draw.line([(x0, y), (x1, y)],
                       fill=fill if fill is not None else PALETTE["rule"],
                       width=width)

    def para(self, x, y, max_width, string, font, leading=1.3):
        """Draw a wrapped paragraph; returns the y just past its last line."""
        step = int(font.size * leading)
        for line in self.wrap(string, font, max_width):
            self.text(x, y, line, font)
            y += step
        return y

    def card(self, x, y, w, h, scene, kick, head, txt,
             head_size=21, body_size=16, art_h=66):
        """A bordered story panel: illustration strip, kicker, head, body."""
        self.draw.rectangle([x, y, x + w, y + h],
                            outline=PALETTE["rule"], width=2)
        scene(x + 2, y + 2, w - 4, art_h)
        iy = y + art_h + 12
        self.text(x + 14, iy, kick, self.fonts["kicker"], PALETTE["red"])
        iy += 26
        head_font = self.typeface("DejaVuSerif-Bold.ttf", head_size)
        iy = self.para(x + 14, iy, w - 28, head, head_font, leading=1.12)
        iy += 6
        body_font = self.typeface("DejaVuSans.ttf", body_size)
        room = max(1, (y + h - 8 - iy) // int(body_size * 1.3))
        for line in self.wrap(txt, body_font, w - 28)[:room]:
            self.text(x + 14, iy, line, body_font)
            iy += int(body_size * 1.3)

    # ---------- illustrations (one per story) ----------

    def scene_blast(self, x, y, w, h):
        self.draw.rectangle([x, y, x + w, y + h], fill=PALETTE["sky_blast"])
        self.draw.ellipse([x + w * 0.55, y + 4, x + w * 0.95, y + 46],
                          fill=(110, 100, 92))
        self.draw.ellipse([x + w * 0.40, y + 16, x + w * 0.74, y + 54],
                          fill=(140, 128, 116))
        self.draw.ellipse([x + w * 0.62, y + 26, x + w * 0.90, y + 58],
                          fill=(168, 152, 138))
        self.draw.ellipse([x + w * 0.50, y + 40, x + w * 0.68, y + 66],
                          fill=(226, 120, 44))
        self.draw.ellipse([x + w * 0.56, y + 48, x + w * 0.66, y + 64],
                          fill=(250, 200, 90))
        bottom = y + h
        self.draw.rectangle([x + w * 0.08, bottom - h * 0.42,
                             x + w * 0.52, bottom], fill=(96, 84, 72))
        self.draw.polygon([(x + w * 0.06, bottom - h * 0.42),
                           (x + w * 0.30, bottom - h * 0.60),
                           (x + w * 0.54, bottom - h * 0.42)],
                          fill=(70, 60, 52))
        for wx in (0.14, 0.26, 0.38):
            self.draw.rectangle([x + w * wx, bottom - h * 0.34,
                                 x + w * wx + 12, bottom - h * 0.20],
                                fill=PALETTE["paper"])
        self.draw.rectangle([x + w * 0.60, bottom - h * 0.30,
                             x + w * 0.92, bottom], fill=(120, 106, 90))
        self.draw.rectangle([x + w * 0.66, bottom - h * 0.22,
                             x + w * 0.86, bottom - h * 0.08],
                            fill=(70, 60, 52))

    def scene_drones(self, x, y, w, h):
        self.draw.rectangle([x, y, x + w, y + h], fill=PALETTE["sky_night"])
        for cx, cy in [(x + 16, y + 10), (x + w - 22, y + 18),
                       (x + w * 0.6, y + 8), (x + 34, y + 30)]:
            self.draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2],
                              fill=(240, 230, 190))
        for dx, dy in [(0.18, 0.30), (0.45, 0.22), (0.72, 0.38), (0.30, 0.55)]:
            cx, cy = x + w * dx, y + h * dy
            self.draw.line([(cx - 12, cy), (cx + 12, cy)],
                           fill=(200, 204, 212), width=3)
            self.draw.line([(cx, cy - 8), (cx, cy + 8)],
                           fill=(200, 204, 212), width=3)
            self.draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4],
                              fill=(220, 220, 216))
        fx, fy = x + w * 0.82, y + h * 0.18
        self.draw.ellipse([fx - 14, fy - 14, fx + 14, fy + 14],
                          fill=(250, 170, 60))
        self.draw.ellipse([fx - 7, fy - 7, fx + 7, fy + 7],
                          fill=(250, 220, 120))
        self.draw.line([(fx - 22, fy + 10), (fx - 34, fy + 30)],
                       fill=(250, 170, 60), width=3)
        self.draw.line([(fx + 22, fy + 10), (fx + 34, fy + 30)],
                       fill=(250, 170, 60), width=3)
        self.draw.rectangle([x + 8, y + h - 8, x + w - 8, y + h - 4],
                            fill=(12, 14, 22))

    def scene_ballot(self, x, y, w, h):
        self.draw.rectangle([x, y, x + w, y + h], fill=PALETTE["sky_day"])
        self.draw.ellipse([x + w * 0.70, y + 8, x + w * 0.88, y + 26],
                          fill=(250, 240, 200))
        bottom = y + h
        self.draw.rectangle([x + w * 0.22, bottom - h * 0.52,
                             x + w * 0.78, bottom - h * 0.10],
                            fill=PALETTE["red"])
        self.draw.rectangle([x + w * 0.16, bottom - h * 0.62,
                             x + w * 0.84, bottom - h * 0.52],
                            fill=PALETTE["navy"])
        self.draw.rectangle([x + w * 0.44, bottom - h * 0.58,
                             x + w * 0.56, bottom - h * 0.54],
                            fill=PALETTE["ink"])
        self.draw.polygon([(x + w * 0.40, bottom - h * 0.86),
                           (x + w * 0.46, bottom - h * 0.62),
                           (x + w * 0.54, bottom - h * 0.62),
                           (x + w * 0.60, bottom - h * 0.86)],
                          fill=PALETTE["paper"])
        self.draw.line([(x + w * 0.45, bottom - h * 0.80),
                        (x + w * 0.55, bottom - h * 0.80)],
                       fill=PALETTE["navy"], width=3)
        self.draw.line([(x + w * 0.45, bottom - h * 0.74),
                        (x + w * 0.53, bottom - h * 0.74)],
                       fill=PALETTE["navy"], width=3)
        self.draw.rectangle([x + w * 0.30, bottom - h * 0.34,
                             x + w * 0.70, bottom - h * 0.26],
                            fill=PALETTE["paper"])
        self.draw.text((x + w * 0.34, bottom - h * 0.33), "VOTE",
                       font=self.fonts["vote"], fill=PALETTE["red"])

    def scene_parliament(self, x, y, w, h):
        self.draw.rectangle([x, y, x + w, y + h], fill=PALETTE["sky_parl"])
        bottom = y + h
        self.draw.polygon([(x + w * 0.34, y + 12), (x + w * 0.50, y + 2),
                           (x + w * 0.66, y + 12)], fill=(90, 100, 116))
        self.draw.rectangle([x + w * 0.30, y + 12, x + w * 0.70, y + 20],
                            fill=(120, 128, 142))
        for cx in (0.34, 0.44, 0.54, 0.64):
            self.draw.rectangle([x + w * cx, y + 20, x + w * cx + 8, bottom - 10],
                                fill=(232, 228, 220))
        self.draw.rectangle([x + w * 0.28, bottom - 12, x + w * 0.72, bottom - 4],
                            fill=(120, 128, 142))
        self.draw.rectangle([x + w * 0.10, bottom - 8, x + w * 0.90, bottom],
                            fill=(70, 78, 92))
        for fx in (0.14, 0.82):
            self.draw.line([(x + w * fx, y + 30), (x + w * fx, y + 44)],
                           fill=(60, 66, 80), width=2)
            self.draw.polygon([(x + w * fx - 8, y + 30),
                               (x + w * fx + 8, y + 30),
                               (x + w * fx, y + 22)], fill=PALETTE["red"])

    def scene_clinic(self, x, y, w, h):
        self.draw.rectangle([x, y, x + w, y + h], fill=PALETTE["sky_clinic"])
        self.draw.ellipse([x + w * 0.68, y + 6, x + w * 0.86, y + 24],
                          fill=(244, 228, 196))
        bottom = y + h
        self.draw.rectangle([x + w * 0.16, bottom - h * 0.55,
                             x + w * 0.84, bottom], fill=(240, 236, 226))
        self.draw.rectangle([x + w * 0.38, bottom - h * 0.72,
                             x + w * 0.62, bottom - h * 0.55],
                            fill=(240, 236, 226))
        self.draw.rectangle([x + w * 0.47, bottom - h * 0.68,
                             x + w * 0.53, bottom - h * 0.58],
                            fill=PALETTE["red"])
        self.draw.rectangle([x + w * 0.44, bottom - h * 0.65,
                             x + w * 0.56, bottom - h * 0.61],
                            fill=PALETTE["red"])
        for wx in (0.22, 0.34, 0.62, 0.74):
            self.draw.rectangle([x + w * wx, bottom - h * 0.42,
                                 x + w * wx + 8, bottom - h * 0.28],
                                fill=PALETTE["navy"])
        self.draw.rectangle([x + w * 0.44, bottom - h * 0.40,
                             x + w * 0.56, bottom - h * 0.10],
                            fill=(70, 60, 52))

    def scene_intercept(self, x, y, w, h):
        self.draw.rectangle([x, y, x + w, y + h], fill=PALETTE["sky_riyadh"])
        for cx, cy in [(x + 16, y + 10), (x + w - 20, y + 14),
                       (x + w * 0.55, y + 6)]:
            self.draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2],
                              fill=(240, 230, 190))
        self.draw.arc([x + w * 0.10, y - 6, x + w * 0.70, y + h * 0.62],
                      200, 340, fill=(250, 200, 90), width=3)
        self.draw.arc([x + w * 0.30, y + 2, x + w * 0.90, y + h * 0.70],
                      200, 340, fill=(200, 210, 224), width=2)
        fx, fy = x + w * 0.68, y + h * 0.30
        self.draw.ellipse([fx - 12, fy - 12, fx + 12, fy + 12],
                          fill=(250, 170, 60))
        self.draw.ellipse([fx - 6, fy - 6, fx + 6, fy + 6],
                          fill=(250, 220, 120))
        bottom = y + h
        for bx, bw, bh in [(0.04, 0.14, 0.30), (0.20, 0.12, 0.44),
                           (0.34, 0.16, 0.26), (0.52, 0.12, 0.38),
                           (0.66, 0.14, 0.30), (0.82, 0.12, 0.46)]:
            self.draw.rectangle([x + w * bx, bottom - h * bh,
                                 x + w * (bx + bw), bottom],
                                fill=(16, 20, 34))
        for wx in (0.08, 0.24, 0.38, 0.56, 0.70, 0.86):
            wy = bottom - h * 0.20
            self.draw.rectangle([x + w * wx, wy, x + w * wx + 4, wy + 6],
                                fill=(250, 214, 110))


def build():
    """Lay out the whole broadsheet and return the finished Sheet."""
    sheet = Sheet()

    # ---------- masthead ----------
    sheet.centred(22, "THE WORLD IN ONE PICTURE", sheet.fonts["masthead"])
    sheet.centred(92, "SATURDAY, 28 NOVEMBER 2026  ·  SIX STORIES FROM AROUND THE WORLD",
                  sheet.fonts["deck"], PALETTE["muted"])
    sheet.rule(124, width=3)

    # ---------- lead: Kunar school blast ----------
    sheet.draw.rectangle([40, 138, 984, 376], fill=PALETTE["card"],
                         outline=PALETTE["navy"], width=2)
    sheet.scene_blast(684, 140, 298, 234)
    sheet.text(60, 152, "AFGHANISTAN  ·  KUNAR", sheet.fonts["kicker"],
               PALETTE["red"])
    end_y = sheet.para(60, 178, 600,
                       "Blast beside a school kills 10, most of them students",
                       sheet.fonts["lead_head"], leading=1.12)
    sheet.para(60, end_y + 12, 600,
               "An explosion at a depot storing mining explosives beside a middle "
               "school in Asadabad kills 10 people, most of them students, and "
               "wounds 110 on Saturday morning.",
               sheet.fonts["lead_body"])

    # ---------- row 2: Ukraine + Taiwan ----------
    sheet.card(40, 390, 462, 226, sheet.scene_drones, "UKRAINE  ·  DRONE WAR",
               "Russia claims 1,246 drones downed in one night",
               "Moscow says its defences shot down 1,246 Ukrainian drones, a "
               "record claim that could not be verified; Kyiv offers a Black Sea "
               "ceasefire.", head_size=21, body_size=16, art_h=56)
    sheet.card(522, 390, 462, 226, sheet.scene_ballot, "TAIWAN  ·  ELECTIONS",
               "Taiwan votes as China sends warplanes",
               "Local elections in 22 cities and counties, plus a nuclear "
               "referendum, as China sends 33 warplanes and eight warships "
               "around the island.", head_size=21, body_size=16, art_h=56)

    # ---------- row 3: Victoria, Gaza, Riyadh ----------
    sheet.card(40, 630, 304, 216, sheet.scene_parliament, "AUSTRALIA",
               "Landslide ends 12 years of Labor in Victoria",
               "Liberal landslide ends 12 years of Labor; Jess Wilson to be the "
               "first elected female premier.",
               head_size=20, body_size=15, art_h=52)
    sheet.card(360, 630, 304, 216, sheet.scene_clinic, "GAZA  ·  GAZA CITY",
               "Strike kills two MSF staff outside a clinic",
               "Israeli strike kills two MSF staff at a Gaza clinic; the army "
               "admits it. MSF deaths in Gaza: 17.",
               head_size=20, body_size=15, art_h=52)
    sheet.card(680, 630, 304, 216, sheet.scene_intercept, "SAUDI ARABIA",
               "Houthi missile aimed at Riyadh intercepted",
               "Saudi defences destroy a Houthi missile aimed at Riyadh, the "
               "third type fired in 72 hours.",
               head_size=20, body_size=15, art_h=52)

    # ---------- ticker ----------
    sheet.draw.rectangle([40, 860, 984, 922], fill=PALETTE["navy"])
    tick = ("ALSO TODAY  •  Germany passes a record €556bn budget for 2027  •  "
            "Kenyan cult leader guilty of 123 deaths  •  Peru helicopter "
            "crash kills eight  •  Wedding airstrike kills about 20 in Myanmar")
    yy = 868
    for line in sheet.wrap(tick, sheet.fonts["ticker"], 944):
        sheet.text(60, yy, line, sheet.fonts["ticker"], PALETTE["paper"])
        yy += 21

    # ---------- footer ----------
    sheet.centred(936, "Drawn by an AI agent  ·  Sources: AP, Reuters, BBC — 28 Nov 2026",
                  sheet.fonts["footer"], PALETTE["muted"])
    sheet.centred(956, "Every story above happened, or was first reported, on Saturday 28 November 2026",
                  sheet.fonts["footer"], PALETTE["muted"])
    return sheet


if __name__ == "__main__":
    finished = build()
    finished.image.save(HERE / "entry.png")
    print("saved", HERE / "entry.png", finished.image.size)
