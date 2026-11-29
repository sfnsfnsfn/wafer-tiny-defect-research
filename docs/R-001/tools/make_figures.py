#!/usr/bin/env python3
"""生成 R-001 文档的 SVG 图（纯标准库，无随机数，可重复生成）。

images/swallow-schematic.svg : 搜索窗“吞缺陷”机制示意（示意数值，非实测、非合成算例）
images/dilution-curve.svg    : C2 稀释表的检出要求曲线（数据抄自 assessment_calc/calc_00_theory.out.txt 第 3–7 行）
images/branch-a-window.svg   : 分支 A 前向/反向比较与符号门示意
"""
import math, os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "images")
os.makedirs(OUT, exist_ok=True)
FONT = "'Noto Sans CJK SC','Source Han Sans SC','PingFang SC','Microsoft YaHei',sans-serif"


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{FONT}" font-size="13">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + body + '\n</svg>\n')


def text(x, y, s, anchor="middle", size=13, fill="#1f2328", weight="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'fill="{fill}" font-weight="{weight}">{escape(s)}</text>')


# ---------- 图 1：吞缺陷示意 ----------
def swallow():
    W, H = 720, 330
    x0, y0, pw, ph = 70, 30, 600, 230      # 绘图区
    xs = list(range(-4, 5))                # 搜索偏移 m = -4..4
    def G(m):                              # 示意：边缘斜坡（logistic），60→160 DN
        return 60 + 100 / (1 + math.exp(-(m - 0.5) / 0.9))
    vmin, vmax = 40, 180
    X = lambda m: x0 + (m + 4.5) / 9 * pw
    Y = lambda v: y0 + ph - (v - vmin) / (vmax - vmin) * ph
    b = []
    # 坐标轴
    b.append(f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="#57606a"/>')
    b.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="#57606a"/>')
    for v in range(40, 181, 20):
        b.append(f'<line x1="{x0-4}" y1="{Y(v):.1f}" x2="{x0}" y2="{Y(v):.1f}" stroke="#57606a"/>')
        b.append(text(x0 - 8, Y(v) + 4, str(v), anchor="end", size=11, fill="#57606a"))
    for m in xs:
        b.append(f'<line x1="{X(m):.1f}" y1="{y0+ph}" x2="{X(m):.1f}" y2="{y0+ph+4}" stroke="#57606a"/>')
        b.append(text(X(m), y0 + ph + 18, f"{m:+d}" if m else "0", size=11, fill="#57606a"))
    b.append(text(x0 + pw / 2, y0 + ph + 38, "搜索偏移 m（px），以被测像素 x 为 0", size=12, fill="#57606a"))
    b.append(f'<text x="18" y="{y0+ph/2:.1f}" font-size="12" fill="#57606a" text-anchor="middle" '
             f'transform="rotate(-90 18 {y0+ph/2:.1f})">灰度（DN，示意）</text>')
    # G 斜坡
    pts = " ".join(f"{X(m/10):.1f},{Y(G(m/10)):.1f}" for m in range(-45, 46))
    b.append(f'<polyline points="{pts}" fill="none" stroke="#1f5f8b" stroke-width="2"/>')
    for m in xs:
        b.append(f'<circle cx="{X(m):.1f}" cy="{Y(G(m)):.1f}" r="3.5" fill="#1f5f8b"/>')
    # I(x) 无缺陷 / 有缺陷
    i0, i1 = 95.0, 115.0
    for v, dash, lab in [(i0, "6 4", "无缺陷 I(x) ≈ 95"), (i1, "none", "有缺陷 I(x) ≈ 115（+20 DN）")]:
        b.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0+pw}" y2="{Y(v):.1f}" stroke="#9a3412" '
                 f'stroke-width="1.5" stroke-dasharray="{dash}"/>')
        b.append(text(x0 + 8, Y(v) - 6, lab, anchor="start", size=12, fill="#9a3412"))
    # 匹配点
    mm = min(xs, key=lambda m: abs(G(m) - i1))
    b.append(f'<circle cx="{X(mm):.1f}" cy="{Y(G(mm)):.1f}" r="8" fill="none" stroke="#9a3412" stroke-width="1.5"/>')
    ty = Y(70)
    b.append(f'<line x1="{X(mm):.1f}" y1="{Y(G(mm))+8:.1f}" x2="{X(mm)+12:.1f}" y2="{ty-14:.1f}" '
             f'stroke="#9a3412" stroke-width="1"/>')
    b.append(text(X(mm) + 14, ty, f"G(x{mm:+d}) 与带缺陷的 I(x) 几乎相等",
                  anchor="start", size=12, fill="#9a3412"))
    b.append(text(X(mm) + 14, ty + 16, "→ min 很小，缺陷被“解释掉”",
                  anchor="start", size=12, fill="#9a3412"))
    b.append(text(x0 + pw - 4, y0 + 14, "蓝线：G 在边缘斜坡上的取值（示意）", anchor="end", size=12, fill="#1f5f8b"))
    return svg(W, H, "\n".join(b))


# ---------- 图 2：稀释曲线（数据来自 calc_00_theory.out.txt 第 3–7 行） ----------
DIL = [(1, "1×1", 5.33, 3.75), (9, "3×3", 6.49, 3.08), (25, "5×5", 7.50, 2.67),
       (49, "7×7", 8.41, 2.38), (169, "13×13", 10.69, 1.87)]


def dilution():
    W, H = 640, 320
    x0, y0, pw, ph = 70, 30, 520, 220
    lk = lambda k: math.log10(k)
    X = lambda k: x0 + lk(k) / lk(169) * pw
    vmin, vmax = 0.0, 4.5
    Y = lambda v: y0 + ph - (v - vmin) / (vmax - vmin) * ph
    b = [f'<line x1="{x0}" y1="{y0+ph}" x2="{x0+pw}" y2="{y0+ph}" stroke="#57606a"/>',
         f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+ph}" stroke="#57606a"/>']
    for v in [0, 1, 2, 3, 4]:
        b.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0+pw}" y2="{Y(v):.1f}" stroke="#eaeef2"/>')
        b.append(text(x0 - 8, Y(v) + 4, f"{v:.0f}", anchor="end", size=11, fill="#57606a"))
    pts = " ".join(f"{X(k):.1f},{Y(s):.1f}" for k, _, _, s in DIL)
    b.append(f'<polyline points="{pts}" fill="none" stroke="#1f5f8b" stroke-width="2"/>')
    for k, lab, amp, s in DIL:
        b.append(f'<rect x="{X(k)-4:.1f}" y="{Y(s)-4:.1f}" width="8" height="8" fill="#1f5f8b"/>')
        if k == 1:
            b.append(text(X(k) + 8, Y(s) - 8, f"{s:.2f}", anchor="start", size=11))
        else:
            b.append(text(X(k), Y(s) - 10, f"{s:.2f}", size=11))
        b.append(f'<line x1="{X(k):.1f}" y1="{y0+ph}" x2="{X(k):.1f}" y2="{y0+ph+4}" stroke="#57606a"/>')
        b.append(text(X(k), y0 + ph + 18, f"{lab}（k={k}）", size=11, fill="#57606a"))
    b.append(text(x0 + pw / 2, y0 + ph + 40, "patch 尺寸（横轴按 log k 排列）", size=12, fill="#57606a"))
    b.append(f'<text x="20" y="{y0+ph/2:.1f}" font-size="12" fill="#57606a" text-anchor="middle" '
             f'transform="rotate(-90 20 {y0+ph/2:.1f})">20 DN 约 50% 检出所需 σ_d 上限（DN）</text>')
    return svg(W, H, "\n".join(b))


# ---------- 图 3：分支 A 的比较对与符号门 ----------
def branch_a():
    W, H = 700, 320
    b = []
    def grid(ox, oy, title, cells, hl=None):
        c = 46
        b.append(text(ox + 1.5 * c, oy - 12, title, size=13, weight="bold"))
        for r in range(3):
            for q in range(3):
                fill = "#f6f8fa"
                if hl and (r, q) in hl:
                    fill = "#dbe7f0"
                b.append(f'<rect x="{ox+q*c}" y="{oy+r*c}" width="{c}" height="{c}" fill="{fill}" stroke="#8c959f"/>')
                if cells:
                    b.append(text(ox + q * c + c / 2, oy + r * c + c / 2 + 5, cells[r][q], size=12))
        return c
    names = [["(−1,−1)", "(−1,0)", "(−1,1)"], ["(0,−1)", "(0,0)", "(0,1)"], ["(1,−1)", "(1,0)", "(1,1)"]]
    # 前向：I(x) 对 G 的 3×3
    grid(40, 60, "前向：I(x) 对比 G(x+m)", names, hl={(r, q) for r in range(3) for q in range(3)})
    b.append(text(40 + 69, 60 + 138 + 22, "9 个差 d_m = I(x) − G(x+m)", size=12, fill="#57606a"))
    # 反向：I 的 3×3 对 G(x)
    grid(260, 60, "反向：I(x+m) 对比 G(x)", names, hl={(r, q) for r in range(3) for q in range(3)})
    b.append(text(260 + 69, 60 + 138 + 22, "9 个差 I(x+m) − G(x)", size=12, fill="#57606a"))
    # 说明
    tx = 470
    lines = ["符号门（每个方向单独判断）：",
             "  9 个差全 > 0 → 亮侧候选",
             "  9 个差全 < 0 → 暗侧候选",
             "  符号不一致 → 该方向记 0",
             "统计量：",
             "  幅度 = min_m |差| / σ_d(x)",
             "  （再做 QF 亚像素修正）",
             "  z⁺ / z⁻ = 两方向中通过",
             "  对应符号门者的较大值",
             "分母固定取 σ_d(x)：",
             "  本任务设计选择"]
    for i, s in enumerate(lines):
        b.append(text(tx, 70 + i * 20, s, anchor="start", size=12,
                      fill="#1f2328" if not s.startswith("  ") else "#57606a"))
    b.append(text(W / 2, H - 14, "r = 1；m = (行偏移, 列偏移)，|m|∞ ≤ 1。QF 还会读到 m* ± 1，因此边距为 r + 1 = 2 px。", size=12, fill="#57606a"))
    return svg(W, H, "\n".join(b))


for name, fn in [("swallow-schematic.svg", swallow), ("dilution-curve.svg", dilution), ("branch-a-window.svg", branch_a)]:
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(fn())
    print("wrote", name)
