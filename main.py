"""Draw the cutest puppy -- pure stdlib, deterministic PNG writer.

Builds an RGB pixel buffer with simple shapes (ellipses, rectangles,
thick lines), then encodes entry.png with zlib. No randomness, no
clock: two runs produce byte-identical output.
"""
import math
import os
import struct
import zlib

W = 800
H = 800

CREAM = (255, 246, 224)
SKY = (255, 240, 205)
SUN = (255, 214, 110)
CLOUD = (255, 255, 255)
GRASS = (126, 200, 110)
GRASS_DARK = (96, 175, 88)
GRASS_LIGHT = (160, 220, 140)
FLOWER_PINK = (255, 150, 180)
FLOWER_YELLOW = (255, 205, 60)
FUR = (196, 138, 82)
FUR_LIGHT = (232, 190, 140)
FUR_DARK = (140, 92, 52)
EAR = (120, 76, 42)
MUZZLE = (250, 228, 195)
NOSE = (60, 40, 34)
EYE = (45, 30, 24)
WHITE = (255, 255, 255)
BLUSH = (255, 165, 165)
TONGUE = (255, 120, 150)
TONGUE_LINE = (225, 85, 115)
COLLAR = (220, 50, 55)
TAG = (255, 200, 60)
BOW = (240, 80, 120)

buf = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = c[0]
        buf[i + 1] = c[1]
        buf[i + 2] = c[2]


def fill(c):
    row = bytes(c) * W
    for y in range(H):
        buf[y * W * 3:(y + 1) * W * 3] = row


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, c)


def ellipse(cx, cy, rx, ry, c, rot=0.0):
    if rx <= 0 or ry <= 0:
        return
    cr = math.cos(rot)
    sr = math.sin(rot)
    ext = int(max(rx, ry)) + 2
    for dy in range(-ext, ext + 1):
        for dx in range(-ext, ext + 1):
            lx = dx * cr + dy * sr
            ly = -dx * sr + dy * cr
            if (lx * lx) / (rx * rx) + (ly * ly) / (ry * ry) <= 1.0:
                set_px(cx + dx, cy + dy, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def thick_line(x0, y0, x1, y1, w, c):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    r = max(1, w // 2)
    for i in range(steps + 1):
        t = i / steps
        x = int(x0 + (x1 - x0) * t)
        y = int(y0 + (y1 - y0) * t)
        circle(x, y, r, c)


def arc(cx, cy, r, a0, a1, w, c):
    steps = 60
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        x = int(cx + r * math.cos(a))
        y = int(cy + r * math.sin(a))
        circle(x, y, max(1, w // 2), c)


def sparkle(cx, cy, s, c):
    thick_line(cx - s, cy, cx + s, cy, 5, c)
    thick_line(cx, cy - s, cx, cy + s, 5, c)
    circle(cx, cy, 3, c)


def draw():
    fill(CREAM)
    # soft sky band, sun and clouds
    rect(0, 0, W, 610, SKY)
    circle(672, 118, 52, SUN)
    circle(672, 118, 66, (255, 228, 150))
    circle(672, 118, 52, SUN)
    for cx, cy, s in ((120, 105, 1), (300, 70, 0), (520, 150, 0)):
        ellipse(cx, cy, 62 - s * 10, 26, CLOUD)
        ellipse(cx + 42, cy + 8, 44, 20, CLOUD)
        ellipse(cx - 44, cy + 9, 40, 18, CLOUD)
    # grass
    rect(0, 600, W, H, GRASS)
    ellipse(160, 640, 300, 55, GRASS_LIGHT)
    ellipse(660, 660, 300, 60, GRASS_DARK)
    ellipse(400, 760, 420, 70, GRASS)
    # little flowers on the grass
    for fx, fy, fc in ((90, 690, FLOWER_PINK), (180, 735, FLOWER_YELLOW),
                       (640, 720, FLOWER_PINK), (715, 680, FLOWER_YELLOW),
                       (60, 770, FLOWER_YELLOW), (740, 775, FLOWER_PINK)):
        for dx, dy in ((0, -9), (8, 0), (0, 9), (-8, 0)):
            circle(fx + dx, fy + dy, 6, fc)
        circle(fx, fy, 4, WHITE)

    # wagging tail (behind body, curving up on the right)
    thick_line(545, 520, 610, 470, 34, FUR)
    thick_line(610, 470, 645, 405, 34, FUR)
    circle(648, 398, 20, FUR_LIGHT)

    # chubby body
    ellipse(400, 545, 175, 112, FUR)
    ellipse(400, 575, 105, 72, FUR_LIGHT)
    # little legs and paws
    ellipse(300, 648, 46, 26, FUR)
    ellipse(500, 648, 46, 26, FUR)
    ellipse(292, 656, 34, 18, FUR_LIGHT)
    ellipse(508, 656, 34, 18, FUR_LIGHT)
    for px in (278, 292, 306):
        thick_line(px, 648, px, 660, 3, FUR_DARK)
    for px in (494, 508, 522):
        thick_line(px, 648, px, 660, 3, FUR_DARK)

    # red collar with a gold tag (peeks out under the head)
    ellipse(400, 468, 118, 40, COLLAR)
    ellipse(400, 458, 118, 36, FUR)

    # droopy ears
    ellipse(258, 330, 48, 102, EAR, rot=0.18)
    ellipse(542, 330, 48, 102, EAR, rot=-0.18)
    ellipse(262, 322, 26, 70, FUR_DARK, rot=0.18)
    ellipse(538, 322, 26, 70, FUR_DARK, rot=-0.18)

    # big round head
    circle(400, 320, 152, FUR)
    ellipse(400, 250, 120, 80, FUR_LIGHT)
    # spot patch over the left eye
    ellipse(322, 285, 58, 52, FUR_DARK)

    # muzzle
    ellipse(400, 398, 88, 60, MUZZLE)
    # nose with a shine
    ellipse(400, 372, 30, 21, NOSE)
    ellipse(390, 365, 10, 6, WHITE)
    # mouth: two small smile arcs
    arc(378, 388, 24, 0.25, 2.6, 5, NOSE)
    arc(422, 388, 24, 0.55, 2.9, 5, NOSE)
    # pink tongue sticking out
    ellipse(400, 448, 27, 36, TONGUE)
    thick_line(400, 428, 400, 462, 4, TONGUE_LINE)
    ellipse(400, 436, 27, 22, TONGUE)

    # big shiny eyes
    for ex in (322, 478):
        circle(ex, 312, 30, EYE)
        circle(ex - 9, 302, 11, WHITE)
        circle(ex + 8, 322, 5, WHITE)
    # rosy cheeks
    ellipse(272, 392, 30, 17, BLUSH)
    ellipse(528, 392, 30, 17, BLUSH)
    # tiny freckles on the muzzle
    for fx, fy in ((352, 402), (366, 410), (448, 402), (434, 410)):
        circle(fx, fy, 3, FUR)

    # collar tag now hangs over the chest
    circle(400, 486, 17, TAG)
    circle(400, 486, 10, (255, 220, 110))

    # pink bow on the right ear
    ellipse(520, 196, 30, 17, BOW, rot=0.6)
    ellipse(566, 178, 30, 17, BOW, rot=0.6)
    circle(543, 187, 11, (255, 130, 170))

    # sparkles around the puppy
    sparkle(150, 300, 16, (255, 190, 80))
    sparkle(660, 300, 13, (255, 190, 80))
    sparkle(610, 540, 11, WHITE)
    sparkle(185, 500, 11, WHITE)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y * W * 3:(y + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    draw()
    write_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
