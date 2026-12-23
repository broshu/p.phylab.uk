#!/usr/bin/env python3
"""必修二四份章末检测卷解析辅助图 → assets/bx2/*.svg。用法：python3 tutor/tools/figures/bx2_tests.py"""
import math
from pathlib import Path
from svgfig import *

OUT = Path(__file__).resolve().parents[2] / "assets/bx2"
rad = math.radians
cosd, sind = (lambda d: math.cos(rad(d))), (lambda d: math.sin(rad(d)))


def right_mark(f, x, y, d1, d2, s=11):
    """在 (x, y) 处画直角标记，两条边的方向为 d1、d2（数学角）。"""
    p = lambda a, b: (x + s * (a * cosd(d1) + b * cosd(d2)), y - s * (a * sind(d1) + b * sind(d2)))
    f.poly([p(1, 0), p(1, 1), p(0, 1)], c=GREY, w=1.4)


# ---------- 卷一 抛体运动 ----------
def k29_q03():
    f = Fig(480, 290, "工人速度的分解")
    px, py, th, v = 230, 165, 38, 150
    f.line(px, py, px + 200 * cosd(180 - th), py - 200 * sind(180 - th), INK, 2.2)
    f.dash(px - 150, py, px, py)
    f.arc(px, py, 46, 180 - th, 180, label="*θ*", lr=62)
    ax, ay = f.vec(px, py, v, 0, RED)
    bx, by = f.vec(px, py, v * cosd(th), -th, TEAL)
    cx, cy = f.vec(px, py, v * sind(th), 90 - th, TEAL)
    f.dash(bx, by, ax, ay); f.dash(cx, cy, ax, ay)
    f.dot(px, py)
    f.text(ax + 16, ay + 6, "*v*", RED); f.text(bx + 4, by + 26, "*v*cos*θ*（沿绳）", TEAL, 17); f.text(cx + 8, cy - 10, "*v*sin*θ*", TEAL, 17)
    f.text(px - 110, py - 112, "绳", INK, 17)
    f.save(OUT / "k29-q03-rope.svg")


def k29_q07():
    f = Fig(460, 280, "门两端速度沿门方向的分量")
    ax, ay, L = 360, 80, 250          # A 在竖直导轨上，门与导轨夹 60°
    bx, by = ax - L * sind(60), ay + L * cosd(60)
    f.line(ax, 30, ax, by, GREY, 1.4); f.line(60, by, ax, by, GREY, 1.4)
    f.line(ax, ay, bx, by, INK, 3)
    f.arc(ax, ay, 36, 210, 270, label="60°", lr=56, size=16); f.arc(bx, by, 40, 0, 30, label="30°", lr=62, size=16)
    va = 120; c = va * cosd(60); vb = c / cosd(30)
    f.arrow(ax, ay, ax, ay + va, RED)
    f.vec(ax, ay, c, 210, TEAL); f.dash(ax, ay + va, ax + c * cosd(210), ay - c * sind(210))
    f.arrow(bx, by, bx - vb, by, RED)
    x2, y2 = f.vec(bx, by, c, 210, TEAL); f.dash(bx - vb, by, x2, y2)
    f.dot(ax, ay, 7); f.dot(bx, by, 7)
    f.text(ax + 22, ay + 4, "A"); f.text(bx + 4, by - 16, "B")
    f.text(ax + 26, ay + va, "*v*_{A}", RED); f.text(bx - vb - 18, by - 8, "*v*_{B}", RED)
    f.text(ax - 108, ay + 14, "*v*_{A}cos60°", TEAL, 16); f.text(x2 + 56, y2 + 20, "*v*_{B}cos30°", TEAL, 16)
    f.save(OUT / "k29-q07-door.svg")


def k29_q10():
    f = Fig(600, 260, "各点间的水平距离")
    u, x0, y0, H = 84, 50, 180, 120   # u：d 到网的水平距离
    X = lambda k: x0 + k * u
    f.curve(lambda t: (X(6) - 6 * u * t, y0 - H * (1 - t * t)), 0, 1, c=TEAL, w=2.4)
    f.curve(lambda t: (X(3) + 3 * u * t, y0 - H * (1 - t * t)), -1, 1, c=RED, w=2.4)
    f.dash(X(0), y0, X(6), y0); f.dash(X(3), y0 - H, X(6), y0 - H)
    f.line(X(4), y0, X(4), y0 - H * 8 / 9, INK, 2); f.dash(X(6), y0, X(6), y0 - H); f.dash(X(3), y0, X(3), y0 - H)
    for k, y, s, dx, dy in ((0, y0, "b", -14, 6), (6, y0, "c", 16, 6), (6, y0 - H, "a", 16, 2), (3, y0 - H, "d", 0, -12), (4, y0 - H * 8 / 9, "e", 14, 24)):
        f.dot(X(k), y); f.text(X(k) + dx, y + dy, f"*{s}*")
    y = y0 + 40
    for a, b, s in ((0, 3, "5.04 m"), (3, 4, "1.68 m"), (4, 6, "3.36 m")):
        f.arrow(X(a) + u * .5 * (b - a), y, X(a) + 2, y, INK, 1.4, 9); f.arrow(X(a) + u * .5 * (b - a), y, X(b) - 2, y, INK, 1.4, 9)
        f.text((X(a) + X(b)) / 2, y + 24, s, size=16)
    f.text(X(1.7), y0 - H * .94, "第二次", RED, 16); f.text(X(1.95), y0 - H * .28, "第一次", TEAL, 16)
    f.save(OUT / "k29-q10-volley.svg")


def k29_q12():
    f = Fig(520, 300, "船速的最小值")
    ax, ay, w = 170, 230, 260
    f.line(20, ay, 500, ay); f.dash(ax, ay, ax + 330 * cosd(30), ay - 330 * sind(30))
    f.arrow(ax, ay, ax + w, ay, INK)
    vx, vy = f.vec(ax, ay, w * cosd(30), 30, TEAL)
    mx, my = f.vec(ax, ay, w * sind(30), 120, RED)
    f.dash(mx, my, vx, vy); f.dash(ax + w, ay, vx, vy)
    right_mark(f, ax, ay, 30, 120)
    f.arc(ax, ay, 62, 0, 30, label="30°", lr=84, size=16)
    f.dot(ax, ay)
    f.text(ax, ay + 28, "*A*"); f.text(ax + w, ay + 28, "*v*_{水}"); f.text(vx + 8, vy - 14, "*v*_{合}", TEAL); f.text(mx - 26, my + 4, "*v*_{min}", RED)
    f.save(OUT / "k29-q12-boat.svg")


def k29_q13():
    f = Fig(560, 330, "沿斜面和垂直斜面分解")
    ax, ay, v = 120, 136, 130
    f.line(ax, ay, ax + 400 * cosd(-30), ay - 400 * sind(-30), INK, 2.2)
    f.dash(ax, ay, ax + 180, ay)
    x, y = f.vec(ax, ay, v, 30, RED)
    p, q = f.vec(ax, ay, v * cosd(60), -30, TEAL); m, n = f.vec(ax, ay, v * sind(60), 60, TEAL)
    f.dash(p, q, x, y); f.dash(m, n, x, y)
    f.arc(ax, ay, 40, -30, 30, label="60°", lr=60, size=16)
    f.dot(ax, ay); f.text(ax - 18, ay + 8, "*A*"); f.text(x + 16, y + 2, "*v*_{0}", RED)
    f.text(p - 34, q + 26, "*v*_{0}cos60°", TEAL, 16); f.text(m - 18, n - 10, "*v*_{0}sin60°", TEAL, 16)
    gx, gy, g = 400, 100, 130
    a, b = f.vec(gx, gy, g, -90, RED); c, d = f.vec(gx, gy, g * cosd(30), -120, TEAL); e, h = f.vec(gx, gy, g * sind(30), -30, TEAL)
    f.dash(c, d, a, b); f.dash(e, h, a, b); f.dot(gx, gy, 6)
    f.arc(gx, gy, 44, -120, -90, label="30°", lr=62, size=15)
    f.text(a + 16, b + 10, "*g*", RED); f.text(c - 50, d - 2, "*g*cos30°", TEAL, 16); f.text(e + 46, h + 4, "*g*sin30°", TEAL, 16)
    f.save(OUT / "k29-q13-incline.svg")


def k29_q17():
    f = Fig(540, 340, "离缓冲坡最远的位置")
    k = 32                            # 1 m 对应的像素；v=10，g=10
    mx, my = 60, 40
    P = lambda t: (mx + 10 * t * k, my + 5 * t * t * k)
    cx, cy = mx, my + 60              # 示意：坡面取在轨迹下方
    f.line(cx, cy, cx + 400 * cosd(37), cy + 400 * sind(37), INK, 2.2)
    f.curve(P, 0, 1.17, c=GREY, w=1.8, dash=True)
    f.vec(mx, my, 100, 0, RED); f.dot(mx, my)
    x, y = P(.75)
    s = 125
    f.vec(x, y, s, -37, RED); f.arrow(x, y, x + s * cosd(37), y, TEAL); f.arrow(x, y, x, y + s * sind(37), TEAL)
    f.dash(x + s * cosd(37), y, x + s * cosd(37), y + s * sind(37)); f.dash(x, y + s * sind(37), x + s * cosd(37), y + s * sind(37))
    f.arc(x, y, 40, -37, 0, label="37°", lr=62, size=16)
    f.dot(x, y)
    f.text(mx + 114, my + 6, "*v*_{M}", RED); f.text(mx - 20, my + 6, "*M*"); f.text(cx - 18, cy + 8, "*C*")
    f.text(x + s * cosd(37) + 20, y + 4, "*v*_{M}", TEAL); f.text(x - 24, y + s * sind(37) + 2, "*gt*_{2}", TEAL); f.text(x + s * cosd(37) + 18, y + s * sind(37) + 12, "*v*", RED)
    f.arc(cx + 330 * cosd(37), cy + 330 * sind(37), 40, 143, 180, label="37°", lr=64, size=16)
    f.dash(cx + 330 * cosd(37), cy + 330 * sind(37), cx + 330 * cosd(37) - 110, cy + 330 * sind(37))
    f.save(OUT / "k29-q17-farthest.svg")


def k29_q18():
    f = Fig(560, 400, "三条临界轨迹")
    k = 175; gx, gy = 80, 350         # 1 m 对应的像素；墙在左
    X, Y = (lambda x: gx + x * k), (lambda y: gy - y * k)
    f.line(gx, 20, gx, gy, INK, 2); f.ground(60, 540, gy)
    f.rect(gx, Y(1.6), 8, .6 * k, INK, "#cfd8df")
    for d, c in ((.2, TEAL), (.8, RED), (1.8, PURPLE)):
        f.curve(lambda t: (X(2.4 * (1 - t)), Y(1.8 - d * t * t)), 0, 1, c=c, w=2.2)
    f.dot(X(2.4), Y(1.8)); f.text(X(2.4) + 18, Y(1.8) + 6, "*O*")
    f.dash(X(2.4), Y(1.8), X(2.4), gy)
    f.text(X(.78), Y(1.80), "*v*_{0}=12 m/s", TEAL, 16); f.text(X(.62), Y(1.02), "6 m/s", RED, 16); f.text(X(.78), Y(.34), "4 m/s", PURPLE, 16)
    f.save(OUT / "k29-q18-dart.svg")


# ---------- 卷二 圆周运动 ----------
def k30_q10():
    f = Fig(460, 290, "椅子和游客受力")
    x, y, th, G = 270, 150, 40, 100
    T = G / cosd(th)
    f.dash(x, y, x, 14)
    a, b = f.vec(x, y, T, 90 + th, TEAL); f.arrow(x, y, x, y + G, TEAL)
    c = G * math.tan(rad(th)); f.arrow(x, y, x - c, y, RED); f.dash(a, b, x - c, y); f.dash(x, y + G, x - c, y)
    f.arc(x, y, 44, 90, 90 + th, label="*θ*", lr=62)
    f.dot(x, y, 7)
    f.text(a - 14, b - 6, "*F*", TEAL); f.text(x + 26, y + G, "*mg*", TEAL); f.text(x - c - 44, y + 6, "*mg*tan*θ*", RED, 17)
    f.save(OUT / "k30-q10-force.svg")


def k30_q11():
    f = Fig(420, 320, "漏斗内小球受力")
    al, vx, vy, s = 30, 200, 300, 300
    f.line(vx, vy, vx - s * sind(al), vy - s * cosd(al)); f.line(vx, vy, vx + s * sind(al), vy - s * cosd(al)); f.dash(vx, vy, vx, 24)
    d = 185; x, y = vx - d * sind(al) + 9, vy - d * cosd(al) - 4
    G = 80
    a, b = f.vec(x, y, G / sind(al), al, TEAL); f.arrow(x, y, x, y + G, TEAL); f.arrow(x, y, a, y, RED); f.dash(a, b, a, y); f.dash(x, y + G, a, y)
    f.arc(vx, vy, 60, 90, 90 + al, label="*α*", lr=78)
    f.dot(x, y, 8)
    f.text(a + 20, b - 2, "*F*_{N}", TEAL); f.text(x - 26, y + G + 4, "*mg*", TEAL); f.text(a - 30, y - 10, "*ma*", RED)
    f.save(OUT / "k30-q11-cone.svg")


def k30_q13():
    f = Fig(420, 380, "俯视图：物品的水平位移")
    k, ox, oy = 33, 210, 190
    f.circle(ox, oy, 5 * k, GREY, dash=True); f.circle(ox, oy, 3 * k, INK)
    ax, ay = ox + 3 * k, oy
    px, py = ax, ay - 4 * k
    f.line(ox, oy, ax, ay, INK, 2); f.arrow(ax, ay, px, py, RED); f.line(ox, oy, px, py, TEAL, 2)
    right_mark(f, ax, ay, 90, 180)
    f.dot(ox, oy); f.dot(ax, ay, 6); f.dot(px, py, 5.5, RED); f.dot(ox, oy - 3 * k, 6)
    f.text(ox - 18, oy + 22, "*O*"); f.text(ax + 18, ay + 8, "*A*"); f.text(ox - 6, oy - 3 * k - 12, "*B*")
    f.text(ox + 1.5 * k, oy + 24, "*R*_{2}"); f.text(ox + 1.1 * k, oy - 2.35 * k, "*R*_{1}", TEAL); f.text(ax + 22, oy - 1.9 * k, "*x*", RED); f.text(px + 34, py - 6, "落点", RED, 16)
    f.save(OUT / "k30-q13-drone.svg")


def k30_q18():
    f = Fig(460, 330, "P 点的受力")
    # P 处切线向右下，与水平成 37°；圆心在右上方
    x, y, r = 170, 170, 330
    cx, cy = x + r * sind(37), y - r * cosd(37)
    f.curve(lambda t: (cx + r * math.cos(t), cy + r * math.sin(t)), rad(90 + 60), rad(90 - 14), c=INK, w=2.4)
    L = 120
    f.dash(x - L * cosd(37), y - L * sind(37), x + L * cosd(37), y + L * sind(37))
    N = 125; a, b = f.vec(x, y, N, 53, TEAL); f.dash(a, b, x + 1.35 * N * cosd(53), y - 1.35 * N * sind(53))
    G = 110; f.arrow(x, y, x, y + G, RED); c, d = f.vec(x, y, G * cosd(37), 233, PURPLE); f.dash(c, d, x, y + G)
    f.arc(x, y, 46, 233, 270, label="37°", lr=66, size=15)
    f.dot(x, y, 7)
    f.text(x - 4, y - 16, "*P*"); f.text(a - 24, b + 6, "*F*_{N}", TEAL); f.text(x + 24, y + G + 2, "*mg*", RED); f.text(c - 44, d + 14, "*mg*cos37°", PURPLE, 16)
    f.text(x + 1.35 * N * cosd(53) + 44, y - 1.35 * N * sind(53) + 6, "指向圆心", GREY, 15); f.text(x + L * cosd(37) + 26, y + L * sind(37) + 4, "切线", GREY, 15)
    f.save(OUT / "k30-q18-curvature.svg")


# ---------- 卷三 万有引力与宇宙航行 ----------
def k31_q10():
    f = Fig(500, 390, "三星再次共线时的位置")
    ox, oy, ra, rb, rc = 230, 195, 62, 145, 48
    f.circle(ox, oy, ra, GREY, 1.4, dash=True); f.circle(ox, oy, rb, GREY, 1.4, dash=True)
    bt = -60                          # A、B 连线顺时针转过 60°
    f.dash(ox - ra, oy, ox + rb, oy)
    for ang, col, w in ((0, GREY, 1.4), (bt, INK, 2)):
        bx, by = ox + rb * cosd(ang), oy - rb * sind(ang); f.dot(ox - ra * cosd(ang), oy + ra * sind(ang), 8, col); f.dot(bx, by, 8, col)
    bx, by = ox + rb * cosd(bt), oy - rb * sind(bt)
    f.line(ox - ra * cosd(bt), oy + ra * sind(bt), bx + 70 * cosd(bt), by - 70 * sind(bt), INK, 1.8)
    f.dot(ox + rb - rc, oy, 6, GREY)
    # C 相对 B：开始在 180° 方向，逆时针转 120° 到 300°（连线的延长线上）
    f.dash(bx, by, bx - rc, by); f.dot(bx + rc * cosd(-60), by - rc * sind(-60), 6, RED)
    f.arc(bx, by, 34, 180, 300, RED, 2.2, "*ω*_{C}*t*", 62)
    f.arc(ox, oy, 38, 0, bt, TEAL, 2.2, "*ω*_{A}*t*", 64)
    f.dot(ox, oy, 4)
    f.text(ox + 8, oy - 12, "*O*", INK, 17); f.text(ox - ra - 20, oy + 6, "A", GREY, 17); f.text(ox + rb + 20, oy + 6, "B", GREY, 17); f.text(ox + rb - rc, oy - 14, "C", GREY, 17)
    f.text(ox - ra * cosd(bt) - 20, oy + ra * sind(bt) + 2, "A", INK, 17); f.text(bx + 22, by - 4, "B", INK, 17); f.text(bx + rc * cosd(-60) + 22, by - rc * sind(-60) + 4, "C", RED, 17)
    f.save(OUT / "k31-q10-binary.svg")


def k31_q17():
    f = Fig(460, 300, "末速度与斜坡垂直")
    th, x, y, v = 32, 260, 152, 140
    ux, uy = cosd(th), -sind(th)
    f.line(x - 190 * ux, y - 190 * uy, x + 130 * ux, y + 130 * uy, INK, 2.4); f.dash(x - 190 * ux, y - 190 * uy, x - 190 * ux + 150, y - 190 * uy)
    f.arc(x - 190 * ux, y - 190 * uy, 50, 0, th, label="*θ*", lr=68)
    sx, sy = x - v * sind(th), y - v * cosd(th)     # 箭头落在碰撞点
    f.arrow(sx, sy, x, y, RED); f.arrow(sx, sy, sx, y, TEAL); f.arrow(sx, sy, x, sy, TEAL); f.dash(sx, y, x, y); f.dash(x, sy, x, y)
    f.arc(sx, sy, 40, 270, 270 + th, label="*θ*", lr=58)
    right_mark(f, x, y, 180 + th, 90 + th)
    f.text(x + 14, sy + 2, "*v*_{0}", TEAL, anchor="start"); f.text(sx - 40, y - 24, "*g*_{月}*t*", TEAL); f.text((sx + x) / 2 + 22, (sy + y) / 2 + 2, "*v*", RED)
    f.save(OUT / "k31-q17-slope.svg")


def k31_q18():
    f = Fig(420, 340, "卫星一要多转的角度")
    ox, oy, a, b = 210, 170, 66, 132
    f.circle(ox, oy, a, GREY, dash=True); f.circle(ox, oy, b, GREY, dash=True); f.dot(ox, oy, 10, ORANGE)
    f.line(ox, oy, ox + a, oy); f.line(ox, oy, ox + b * cosd(240), oy - b * sind(240))
    f.arc(ox, oy, 30, 240, 360, label=None)
    f.text(ox + 24, oy + 49, "2π/3", INK, 15)
    f.curve(lambda t: (ox + (a + 18) * cosd(t), oy - (a + 18) * sind(t)), 4, 228, c=TEAL, w=2.4)
    t = 228; p = (ox + (a + 18) * cosd(t), oy - (a + 18) * sind(t)); f.arrow(p[0], p[1], ox + (a + 18) * cosd(238), oy - (a + 18) * sind(238), TEAL, 2.4)
    f.text(ox - 54, oy - a - 26, "4π/3", TEAL, 17)
    f.dot(ox + a, oy, 6, RED); f.dot(ox + b * cosd(240), oy - b * sind(240), 7, RED)
    f.text(ox + a + 33, oy + 22, "卫星一", RED, 15); f.text(ox + b * cosd(240) - 40, oy - b * sind(240) + 22, "卫星二", RED, 16)
    f.save(OUT / "k31-q18-catchup.svg")


# ---------- 卷四 机械能守恒定律 ----------
def k32_q08():
    f = Fig(600, 270, "小车和小物块的位移")
    L, s, x0, g = 150, 280, 40, 170
    for x, col, bx in ((x0, GREY, x0 + L - 26), (x0 + s, INK, x0 + s)):
        f.rect(x, g - 44, L, 32, col, "#f6f8fa" if col == GREY else "#dde5ea"); f.rect(bx, g - 70, 26, 26, col, "#ffffff" if col == GREY else "#e9cfc5")
        for q in (30, L - 30):
            f.circle(x + q, g - 7, 7, col, 1.6, "#ffffff")
    f.ground(20, 590, g)
    def dim(a, b, y, t, c):
        f.dash(a, y - 8, a, y + 8); f.dash(b, y - 8, b, y + 8); f.arrow(a, y, b, y, c, 2, 11); f.text((a + b) / 2, y - 8, t, c)
    dim(x0 + L, x0 + L + s, 210, "*s*", TEAL)
    dim(x0 + L - 13, x0 + s + 13, 76, "*s*−*L*", RED)
    f.text(x0 + L + s - 30, 232, "小车的位移", TEAL, 15); f.text(x0 + s + 30, 60, "小物块的位移", RED, 15, "start")
    f.save(OUT / "k32-q08-cart.svg")


def k32_q16():
    f = Fig(460, 290, "推力做功对应的面积")
    ox, oy, ux, uy = 70, 230, 80, 110
    X, Y = (lambda x: ox + x * ux), (lambda y: oy - y * uy)
    f.poly([(X(0), Y(0)), (X(0), Y(1.5)), (X(1), Y(1.5)), (X(3), Y(.5)), (X(3), Y(0))], c="none", w=0, fill="#d5e8ec", close=True)
    f.axes(ox, oy, 360, 200, "*x*/m", "*F*/N")
    f.poly([(X(0), Y(1.5)), (X(1), Y(1.5)), (X(4), Y(0))], c=TEAL, w=2.8)
    f.dash(X(1), Y(0), X(1), Y(1.5)); f.line(X(3), Y(0), X(3), Y(.5), RED, 2.2); f.dash(X(0), Y(.5), X(3), Y(.5)); f.dot(X(3), Y(.5), 5, RED)
    for x in (1, 3, 4): f.text(X(x), oy + 22, str(x), size=16)
    f.text(ox - 20, Y(1.5) + 6, "1.5", size=16); f.text(ox - 20, Y(.5) + 6, "0.5", size=16)
    f.text(X(.5), Y(.72), "1.5 J", size=17); f.text(X(1.75), Y(.6), "2 J", size=17); f.text(X(3) + 20, Y(.5) - 10, "分离", RED, 16)
    f.save(OUT / "k32-q16-area.svg")


def k32_q17():
    f = Fig(500, 270, "煤块和传送带的速度图像")
    ox, oy, ux, uy = 70, 210, 72, 46
    X, Y = (lambda t: ox + t * ux), (lambda v: oy - v * uy)
    f.poly([(X(0), Y(0)), (X(0), Y(3)), (X(3), Y(3))], c="none", w=0, fill="#d5e8ec", close=True)
    f.axes(ox, oy, 390, 180, "*t*/s", "*v*/(m·s^{−1})")
    f.line(X(0), Y(3), X(3), Y(3), RED, 2.4, True); f.poly([(X(0), Y(0)), (X(3), Y(3)), (X(4.83), Y(3))], c=TEAL, w=2.8)
    f.dash(X(3), Y(0), X(3), Y(3))
    f.text(ox - 16, Y(3) + 6, "3", size=16); f.text(X(3), oy + 22, "3", size=16)
    f.text(X(.92), Y(2.05), "痕迹 4.5 m", size=16); f.text(X(1.5), Y(3) - 10, "传送带", RED, 16); f.text(X(2.1), Y(1.35), "煤块", TEAL, 16)
    f.save(OUT / "k32-q17-vt.svg")


for fn in [v for k, v in list(globals().items()) if k.startswith("k") and callable(v) and "_q" in k]:
    fn()
