#!/usr/bin/env python3
import math, os, sys

BG = "#6B4BFF"
FG = "#FFFFFF"
SW = 6.0
RADIUS = 0.22
SUPER = 8

# DavinMotion mark: a play triangle with three speed lines (own drawing, 108x108 grid).
TRI = [(47.0, 37.0), (75.0, 54.0), (47.0, 71.0)]
LINES = [((27.0, 44.0), (37.0, 44.0)), ((22.0, 54.0), (37.0, 54.0)), ((27.0, 64.0), (37.0, 64.0))]

def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")

def tri_path():
    (a, b), (c, d), (e, g) = TRI
    return "M%s,%s L%s,%s L%s,%s Z" % tuple(f(v) for v in (a, b, c, d, e, g))

def line_paths():
    return ["M%s,%s L%s,%s" % (f(x0), f(y0), f(x1), f(y1)) for (x0, y0), (x1, y1) in LINES]

def svg_marks():
    out = ['<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (tri_path(), FG, FG, f(SW))]
    for d in line_paths():
        out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (d, FG, f(SW)))
    return "\n  ".join(out)

def write_svg(path):
    with open(path, "w") as fh:
        fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="108" height="108">\n'
                 '  <rect width="108" height="108" fill="%s"/>\n  %s\n</svg>\n' % (BG, svg_marks()))

def write_android(root):
    d = os.path.join(root, "android/src/main/res/drawable")
    w = "#FF" + FG[1:]
    lines = ['<?xml version="1.0" encoding="utf-8"?>',
             '<vector xmlns:android="http://schemas.android.com/apk/res/android"',
             '    android:width="108dp" android:height="108dp"',
             '    android:viewportWidth="108" android:viewportHeight="108">',
             '    <path android:pathData="%s" android:fillColor="%s" android:strokeColor="%s" android:strokeWidth="%s" android:strokeLineJoin="round" />' % (tri_path(), w, w, f(SW))]
    for p in line_paths():
        lines.append('    <path android:pathData="%s" android:strokeColor="%s" android:strokeWidth="%s" android:strokeLineCap="round" />' % (p, w, f(SW)))
    lines.append('</vector>')
    with open(os.path.join(d, "ic_launcher_foreground.xml"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(d, "ic_launcher_background.xml"), "w") as fh:
        fh.write('<?xml version="1.0" encoding="utf-8"?>\n'
                 '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
                 '    android:width="108dp" android:height="108dp"\n'
                 '    android:viewportWidth="108" android:viewportHeight="108">\n'
                 '    <path android:fillColor="%s" android:pathData="M0,0h108v108h-108z" />\n'
                 '</vector>\n' % ("#FF" + BG[1:]))

def rgba(hex_color):
    return tuple(int(hex_color[i:i + 2], 16) for i in (1, 3, 5)) + (255,)

def raster(size, rounded=True):
    from PIL import Image, ImageDraw
    n = size * SUPER
    k = n / 108.0
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if rounded:
        d.rounded_rectangle((0, 0, n - 1, n - 1), radius=RADIUS * n, fill=rgba(BG))
    else:
        d.rectangle((0, 0, n - 1, n - 1), fill=rgba(BG))
    white = rgba(FG)
    r = SW / 2
    def disc(x, y):
        d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=white)
    def seg(p, q):
        d.line([(p[0] * k, p[1] * k), (q[0] * k, q[1] * k)], fill=white, width=round(SW * k))
        disc(*p); disc(*q)
    d.polygon([(x * k, y * k) for x, y in TRI], fill=white)
    for i in range(3):
        seg(TRI[i], TRI[(i + 1) % 3])
    for p, q in LINES:
        seg(p, q)
    return im.convert("RGBa").resize((size, size), Image.BOX).convert("RGBA")

def png_bytes(im):
    import io
    out = io.BytesIO()
    im.save(out, "PNG", optimize=True)
    return out.getvalue()

def write_ico(path, sizes):
    import struct
    blobs = [png_bytes(raster(s)) for s in sizes]
    head = struct.pack("<HHH", 0, 1, len(sizes))
    offset = 6 + 16 * len(sizes)
    entries = b""
    for s, blob in zip(sizes, blobs):
        entries += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(blob), offset)
        offset += len(blob)
    with open(path, "wb") as fh:
        fh.write(head + entries + b"".join(blobs))

def write_png(path, size, rounded=True):
    with open(path, "wb") as fh:
        fh.write(png_bytes(raster(size, rounded)))

def write_rasters(root):
    write_ico(os.path.join(root, "windows/DavinMotion.ico"), [16, 20, 24, 32, 40, 48, 64, 128, 256])
    write_ico(os.path.join(root, "site/assets/favicon.ico"), [16, 32, 48])
    write_png(os.path.join(root, "docs/logo.png"), 512)
    write_png(os.path.join(root, "fastlane/metadata/android/en-US/images/icon.png"), 512)
    write_png(os.path.join(root, "site/assets/logo.png"), 192)
    write_png(os.path.join(root, "site/assets/icon-192.png"), 192)
    write_png(os.path.join(root, "site/assets/apple-touch-icon.png"), 180, rounded=False)
    write_png(os.path.join(root, "linux/DavinMotion.png"), 256)
    from PIL import Image
    raster(1024).save(os.path.join(root, "macos/DavinMotion.icns"))

if __name__ == "__main__":
    root = os.getcwd()
    here = os.path.join(root, "tools/icon")
    write_svg(os.path.join(here, "mark.svg"))
    write_android(root)
    write_rasters(root)
    print("ok")
