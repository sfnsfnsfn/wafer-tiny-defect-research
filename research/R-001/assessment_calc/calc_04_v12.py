#!/usr/bin/env python3
"""R-001 S3 assessment v1.2 补充计算（MF-1、MF-4、MF-5、S 下限）。
【合成示意】除解析式外，所有数字来自 synth.py 合成场景或 iid 高斯 Monte Carlo，不是实测，不构成验证结论。
用法：python3 calc_04_v12.py [trials]   输出：calc_04_v12.out.txt
"""
import sys, itertools
import numpy as np
from scipy import stats
from scipy.ndimage import uniform_filter
import synth, routes_impl as R

TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
N = 1e7
out = open("calc_04_v12.out.txt", "w")
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")

p("# calc_04_v12 输出【合成示意 / 解析计算，不构成验证结论】")

# ---------------------------------------------------------------- MF-5
p("\n== 1. MF-5 插值后 G 的噪声方差缩减因子 sum(w^2) ==")
def lin_w(f):  return np.array([1 - f, f])
def keys_w(f, a=-0.5):
    t = np.array([1 + f, f, 1 - f, 2 - f])
    w = np.where(t <= 1, (a + 2) * t**3 - (a + 3) * t**2 + 1,
                 np.where(t < 2, a * t**3 - 5 * a * t**2 + 8 * a * t - 4 * a, 0))
    return w
for name, fn in [("双线性", lin_w), ("Keys 三次 a=-0.5", keys_w)]:
    for f in [0, 0.25, 0.5]:
        w = fn(f); s1 = float((w**2).sum())
        p(f"{name}: 相位 f={f}: 1D sum w={w.sum():.3f}, sum w^2={s1:.4f}; 2D 同相位 (fx=fy=f) sum w^2={s1*s1:.4f}; min w={w.min():.4f}")
rng = np.random.default_rng(1)
z = rng.normal(0, 1, (2000, 2000))
for fx, fy in [(0.5, 0), (0.5, 0.5), (0.25, 0.25)]:
    zi = (1-fy)*((1-fx)*z[:-1,:-1] + fx*z[:-1,1:]) + fy*((1-fx)*z[1:,:-1] + fx*z[1:,1:])
    p(f"Monte Carlo 双线性 (fx,fy)=({fx},{fy}): Var(插值后)/Var = {zi.var():.4f}（解析 {((1-fx)**2+fx**2)*((1-fy)**2+fy**2):.4f}）")
p("sigma_d 换算修正（M=5，pi/(2M)=0.3142）：sigma_d^2 = S_I^2 + (pi/(2M)) * sum_i w_i^2 S_i^2；S 各处相等时 sigma_d/S = sqrt(1 + 0.3142*sum w^2)")
for sw in [1.0, 0.625, 0.5, 0.390625, 0.25]:
    p(f"  sum w^2={sw:.4f}: sigma_d/S = {np.sqrt(1+np.pi/10*sw):.4f}（v1.1 不修正为 {synth.C_M:.4f}，高估 {100*(synth.C_M/np.sqrt(1+np.pi/10*sw)-1):.1f}%）")

# ---------------------------------------------------------------- S 下限
p("\n== 2. S 下限：8-bit 整数 die 图下 S=0 的概率与纯噪声误报率（iid 高斯 Monte Carlo，合成示意）==")
p("z = (I-G)/(S_eff*c_M)，门限 5.33（名义单像素双侧 1e-7）。I、die 均为 round(100+N(0,sigma))。")
p("S_eff 方案：raw=不设下限；fq=max(S, 1/sqrt(12) DN)；f1=max(S,1 DN)；poolN=sqrt(N 个同分布像素 S^2 均值) 后再取 1/sqrt(12) 下限")
rng = np.random.default_rng(2)
n = 200000
for Md in [5, 7, 11]:
    cM = np.sqrt(1 + np.pi / (2 * Md))
    for sig in [0.5, 1, 2, 3, 4]:
        x = np.round(rng.normal(100, sig, (n, 9, Md)))           # 9 个相邻像素（同分布），用于池化
        G = np.median(x, 2); S = 1.4826 * np.median(np.abs(x - G[..., None]), 2)
        I = np.round(rng.normal(100, sig, (n, 9)))
        d = (I - G)[:, 0]; S0 = S[:, 0]
        res = {}
        with np.errstate(divide="ignore", invalid="ignore"):
            res["raw"] = np.mean(np.abs(d) / (S0 * cM) > 5.33)
        res["fq"] = np.mean(np.abs(d) / (np.maximum(S0, 1/np.sqrt(12)) * cM) > 5.33)
        res["f1"] = np.mean(np.abs(d) / (np.maximum(S0, 1.0) * cM) > 5.33)
        res["pool9"] = np.mean(np.abs(d) / (np.maximum(np.sqrt((S**2).mean(1)), 1/np.sqrt(12)) * cM) > 5.33)
        p(f"M={Md}, sigma={sig}: P(S=0)={np.mean(S0==0):.3f}, E[S]/sigma={S0.mean()/sig:.3f}, E[pool9]/sigma={np.sqrt((S**2).mean(1)).mean()/sig:.3f}; "
          + ", ".join(f"P(|z|>5.33|{k})={v:.2e}" for k, v in res.items()))
p("连续值对照（不量化，M=5）：")
for sig in [1, 2]:
    x = rng.normal(100, sig, (n, 9, 5)); G = np.median(x, 2); S = 1.4826 * np.median(np.abs(x - G[..., None]), 2)
    d = rng.normal(100, sig, n) - G[:, 0]
    p(f"  sigma={sig}: P(|z|>5.33|raw)={np.mean(np.abs(d)/(S[:,0]*synth.C_M)>5.33):.2e}, pool9={np.mean(np.abs(d)/(np.sqrt((S**2).mean(1))*synth.C_M)>5.33):.2e}")

# ---------------------------------------------------------------- 并行分支门限
p("\n== 3. MF-4/D1 并行分支的误报预算（alpha = 全图期望误报像素数，N = 有效检验数）==")
for alpha in [1.0, 0.1]:
    tA = stats.norm.isf(alpha / 2 / (4 * N))
    tA_naive = stats.norm.isf(alpha / 2 / (2 * N))
    q9 = stats.chi2.isf(alpha / 2 / N, 9); q9f = stats.chi2.isf(alpha / N, 9)
    p(f"alpha={alpha}: 分支 A（SLCRA r=1，对称，上界 E[FP]<=2*N*2*Phic(t)）t_A={tA:.3f}（若只按 N*2*Phic 计 {tA_naive:.3f}）；"
      f"分支 B（3x3 NFA，eps=alpha/2）q={q9:.2f}（单分支用满 alpha 时 {q9f:.2f}）；单分支 z 门限（用满 alpha，v1.1 口径）{stats.norm.isf(alpha/(2*N)):.3f}")
TA = stats.norm.isf(0.5 / (4 * N)); EPS_B = 0.5

# ---------------------------------------------------------------- MF-2 N 计数
p("\n== 4. MF-2 有效检验数示例（4096x2448 图，单一有效区，无内部无效区）==")
Hh, Ww = 4096, 2448
for name, h in [("R2 SLCRA r=1 / QF", 1 + 1), ("R3 3x3 ±4", 1 + 4), ("R3 13x13 ±4", 6 + 4), ("R0 13x13 ±7", 6 + 7), ("R4 盘-环 r_out=3", 3), ("R5b KLA win=33", 16)]:
    p(f"{name}: 边距 h={h}（含 QF 的 ±1 插值邻居 / patch 半径+搜索半径），N_valid=(H-2h)(W-2h)={(Hh-2*h)*(Ww-2*h):,}（全图 {Hh*Ww:,}）")

# ---------------------------------------------------------------- 合成场景
SIGMAS = [2, 4, 6]; DELTAS = [0, 1, 2, 3]; SITES = ["flat", "space", "edge"]; SIZES = [1, 2]
MODES = ["mad5", "pool3", "ideal"]
def sd_maps(sc, sigma, mode):
    if mode == "mad5":  return sc["Sp"] * synth.C_M
    if mode == "pool3": return np.maximum(np.sqrt(uniform_filter(sc["S"]**2, 3, mode="reflect")), 1.0) * synth.C_M
    return np.full_like(sc["I"], sigma * synth.C_M)
def branchA(I, G, sd, mode="tested"):
    return R.r2_slcra(I, G, sd, 1, qf=True, thr=TA, sd_mode=mode)["flag"]
def branchB(I, G, sd):
    return R.r3_anchor_nfa(I, G, sd, 3, 4, N=N / EPS_B)["flag"]     # q = chi2inv(1 - EPS_B/N, 9)
ROUTES = {}
for sm in ["neighbor", "tested", "composite"]:
    ROUTES[f"SLCRA_r1[{sm}]"] = (lambda sm: lambda I, G, sd: R.r2_slcra(I, G, sd, 1, sd_mode=sm)["flag"])(sm)
    ROUTES[f"QFSLCRA_r1[{sm}]"] = (lambda sm: lambda I, G, sd: R.r2_slcra(I, G, sd, 1, qf=True, sd_mode=sm)["flag"])(sm)
ROUTES["A_only(QF r1 tested, t_A)"] = branchA
ROUTES["B_only(3x3 NFA ±4, eps=0.5)"] = branchB
ROUTES["A∪B(并集)"] = lambda I, G, sd: branchA(I, G, sd) | branchB(I, G, sd)

def _job(args):
    sigma, delta, site, size, t = args
    seed = 1000 * sigma + 100 * delta + 10 * SITES.index(site) + size + 100000 * t   # 与 calc_01 相同种子
    sc = synth.make_scene(sigma, delta, site, size, seed)
    o = {}
    for mode in MODES:
        sd = sd_maps(sc, sigma, mode)
        for name, fn in ROUTES.items():
            o[(mode, name)] = synth.score(fn(sc["I"], sc["G"], sd), sc["mask"], fn(sc["I0"], sc["G"], sd))
    return (sigma, delta, site, size), o

def trace():
    p("\n== 5. MF-1 trace：calc_02 同一场景（sigma=2, delta=2, seed=20261129），三种分母取法下的 SLCRA / QF-SLCRA 统计量 ==")
    for site in ["flat", "edge"]:
        sc = synth.make_scene(2, 2, site, 1, 20261129)
        r, c = np.argwhere(sc["mask"])[0]
        sd = sc["Sp"] * synth.C_M
        p(f"[{site}] 缺陷像素 (行{r},列{c})：I-G={sc['I'][r,c]-sc['G'][r,c]:.2f}, sigma_d(x)={sd[r,c]:.2f}, 3x3 邻居 sigma_d 范围 [{sd[r-1:r+2,c-1:c+2].min():.2f}, {sd[r-1:r+2,c-1:c+2].max():.2f}]")
        for sm in ["neighbor", "tested", "composite"]:
            for qf in (False, True):
                o = R.r2_slcra(sc["I"], sc["G"], sd, 1, qf=qf, sd_mode=sm)
                ot = R.r2_slcra(sc["I0"], sc["G"], sd, 1, qf=qf, sd_mode=sm)
                p(f"   {'QF-' if qf else ''}SLCRA r=1 [{sm}]: fwd={o['fwd'][r,c]:.2f}, bwd={o['bwd'][r,c]:.2f}, A={o['A'][r,c]:.2f}（孪生 {ot['A'][r,c]:.2f}）；"
                  f"A>5.33:{'是' if o['A'][r,c]>5.33 else '否'}，A>t_A={TA:.2f}:{'是' if o['A'][r,c]>TA else '否'}；内部误报像素（门限 5.33）={int((o['flag'] & synth.interior() & ~sc['mask']).sum())}")

if __name__ == "__main__":
    trace()
    from multiprocessing import Pool
    jobs = list(itertools.product(SIGMAS, DELTAS, SITES, SIZES, range(TRIALS)))
    acc = {}
    with Pool(8) as pool:
        for cfg, o in pool.imap_unordered(_job, jobs, chunksize=8):
            for k, (d, f) in o.items():
                acc.setdefault(k + cfg, []).append((d, f))
    res = {k: (np.mean([a for a, _ in v]), np.mean([b for _, b in v]), len(v)) for k, v in acc.items()}
    p(f"\n== 6. 合成场景统计（trials={TRIALS}，同 calc_01 口径：净检出率；FP=flat/1px 场景内部 1024 px 的误报像素均值）==")
    for mode in MODES:
        p(f"\n### S 模式 = {mode}")
        for name in ROUTES:
            p(f"\n#### {name}\n\n| sigma | delta | " + " | ".join(f"{s}/{z}px" for s in SITES for z in SIZES) + " | FP |")
            p("|---|---|" + "---|" * 7)
            for sigma in SIGMAS:
                for delta in DELTAS:
                    cells = [f"{res[(mode, name, sigma, delta, s, z)][0]:.2f}" for s in SITES for z in SIZES]
                    p(f"| {sigma} | {delta} | " + " | ".join(cells) + f" | {res[(mode, name, sigma, delta, 'flat', 1)][1]:.1f} |")
    out.close()
