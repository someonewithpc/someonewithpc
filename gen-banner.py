import io
import subprocess

import uharfbuzz as hb

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

W, H = 1280, 224

THEMES = {
    "light": dict(bg="#f8f5ed", grid="#5089ce", minor=0.08, major=0.18, ink="#18202b", line="#5089ce", muted="#4a5566"),
    "dark": dict(bg="#031f3f", grid="#8fb6e6", minor=0.10, major=0.22, ink="#f8f5ed", line="#8fb6e6", muted="#b9c9dd"),
}


def font(pattern):
    path = subprocess.run(["fc-match", "-f", "%{file}", pattern], capture_output=True, text=True, check=True).stdout
    return TTFont(path)


REGULAR = font("Liberation Mono:regular")
NAME = TTFont("fonts/poppins-600-latin.woff2")


def shaped(face, text, x, y, size):
    """Like outline, but laid out by HarfBuzz so the font's kerning applies."""
    data = io.BytesIO()
    face.flavor = None
    face.save(data)
    hb_font = hb.Font(hb.Face(hb.Blob(data.getvalue())))
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hb_font, buf, {"kern": True, "liga": False})

    glyphs = face.getGlyphSet()
    order = face.getGlyphOrder()
    scale = size / face["head"].unitsPerEm
    svg = SVGPathPen(glyphs)
    left, right = None, None
    pen_x = x
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        transform = (scale, 0, 0, -scale, pen_x + pos.x_offset * scale, y - pos.y_offset * scale)
        glyphs[name].draw(TransformPen(svg, transform))
        bounds = BoundsPen(glyphs)
        glyphs[name].draw(TransformPen(bounds, transform))
        if bounds.bounds:
            left = bounds.bounds[0] if left is None else left
            right = bounds.bounds[2]
        pen_x += pos.x_advance * scale
    return svg.getCommands(), left, right


def outline(face, text, x, y, size, tracking=0):
    """Text as one SVG path, so it looks the same without the font, and its ink's left and right edges."""
    glyphs = face.getGlyphSet()
    cmap = face.getBestCmap()
    scale = size / face["head"].unitsPerEm
    svg = SVGPathPen(glyphs)
    left, right = None, None
    pen_x = x
    for char in text:
        name = cmap[ord(char)]
        transform = (scale, 0, 0, -scale, pen_x, y)
        glyphs[name].draw(TransformPen(svg, transform))
        bounds = BoundsPen(glyphs)
        glyphs[name].draw(TransformPen(bounds, transform))
        if bounds.bounds:
            left = bounds.bounds[0] if left is None else left
            right = bounds.bounds[2]
        pen_x += glyphs[name].width * scale + tracking
    return svg.getCommands(), left, right


def banner(t):
    name, name_left, name_right = shaped(NAME, "Hugo Sales", 56, 96, 68)
    role, _, _ = outline(REGULAR, "full stack and native developer, Porto", 56, 176, 22)

    bx, by, bw, bh = 880, 124, 336, 64
    row = bh / 2
    labels = outline(REGULAR, "SITE", bx + 12, by + 21, 12, tracking=1)[0] + outline(
        REGULAR, "MAIL", bx + 12, by + row + 21, 12, tracking=1
    )[0]
    values = outline(REGULAR, "hsal.es", bx + 80, by + 22, 16)[0] + outline(
        REGULAR, "hugo@hsal.es", bx + 80, by + row + 22, 16
    )[0]

    dim_y = 130
    l, r = round(name_left, 1), round(name_right, 1)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <pattern id="minor" width="8" height="8" patternUnits="userSpaceOnUse">
      <path d="M8 0V8H0" fill="none" stroke="{t['grid']}" stroke-opacity="{t['minor']}"/>
    </pattern>
    <pattern id="major" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0V40H0" fill="none" stroke="{t['grid']}" stroke-opacity="{t['major']}"/>
    </pattern>
  </defs>
  <rect width="{W}" height="{H}" fill="{t['bg']}"/>
  <rect width="{W}" height="{H}" fill="url(#minor)"/>
  <rect width="{W}" height="{H}" fill="url(#major)"/>
  <g fill="none" stroke="{t['line']}" stroke-width="1.5">
    <rect x="16" y="16" width="{W - 32}" height="{H - 32}"/>
    <rect x="{bx}" y="{by}" width="{bw}" height="{bh}"/>
    <path d="M{bx} {by + row}H{bx + bw}M{bx + 68} {by}V{by + bh}"/>
    <circle cx="1176" cy="64" r="26"/>
    <path d="M1140 64H1212M1176 28V100" stroke-dasharray="12 4 3 4"/>
    <path d="M{l} {dim_y}H{r}M{l} {dim_y - 10}V{dim_y + 8}M{r} {dim_y - 10}V{dim_y + 8}"/>
    <path d="M{l} {dim_y}l12 -4v8zM{r} {dim_y}l-12 -4v8z" fill="{t['line']}"/>
  </g>
  <path fill="{t['ink']}" d="{name}{values}"/>
  <path fill="{t['muted']}" d="{role}{labels}"/>
</svg>
"""


for theme_name, theme in THEMES.items():
    with open(f"banner-{theme_name}.svg", "w") as f:
        f.write(banner(theme))
