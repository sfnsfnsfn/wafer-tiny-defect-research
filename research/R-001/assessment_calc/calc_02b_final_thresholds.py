#!/usr/bin/env python3
"""R-001 S3：calc_02_trace 的逐步数值示例改用最终门限重跑（v1.4 签后源材料一致性修正，S4 作者报告第 6 项）。

【合成示意】场景与 calc_02_trace.py 完全相同：synth.make_scene(sigma=2, delta=2, site, size=1, seed=20261129)，
不是实测，不构成验证结论。calc_02_trace.py 及其输出不改动。

门限口径：
- v1.1（calc_02 原口径）：路线 2 用 Z_BONF = Φc⁻¹(1/(2N)) = 5.33；路线 3 用 q = chi2inv(1 − 1/N, k)（k=9 时 50.2）。
- 最终（§7 并行分支，各 α/2，α = 1，N = 1e7）：分支 A / 路线 2 用 t_A = Φc⁻¹(α/(8N)) = 5.573；
  分支 B / 路线 3 用 q_B = chi2inv(1 − (α/2)/N, k)（k=9 时 51.77；1×1、13×13 按同一 ε_B 口径给出，只作对照）。
- 路线 0、1、4、5a、5b 不在最终管线中，它们各自的门限与统计量不变，本脚本照原口径重算，确认与 calc_02 相同。
第 1–3 节逐项列出 v1.1 门限与最终门限下的判定；第 4 节是最终定义的分支 A（tested 分母、QF、单侧符号门，§3.2 v1.3）
与分支 B 在同一批像素上的判定；第 5 节汇总所有判定变化。
"""
import numpy as np
from scipy import stats
import synth, routes_impl as R

SEED = 20261129
N = 1e7
ALPHA = 1.0
T_OLD = R.Z_BONF
T_A = stats.norm.isf(ALPHA / (8 * N))
def q_old(k): return stats.chi2.isf(1 / N, k)
def q_new(k): return stats.chi2.isf((ALPHA / 2) / N, k)
N_B = N / (ALPHA / 2)          # 传给 r3_anchor_nfa 的 N，使 q = chi2inv(1 − (α/2)/N, k)

rows = []                     # (场景, 项目, 统计量, 旧门限, 旧判定, 新门限, 新判定)
def p(*a): print(*a, flush=True)
def rec(scene, item, stat, thr_old, flag_old, thr_new, flag_new, fmt="{:.2f}"):
    rows.append((scene, item, fmt.format(stat), f"{thr_old:.3f}", flag_old, f"{thr_new:.3f}", flag_new))
    p(f"  [{item}] 统计量={fmt.format(stat)}；v1.1 门限 {thr_old:.3f} → {'是' if flag_old else '否'}；最终门限 {thr_new:.3f} → {'是' if flag_new else '否'}"
      + ("  ← 判定变化" if flag_old != flag_new else ""))

def sign_gate(X, Y, r=1):
    D = np.array([(X - R._roll(Y, m, n)) for (m, n) in R.offsets(r)])
    return np.where((D > 0).all(0), 1, np.where((D < 0).all(0), -1, 0))
def one_sided(I, G, sd):
    af = np.sqrt(R.lcra_dir(I, G, sd, 1, True, "tested")); ab = np.sqrt(R.lcra_dir(G, I, sd, 1, True, "tested"))
    sf = sign_gate(I, G); sb = -sign_gate(G, I)
    return (np.maximum(np.where(sf == 1, af, 0), np.where(sb == 1, ab, 0)),
            np.maximum(np.where(sf == -1, af, 0), np.where(sb == -1, ab, 0)))

p(f"门限：v1.1 Z_BONF={T_OLD:.4f}，最终 t_A={T_A:.4f}；q(k=1/9/169) v1.1 = {q_old(1):.2f}/{q_old(9):.2f}/{q_old(169):.2f}，"
  f"最终 = {q_new(1):.2f}/{q_new(9):.2f}/{q_new(169):.2f}")

def route23(scene, I, G, sd, r, c, label_true="缺陷"):
    for rr, qf in [(1, False), (3, False), (1, True)]:
        o = R.r2_slcra(I, G, sd, rr, qf)          # 统计量与 calc_02 相同（neighbor 分母），门限不同
        A = o["A"][r, c]
        rec(scene, f"R2 SLCRA r={rr}{' QF' if qf else ''}（neighbor，calc_02 口径）", A, T_OLD, A > T_OLD, T_A, A > T_A)
    for k in [1, 3, 13]:
        o_old = R.r3_anchor_nfa(I, G, sd, k, 4); o_new = R.r3_anchor_nfa(I, G, sd, k, 4, N=N_B)
        lse = o_old["lse"][r, c]
        assert abs(lse - o_new["lse"][r, c]) < 1e-9
        rec(scene, f"R3 NFA {k}x{k} ±4：logΣexp(−2D) ≤ −2q", lse, -2 * q_old(k * k), lse <= -2 * q_old(k * k),
            -2 * q_new(k * k), lse <= -2 * q_new(k * k))

def others(scene, I, G, sd, r, c):
    o = R.r1_maeda(I, G, None, sd)
    p(f"  [R1 Maeda，门限不变] DIFF1={o['DIFF1'][r,c]:.2f}/T1={o['T1'][r,c]:.2f}，DIFF2={o['DIFF2'][r,c]:.2f}/T2={o['T2'][r,c]:.2f} → {'是' if o['flag'][r,c] else '否'}")
    o = R.r4_z(I, G, sd)
    z = o["z"][r, c]
    p(f"  [R4 z 层，门限不变] z={z:.2f}，|z|>{R.Z_BONF:.2f} → {'是' if o['bonf'][r,c] else '否'}；对照 |z|>{T_A:.3f} → {'是' if abs(z) > T_A else '否'}")
    o = R.r5a_lrt(I, G, sd, 0.5)
    p(f"  [R5a，门限不变] score={o['score'][r,c]:.2f}，门限 {o['thr']:.2f} → {'是' if o['flag'][r,c] else '否'}")

def final_branches(scene, I, G, Sp, r, c):
    sd = Sp * synth.C_M
    zp, zm = one_sided(I, G, sd)
    b = R.r3_anchor_nfa(I, G, sd, 3, 4, N=N_B)
    p(f"  [最终分支 A：tested、QF、单侧] z⁺={zp[r,c]:.2f}，z⁻={zm[r,c]:.2f}，t±={T_A:.3f} → {'是' if max(zp[r,c], zm[r,c]) > T_A else '否'}；"
      f"[最终分支 B：3x3 ±4] logΣexp={b['lse'][r,c]:.2f} ≤ {-2*q_new(9):.2f} → {'是' if b['flag'][r,c] else '否'}；"
      f"并集 → {'是' if (max(zp[r,c], zm[r,c]) > T_A) or b['flag'][r,c] else '否'}")

# 1. 缺陷像素（flat / edge）及其孪生图
for site in ["flat", "edge"]:
    sc = synth.make_scene(2, 2, site, 1, SEED)
    I, G, Sp = sc["I"], sc["G"], sc["Sp"]; sd = Sp * synth.C_M
    (r, c), = np.argwhere(sc["mask"])
    p(f"\n== 1/{site}. 缺陷 {site} 1 px 于 (行{r},列{c})，σ=2 DN，δ=2 px，+20 DN（“是”= 判缺陷） ==")
    route23(f"{site} 缺陷", I, G, sd, r, c); others(f"{site} 缺陷", I, G, sd, r, c); final_branches(f"{site} 缺陷", I, G, Sp, r, c)
    p(f"-- 同一像素的无缺陷孪生图（“是”= 被标记）")
    route23(f"{site} 孪生", sc["I0"], G, sd, r, c); others(f"{site} 孪生", sc["I0"], G, sd, r, c); final_branches(f"{site} 孪生", sc["I0"], G, Sp, r, c)

# 2. 无缺陷、错位边缘像素（calc_02 同一取法）
sc = synth.make_scene(2, 2, None, 1, SEED)
I, G, Sp = sc["I"], sc["G"], sc["Sp"]; sd = Sp * synth.C_M
inn = synth.interior()
d = np.where(inn, np.abs(I - G), 0); (r, c) = np.unravel_index(np.argmax(d), d.shape)
p(f"\n== 2. 无缺陷、错位边缘像素 (行{r},列{c})（“是”= 误报） ==")
route23("错位边缘（无缺陷）", I, G, sd, r, c); others("错位边缘（无缺陷）", I, G, sd, r, c); final_branches("错位边缘（无缺陷）", I, G, Sp, r, c)

# 3. 饱和算术（calc_02 末节）
p("\n== 3. 饱和算术（σ_d = 3 DN，+20 DN 亮缺陷截顶 255） ==")
for g0 in [235, 245, 250]:
    z = (min(g0 + 20, 255) - g0) / 3
    rec("饱和算术", f"G={g0}", z, T_OLD, z > T_OLD, T_A, z > T_A)

# 5. 汇总
p("\n== 5. 汇总：v1.1 门限与最终门限下的判定（同一统计量） ==")
p("| 场景 | 项目 | 统计量 | v1.1 门限 | v1.1 判定 | 最终门限 | 最终判定 | 变化 |")
p("|---|---|---|---|---|---|---|---|")
nchg = 0
for sc_, it, st, to, fo, tn, fn in rows:
    chg = fo != fn; nchg += chg
    p(f"| {sc_} | {it} | {st} | {to} | {'是' if fo else '否'} | {tn} | {'是' if fn else '否'} | {'**变化**' if chg else '—'} |")
p(f"判定变化 {nchg} 项（共 {len(rows)} 项）")
