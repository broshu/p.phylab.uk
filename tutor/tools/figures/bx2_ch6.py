#!/usr/bin/env python3
"""必修二第六章解析辅助图 → assets/bx2/*.svg。用法：python3 tutor/tools/figures/bx2_ch6.py"""
import math
from pathlib import Path
from svgfig import *

OUT = Path(__file__).resolve().parents[2] / "assets/bx2"
rad = math.radians


def k07_q09():
    f = Fig(520, 320, "水流垂直落在叶面上时的速度分解")
    x, y = 200, 80
    # 叶面：与水平面成 30°
    f.line(x - 150 * math.cos(rad(30)), y + 150 * math.sin(rad(30)), x + 110 * math.cos(rad(30)), y - 110 * math.sin(rad(30)), INK, 4)
    f.text(x + 108, y - 38, "叶面", INK, 17, "start")
    ax, ay = x - 150 * math.cos(rad(30)), y + 150 * math.sin(rad(30))
    f.dash(ax, ay, ax + 90, ay); f.arc(ax, ay, 48, 0, 30, label="30°", lr=68)
    ex, ey = f.vec(x, y, 200, -60, RED)
    f.arrow(x, y, ex, y, TEAL); f.arrow(x, y, x, ey, TEAL); f.dash(ex, y, ex, ey); f.dash(x, ey, ex, ey)
    f.arc(x, y, 46, -90, -60, label="30°", lr=66)
    f.text(ex + 12, y + 6, "*v*_{0}", TEAL, 19, "start"); f.text(x - 26, ey, "*v*_{y}", TEAL); f.text(ex + 12, ey + 4, "*v*（垂直于叶面）", RED, 18, "start")
    f.save(OUT / "k07-q09-velocity.svg")


def k10_q10():
    f = Fig(560, 330, "雪圈运动半径的几何关系")
    # 左：竖直面内绳的投影；右：俯视图
    a, b, u = 50, 210, 34
    f.line(a, b, a, b - 3 * u, GREY, 1.8); f.line(a, b, a + 4 * u, b, TEAL, 2.4); f.line(a, b - 3 * u, a + 4 * u, b, INK, 2.4)
    f.text(a - 22, b - 45, "3 m", GREY, 16); f.text(a + 88, b - 66, "绳 5 m", INK, 16); f.text(a + 2 * u, b + 24, "水平投影 4 m", TEAL, 16)
    f.text(a + 2 * u, 300, "沿绳的竖直面", INK, 16)
    ox, oy = 330, 90
    f.dot(ox, oy); f.text(ox - 16, oy - 10, "*O*")
    f.line(ox, oy, ox, oy + 3 * u, INK, 2.4); f.line(ox, oy + 3 * u, ox + 4 * u, oy + 3 * u, TEAL, 2.4); f.line(ox, oy, ox + 4 * u, oy + 3 * u, RED, 2.6)
    f.poly([(ox, oy + 3 * u - 13), (ox + 13, oy + 3 * u - 13), (ox + 13, oy + 3 * u)], c=GREY, w=1.4)
    f.dot(ox + 4 * u, oy + 3 * u); f.text(ox + 4 * u + 12, oy + 3 * u + 6, "雪圈", INK, 16, "start")
    f.text(ox - 42, oy + 58, "杆 3 m", INK, 16); f.text(ox + 2 * u, oy + 3 * u + 24, "4 m", TEAL, 16); f.text(ox + 84, oy + 38, "*r* = 5 m", RED, 17, "start")
    f.text(ox + 2 * u, 300, "俯视图", INK, 16)
    f.save(OUT / "k10-q10-radius.svg")


def k11_q03():
    f = Fig(460, 330, "火车以规定速度转弯时的受力")
    x, y = 220, 180
    t = 22
    f.poly([(70, 250), (420, 250 ), (70, 250 - 350 * math.tan(rad(t)))], c=GREY, w=1.6, close=True)
    x, y = 230, 250 - 190 * math.tan(rad(t)) - 6
    n = 110 / math.cos(rad(t))
    ex, ey = f.vec(x, y, n, 90 - t, TEAL); f.arrow(x, y, x, y + 110, RED); f.arrow(x, y, ex, y, PURPLE, head=11)
    f.dash(ex, ey, ex, y); f.dash(ex, y, x, y + 110)
    f.dot(x, y); f.arc(x, y, 52, 90 - t, 90, label="*θ*", lr=70); f.arc(420, 250, 60, 180 - t, 180, label="*θ*", lr=80); f.dash(x, y, x, y - 90)
    f.text(ex + 20, ey + 4, "*F*_{N}", TEAL); f.text(x - 24, y + 108, "*mg*", RED); f.text(ex + 10, y + 7, "*F*_{合} = *mg*tan*θ*", PURPLE, 17, "start")
    f.text(100, 278, "外轨侧", GREY, 15); f.text(410, 278, "内轨侧", GREY, 15)
    f.save(OUT / "k11-q03-train.svg")


def k11_q08():
    f = Fig(520, 330, "泥巴在最高点和最低点所需的附着力")
    ox, oy, R = 170, 165, 90
    f.circle(ox, oy, R); f.dot(ox, oy, 3)
    for s, n in ((-1, "a"), (1, "c")):
        y = oy + s * R
        f.dot(ox, y, 7, ORANGE); f.text(ox - 24, y + (18 if s > 0 else -4), f"*{n}*")
    f.arrow(ox + 10, oy - R, ox + 10, oy - R + 42, RED); f.text(ox + 34, oy - R + 40, "*mg*", RED, 17)
    f.arrow(ox - 10, oy - R, ox - 10, oy - R + 36, TEAL); f.text(ox - 32, oy - R + 40, "*F*_{a}", TEAL, 17)
    f.arrow(ox + 10, oy + R, ox + 10, oy + R + 42, RED); f.text(ox + 34, oy + R + 44, "*mg*", RED, 17)
    f.arrow(ox - 10, oy + R, ox - 10, oy + R - 82, TEAL); f.text(ox - 32, oy + R - 60, "*F*_{c}", TEAL, 17)
    f.text(300, 90, "*a*：*F*_{a} + *mg* = *m**ω*^{2}*r*", INK, 18, "start"); f.text(300, 235, "*c*：*F*_{c} − *mg* = *m**ω*^{2}*r*", INK, 18, "start")
    f.text(300, 165, "绿色为所需的附着力", TEAL, 16, "start")
    f.save(OUT / "k11-q08-forces.svg")


def k11_q11():
    f = Fig(520, 340, "俯视图：物品落地点与转轴的距离")
    ox, oy, k = 220, 170, 10
    f.circle(ox, oy, 5 * k * 1.0, GREY, dash=True); f.circle(ox, oy, 15 * k * 1.0, GREY, dash=True)
    px, py = ox, oy + 5 * k
    qx, qy = px + 14.14 * k, py
    f.line(ox, oy, px, py, INK, 2.4); f.arrow(px, py, qx, qy, TEAL); f.line(ox, oy, qx, qy, RED, 2.4)
    f.dot(ox, oy); f.dot(px, py, 5, ORANGE); f.dot(qx, qy)
    f.text(ox - 12, oy - 10, "转轴", INK, 16); f.text(ox - 34, oy + 32, "*r* = 5 m", INK, 15); f.text(px + 74, py + 24, "*x* = *vt*", TEAL, 17)
    f.text(ox + 78, oy + 8, "*R′*", RED, 18); f.text(qx + 10, qy + 18, "落地点", INK, 16, "start"); f.text(px - 26, py + 24, "掉落点", ORANGE, 16)
    f.save(OUT / "k11-q11-topview.svg")


def k12_q10():
    f = Fig(460, 360, "两绳都有拉力时小球的受力")
    x, y, L = 300, 180, 230
    px, py, qx, qy = x - L * math.cos(rad(30)), y - L / 2, x - L * math.cos(rad(30)), y + L / 2
    f.line(px, 30, px, 330, INK, 5); f.line(px, py, x, y, GREY, 1.6); f.line(qx, qy, x, y, GREY, 1.6)
    f.vec(x, y, 150, 150, TEAL); f.vec(x, y, 75, 210, TEAL); f.arrow(x, y, x, y + 75, RED); f.dash(x - L * .87, y, x + 60, y)
    f.arc(x, y, 60, 150, 180, label="30°", lr=84, size=16); f.arc(x, y, 50, 180, 210, label="30°", lr=74, size=16)
    f.dot(x, y, 7)
    f.text(x - 96, y - 88, "*F*_{a}", TEAL); f.text(x - 46, y + 58, "*F*_{b}", TEAL); f.text(x + 26, y + 74, "*mg*", RED)
    f.text(px - 20, py + 6, "*P*"); f.text(qx - 20, qy + 6, "*Q*")
    f.save(OUT / "k12-q10-forces.svg")


def k12_q11():
    f = Fig(520, 360, "P 点的速度方向与管道相切")
    ox, oy, R = 330, 170, 130
    f.curve(lambda t: (ox + R * math.cos(rad(t)), oy - R * math.sin(rad(t))), 90, -143, c=INK, w=4)
    px, py = ox - R * math.sin(rad(53)), oy + R * math.cos(rad(53))
    f.dash(ox, oy, px, py); f.dash(ox, oy - R, ox, oy + R); f.dot(ox, oy, 4)
    f.arc(ox, oy, 34, -90, -143, label="53°", lr=54)
    ex, ey = f.vec(px, py, 125, -53, RED); f.arrow(px, py, ex, py, TEAL); f.arrow(px, py, px, ey, TEAL); f.dash(ex, py, ex, ey); f.dash(px, ey, ex, ey)
    f.arc(px, py, 26, -53, 0, label="53°", lr=46, size=15)
    f.text(ex + 14, py - 8, "*v*_{0}", TEAL); f.text(px - 22, ey, "*v*_{y}", TEAL); f.text(ex + 16, ey + 4, "*v*_{P}", RED)
    f.text(px - 18, py - 4, "*P*"); f.text(ox + 16, oy + 2, "*O*"); f.text(ox - 16, oy - R + 4, "*Q*")
    f.dash(px - 130, oy - R, ox, oy - R); f.line(px - 90, oy - R, px - 90, py, GREY, 1.4); f.text(px - 98, (oy - R + py) / 2 + 6, "*h* = *R* + *R*cos53°", GREY, 15, "end")
    f.w = 500
    f.save(OUT / "k12-q11-velocity.svg")


for fn in [v for k, v in list(globals().items()) if k.startswith("k0") or k.startswith("k1")]:
    fn()
