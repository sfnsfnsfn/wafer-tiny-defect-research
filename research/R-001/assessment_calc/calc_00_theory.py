#!/usr/bin/env python3
"""R-001 S3 理论数值（不依赖任何图像数据）。
1) patch 稀释表：N=1e7, alpha=1/N, k=1/9/25/49/169
2) 双侧 Bonferroni z 门限、20 DN 对应的 sigma_d 上限
3) 锚点 Zontak&Cohen 2010 原参数下单像素 20 DN 缺陷的权重与判据门槛
   （假设：灰度归一到 [0,1]，即 /255；像素域 L2 距离，无频率加权）
4) Ehret 2019 §3.4 NFA 门限 tau_eps（h = sigma）
5) BH 在稀疏发现时的等效 z 门限
6) Grosjean 2009 式(14) 圆盘-圆环在白噪声 z 图上的可检对比度
运行：python3 calc_00_theory.py
"""
import numpy as np
from scipy import stats, optimize

N = 1e7
alpha = 1.0 / N
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

p("== 1. patch 稀释表 (N=1e7, alpha=1/N, iid 高斯白噪声) ==")
p("k | q=chi2inv(1-1/N,k) | sqrt(q-k) | 精确50%检出幅度 lambda^0.5 (ncx2) | 20DN 时要求 sigma_d<=")
rows = []
for k in [1, 9, 25, 49, 169]:
    q = stats.chi2.isf(alpha, k)
    approx = np.sqrt(q - k)
    # 精确：非中心 chi2 的 P(X>q)=0.5 求 lambda
    f = lambda lam: stats.ncx2.sf(q, k, lam) - 0.5
    lam = optimize.brentq(f, 1e-6, 1e4)
    ex = np.sqrt(lam)
    rows.append((k, q, approx, ex))
    p(f"{k} | {q:.1f} | {approx:.2f} | {ex:.2f} | {20/ex:.2f} DN")

p("\n== 2. 双侧 Bonferroni 逐像素 z 门限 ==")
for nfa in [1.0, 0.1]:
    z = stats.norm.isf(nfa / N / 2)
    p(f"期望误报 {nfa} 个/1e7 像素: z = {z:.2f}; 20 DN 要求 sigma_d <= {20/z:.2f} DN")
q169 = rows[-1]
p(f"13x13 patch(均值近似 sqrt(q-k)={q169[2]:.2f}): 20 DN 要求 sigma_d <= {20/q169[2]:.2f} DN")

p("\n== 3. 锚点原参数：单像素 20 DN 缺陷（其余像素完全相同）==")
rho2 = (20/255)**2
p(f"rho^2 = (20/255)^2 = {rho2:.6f}")
for eps, m_side in [(0.04, 81), (0.03, 151)]:
    w = np.exp(-rho2/eps)
    p(f"eps={eps}: W=exp(-rho^2/eps) = {w:.3f}")
    p(f"  式(20) ||r||<sqrt(eps): sqrt(eps)={np.sqrt(eps):.4f} -> 单像素需 > {255*np.sqrt(eps):.1f} DN")
    # 字面 1e-15 判据：S_W = sum_i W_i < 1e-15
    nec = eps*np.log(1e15)          # 必要条件：最近 patch 的 rho^2 > eps ln 1e15
    m = m_side**2
    suf = eps*(np.log(1e15)+np.log(m))  # 充分条件：所有 m 个 patch rho^2 > eps(ln1e15+ln m)
    p(f"  字面 S_W<1e-15：必要 rho^2_min > eps*ln(1e15) = {nec:.3f} -> 单像素需 > {255*np.sqrt(nec):.1f} DN")
    p(f"  充分（m={m_side}x{m_side}={m}）：rho^2 > eps*(ln1e15+ln m) = {suf:.3f} -> 单像素需 > {255*np.sqrt(suf):.1f} DN")
    p(f"  8-bit 单像素最大可能 rho^2 = 1.0 (255 DN)，必要条件 {'不可满足' if nec>1 else '可满足'}")
    for sig in [2, 4, 6]:
        # 13x13 patch 中两幅图各自独立噪声 sigma 时，rho^2 的噪声期望
        e_noise = 169*2*(sig/255)**2
        p(f"  噪声 sigma={sig} DN（两幅图独立，13x13）：E[rho^2_noise]={e_noise:.4f} = {e_noise/eps:.2f} eps；"
          f"20 DN 缺陷增量 {rho2:.4f} = {rho2/eps:.3f} eps")

p("\n== 4. Ehret 2019 §3.4 NFA 门限（预印本 p.20）==")
p("tau_eps = exp(-(2 sigma^2/h^2) * chi2inv(1-eps/N, k))；h=sigma（Ehret §4 实验设置）")
for k in [1, 9, 25, 64, 169]:
    q = stats.chi2.isf(1.0/N, k)
    p(f"k={k}: chi2inv={q:.1f}, ln tau = {-2*q:.1f}, tau = {np.exp(-2*q):.3e}")
p("等价理解：在 h=sigma 时，至少要求最相似候选的 ||x-p||^2/(2sigma^2) > chi2inv(1-eps/N,k)，"
  "单像素缺陷所需幅度即第 1 节表（以 sigma_d = sqrt(2) sigma 计）")

p("\n== 5. BH (q*=0.05, m=N=1e7) 稀疏发现时的等效双侧 z 门限 ==")
for kdisc in [1, 10, 100]:
    pthr = kdisc*0.05/N
    p(f"发现数 k={kdisc}: p<= {pthr:.1e} -> |z| >= {stats.norm.isf(pthr/2):.2f}")

p("\n== 6. Grosjean 式(14)：白噪声 z 图（sigma=1）上圆盘-圆环 ==")
p("NFA = |T| * Phi_c((m1-m2)/||phi1-phi2||)；不相交支撑时 ||phi1-phi2||^2 = 1/n1 + 1/n2")
T = N*2*2  # 2 个尺度 x 双极性
thr = stats.norm.isf(1.0/T)
p(f"|T| = 1e7 像素 x 2 尺度 x 2 极性 = {T:.0e}；NFA<1 要求统计量 > {thr:.2f}")
for name, n1, n2 in [("中心1像素 / 环 2<=r<=3 (n2=", 1, None), ("半径1圆盘(5像素) / 环 2<=r<=3 (n2=", 5, None)]:
    yy, xx = np.mgrid[-3:4, -3:4]; rr = np.hypot(yy, xx)
    n2 = int(((rr >= 2) & (rr <= 3)).sum())
    norm = np.sqrt(1/n1 + 1/n2)
    # 1px 缺陷幅度 a（z 单位）：m1 = a/n1, m2 = 0
    a_need = thr*norm*n1
    p(f"{name}{n2}): ||phi1-phi2||={norm:.3f}; 1px 缺陷需 z 幅度 > {a_need:.2f}")
    # 2x2 缺陷 落在5像素圆盘中至多 4 像素? 圆盘 5 像素(十字)覆盖 2x2 的 3 个像素
p("\n== 7. 锚点 S_W 判据在 eps 与噪声挂钩时的等价门限 ==")
p("令 eps = h^2/255^2，h = sigma（Ehret 设置，sigma_d^2 = 2 sigma^2），则 rho^2/eps = 2 D（D 为按 sigma_d 标准化的 chi2_k 距离）")
for k in [1, 9]:
    q_fixed = np.log(1e15) / 2           # 固定 tau=1e-15 时，仅最近候选项的等效 chi2 门限
    a = stats.chi2.sf(q_fixed, k)
    p(f"k={k}: 固定 tau=1e-15 等效 chi2 门限 {q_fixed:.2f}，单检验 alpha={a:.2e}，1e7 像素期望误报约 {a*N:.0f} 个"
      f"（下界：只算最近候选；NFA 门限 tau_eps 为 {np.exp(-2*stats.chi2.isf(1/N,k)):.2e}）")
for sd in [2, 3, 4]:
    p(f"sigma_d={sd} DN -> eps = sigma_d^2/(2*255^2) = {sd**2/(2*255**2):.2e}（对比原文 0.03–0.04）")
p("单像素 20 DN、1x1 patch、搜索 m=81 时字面判据所需 eps 上限：eps < (20/255)^2/(ln1e15+ln81) = "
  f"{(20/255)**2/(np.log(1e15)+np.log(81)):.2e}，即 sqrt(eps)*255 = {255*np.sqrt((20/255)**2/(np.log(1e15)+np.log(81))):.2f} DN")

p("\n== 8. S = 1.4826*MAD（M 个 die，逐像素）的估计偏差与对 z 门限的影响（Monte Carlo, iid 高斯）==")
rng = np.random.default_rng(0)
for Md in [5, 7, 11, 21]:
    x = rng.normal(0, 1, (400000, Md)); med = np.median(x, 1, keepdims=True)
    S = 1.4826 * np.median(np.abs(x - med), 1)
    d = rng.normal(0, 1, 400000) - med[:, 0]
    sdd = d.std()
    z = d / np.maximum(S, 1e-12) / np.sqrt(1 + np.pi / (2 * Md))
    p(f"M={Md}: E[S]/sigma={S.mean():.3f}, median={np.median(S):.3f}, P(S<0.5sigma)={(S<0.5).mean():.3f}, "
      f"std(I-G)/sigma={sdd:.3f}, 纯噪声 P(|z|>5.33)={(np.abs(z)>5.33).mean():.4f}（名义 1e-7）")
open("calc_00_theory.out.txt", "w").write("\n".join(out) + "\n")
