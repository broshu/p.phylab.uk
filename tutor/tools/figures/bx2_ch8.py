#!/usr/bin/env python3
"""必修二第八章解析辅助图 → assets/bx2/*.svg。用法：python3 tutor/tools/figures/bx2_ch8.py"""
import math
from pathlib import Path
from svgfig import *

OUT = Path(__file__).resolve().parents[2] / "assets/bx2"
rad = math.radians


def k20_q05():
    f = Fig(460, 300, "乒乓球的受力与速度方向")
    x, y, th, r = 220, 150, 40, 20
    c, s = math.cos(rad(th)), math.sin(rad(th))
    px, py = x - r * s, y + r * c  # 接触点
    f.line(px - 150 * c, py - 150 * s, px + 150 * c, py + 150 * s, INK, 5)
    f.circle(x, y, r, INK, 1.8, "#eef2f5")
    G = 100
    f.arrow(x, y, x, y + G, PURPLE); f.text(x + 22, y + G, "*mg*", PURPLE)
    a, b = f.vec(x, y, G * c, 90 - th, TEAL); f.text(a + 22, b + 2, "*F*_{N}", TEAL)
    a, b = f.vec(x, y, G * s, 180 - th, RED); f.text(a - 8, b - 14, "*F*_{f}", RED)
    f.arrow(330, 150, 410, 150, INK, 2); f.text(424, 156, "*v*")
    f.save(OUT / "k20-q05-force.svg")


def k21_q06():
    f = Fig(480, 320, "加速度减小的加速过程，平均速度大于初末速度的平均值")
    ox, oy, u = 70, 270, 34
    f.axes(ox, oy, 360, 240, "*t*", "*v*/(cm·s^{−1})")
    x1, x2 = ox + 90, ox + 280
    g = lambda t: oy - u * (4 + 2 * (1 - (1 - t) ** 2.2))
    pts = [(x1 + (x2 - x1) * i / 50, g(i / 50)) for i in range(51)]
    f.poly(pts, c="none", w=0, fill="#d5e8ec", close=True)
    f.line(ox, oy, x1, oy - 4 * u); f.poly(pts, c=TEAL, w=2.6)
    f.line(x1, oy - 4 * u, x2, oy - 6 * u, RED, 2, True)
    for x, v, l in ((x1, 4, "*t*_{1}"), (x2, 6, "*t*_{2}")):
        f.dash(x, oy, x, oy - v * u); f.dash(ox, oy - v * u, x, oy - v * u); f.text(x, oy + 22, l); f.text(ox - 18, oy - v * u + 6, str(v), size=17)
    f.text(x2 - 62, oy - 4.35 * u, "匀加速", RED, 16)
    f.save(OUT / "k21-q06-area.svg")


def k22_q09():
    f = Fig(420, 320, "弹力做功的大小等于图线下的面积")
    ox, oy, ux, uy = 80, 270, 34, 3.4
    f.poly([(ox + 4 * ux, oy), (ox + 4 * ux, oy - 30 * uy), (ox + 8 * ux, oy - 60 * uy), (ox + 8 * ux, oy)], c="none", w=0, fill="#d5e8ec", close=True)
    f.axes(ox, oy, 310, 240, "*x*/cm", "*F*/N")
    f.line(ox, oy, ox + 8.6 * ux, oy - 64.5 * uy, TEAL, 2.4)
    for x, F in ((4, 30), (8, 60)):
        f.dash(ox + x * ux, oy, ox + x * ux, oy - F * uy); f.dash(ox, oy - F * uy, ox + x * ux, oy - F * uy)
        f.text(ox + x * ux, oy + 22, str(x), size=17); f.text(ox - 20, oy - F * uy + 6, str(F), size=17)
    f.text(ox + 6.1 * ux, oy - 50, "1.8 J", INK, 18)
    f.save(OUT / "k22-q09-area.svg")


def k24_q08():
    f = Fig(560, 340, "A、B、C、D 各点的高度关系")
    R, th = 150, rad(37)
    ox, oy = 370, 130
    bx, by = ox - R * math.sin(th), oy + R * math.cos(th)
    cy = oy + R
    ax, ay = bx - 270 * math.cos(th), by - 270 * math.sin(th)
    f.line(ax, ay, bx, by)
    f.curve(lambda a: (ox + R * math.sin(a), oy + R * math.cos(a)), -th, math.pi / 2)
    f.dash(ox, oy, bx, by); f.dash(ox, oy, ox, cy); f.dash(ox, oy, ox + R, oy); f.dash(120, cy, ox, cy); f.dash(bx, by, ox, by, TEAL, 1.8)
    f.arc(ox, oy, 38, 270 - 37, 270, label="37°", lr=62, size=16)
    f.dot(ax, ay); f.dot(bx, by); f.dot(ox, cy); f.dot(ox + R, oy); f.dot(ox, oy, 3.5)
    f.text(ax - 16, ay + 8, "*A*"); f.text(bx - 14, by + 24, "*B*"); f.text(ox, cy + 26, "*C*"); f.text(ox + R + 18, oy + 6, "*D*"); f.text(ox + 4, oy - 12, "*O*")
    f.text(ox + 12, oy + 72, "*R*cos37°", TEAL, 16, "start")
    f.text(ox + 24, cy + 26, "*R* − *R*cos37°", RED, 16, "start")
    f.line(ox, by, ox, cy, RED, 3.2)
    f.dash(bx, by, bx - 235, by); f.arc(bx, by, 46, 143, 180, label="37°", lr=70, size=16)
    f.save(OUT / "k24-q08-height.svg")


def k25_q05():
    f = Fig(420, 330, "小球在 B 点时重力的分解")
    R, ox, oy = 130, 150, 160
    bx, by = ox + R * math.cos(rad(30)), oy - R * math.sin(rad(30))
    f.curve(lambda a: (ox + R * math.cos(a), oy - R * math.sin(a)), rad(-90), rad(30))
    f.line(20, oy + R, ox, oy + R); f.dash(ox, oy, bx, by); f.dash(ox, oy, ox, oy + R); f.dash(ox, oy, ox + R, oy)
    f.arc(ox, oy, 40, 0, 30, label="30°", lr=64, size=16)
    G = 110
    f.arrow(bx, by, bx, by + G, PURPLE)
    a, b = f.vec(bx, by, G * .5, 210, RED)
    c, d = f.vec(bx, by, G * math.cos(rad(30)), -60, TEAL)
    f.dash(a, b, bx, by + G); f.dash(c, d, bx, by + G)
    f.dot(bx, by, 6)
    f.text(bx + 14, by - 12, "*B*"); f.text(ox - 16, oy + 4, "*O*")
    f.text(bx - 26, by + G - 4, "*mg*", PURPLE); f.text(a - 8, b - 18, "*mg*sin30°", RED, 16); f.text(c + 8, d + 10, "*mg*cos30°", TEAL, 16, "start")
    f.save(OUT / "k25-q05-force.svg")


def k25_q08():
    f = Fig(470, 330, "小球在 A 点的速度分解")
    R, th = 130, rad(53)
    ox, oy = 250, 130
    ax, ay = ox - R * math.sin(th), oy + R * math.cos(th)
    f.curve(lambda a: (ox + R * math.sin(a), oy + R * math.cos(a)), -th, math.pi / 2)
    f.dash(ox, oy, ax, ay); f.dash(ox, oy, ox, oy + R); f.ground(120, 400, oy + R)
    f.arc(ox, oy, 34, 270 - 53, 270, label="53°", lr=54, size=16)
    v = 105
    f.arrow(ax, ay, ax + v * math.cos(th), ay, TEAL); f.arrow(ax, ay, ax, ay + v * math.sin(th), PURPLE); f.arrow(ax, ay, ax + v * math.cos(th), ay + v * math.sin(th), RED)
    f.dash(ax + v * math.cos(th), ay, ax + v * math.cos(th), ay + v * math.sin(th)); f.dash(ax, ay + v * math.sin(th), ax + v * math.cos(th), ay + v * math.sin(th))
    f.arc(ax, ay, 24, -53, 0, RED)
    f.text(ax + 40, ay + 26, "53°", RED, 14)
    f.dot(ax, ay, 5)
    f.text(ax - 18, ay - 4, "*A*"); f.text(ox + 14, oy + 2, "*O*"); f.text(ox + 12, oy + R - 10, "*B*")
    f.text(ax + v * math.cos(th) + 20, ay - 4, "*v*_{0}", TEAL); f.text(ax - 20, ay + v * math.sin(th), "*v*_{y}", PURPLE); f.text(ax + v * math.cos(th) + 18, ay + v * math.sin(th) + 20, "*v*_{A}", RED)
    f.save(OUT / "k25-q08-velocity.svg")


def k25_q12():
    f = Fig(540, 320, "链条初末状态的重心位置")
    tx, ty, L = 110, 70, 220
    c, s = math.cos(rad(30)), math.sin(rad(30))
    f.poly([(tx, 300), (tx, ty), (tx + 230 * c / s * .8, ty + 184), (tx + 230 * c / s * .8, 300)], c=GREY, w=1.4)
    f.dash(20, ty, 520, ty)
    f.line(tx, ty, tx + L / 2 * c, ty + L / 2 * s, TEAL, 6); f.line(tx, ty, tx, ty + L / 2, TEAL, 6)
    gx, gy = tx + L / 4 * c, ty + L / 4 * s
    f.dot(gx, gy, 6.5, RED); f.dot(tx, ty + L / 4, 6.5, RED)
    f.dash(gx, ty, gx, gy, RED); f.text(gx + 10, ty - 10, "*L*/8", RED, 17)
    f.text(tx - 34, ty + L / 4 + 6, "*L*/4", RED, 17)
    x2 = 440
    f.line(x2, ty, x2, ty + L, TEAL, 6); f.dot(x2, ty + L / 2, 6.5, RED); f.text(x2 + 34, ty + L / 2 + 6, "*L*/2", RED, 17)
    f.text(tx + 40, 40, "开始时", INK, 16); f.text(x2, 40, "全部滑出时", INK, 16)
    f.save(OUT / "k25-q12-chain.svg")


def k26_q04():
    f = Fig(520, 290, "甲从 A 到 B 的几何关系")
    ox, oy, k = 80, 60, 180
    ax = ox + 2 * k
    bx, by = ax - math.sqrt(3) * k * math.cos(rad(30)), oy + math.sqrt(3) * k * .5
    f.line(ax + 26, oy - 15, bx - 60, by + 35)
    f.line(ox, oy, ax, oy, TEAL, 2.2); f.line(ox, oy, bx, by, TEAL, 2.2, True)
    f.dash(bx, by, ax, by); f.line(ax, oy, ax, by, RED, 2, True)
    f.arc(ax, oy, 54, 180, 210, label="30°", lr=82, size=16)
    e, n = (math.cos(rad(30)), -.5), (-.5, -math.cos(rad(30)))
    q = 13
    f.poly([(bx + q * e[0], by + q * e[1]), (bx + q * (e[0] + n[0]), by + q * (e[1] + n[1])), (bx + q * n[0], by + q * n[1])], c=GREY, w=1.4)
    f.dot(ox, oy); f.dot(ax, oy, 6, ORANGE); f.dot(bx, by, 6, ORANGE)
    f.text(ox - 18, oy + 4, "*O*"); f.text(ax + 8, oy - 14, "*A*"); f.text(bx + 4, by + 28, "*B*")
    f.text((ox + ax) / 2, oy - 12, "2*L*", TEAL); f.text((ox + bx) / 2 - 18, (oy + by) / 2 + 12, "*L*", TEAL); f.text((ax + bx) / 2 - 24, (oy + by) / 2 - 2, "√3*L*", INK, 18)
    f.text(ax + 38, (oy + by) / 2 + 8, "√3*L*/2", RED, 17)
    f.save(OUT / "k26-q04-geometry.svg")


def k26_q07():
    f = Fig(440, 340, "P、Q 速度沿杆方向的分解")
    px, py, L, al = 320, 60, 230, 40
    qx, qy = px - L * math.sin(rad(al)), py + L * math.cos(rad(al))
    f.line(px, 20, px, qy + 14, GREY, 1.4); f.ground(60, 380, qy + 14)
    f.line(px, py, qx, qy, INK, 2.4)
    f.arc(px, py, 40, 270 - al, 270, label="*α*", lr=58)
    vp = 100; comp = vp * math.cos(rad(al)); vq = comp / math.sin(rad(al))
    vq_draw = min(vq, 120)
    ux, uy = -math.sin(rad(al)), math.cos(rad(al))
    f.arrow(px, py, px, py + vp, RED); f.arrow(px, py, px + comp * ux, py + comp * uy, TEAL)
    f.dash(px, py + vp, px + comp * ux, py + comp * uy)
    f.arrow(qx, qy, qx - vq_draw, qy, RED); f.arrow(qx, qy, qx + comp * ux, qy + comp * uy, TEAL)
    f.dash(qx - vq_draw, qy, qx + comp * ux, qy + comp * uy)
    f.dot(px, py, 7); f.dot(qx, qy, 7)
    f.text(px + 20, py + 2, "P"); f.text(qx + 22, qy + 4, "Q")
    f.text(px + 26, py + vp, "*v*_{P}", RED); f.text(qx - vq_draw + 6, qy - 12, "*v*_{Q}", RED)
    f.text(px + comp * ux - 52, py + comp * uy - 8, "*v*_{P}cos*α*", TEAL, 16); f.text(qx + comp * ux + 50, qy + comp * uy + 6, "*v*_{Q}sin*α*", TEAL, 16)
    f.h = 370
    f.save(OUT / "k26-q07-velocity.svg")


def k28_q10():
    f = Fig(560, 350, "物块在传送带上的速度图像")
    ox, oy, ux, uy = 70, 140, 46, 20
    X = lambda t: ox + t * ux
    Y = lambda v: oy - v * uy
    f.poly([(X(0), Y(4)), (X(0), Y(-8)), (X(6), Y(4))], c="none", w=0, fill="#d5e8ec", close=True)
    f.arrow(ox, Y(-9), ox, Y(6), INK, 1.6, 11); f.arrow(ox, oy, X(9.8), oy, INK, 1.6, 11)
    f.text(X(9.8), oy + 24, "*t*/s", size=17); f.text(ox + 12, Y(6) + 4, "*v*/(m·s^{−1})", size=17, anchor="start"); f.text(ox - 16, oy + 6, "0", size=17)
    f.line(X(0), Y(4), X(6), Y(4), RED, 2, True); f.poly([(X(0), Y(-8)), (X(6), Y(4)), (X(9), Y(4))], c=TEAL, w=2.8)
    f.dash(X(6), oy, X(6), Y(4)); f.dash(X(9), oy, X(9), Y(4))
    f.text(ox - 16, Y(4) + 6, "4", size=17); f.text(ox - 22, Y(-8) + 6, "−8", size=17)
    for t in (4, 6, 9):
        f.text(X(t) + (8 if t == 4 else 0), oy + 24, str(t), size=17)
    f.text(X(1.6), Y(1.4), "相对位移 36 m", INK, 16)
    f.text(X(7.6), Y(4) - 12, "共速", INK, 16); f.text(X(3.2), Y(4) - 12, "传送带", RED, 16); f.text(X(3.6), Y(-4.4), "物块", TEAL, 16)
    f.save(OUT / "k28-q10-vt.svg")


for fn in [v for k, v in list(globals().items()) if k.startswith("k2")]:
    fn()
