#!/usr/bin/env python3
"""R-001 S3 逐步数值示例（每条路线一个像素的完整计算轨迹）。
【合成示意】场景 = synth.make_scene(sigma=2, delta=2, site, size=1, seed=20261129)，不是实测，不构成验证结论。
输出：calc_02_trace.out.txt
"""
import numpy as np
from scipy import stats
import synth, routes_impl as R

SEED = 20261129
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
np.set_printoptions(precision=1, suppress=True, linewidth=150)

for site in ["flat", "edge"]:
    sc = synth.make_scene(2, 2, site, 1, SEED)
    I, G, S, Sp = sc["I"], sc["G"], sc["S"], sc["Sp"]
    sd = Sp * synth.C_M
    (r, c), = np.argwhere(sc["mask"])
    p(f"\n================ 场景 sigma=2 DN, delta=2 px, 缺陷 {site} 1px 于 (行{r},列{c}), +20 DN, seed={SEED} ================")
    p("I 5x5 (中心=缺陷):\n", I[r-2:r+3, c-2:c+3])
    p("G 5x5:\n", G[r-2:r+3, c-2:c+3])
    p("S=1.4826*MAD(5 die) 5x5:\n", S[r-2:r+3, c-2:c+3])
    p(f"中心: I={I[r,c]:.2f}, I(无缺陷孪生)={sc['I0'][r,c]:.2f}, G={G[r,c]:.2f}, S={S[r,c]:.2f}, S'=max(S,1)={Sp[r,c]:.2f}, "
      f"c_M=sqrt(1+pi/10)={synth.C_M:.4f}, sigma_d={sd[r,c]:.2f}, z=(I-G)/sigma_d={(I[r,c]-G[r,c])/sd[r,c]:.2f}")

    # R0
    o = R.r0_anchor(I, G, 13, 0.04, 7)
    ot = R.r0_anchor(sc["I0"], G, 13, 0.04, 7)
    lw = o["logw"][:, r, c]; j = int(np.argmax(lw)); off = R.offsets(7)[j]
    p(f"[R0 锚点原参数 13x13, eps=0.04, 搜索 ±7] 最大权重候选偏移 (dy,dx)={off}: rho^2={-lw[j]*0.04:.4f}, W_max={np.exp(lw[j]):.3e}; "
      f"ln S_W={o['lnSW'][r,c]:.2f}（孪生 {ot['lnSW'][r,c]:.2f}），判据 ln(1e-15)={np.log(1e-15):.2f} -> {'缺陷' if o['flag'][r,c] else '非缺陷'}; "
      f"D(s)*255^2={o['D'][r,c]*255**2:.1f} DN^2（孪生 {ot['D'][r,c]*255**2:.1f}）; 内部区域(32x32)被判缺陷像素数={int((o['flag'] & synth.interior()).sum())}")

    # R1
    o = R.r1_maeda(I, G, None, sd)
    p(f"[R1 Maeda] 类别 cat={o['cat'][r,c]}; DIFF1=|I-G|={o['DIFF1'][r,c]:.2f}, T1={o['T1'][r,c]:.2f}; "
      f"DIFF2={o['DIFF2'][r,c]:.2f}, T2={o['T2'][r,c]:.2f}; 采用 {'DIFF2(自参考)' if o['use2'][r,c] else 'DIFF1(die-to-golden)'} -> "
      f"{'缺陷' if o['flag'][r,c] else '非缺陷'}; 仅分层门限 -> {'缺陷' if o['flag_strat_only'][r,c] else '非缺陷'}")

    # R2
    for rr, qf in [(1, False), (3, False), (1, True)]:
        o = R.r2_slcra(I, G, sd, rr, qf)
        p(f"[R2 SLCRA r={rr}{' QF' if qf else ''}] A_fwd={o['fwd'][r,c]:.2f}, A_bwd={o['bwd'][r,c]:.2f}, A=max={o['A'][r,c]:.2f}, 门限 {R.Z_BONF:.2f} -> "
          f"{'缺陷' if o['flag'][r,c] else '非缺陷'}")
    # 前向 min 的逐偏移明细（r=1）
    vals = [(m, n, abs(I[r,c] - G[r+m, c+n]) / sd[r+m, c+n]) for m, n in R.offsets(1)]
    p("   r=1 前向 |I(x)-G(x+m)|/sigma_d(x+m) 逐偏移: " + ", ".join(f"({m},{n}):{v:.2f}" for m, n, v in vals))

    # R3
    for k in [1, 3, 13]:
        o = R.r3_anchor_nfa(I, G, sd, k, 4)
        q = stats.chi2.isf(1 / R.N_TEST, k * k)
        p(f"[R3 锚点+NFA patch {k}x{k}, 搜索 ±4] min_j D_j={o['Dmin'][r,c]:.2f}（chi2inv(1-1e-7,{k*k})={q:.1f}）, "
          f"logsumexp(-2D_j)={o['lse'][r,c]:.2f}, ln tau=-2q={o['thr']:.2f} -> {'缺陷' if o['flag'][r,c] else '非缺陷'}")

    # R4
    o = R.r4_z(I, G, sd)
    p(f"[R4 z 层] z={o['z'][r,c]:.2f}, Bonferroni |z|>{R.Z_BONF:.2f} -> {'缺陷' if o['bonf'][r,c] else '非缺陷'}; "
      f"圆盘-圆环 s1=(z-m2)/sqrt(1+1/20)={o['s1'][r,c]:.2f}, s2={o['s2'][r,c]:.2f}, 门限 {o['thr_gm']:.2f} -> {'缺陷' if o['gm'][r,c] else '非缺陷'}")

    # R5a
    o = R.r5a_lrt(I, G, sd, 0.5)
    p(f"[R5a 白化 LRT+罚分 c=0.5] score={o['score'][r,c]:.2f}, 门限 {o['thr']:.2f} -> {'缺陷' if o['flag'][r,c] else '非缺陷'}")
    # R5b
    o = R.r5b_kla(I, G)
    p(f"[R5b KLA 局部 Range, R1=R2=G] Signal={o['sig'][r,c]:.2f}, Th=mu+5sigma={o['Th'][r,c]:.2f}, 最小信号 10 -> {'缺陷' if o['flag'][r,c] else '非缺陷'}")

# 错位边缘的无缺陷像素：sigma=2, delta=2，取内部区域 |I-G| 最大的像素
sc = synth.make_scene(2, 2, None, 1, SEED)
I, G, Sp = sc["I"], sc["G"], sc["Sp"]; sd = Sp * synth.C_M
inn = synth.interior()
d = np.where(inn, np.abs(I - G), 0); (r, c) = np.unravel_index(np.argmax(d), d.shape)
p(f"\n================ 无缺陷、错位边缘像素 (行{r},列{c})：sigma=2, delta=2 ================")
p("I 行片段 列 c-3..c+3:", I[r, c-3:c+4]); p("G 行片段:", G[r, c-3:c+4]); p("S 行片段:", sc["S"][r, c-3:c+4])
p(f"I-G={I[r,c]-G[r,c]:.2f}, sigma_d={sd[r,c]:.2f}, z={(I[r,c]-G[r,c])/sd[r,c]:.2f}")
o = R.r2_slcra(I, G, sd, 1); p(f"[R2 r=1] A={o['A'][r,c]:.2f} -> {'误报' if o['flag'][r,c] else '不报'}")
o = R.r2_slcra(I, G, sd, 3); p(f"[R2 r=3] A={o['A'][r,c]:.2f} -> {'误报' if o['flag'][r,c] else '不报'}")
o = R.r1_maeda(I, G, None, sd); p(f"[R1] DIFF1={o['DIFF1'][r,c]:.2f}/T1={o['T1'][r,c]:.2f}, DIFF2={o['DIFF2'][r,c]:.2f}/T2={o['T2'][r,c]:.2f} -> {'误报' if o['flag'][r,c] else '不报'}")
o = R.r5a_lrt(I, G, sd, 0.5); p(f"[R5a] score={o['score'][r,c]:.2f}/thr={o['thr']:.2f} -> {'误报' if o['flag'][r,c] else '不报'}")
o = R.r3_anchor_nfa(I, G, sd, 3, 4); p(f"[R3 3x3] minD={o['Dmin'][r,c]:.2f} -> {'误报' if o['flag'][r,c] else '不报'}")

# 饱和像素的算术示意
p("\n================ 饱和与 S 下限（算术） ================")
for g0 in [235, 245, 250]:
    i_obs = min(g0 + 20, 255)
    p(f"G={g0}, 亮缺陷 +20 DN, 截顶 255: 观测 d={i_obs-g0} DN，sigma_d=3 时 z={(i_obs-g0)/3:.2f}（门限 5.33）")
for s in [0.3, 1.0, 2.0]:
    p(f"纯噪声 d=3 DN、S={s} DN（无下限）时 z={3/s:.1f}；S 下限 1 DN 时 z={3/max(s,1.0):.1f}")
open("calc_02_trace.out.txt", "w").write("\n".join(out) + "\n")

# 边缘缺陷场景的"无缺陷孪生图"在同一像素上的判定（区分净检出与错位本身造成的标记）
sc = synth.make_scene(2, 2, "edge", 1, SEED)
(r, c), = np.argwhere(sc["mask"])
I0, G, sd = sc["I0"], sc["G"], sc["Sp"] * synth.C_M
p(f"\n================ 边缘场景孪生图（无缺陷）同一像素 (行{r},列{c}) ================")
p(f"z_twin={(I0[r,c]-G[r,c])/sd[r,c]:.2f} -> {'标记' if abs((I0[r,c]-G[r,c])/sd[r,c])>R.Z_BONF else '不标记'}")
o = R.r1_maeda(I0, G, None, sd); p(f"[R1] DIFF1={o['DIFF1'][r,c]:.2f}/T1={o['T1'][r,c]:.2f}, DIFF2={o['DIFF2'][r,c]:.2f}/T2={o['T2'][r,c]:.2f} -> {'标记' if o['flag'][r,c] else '不标记'}")
for rr, qf in [(1, False), (1, True), (3, False)]:
    o = R.r2_slcra(I0, G, sd, rr, qf); p(f"[R2 r={rr}{' QF' if qf else ''}] A={o['A'][r,c]:.2f} -> {'标记' if o['flag'][r,c] else '不标记'}")
for k in [1, 3]:
    o = R.r3_anchor_nfa(I0, G, sd, k, 4); p(f"[R3 {k}x{k}] minD={o['Dmin'][r,c]:.2f} -> {'标记' if o['flag'][r,c] else '不标记'}")
o = R.r5a_lrt(I0, G, sd, 0.5); p(f"[R5a] score={o['score'][r,c]:.2f} -> {'标记' if o['flag'][r,c] else '不标记'}")
open("calc_02_trace.out.txt", "w").write("\n".join(out) + "\n")
