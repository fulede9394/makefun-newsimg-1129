#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page (1024x1024).

Own layout: masthead + lead story + 2x2 story grid + 'also today' strip.
Stories verified from BBC / Reuters / NYT / The Hindu on 29 Nov 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 234)
INK = (18, 18, 18)
RULE = (30, 30, 30)
ACCENT = (148, 28, 28)
MUTED = (90, 84, 74)
CARD = (255, 252, 245)

W, H = 1024, 1024
MARGIN = 40


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 66)
F_DATE = font("DejaVuSans-Bold.ttf", 20)
F_KICKER = font("DejaVuSans-Bold.ttf", 16)
F_LEAD_HEAD = font("DejaVuSerif-Bold.ttf", 40)
F_LEAD_BODY = font("DejaVuSerif.ttf", 21)
F_CARD_KICK = font("DejaVuSans-Bold.ttf", 15)
F_CARD_HEAD = font("DejaVuSerif-Bold.ttf", 25)
F_CARD_BODY = font("DejaVuSans.ttf", 17)
F_STRIP = font("DejaVuSans.ttf", 17)
F_STRIP_B = font("DejaVuSans-Bold.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 14)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, y, weight=2):
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=weight)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 26), title, font=F_TITLE, fill=INK)
    date_line = "SUNDAY, 29 NOVEMBER 2026  •  ONE PAGE  •  SIX STORIES"
    dw = d.textlength(date_line, font=F_DATE)
    d.text(((W - dw) / 2, 108), date_line, font=F_DATE, fill=ACCENT)
    hrule(d, 146, 3)
    hrule(d, 152, 1)

    # ---- Lead story ----
    y = 170
    d.text((MARGIN, y), "LEAD STORY  —  ISRAEL", font=F_KICKER, fill=ACCENT)
    y += 26
    y = draw_wrapped(
        d,
        "Netanyahu offers rival Eisenkot first turn as PM in unity bid",
        F_LEAD_HEAD, MARGIN, y, W - 2 * MARGIN, INK, 48,
    )
    y += 6
    y = draw_wrapped(
        d,
        "Prime Minister Benjamin Netanyahu says he would let Gadi Eisenkot, the man "
        "trying to oust him, serve first as prime minister if the two form a national "
        "unity government. Coalition talks are due to be held today.",
        F_LEAD_BODY, MARGIN, y, W - 2 * MARGIN, INK, 29,
    )
    y += 14
    hrule(d, y, 1)

    # ---- 2x2 story grid ----
    grid_top = y + 16
    gap = 24
    col_w = (W - 2 * MARGIN - gap) // 2
    row_h = 208
    cards = [
        ("SPAIN VOTES", "Spain goes to the polls in snap election",
         "More than 38 million Spaniards vote today in an early general "
         "election called by PM Pedro Sanchez. Polls put the centre-right "
         "People's Party ahead, with Vox possibly entering government."),
        ("MYANMAR", "Air strikes kill dozens at wedding and school",
         "Myanmar's military killed at least 21 people at a wedding venue "
         "in Moe Bye and at least 20 civilians at a school in Magway, "
         "rescuers and the exiled government say."),
        ("UNITED STATES", "Magnitude 5.0 quake rattles Los Angeles",
         "A 5.0-magnitude earthquake struck off the California coast and "
         "was felt across Los Angeles, the US Geological Survey said. No "
         "immediate reports of serious damage or injuries."),
        ("SPORT", "Alcaraz powers Spain into Davis Cup final",
         "Carlos Alcaraz beat Britain's number one to seal a 2-0 win and "
         "send Spain through to the Davis Cup final, delighting the home "
         "crowd in a straight-sets victory."),
    ]
    for idx, (kick, head, body) in enumerate(cards):
        cx = MARGIN + (idx % 2) * (col_w + gap)
        cy = grid_top + (idx // 2) * (row_h + 16)
        d.rounded_rectangle([cx, cy, cx + col_w, cy + row_h], radius=8,
                            outline=(180, 172, 158), width=1, fill=CARD)
        ix, iy = cx + 16, cy + 14
        d.text((ix, iy), kick, font=F_CARD_KICK, fill=ACCENT)
        iy += 24
        iy = draw_wrapped(d, head, F_CARD_HEAD, ix, iy, col_w - 32, INK, 30)
        iy += 4
        draw_wrapped(d, body, F_CARD_BODY, ix, iy, col_w - 32, MUTED, 23)

    strip_top = grid_top + 2 * row_h + 16 + 14
    hrule(d, strip_top, 1)

    # ---- Also today strip ----
    y = strip_top + 12
    d.text((MARGIN, y), "ALSO TODAY", font=F_KICKER, fill=ACCENT)
    y += 26
    d.text((MARGIN, y), "PARADE  •  ", font=F_STRIP_B, fill=INK)
    x = MARGIN + d.textlength("PARADE  •  ", font=F_STRIP_B)
    y = draw_wrapped(
        d,
        "Macy's Thanksgiving Day Parade returns for its 100th year after a "
        "historic storm postponement.",
        F_STRIP, x, y, W - MARGIN - x, INK, 23,
    )
    y += 4
    d.text((MARGIN, y), "CHESS  •  ", font=F_STRIP_B, fill=INK)
    x = MARGIN + d.textlength("CHESS  •  ", font=F_STRIP_B)
    y = draw_wrapped(
        d,
        "World Chess Championship, Game 4: Gukesh v Sindarov drawn; "
        "the match stands level at 2-2.",
        F_STRIP, x, y, W - MARGIN - x, INK, 23,
    )

    # ---- Footer ----
    fy = H - 44
    hrule(d, fy - 10, 1)
    foot = "Sources: BBC, Reuters, The New York Times, The Hindu, USGS — reported 29 November 2026"
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, fy), foot, font=F_FOOT, fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
