"""解析辅助图的小画板：箭头、虚线、角度弧、带斜体和下标的文字，输出统一配色的 SVG。

坐标用像素，y 轴向下。文字标记：*v* 斜体，_{0} 下标，^{2} 上标，其余为正体。
"""
import html
import math
import re

INK, GREY = "#304458", "#8a99a8"
RED, TEAL, PURPLE, ORANGE = "#b25132", "#147d92", "#6b4fa0", "#c0851a"
FONT = '"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif'


def pieces(s):
    return [p for p in re.split(r"(\*[^*]+\*|_\{[^}]*\}|\^\{[^}]*\})", s) if p]


def markup(s):
    out, back = [], 0  # back：上一段下标/上标之后要移回的竖直距离
    for part in pieces(s):
        dy, attr, t = back, "", part
        back = 0
        if part.startswith("*"):
            attr, t = ' font-style="italic"', part[1:-1]
        elif part.startswith("_{"):
            attr, t, dy, back = ' font-size="0.72em"', part[2:-1], dy + 5, -5
        elif part.startswith("^{"):
            attr, t, dy, back = ' font-size="0.72em"', part[2:-1], dy - 7, 7
        out.append(f'<tspan{attr}' + (f' dy="{dy}"' if dy else "") + f">{html.escape(t)}</tspan>")
    return "".join(out)


def width(s, size):
    """估算文字宽度，用来把居中、右对齐都换算成左对齐（各浏览器表现一致）。"""
    w = 0
    for part in pieces(s):
        k, t = (.72, part[2:-1]) if part[:2] in ("_{", "^{") else (1, part.strip("*"))
        w += k * sum(1 if ord(c) > 0x2E80 else .3 if c in " .,'il/()|°" else .56 for c in t)
    return w * size


class Fig:
    def __init__(self, w, h, title):
        self.w, self.h, self.title, self.b = w, h, title, []

    def line(self, x1, y1, x2, y2, c=INK, w=1.8, dash=False):
        d = ' stroke-dasharray="6 5"' if dash else ""
        self.b.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>')

    def dash(self, x1, y1, x2, y2, c=GREY, w=1.4):
        self.line(x1, y1, x2, y2, c, w, True)

    def poly(self, pts, c=INK, w=1.8, dash=False, fill="none", close=False):
        d = ' stroke-dasharray="6 5"' if dash else ""
        p = " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        self.b.append(f'<path d="M{p}{" Z" if close else ""}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def curve(self, f, a, b, n=60, **k):
        self.poly([f(a + (b - a) * i / n) for i in range(n + 1)], **k)

    def arrow(self, x1, y1, x2, y2, c=RED, w=2.6, head=13):
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * .8 * math.cos(a), y2 - head * .8 * math.sin(a)
        self.line(x1, y1, bx, by, c, w)
        s = head * .46
        p = [(x2, y2), (x2 - head * math.cos(a) - s * math.sin(a), y2 - head * math.sin(a) + s * math.cos(a)),
             (x2 - head * math.cos(a) + s * math.sin(a), y2 - head * math.sin(a) - s * math.cos(a))]
        self.b.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{c}"/>')

    def vec(self, x, y, length, deg, c=RED, **k):
        """从 (x, y) 出发，长 length，方向 deg（数学角，逆时针为正）；返回箭头端点。"""
        x2, y2 = x + length * math.cos(math.radians(deg)), y - length * math.sin(math.radians(deg))
        self.arrow(x, y, x2, y2, c, **k)
        return x2, y2

    def text(self, x, y, s, c=INK, size=19, anchor="middle"):
        x -= width(s, size) * {"start": 0, "middle": .5, "end": 1}[anchor]
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" style="fill:{c}">{markup(s)}</text>')

    def circle(self, x, y, r, c=INK, w=1.8, fill="none", dash=False):
        d = ' stroke-dasharray="6 5"' if dash else ""
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>')

    def dot(self, x, y, r=4.5, c=INK):
        self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>')

    def rect(self, x, y, w, h, c=INK, fill="#eef2f5", sw=1.8):
        self.b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')

    def arc(self, x, y, r, a, b, c=INK, w=1.5, label=None, lr=None, size=17):
        """以 (x, y) 为顶点，从 a 度画到 b 度（数学角）的角度弧。"""
        pts = [(x + r * math.cos(math.radians(a + (b - a) * i / 24)), y - r * math.sin(math.radians(a + (b - a) * i / 24))) for i in range(25)]
        self.poly(pts, c=c, w=w)
        if label:
            m, q = math.radians((a + b) / 2), lr or r + 15
            self.text(x + q * math.cos(m), y - q * math.sin(m) + 6, label, c, size)

    def ground(self, x1, x2, y, up=False):
        self.line(x1, y, x2, y)
        s = -9 if up else 9
        x = x1 + 6
        while x < x2:
            self.line(x, y, x - 8, y + s, GREY, 1.2)
            x += 14

    def axes(self, x0, y0, w, h, xl, yl):
        self.arrow(x0, y0, x0 + w, y0, INK, 1.6, 11)
        self.arrow(x0, y0, x0, y0 - h, INK, 1.6, 11)
        self.text(x0 + w + 4, y0 + 22, xl, size=17)
        self.text(x0 + 8, y0 - h - 6, yl, size=17, anchor="start")
        self.text(x0 - 12, y0 + 16, "*O*", size=16)

    def save(self, path):
        path.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img"><title>{html.escape(self.title)}</title>'
            f"<style>text{{font-family:{FONT};fill:{INK}}}</style><rect width=\"{self.w}\" height=\"{self.h}\" fill=\"white\"/>"
            + "".join(self.b) + "</svg>\n", encoding="utf8")
