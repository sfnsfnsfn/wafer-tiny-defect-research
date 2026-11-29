"""R-001 S3 assessment v1.4：MF-7（分支 A 两侧都不检验）与 SN-4（tol_G 默认值）的计算。

【合成示意】第 3 节是 iid 高斯 Monte Carlo 合成场景，不是实测数据，不构成验证结论。第 1、2 节是解析/穷举。
第 3 节按 impl_review v1.2 §W4 SN-4 的场景设定独立重写（本人代码、不同种子），用来复算复核人的数字；
只复用 routes_impl.lcra_dir 取 QF 幅度，不修改 synth.py / routes_impl.py，不重跑 calc_00–calc_07。
"""
import sys, itertools
import numpy as np
from scipy.stats import norm
from scipy.ndimage import uniform_filter, maximum_filter, minimum_filter
sys.path.insert(0, ".")
import routes_impl as R

def p(*a):
    print(*a, flush=True)

N = 1e7
# ---------------- 1 ----------------
p("== 1. H⁺、H⁻ 同时 < k_sat 的条件（解析） ==")
p("H⁺ + H⁻ = (sat_hi − G)/σ_d + (G − sat_lo)/σ_d = (sat_hi − sat_lo)/σ_d（两者用同一 σ_d(x)）")
p("两者都 < k_sat ⇒ (sat_hi − sat_lo)/σ_d < 2·k_sat ⇒ σ_d > (sat_hi − sat_lo)/(2·k_sat)（必要条件）；")
p("σ_d 超过该值时，G(x) ∈ (sat_hi − k_sat·σ_d, sat_lo + k_sat·σ_d) 这一非空区间内的像素两侧都不检验（充分条件）")
for alpha in (1.0, 0.1):
    k = norm.isf(alpha / (8 * N))
    for name, rng_ in (("8-bit", 255.0), ("10-bit", 1023.0), ("12-bit", 4095.0)):
        p(f"α={alpha}: k_sat=t⁺={k:.4f}，{name}（sat_hi−sat_lo={rng_:g}）：σ_d > {rng_/(2*k):.2f} DN")
k1 = norm.isf(1.0 / (8 * N))
p(f"对照：20 DN 单像素约 50% 检出要求 σ_d ≤ 20/{k1:.3f} = {20/k1:.2f} DN；σ_d > 22.88 DN 时比该要求大 {22.88/(20/k1):.1f} 倍")
for sd in (25.0, 30.0):
    lo, hi = 255 - k1 * sd, 0 + k1 * sd
    p(f"  例：8-bit、σ_d={sd:g} DN：G ∈ ({lo:.1f}, {hi:.1f}) 时两侧都不检验")

# ---------------- 2 ----------------
p("\n== 2. 穷举：分支 A 两侧都不检验的组合，以及分支 B 是否被 S6 排除 ==")
p("变量：(A 的 5×5 G 支撑域有上限 G 侧饱和, 有下限 G 侧饱和, H⁺<k_sat, H⁻<k_sat)；B 的 G 支撑域 (2R_s+3)² ⊇ 5×5（R_s ≥ 1）")
for c in itertools.product((0, 1), repeat=4):
    ghi, glo, hp, hm = c
    bright = not (ghi or hp); dark = not (glo or hm)
    if bright or dark:
        continue
    b_excl = bool(ghi or glo)
    tag = "14a：B 也不检验 → mask=0，状态 unobservable" if b_excl else \
          "14b：B 检验（除非 B 支撑域 5×5 之外另有 G 侧饱和，则归 14a）→ mask=mask_B，状态 unobservable_A"
    p(f"  {c}: {tag}")

# ---------------- 3 ----------------
p("\n== 3. SN-4 复算【合成示意】：零假设近饱和，真实场景斜坡 μ=200→280 DN（列方向），M=5 die，σ=3 DN，8-bit 截顶取整；"
  "G=die 中值，S=MAD×1.4826，σ_d = max(√mean₃ₓ₃(S²), 1)·c_M（pool3）；按 C6.2 v1.3 规则逐侧决定检验；"
  "t=3 时每个检验侧的超限率按 μ 分带统计（逐侧上界 2Φc(3)=2.70e−3），种子 20261201，8 幅 ==")
rng = np.random.default_rng(20261201)
H, W, M, sig = 300, 800, 5, 3.0
cM = np.sqrt(1 + np.pi / (2 * M))
mu = np.tile(np.linspace(200, 280, W), (H, 1))
bands = [(200, 230), (230, 245), (245, 252), (252, 258), (258, 265), (265, 281)]
T = 3.0
KS = k1
OFF = R.offsets(1)
scenes = []
for rep in range(8):
    dies = np.clip(mu[None] + rng.normal(0, sig, (M, H, W)), 0, 255).round()
    G = np.median(dies, 0); S = 1.4826 * np.median(np.abs(dies - G), 0)
    I = np.clip(mu + rng.normal(0, sig, (H, W)), 0, 255).round()
    sd = np.maximum(np.sqrt(np.maximum(uniform_filter(S ** 2, 3, mode="reflect"), 0.0)), 1.0) * cM   # 截掉浮点误差造成的微小负值
    af = np.sqrt(R.lcra_dir(I, G, sd, 1, True, "tested")); ab = np.sqrt(R.lcra_dir(G, I, sd, 1, True, "tested"))
    Df = np.array([I - R._roll(G, m, n) for (m, n) in OFF]); Db = np.array([R._roll(I, m, n) - G for (m, n) in OFF])
    sf = np.where((Df > 0).all(0), 1, np.where((Df < 0).all(0), -1, 0))
    sb = np.where((Db > 0).all(0), 1, np.where((Db < 0).all(0), -1, 0))
    zp = np.maximum(af * (sf == 1), ab * (sb == 1)); zm = np.maximum(af * (sf == -1), ab * (sb == -1))
    scenes.append((G, I, sd, zp, zm))
inn = np.zeros((H, W), bool); inn[3:-3, 3:-3] = True
for tolG in (0, 3, 6):
    acc = {bd: [0, 0, 0, 0] for bd in bands}
    for G, I, sd, zp, zm in scenes:
        Gsat_hi = G >= 255 - tolG
        win_hi = maximum_filter(Gsat_hi.astype(np.uint8), 5, mode="nearest") > 0        # S5（5×5 = |m|,|n| ≤ r+1）
        bright_ok = ~win_hi & ((255 - G) / sd >= KS)                                    # S3/S5、S1
        pool = np.median(sd[~Gsat_hi])                                                 # S3：同类池化值（这里简化为全图非饱和像素的中位数）
        zm_use = np.where(Gsat_hi, zm * sd / pool, zm)                                 # S3：G(x) 饱和时 σ_d 改用池化值
        sd_use = np.where(Gsat_hi, pool, sd)
        dark_ok = (G / sd_use >= KS)                                                    # S2（本场景无下限饱和）
        for lo, hi in bands:
            bm = inn & (mu >= lo) & (mu < hi)
            acc[(lo, hi)][0] += np.sum(bm & bright_ok); acc[(lo, hi)][1] += np.sum(bm & bright_ok & (zp > T))
            acc[(lo, hi)][2] += np.sum(bm & dark_ok); acc[(lo, hi)][3] += np.sum(bm & dark_ok & (zm_use > T))
    p(f"tol_G={tolG}:")
    for bd, (nb, fb, nd, fd) in acc.items():
        p(f"   μ∈[{bd[0]},{bd[1]}): 亮侧 N={nb:7d} 超限率={fb/max(nb,1):.2e} | 暗侧 N={nd:7d} 超限率={fd/max(nd,1):.2e}")
