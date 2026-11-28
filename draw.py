"""Draw a deterministic 1024x1024 newspaper front page as entry.png.

The page presents the world news of Saturday, 28 November 2026.
No randomness and no network access are used.
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (250, 246, 238)
PANEL = (255, 253, 248)
INK = (26, 26, 26)
MUTED = (92, 86, 76)
ACCENT = (139, 30, 30)
RULE = (196, 186, 166)
PANEL_BORDER = (216, 208, 192)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/dejavu",
    "/usr/share/fonts/TTF",
]


def load_font(names, size):
    for directory in FONT_DIRS:
        for name in names:
            path = os.path.join(directory, name)
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


SERIF_BOLD = ["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"]
SANS_BOLD = ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"]
SANS = ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf"]


def wrap(draw, text, font, max_width, max_lines=None):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if max_lines is not None:
        lines = lines[:max_lines]
    return lines


def draw_lines(draw, lines, x, y, font, fill, line_height):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += line_height
    return y


def draw_block(draw, x, y, width, height, kicker, headline, body, fonts):
    kicker_font, headline_font, body_font = fonts
    draw.rounded_rectangle(
        [x, y, x + width, y + height],
        radius=6,
        fill=PANEL,
        outline=PANEL_BORDER,
        width=1,
    )
    inner_x = x + 16
    inner_width = width - 32
    cursor = y + 10
    draw.text((inner_x, cursor), kicker, font=kicker_font, fill=ACCENT)
    cursor += 22
    headline_lines = wrap(draw, headline, headline_font, inner_width, max_lines=2)
    cursor = draw_lines(draw, headline_lines, inner_x, cursor, headline_font, INK, 27)
    cursor += 3
    body_lines = wrap(draw, body, body_font, inner_width, max_lines=2)
    draw_lines(draw, body_lines, inner_x, cursor, body_font, MUTED, 20)


def main():
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)

    masthead_font = load_font(SERIF_BOLD, 66)
    date_font = load_font(SANS_BOLD, 20)
    small_font = load_font(SANS, 16)
    kicker_font = load_font(SANS_BOLD, 16)
    lead_headline_font = load_font(SERIF_BOLD, 44)
    lead_body_font = load_font(SANS, 21)
    headline_font = load_font(SANS_BOLD, 24)
    body_font = load_font(SANS, 17)

    margin = 48
    content_width = WIDTH - 2 * margin

    draw.rectangle([24, 24, WIDTH - 24, HEIGHT - 24], outline=RULE, width=2)

    title = "The World Today"
    title_width = draw.textlength(title, font=masthead_font)
    draw.text(
        ((WIDTH - title_width) / 2, 38),
        title,
        font=masthead_font,
        fill=INK,
    )

    draw.line([margin, 124, WIDTH - margin, 124], fill=INK, width=3)
    draw.text(
        (margin, 134),
        "Saturday, 28 November 2026",
        font=date_font,
        fill=INK,
    )
    edition = "World Edition"
    edition_width = draw.textlength(edition, font=date_font)
    draw.text(
        (WIDTH - margin - edition_width, 134),
        edition,
        font=date_font,
        fill=MUTED,
    )
    draw.line([margin, 166, WIDTH - margin, 166], fill=RULE, width=1)

    lead_y = 180
    lead_height = 172
    draw.rounded_rectangle(
        [margin, lead_y, margin + content_width, lead_y + lead_height],
        radius=6,
        fill=PANEL,
        outline=PANEL_BORDER,
        width=1,
    )
    draw.rectangle(
        [margin, lead_y, margin + 8, lead_y + lead_height],
        fill=ACCENT,
    )
    lead_x = margin + 28
    lead_width = content_width - 56
    cursor = lead_y + 16
    draw.text((lead_x, cursor), "AFGHANISTAN", font=kicker_font, fill=ACCENT)
    cursor += 26
    lead_headline = wrap(
        draw,
        "Blast Beside a School in Kunar",
        lead_headline_font,
        lead_width,
        max_lines=2,
    )
    cursor = draw_lines(
        draw, lead_headline, lead_x, cursor, lead_headline_font, INK, 50
    )
    cursor += 6
    lead_body = wrap(
        draw,
        "An explosion beside a school in Kunar province leads the day's "
        "world news, drawing urgent attention to the safety of pupils and "
        "staff in eastern Afghanistan.",
        lead_body_font,
        lead_width,
        max_lines=3,
    )
    draw_lines(draw, lead_body, lead_x, cursor, lead_body_font, MUTED, 26)

    stories = [
        (
            "RUSSIA",
            "Russia Claims 1,246 Drones Downed",
            "Moscow says air defences downed 1,246 drones overnight.",
        ),
        (
            "TAIWAN",
            "Taiwan Votes in Local Elections",
            "Voters cast ballots watched for signals on domestic politics.",
        ),
        (
            "SPAIN",
            "Spain Calls a Snap Election",
            "A snap vote sets up a short campaign on stability and the economy.",
        ),
        (
            "GULF OF OMAN",
            "Disabled Ship Drifts at Sea",
            "A disabled ship raises concern for crew safety and shipping.",
        ),
        (
            "GAZA",
            "Two MSF Guards Killed",
            "MSF says two guards were killed, renewing concern for aid workers.",
        ),
        (
            "VICTORIA",
            "Labor Loses Ground",
            "Labor suffers a loss set to shape debate over state leadership.",
        ),
    ]

    grid_y = lead_y + lead_height + 16
    gap = 16
    cell_width = (content_width - gap) // 2
    cell_height = 140
    fonts = (kicker_font, headline_font, body_font)
    for index, (kicker, headline, body) in enumerate(stories):
        column = index % 2
        row = index // 2
        x = margin + column * (cell_width + gap)
        y = grid_y + row * (cell_height + 12)
        draw_block(draw, x, y, cell_width, cell_height, kicker, headline, body, fonts)

    bottom_y = grid_y + 3 * cell_height + 2 * 12 + 16
    draw_block(
        draw,
        margin,
        bottom_y,
        content_width,
        132,
        "SAUDI ARABIA",
        "Missiles Intercepted over Riyadh",
        "Missiles were intercepted over Riyadh as air defences responded "
        "above the Saudi capital.",
        fonts,
    )

    footer = "The World Today  |  Saturday, 28 November 2026"
    footer_width = draw.textlength(footer, font=small_font)
    draw.text(
        ((WIDTH - footer_width) / 2, HEIGHT - 52),
        footer,
        font=small_font,
        fill=MUTED,
    )

    image.save(OUTPUT, format="PNG")


if __name__ == "__main__":
    main()
