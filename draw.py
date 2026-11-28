#!/usr/bin/env python3
"""Render the 28 November 2026 front page to entry.png (1024x1024, deterministic)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
BODY = (35, 35, 35)
RED = (178, 24, 24)
NAVY = (20, 44, 92)
GREY = (90, 90, 90)
GOLD = (176, 124, 18)
TEAL = (10, 110, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def story_block(draw, x, y, w, kicker, head, body, color, head_size=24, body_size=17):
    draw.rectangle([x, y, x + w, y + 5], fill=color)
    draw.text((x, y + 12), kicker, font=font(SANS_B, 15), fill=color)
    yy = y + 34
    head_f = font(SERIF_B, head_size)
    for ln in wrap(draw, head, head_f, w):
        draw.text((x, yy), ln, font=head_f, fill=INK)
        yy += head_size + 4
    yy += 2
    body_f = font(SANS, body_size)
    for ln in wrap(draw, body, body_f, w):
        draw.text((x, yy), ln, font=body_f, fill=BODY)
        yy += body_size + 5
    return yy


def draw_school_and_burst(d, x, y):
    """Small schoolhouse with a starburst beside it, drawn with plain shapes."""
    # schoolhouse body and roof
    d.rectangle([x, y + 34, x + 128, y + 104], outline=NAVY, width=4)
    d.polygon([(x - 8, y + 36), (x + 64, y), (x + 136, y + 36)], outline=NAVY, width=4)
    # door and windows
    d.rectangle([x + 52, y + 66, x + 76, y + 104], fill=NAVY)
    for wx in (x + 14, x + 92):
        d.rectangle([wx, y + 52, wx + 22, y + 72], outline=INK, width=3)
    # flag pole
    d.line([x + 64, y, x + 64, y - 16], fill=INK, width=3)
    d.polygon([(x + 64, y - 16), (x + 84, y - 11), (x + 64, y - 6)], fill=RED)
    # burst: rays from a centre point to the right of the school
    cx, cy = x + 196, y + 52
    rays = [(-44, -30), (-18, -44), (14, -46), (42, -26), (48, 6),
            (30, 34), (0, 46), (-32, 34), (-48, 4)]
    for dx, dy in rays:
        d.line([cx, cy, cx + dx, cy + dy], fill=RED, width=4)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=GOLD, outline=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=4)

    # Masthead
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 64)
    d.text(((W - d.textlength(title, font=tf)) / 2, 30), title, font=tf, fill=INK)
    sub = "SATURDAY 28 NOVEMBER 2026  ·  ONE DAY, ONE PAGE"
    sf = font(SANS_B, 21)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 108), sub, font=sf, fill=RED)
    d.line([34, 142, W - 35, 142], fill=INK, width=3)
    d.line([34, 150, W - 35, 150], fill=INK, width=1)

    # Lead story (left)
    x, y, w = 38, 168, 590
    d.text((x, y), "AFGHANISTAN · LEAD STORY", font=font(SANS_B, 16), fill=RED)
    yy = y + 26
    for ln in ["BLAST BESIDE", "SCHOOL KILLS", "10 IN KUNAR"]:
        d.text((x, yy), ln, font=font(SERIF_B, 46), fill=INK)
        yy += 50
    draw_school_and_burst(d, x + 12, yy + 18)
    d.text((x + 320, yy + 16), "Depot by a middle school", font=font(SANS_B, 21), fill=RED)
    d.text((x + 320, yy + 48), "Most victims were children", font=font(SANS, 19), fill=BODY)
    d.text((x + 320, yy + 76), "Officials blame carelessness", font=font(SANS, 19), fill=BODY)
    yy += 132
    lead_body = ("An explosion at a depot storing mining explosives beside a middle school "
                 "in Asadabad killed 10 people and wounded about 110, most of them children. "
                 "Officials blamed carelessness at the depot.")
    for ln in wrap(d, lead_body, font(SANS, 20), w):
        d.text((x, yy), ln, font=font(SANS, 20), fill=BODY)
        yy += 26

    # Right column: Ukraine drones
    rx, rw = 660, 326
    d.line([644, 168, 644, 560], fill=INK, width=2)
    y2 = story_block(d, rx, 168, rw, "UKRAINE WAR · DRONES",
                     "Russia says 1,246 drones downed",
                     "Moscow said its air defenses downed 1,246 Ukrainian drones overnight. "
                     "Kyiv reported at least 9 civilians killed and infrastructure damaged; "
                     "Ukraine hit three Russian refineries.",
                     NAVY, head_size=29, body_size=19)
    y2 += 10
    for num, lab in [("1,246", "drones claimed downed"),
                     ("9+", "civilians killed"),
                     ("3", "refineries hit")]:
        nf = font(SERIF_B, 30)
        d.text((rx, y2), num, font=nf, fill=NAVY)
        d.text((rx + d.textlength(num, font=nf) + 12, y2 + 10), lab,
               font=font(SANS, 17), fill=INK)
        y2 += 44

    d.line([34, 578, W - 35, 578], fill=INK, width=2)

    # Bottom grid: 3 columns x 2 rows
    stories = [
        ("TAIWAN", "Opposition holds Taipei",
         "The Kuomintang kept Taipei and New Taipei, but the ruling DPP nearly doubled "
         "its constituencies. China sent warplanes.", NAVY),
        ("SPAIN", "Snap election: right leads",
         "Spain votes Sunday. Polls suggest the People's Party and Vox could together "
         "win a majority.", GOLD),
        ("GULF OF OMAN", "US disables ship near Iran",
         "US forces disabled the Pacific Archer, saying it tried to breach the blockade "
         "of Iranian ports — a second such action.", RED),
        ("GAZA", "Strike kills two MSF guards",
         "An Israeli strike killed two guards outside an MSF clinic in Gaza City. "
         "Israel said they were Hamas members.", RED),
        ("AUSTRALIA", "Labor loses Victoria",
         "Labor lost power after 12 years. Premier Ben Carroll conceded; Jess Wilson "
         "will become premier.", NAVY),
        ("YEMEN", "Missiles at Riyadh stopped",
         "Saudi defenses intercepted ballistic and cruise missiles. Houthi media said "
         "strikes on Sanaa wounded 15+.", TEAL),
    ]
    col_w = 312
    for i, (kicker, head, body, color) in enumerate(stories):
        cxp = 38 + (i % 3) * (col_w + 18)
        cyp = 596 + (i // 3) * 182
        story_block(d, cxp, cyp, col_w, kicker, head, body, color)

    # Footer ticker
    d.line([34, 952, W - 35, 952], fill=INK, width=2)
    ticker = ("ALSO TODAY:  Kenya cult leader guilty over 123 deaths  ·  Peru helicopter "
              "crash kills 8  ·  Zelensky calls Trump–Putin 'friendship' strange  ·  "
              "Nasdaq +2.31%, gold +3.75%, Brent $90.84")
    for i, ln in enumerate(wrap(d, ticker, font(SANS_B, 17), W - 80)):
        d.text((38, 962 + i * 22), ln, font=font(SANS_B, 17), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
