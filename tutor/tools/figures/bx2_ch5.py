#!/usr/bin/env python3
"""必修二第五章解析辅助图 → assets/bx2/*.svg。用法：python3 tutor/tools/figures/bx2_ch5.py"""
import math
from pathlib import Path
from svgfig import *

OUT = Path(__file__).resolve().parents[2] / "assets/bx2"


def k01_q06():
    f = Fig(560, 330, "各点速度与加速度的夹角")
    X = lambda t: (60 + 46 * t, 296 - 6.2 * (t - 6.6) ** 2)
    pts = {"A": 0.6, "C": 4.2, "D": 6.6, "E": 9.2}
    f.curve(lambda t: (X(t)[0], X(t)[1]), 0.3, 9.6)
    for n, t in pts.items():
        x, y = X(t)
        dx, dy = 46, -12.4 * (t - 6.6)
        L = math.hypot(dx, dy); s = 62 / L
        f.arrow(x, y, x + dx * s, y + dy * s, TEAL)
        f.arrow(x, y, x, y - 62, RED)
        f.dot(x, y)
        f.text(x - 16, y + 20, f"*{n}*")
    f.text(430, 40, "*a*（恒定）", RED, 18); f.text(430, 66, "*v*（沿切线）", TEAL, 18)
    f.save(OUT / "k01-q06-angle.svg")


def k02_q02():
    f = Fig(460, 330, "雨滴相对人的速度")
    x, y = 150, 50
    f.arrow(x, y, x, y + 213, TEAL); f.arrow(x, y + 213, x + 160, y + 213, PURPLE); f.arrow(x, y, x + 160, y + 213, RED)
    f.arc(x, y, 50, -90, -53, label="37°", lr=74)
    f.text(x - 52, y + 120, "*v*_{雨}", TEAL); f.text(x + 84, y + 244, "2 m/s（人看雨向后的速度）", PURPLE, 17)
    f.text(x + 178, y + 110, "雨滴相对人的速度", RED, 17)
    f.save(OUT / "k02-q02-rain.svg")


def k02_q10():
    f = Fig(560, 300, "切割刀的速度分解")
    x, y = 120, 230
    f.dash(60, y, 500, y); f.dash(60, 50, 500, 50)
    f.arrow(x, y, x + 200, y, TEAL); f.arrow(x, y, x, y - 150, TEAL); ex, ey = f.vec(x, y, 250, 36.87, RED)
    f.dash(ex, ey, x + 200, y); f.dash(ex, ey, x, y - 150)
    f.arc(x, y, 42, 0, 36.87, label="*θ*", lr=60)
    f.text(x + 215, y + 26, "*v*_{玻} = 0.4 m/s（随玻璃平移）", TEAL, 17); f.text(x + 12, y - 158, "*v*_{y}（切割方向）", TEAL, 17, "start")
    f.text(ex + 20, ey - 8, "*v*_{刀} = 0.5 m/s", RED, 17, "start"); f.text(480, 44, "玻璃板边缘", GREY, 15); f.text(480, 222, "玻璃板边缘", GREY, 15)
    f.save(OUT / "k02-q10-cut.svg")


def k03_q05():
    f = Fig(460, 380, "细杆两端速度沿杆方向的分量")
    ax, ay, bx, by = 90, 70, 90 + 250 * math.cos(math.radians(50)), 70 + 250 * math.sin(math.radians(50))
    f.line(90, 40, 90, by); f.ground(70, 440, by)
    f.line(ax, ay, bx, by, INK, 4)
    f.arrow(ax, ay, ax, ay + 110, RED); f.arrow(bx, by, bx + 131, by, RED)
    u = (math.cos(math.radians(50)), math.sin(math.radians(50)))
    p = 110 * u[1]
    f.arrow(ax + 8, ay - 4, ax + 8 + p * u[0], ay - 4 + p * u[1], TEAL)
    q = 131 * u[0]
    f.arrow(bx, by, bx + q * u[0], by + q * u[1], TEAL)
    f.dash(ax, ay + 110, ax + p * u[0], ay + p * u[1]); f.dash(bx + 131, by, bx + q * u[0], by + q * u[1])
    f.arc(bx, by, 40, 130, 180, label="*θ*", lr=56); f.arc(bx, by, 34, -50, 0, label="*θ*", lr=50)
    f.text(ax - 28, ay + 108, "*v*_{A}", RED); f.text(bx + 140, by - 12, "*v*_{B}", RED)
    f.text(ax + 84, ay + 62, "*v*_{A}sin*θ*", TEAL, 17, "start"); f.text(bx + 74, by + 76, "*v*_{B}cos*θ*", TEAL, 17, "start")
    f.text(ax - 22, ay, "*A*"); f.text(bx - 22, by + 28, "*B*")
    f.h = 390
    f.save(OUT / "k03-q05-rod.svg")


def k03_q11():
    f = Fig(520, 300, "无人机的速度合成")
    x, y = 110, 90
    L = 60
    f.dash(60, y, 480, y)
    ex, ey = f.vec(x, y, 4 * L, -30, RED); f.arrow(ex, ey, ex, y, PURPLE); f.arrow(x, y, ex, y, TEAL)
    f.arc(x, y, 60, -30, 0, label="30°", lr=84)
    f.text(x + 90, ey - 10, "*v*_{机} = 4 m/s", RED, 18); f.text(ex + 14, (y + ey) / 2 + 6, "*v*_{风} = 2 m/s", PURPLE, 18, "start")
    f.text((x + ex) / 2, y - 16, "*v*（合速度，向正东）", TEAL, 18)
    f.arrow(440, 270, 440, 220, GREY, 1.6, 10); f.text(440, 212, "北", GREY, 16); f.arrow(440, 270, 490, 270, GREY, 1.6, 10); f.text(503, 276, "东", GREY, 16)
    f.save(OUT / "k03-q11-drone.svg")


def k06_q01():
    f = Fig(480, 320, "C 点的水平位移和竖直位移")
    R, ox, oy = 200, 250, 50
    f.curve(lambda t: (ox + R * math.cos(t), oy + R * math.sin(t)), 0, math.pi); f.dash(ox - R, oy, ox + R, oy)
    cx, cy = ox - R / 2, oy + R * math.sin(math.radians(60))
    f.dash(ox, oy, cx, cy); f.line(cx, oy, cx, cy, TEAL, 2.2); f.line(ox - R, oy, cx, oy, TEAL, 2.6)
    f.curve(lambda s: (ox - R + s * R / 2, oy + s * s * (cy - oy)), 0, 1, c=RED, dash=True)
    f.arc(ox, oy, 30, 180, 240, label="60°", lr=50)
    f.text(ox - R - 16, oy + 4, "*A*"); f.text(ox + 6, oy - 12, "*O*"); f.text(cx - 14, cy + 24, "*C*")
    f.text(ox - R * .75, oy - 14, "*x* = *R*−*R*cos60°", TEAL, 16); f.text(cx + 8, oy + 110, "*y* = *R*sin60°", TEAL, 16, "start")
    f.save(OUT / "k06-q01-geometry.svg")


for fn in [v for k, v in list(globals().items()) if k.startswith("k0")]:
    fn()
