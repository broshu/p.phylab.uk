#!/usr/bin/env python3
"""必修二第七章解析辅助图 → assets/bx2/*.svg。用法：python3 tutor/tools/figures/bx2_ch7.py"""
import math
from pathlib import Path
from svgfig import *

OUT = Path(__file__).resolve().parents[2] / "assets/bx2"
rad = math.radians


def ellipse(f, cx, cy, a, b, **k):
    f.curve(lambda t: (cx + a * math.cos(t), cy + b * math.sin(t)), 0, 2 * math.pi, n=90, **k)


def k15_q05():
    f = Fig(480, 280, "卫星对地张角与轨道半径的关系")
    ox, oy, R, d = 340, 140, 80, 250
    sx = ox - d
    th = math.asin(R / d)
    tx, ty = ox - R * math.sin(th), oy - R * math.cos(th)
    f.circle(ox, oy, R); f.dash(sx, oy, ox, oy); f.line(sx, oy, tx, ty, TEAL, 2.2); f.line(ox, oy, tx, ty, RED, 2.2)
    f.line(sx, oy, tx, 2 * oy - ty, GREY, 1.4)
    ux, uy = math.sin(th), math.cos(th)
    # 切点处的直角标记
    f.poly([(tx + 12 * ux, ty + 12 * uy), (tx + 12 * ux - 12 * uy, ty + 12 * uy + 12 * ux), (tx - 12 * uy, ty + 12 * ux)], c=GREY, w=1.4)
    f.dot(sx, oy, 6, ORANGE); f.dot(ox, oy)
    f.arc(sx, oy, 58, 0, math.degrees(th), label="*θ*", lr=76)
    f.text(sx - 6, oy + 28, "卫星", INK, 16); f.text(ox + 16, oy + 6, "*O*"); f.text(ox + 6, oy - 44, "*R*", RED); f.text(ox - 110, oy + 24, "*r*", INK)
    f.save(OUT / "k15-q05-angle.svg")


def k16_q10():
    f = Fig(480, 340, "相距最远时火星与地球的速度方向")
    ox, oy, a, b = 240, 165, 90, 135
    f.circle(ox, oy, a, GREY, dash=True); f.circle(ox, oy, b, GREY, dash=True); f.dot(ox, oy, 9, ORANGE)
    f.dash(ox - b, oy, ox + a, oy)
    f.dot(ox + a, oy, 6, TEAL); f.dot(ox - b, oy, 7, RED)
    f.arrow(ox + a, oy, ox + a, oy - 80, TEAL); f.arrow(ox - b, oy, ox - b, oy + 66, RED)
    f.text(ox + a + 26, oy + 24, "地球", TEAL, 17); f.text(ox - b - 28, oy - 8, "火星", RED, 17); f.text(ox, oy + 32, "太阳", INK, 16)
    f.text(ox + a + 26, oy - 74, "*v*_{地}", TEAL); f.text(ox - b - 28, oy + 64, "*v*_{火}", RED)
    f.save(OUT / "k16-q10-relative.svg")


def k18_q05():
    f = Fig(540, 300, "两条轨道到月心的距离")
    u = 48
    mx, y = 190, 140
    f.circle(mx, y, u, INK, 1.8, "#eef2f5"); f.circle(mx, y, 2 * u, TEAL); ellipse(f, mx + 2 * u, y, 4 * u, u * math.sqrt(12) * .82, c=RED)
    f.dot(mx, y); f.dot(mx - 2 * u, y, 5.5); f.dot(mx + 6 * u, y, 5.5)
    f.dash(mx - 2 * u, y, mx + 6 * u, y)
    f.text(mx - 2 * u - 18, y + 6, "*M*"); f.text(mx + 6, y + 24, "月心", INK, 15); f.text(mx - 1 * u, y - 8, "2*R*", TEAL, 17); f.text(mx + 4 * u, y - 10, "6*R*", RED, 17)
    f.text(mx + 2 * u - 4, y - 74, "Ⅱ", TEAL); f.text(mx + 5.4 * u, y - 86, "Ⅰ", RED)
    f.save(OUT / "k18-q05-orbits.svg")


def k18_q11():
    f = Fig(500, 260, "双星的受力与轨道半径")
    ax, bx, y = 80, 400, 120
    ox = ax + 320 * 5 / 8
    f.dash(ax, y, bx, y); f.dot(ax, y, 11, TEAL); f.dot(bx, y, 15, RED); f.dot(ox, y, 4)
    f.arrow(ax + 12, y, ax + 85, y, TEAL); f.arrow(bx - 16, y, bx - 89, y, RED)
    f.text(ax, y + 36, "A（*m*_{A}）", TEAL, 17); f.text(bx, y + 38, "B（*m*_{B}）", RED, 17); f.text(ox, y - 14, "*O*")
    f.text(ax + 60, y - 14, "*F*", TEAL); f.text(bx - 66, y - 14, "*F*", RED)
    f.arrow((ax + ox) / 2, y + 66, ax, y + 66, GREY, 1.4, 9); f.arrow((ax + ox) / 2, y + 66, ox, y + 66, GREY, 1.4, 9)
    f.arrow((bx + ox) / 2, y + 66, ox, y + 66, GREY, 1.4, 9); f.arrow((bx + ox) / 2, y + 66, bx, y + 66, GREY, 1.4, 9)
    f.dash(ox, y, ox, y + 76); f.text((ax + ox) / 2, y + 90, "*r*_{A}"); f.text((bx + ox) / 2, y + 90, "*r*_{B}")
    f.text((ax + bx) / 2, y + 122, "*r*_{A} + *r*_{B} = *L*", INK, 17)
    f.save(OUT / "k18-q11-binary.svg")


def k19_q05():
    f = Fig(540, 300, "地面上的人看闪光同时到达前后壁")
    x, w, h, s = 60, 300, 70, 45
    f.rect(x, 40, w, h); f.dot(x + 195, 75, 6, ORANGE); f.dash(x + w / 2, 40, x + w / 2, 110)
    f.text(x + 195, 64, "光源", ORANGE, 15); f.text(x + w / 2 - 22, 104, "中点", GREY, 14); f.text(x - 28, 80, "后壁", INK, 15); f.text(x + w + 26, 80, "前壁", INK, 15)
    f.text(470, 80, "发光时", INK, 16)
    f.rect(x + s, 170, w, h); f.dash(x + 195, 60, x + 195, 262)
    f.arrow(x + 195, 205, x + s + 2, 205, TEAL); f.arrow(x + 195, 205, x + s + w - 2, 205, TEAL)
    f.text((2 * x + 195 + s) / 2, 196, "*ct*", TEAL, 17); f.text((2 * x + 195 + s + w) / 2, 196, "*ct*", TEAL, 17)
    f.text(500, 210, "到达时", INK, 16); f.arrow(x + s + w / 2 - 40, 268, x + s + w / 2 + 40, 268, INK, 2); f.text(x + s + w / 2 + 58, 274, "*v*")
    f.save(OUT / "k19-q05-light.svg")


for fn in [v for k, v in list(globals().items()) if k.startswith("k1")]:
    fn()
