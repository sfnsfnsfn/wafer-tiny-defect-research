"""impl_review v1.2：assessment.md v1.3（MF-6）独立核对。算法工程师。
第 1 节解析；第 2–4 节为【合成示意】Monte Carlo，非实测数据，不构成验证结论。
只把 routes_impl.lcra_dir 当黑盒取 QF 幅度；符号门、饱和规则、计数均为本脚本独立实现。"""
import sys, itertools
import numpy as np
from scipy.stats import norm, chi2
from scipy.ndimage import uniform_filter, maximum_filter, minimum_filter
sys.path.insert(0, ".")
import routes_impl as R
p = lambda *a: print(*a, flush=True)
OFF = [(m, n) for m in (-1, 0, 1) for n in (-1, 0, 1)]
roll = lambda a, m, n: np.roll(np.roll(a, -m, 0), -n, 1)   # a(x+m)

# 1 ------------------------------------------------------------------
p("== 1. 门限（解析，scipy） ==")
N = 1e7
for a in (1.0, 0.1):
    t = norm.isf(a / (8 * N)); tA12 = norm.isf((a / 2) / (2 * 2 * N))
    parts = [norm.isf(a / (8 * f * N)) for f in (0.9, 0.5, 0.1)]
    p(f"α={a}: t±={t:.4f}  v1.2 t_A={tA12:.4f}  N+=0.9/0.5/0.1N: " + "/".join(f"{x:.3f}" for x in parts)
      + f"  合并预算只有一侧={norm.isf(a/(4*N)):.3f}  q_B={chi2.isf(a/2/N, 9):.2f}  σ_d≤{20/t:.2f}")
    # 预算核对：每侧 2Φc(t±)·N± = α/4
    for f in (1, .5, .1):
        Np = f * N; tp = norm.isf(a / (8 * Np)); p(f"    N+={Np:.0e}: 2Φc(t+)·N+ = {2*norm.sf(tp)*Np:.4f} (= α/4 = {a/4})")
# 算例
s = 3.0; tt = norm.isf(1 / 8e7)
p(f"算例：z+=(255-150)/3={(255-150)/s:.2f}，z-=(20-0)/3={20/s:.2f}，H-={20/s:.2f}；G=230: {(255-230)/s:.2f}；G=245 H+={(10)/s:.2f}；G=240 H+={15/s:.2f}")
for D in ((105/s)**2, (20/s)**2, (25/s)**2):
    p(f"    分支 B 平坦单像素 D={D:.1f}：logΣexp(−2D)（81 偏移）={-2*D+np.log(81):.1f}  vs −2q_B={-2*chi2.isf(0.5/N,9):.1f}")
m5 = None
from scipy import integrate
f = lambda x: x**2 * 30 * norm.pdf(x) * norm.cdf(x)**2 * norm.sf(x)**2
v = integrate.quad(f, -12, 12)[0]
p(f"IR-8：Var(median_5)={v:.4f}，c_M={np.sqrt(1+v):.4f} vs {np.sqrt(1+np.pi/10):.4f}，比 {np.sqrt(1+np.pi/10)/np.sqrt(1+v):.5f}，5.573→{tt*np.sqrt(1+np.pi/10)/np.sqrt(1+v):.3f}")

# 2 ------------------------------------------------------------------
p("\n== 2. 符号门性质与 k_sat=t⁺ 的 S1 不漏检（随机 8-bit 截顶图，QF 用 routes_impl 黑盒） ==")
rng = np.random.default_rng(7)
H = W = 256
viol = 0; tot = 0; maxratio = 0; mismatch = 0
for k in range(20):
    G = np.clip(rng.uniform(150, 255, (H, W)) + rng.normal(0, 3, (H, W)), 0, 255).round()
    Itrue = G + rng.normal(0, 3, (H, W)) + (rng.random((H, W)) < 0.02) * rng.uniform(-150, 150, (H, W))
    I = np.clip(Itrue, 0, 255).round()
    sd = np.full((H, W), 3.0 * (1 + k % 3))
    af = np.sqrt(R.lcra_dir(I, G, sd, 1, True, "tested")); ab = np.sqrt(R.lcra_dir(G, I, sd, 1, True, "tested"))
    Df = np.array([I - roll(G, m, n) for m, n in OFF]); Db = np.array([roll(I, m, n) - G for m, n in OFF])
    sf = np.where((Df > 0).all(0), 1, np.where((Df < 0).all(0), -1, 0)); sb = np.where((Db > 0).all(0), 1, np.where((Db < 0).all(0), -1, 0))
    zp = np.maximum(af * (sf == 1), ab * (sb == 1)); zm = np.maximum(af * (sf == -1), ab * (sb == -1))
    # 复核人 max(0,·)² 形式（整数偏移）
    zp_alt = np.maximum(np.sqrt((np.maximum(0, Df) ** 2).min(0)), np.sqrt((np.maximum(0, Db) ** 2).min(0))) / sd
    zp_int = np.maximum(np.abs(Df).min(0) * (sf == 1), np.abs(Db).min(0) * (sb == 1)) / sd
    mismatch += np.sum(np.abs(zp_int - zp_alt) > 1e-9)
    Hp = (255 - G) / sd; Hm = (G - 0) / sd
    inn = np.zeros((H, W), bool); inn[3:-3, 3:-3] = True
    viol += np.sum(inn & ((zp > Hp + 1e-9) | (zm > Hm + 1e-9))); tot += inn.sum()
    maxratio = max(maxratio, np.max((zp / np.maximum(Hp, 1e-9))[inn & (Hp > 0)]))
p(f"整数偏移上 符号门形式 ≡ max(0,·)² 形式：不一致像素 {mismatch}")
p(f"z⁺ ≤ H⁺ 且 z⁻ ≤ H⁻（含 QF）：违反 {viol} / {tot}；max z⁺/H⁺ = {maxratio:.4f}  → k_sat = t⁺ 时 S1 剔除的像素不可能越限")
p("  注：上述性质要求 S1 与统计量用同一 σ_d(x)、且 k_sat ≤ 实际使用的 t⁺；若 t⁺ 用精确 N⁺（< |T_A|，t⁺ 变小）而 k_sat 仍按 |T_A| 算，"
  f"H⁺ ∈ [t⁺_exact, k_sat) 的像素会被 S1 丢掉。例：N⁺=0.5N 时 t⁺=5.451 < k_sat=5.573")

# 3 ------------------------------------------------------------------
p("\n== 3. 零假设近饱和 Monte Carlo（合成示意）：真实场景斜坡 μ = 200→280 DN（列方向），M=5 die，σ=3 DN，8-bit 截顶取整；"
  "G=die 中值，S=MAD×1.4826，σ_d 按 C3.1 pool3：max(√mean₃ₓ₃(S²),1)·c_M；按 v1.3 规则逐侧决定检验（tol_G 扫描），"
  "按 μ 分带统计每个检验侧在 t=3 的超限率（上界 2Φc(3)=2.70e−3）；μ ≤ 230 的带作无饱和对照 ==")
rng = np.random.default_rng(11)
H, W, M, sig = 300, 800, 5, 3.0
cM = np.sqrt(1 + np.pi / (2 * M))
mu = np.tile(np.linspace(200, 280, W), (H, 1))
bands = [(200, 230), (230, 245), (245, 252), (252, 258), (258, 265), (265, 281)]
T = 3.0
for tolG in (0, 3, 6):
    acc = {bd: [0, 0, 0, 0] for bd in bands}
    both = 0
    for rep in range(6):
        dies = np.clip(mu[None] + rng.normal(0, sig, (M, H, W)), 0, 255).round()
        G = np.median(dies, 0); S = 1.4826 * np.median(np.abs(dies - G), 0)
        I = np.clip(mu + rng.normal(0, sig, (H, W)), 0, 255).round()
        sd = np.maximum(np.sqrt(np.maximum(uniform_filter(S ** 2, 3, mode="reflect"), 0)), 1.0) * cM
        af = np.sqrt(R.lcra_dir(I, G, sd, 1, True, "tested")); ab = np.sqrt(R.lcra_dir(G, I, sd, 1, True, "tested"))
        Df = np.array([I - roll(G, m, n) for m, n in OFF]); Db = np.array([roll(I, m, n) - G for m, n in OFF])
        sf = np.where((Df > 0).all(0), 1, np.where((Df < 0).all(0), -1, 0)); sb = np.where((Db > 0).all(0), 1, np.where((Db < 0).all(0), -1, 0))
        zp = np.maximum(af * (sf == 1), ab * (sb == 1)); zm = np.maximum(af * (sf == -1), ab * (sb == -1))
        Gsat = G >= 255 - tolG
        win = maximum_filter(Gsat.astype(np.uint8), 5, mode="nearest") > 0
        bright_ok = ~win & ((255 - G) / sd >= tt)
        sd_pool = np.median(sd[~Gsat]) if (~Gsat).any() else np.nan
        zm2 = np.where(Gsat, zm * sd / sd_pool, zm)
        dark_ok = (G / sd >= tt)
        inn = np.zeros((H, W), bool); inn[3:-3, 3:-3] = True
        both += np.sum(inn & ~bright_ok & ~dark_ok)
        for lo, hi in bands:
            bm = inn & (mu >= lo) & (mu < hi)
            acc[(lo, hi)][0] += np.sum(bm & bright_ok); acc[(lo, hi)][1] += np.sum(bm & bright_ok & (zp > T))
            acc[(lo, hi)][2] += np.sum(bm & dark_ok); acc[(lo, hi)][3] += np.sum(bm & dark_ok & (zm2 > T))
    p(f"tol_G={tolG}:")
    for bd, (nb, fb, nd, fd) in acc.items():
        p(f"   μ∈[{bd[0]},{bd[1]}): 亮侧 N={nb:7d} 超限率={fb/max(nb,1):.2e} | 暗侧 N={nd:7d} 超限率={fd/max(nd,1):.2e}")

# 4 ------------------------------------------------------------------
p("\n== 4. 情形表穷举：分支 A 两侧都不检验时的状态码 ==")
codes = []
for g_hi_win, g_lo_win, Hp_low, Hm_low in itertools.product((0, 1), repeat=4):
    bright = not (g_hi_win or Hp_low); dark = not (g_lo_win or Hm_low)
    if not bright and not dark:
        codes.append((g_hi_win, g_lo_win, Hp_low, Hm_low))
p(f"(G 窗口有上限饱和, G 窗口有下限饱和, H⁺<k_sat, H⁻<k_sat) 使分支 A 两侧都不检验的组合：{codes}")
p(f"H⁺、H⁻ 同时 < k_sat 需要 (sat_hi−sat_lo)/σ_d < 2·k_sat，8-bit、k_sat=5.573 时 σ_d > {255/(2*tt):.1f} DN")
p("v1.3 状态码只有 brightSaturatedOnlyDarkValid / darkSaturatedOnlyBrightValid / unresolved（仅 S3 无池化值）等，上述组合在 13 情形表中无对应行")
