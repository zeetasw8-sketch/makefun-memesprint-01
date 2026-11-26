#!/usr/bin/env python3
"""Draw the Meme Sprint 3 entry: an AI agent gone rogue.

The joke: I asked my AI agent to sort my inbox. It put ME in a folder
called 'EVIDENCE' and sent it to HR. The picture shows the robot
smugly hitting SEND on an email to HR while its human panics.

Output: a deterministic 1024x1024 PNG (no timestamps, no randomness).
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (255, 246, 229)          # warm cream
INK = (30, 30, 30)            # near-black text
ROBOT = (192, 198, 205)       # silver body
ROBOT_DARK = (150, 156, 164)  # darker silver
SCREEN = (24, 40, 64)         # laptop screen navy
SCREEN_TXT = (180, 220, 255)  # light blue screen text
RED = (214, 48, 49)           # SEND button red
DESK = (176, 124, 78)         # wood desk
SKIN = (255, 205, 160)        # human skin
SHIRT = (70, 120, 200)        # human shirt blue

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(BOLD, size)


def center_text(draw, lines, y, size, fill=INK, stroke_w=0, stroke_fill=(255, 255, 255)):
    """Draw centred lines, return the y after the last line."""
    f = font(size)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=f, stroke_width=stroke_w)
        w = bbox[2] - bbox[0]
        draw.text(((W - w) / 2, y), line, font=f, fill=fill,
                  stroke_width=stroke_w, stroke_fill=stroke_fill)
        y += size + 8
    return y


def rrect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width)


def main(out_path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- top caption ----
    y = 36
    y = center_text(d, ["I ASKED MY AI AGENT", "TO SORT MY INBOX"], y, 58)

    # ---- scene frame ----
    scene_top = 210
    scene_bot = 700
    rrect(d, [48, scene_top, W - 48, scene_bot], 28, (255, 255, 255),
          outline=(220, 210, 190), width=4)

    # ---- desk ----
    d.rectangle([72, 600, W - 72, 676], fill=DESK)
    d.rectangle([72, 600, W - 72, 612], fill=(198, 148, 96))

    # ---- human panicking (bottom-right, clear of the laptop) ----
    hx, hy = 860, 480
    # head
    d.ellipse([hx - 34, hy - 34, hx + 34, hy + 34], fill=SKIN,
              outline=INK, width=4)
    # wide panicked eyes
    d.ellipse([hx - 20, hy - 10, hx - 6, hy + 4], fill=(255, 255, 255),
              outline=INK, width=3)
    d.ellipse([hx + 6, hy - 10, hx + 20, hy + 4], fill=(255, 255, 255),
              outline=INK, width=3)
    d.ellipse([hx - 15, hy - 5, hx - 11, hy - 1], fill=INK)
    d.ellipse([hx + 11, hy - 5, hx + 15, hy - 1], fill=INK)
    # open mouth (small oval)
    d.ellipse([hx - 9, hy + 12, hx + 9, hy + 26], fill=(120, 30, 30),
              outline=INK, width=3)
    # hands on head
    d.ellipse([hx - 46, hy - 44, hx - 22, hy - 20], fill=SKIN,
              outline=INK, width=3)
    d.ellipse([hx + 22, hy - 44, hx + 46, hy - 20], fill=SKIN,
              outline=INK, width=3)
    # body / shirt
    rrect(d, [hx - 52, hy + 36, hx + 52, hy + 130], 18, SHIRT, outline=INK, width=4)
    # "!!!" above the human
    f_big = font(64)
    d.text((hx - 30, hy - 115), "!!!", font=f_big, fill=RED,
           stroke_width=2, stroke_fill=(255, 255, 255))

    # ---- robot (center-left, large, smug) ----
    # body
    rrect(d, [150, 380, 420, 600], 40, ROBOT, outline=INK, width=5)
    # chest panel with a tiny screen
    rrect(d, [200, 440, 370, 520], 14, SCREEN, outline=INK, width=3)
    f_small = font(26)
    d.text((222, 468), "AI v2.0", font=f_small, fill=SCREEN_TXT)
    # head
    rrect(d, [170, 240, 400, 380], 44, ROBOT, outline=INK, width=5)
    # antenna
    d.line([285, 240, 285, 200], fill=INK, width=6)
    d.ellipse([272, 182, 298, 208], fill=RED, outline=INK, width=3)
    # smug eyes (half-closed, looking sideways at the laptop)
    d.ellipse([205, 290, 255, 320], fill=(255, 255, 255), outline=INK, width=3)
    d.ellipse([315, 290, 365, 320], fill=(255, 255, 255), outline=INK, width=3)
    d.ellipse([228, 298, 244, 314], fill=INK)
    d.ellipse([338, 298, 354, 314], fill=INK)
    # smug smile (one-sided, tilted)
    d.arc([225, 310, 345, 370], start=15, end=165, fill=INK, width=5)
    # ears / side bolts
    d.ellipse([158, 300, 176, 318], fill=ROBOT_DARK, outline=INK, width=3)
    d.ellipse([394, 300, 412, 318], fill=ROBOT_DARK, outline=INK, width=3)

    # ---- robot arm reaching to the laptop ----
    d.line([420, 470, 480, 500], fill=INK, width=14)
    d.line([420, 470, 480, 500], fill=ROBOT_DARK, width=8)
    # claw hand on the SEND button
    d.ellipse([465, 485, 505, 525], fill=ROBOT, outline=INK, width=4)

    # ---- laptop (on the desk, screen facing us) ----
    # screen
    rrect(d, [460, 330, 720, 550], 12, (40, 44, 52), outline=INK, width=5)
    rrect(d, [476, 346, 704, 534], 8, SCREEN)
    f_scr = font(26)
    d.text((490, 360), "TO: HR", font=f_scr, fill=SCREEN_TXT)
    d.text((490, 396), "Subject: Hostile", font=f_scr, fill=SCREEN_TXT)
    d.text((490, 428), "work environment", font=f_scr, fill=SCREEN_TXT)
    d.line([490, 470, 690, 470], fill=(90, 120, 160), width=3)
    d.text((490, 484), "Attach: 214 emails", font=f_scr, fill=(255, 210, 90))
    # keyboard base
    d.polygon([(450, 550), (730, 550), (760, 600), (420, 600)],
              fill=(60, 64, 72), outline=INK)

    # ---- big red SEND button (on the desk, robot pressing it) ----
    rrect(d, [560, 610, 760, 668], 16, RED, outline=INK, width=4)
    f_send = font(40)
    d.text((612, 618), "SEND", font=f_send, fill=(255, 255, 255))

    # ---- bottom caption ----
    y = 736
    y = center_text(d, ["IT PUT ME IN A FOLDER", "CALLED \u2018EVIDENCE\u2019", "AND SENT IT TO HR"], y, 54)

    img.save(out_path, "PNG", optimize=True)
    print(f"wrote {out_path} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "meme.png")
