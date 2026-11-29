#!/usr/bin/env python3
"""R-001 S3 合成示意算例：六条路线在 48x48 合成场景上的检出/误报统计。
【合成示意】数据由 synth.py 生成，不是实测，不构成验证结论。
用法：python3 calc_01_synthetic.py [trials]
输出：calc_01_synthetic.out.txt（markdown 表）、calc_01_synthetic.json
"""
import sys, json, itertools
import numpy as np
import synth, routes_impl as R

TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
SIGMAS = [2, 4, 6]
DELTAS = [0, 1, 2, 3]
SITES = ["flat", "space", "edge"]
SIZES = [1, 2]

MODES = ["mad5", "pool3", "ideal"]
def sd_maps(sc, sigma, mode):
    from scipy.ndimage import uniform_filter
    if mode == "mad5":    # S'=max(MAD5*1.4826, 1 DN)，乘 c_M 换成 I-G 的尺度
        return sc["Sp"] * synth.C_M
    if mode == "pool3":   # [工程设想] S' 的 3x3 均方根池化（降低 M=5 时 MAD 的估计方差），再取 1 DN 下限
        return np.maximum(np.sqrt(uniform_filter(sc["S"] ** 2, 3, mode="reflect")), 1.0) * synth.C_M
    if mode == "ideal":   # 理想对照：噪声尺度已知、无偏、且不含错位贡献
        return np.full_like(sc["I"], sigma * synth.C_M)
    raise ValueError

ROUTES = {
    "R0_anchor_orig(13x13,eps=0.04,±7)": lambda sc, sd: R.r0_anchor(sc["I"], sc["G"], 13, 0.04, 7)["flag"],
    "R1_maeda_strat_only": lambda sc, sd: R.r1_maeda(sc["I"], sc["G"], None, sd)["flag_strat_only"],
    "R1_maeda_combined": lambda sc, sd: R.r1_maeda(sc["I"], sc["G"], None, sd)["flag"],
    "R2_SLCRA_r1": lambda sc, sd: R.r2_slcra(sc["I"], sc["G"], sd, 1)["flag"],
    "R2_SLCRA_r3": lambda sc, sd: R.r2_slcra(sc["I"], sc["G"], sd, 3)["flag"],
    "R2_QFSLCRA_r1": lambda sc, sd: R.r2_slcra(sc["I"], sc["G"], sd, 1, qf=True)["flag"],
    "R3_nfa_1x1_±4": lambda sc, sd: R.r3_anchor_nfa(sc["I"], sc["G"], sd, 1, 4)["flag"],
    "R3_nfa_3x3_±4": lambda sc, sd: R.r3_anchor_nfa(sc["I"], sc["G"], sd, 3, 4)["flag"],
    "R3_nfa_13x13_±4": lambda sc, sd: R.r3_anchor_nfa(sc["I"], sc["G"], sd, 13, 4)["flag"],
    "R4_z_bonf": lambda sc, sd: R.r4_z(sc["I"], sc["G"], sd)["bonf"],
    "R4_z_disc_ring": lambda sc, sd: R.r4_z(sc["I"], sc["G"], sd)["gm"],
    "R5a_lrt_c0.5": lambda sc, sd: R.r5a_lrt(sc["I"], sc["G"], sd, 0.5)["flag"],
    "R5b_kla_L5": lambda sc, sd: R.r5b_kla(sc["I"], sc["G"])["flag"],
}

def _job(args):
    sigma, delta, site, size, t = args
    seed = 1000 * sigma + 100 * delta + 10 * SITES.index(site) + size + 100000 * t
    sc = synth.make_scene(sigma, delta, site, size, seed)
    out = {}
    for mode in MODES:
        sd = sd_maps(sc, sigma, mode)
        for name, fn in ROUTES.items():
            if name.startswith("R0") and (mode != "mad5" or t >= R0_TRIALS):
                continue   # 原参数锚点不用 S，只算一次；且只跑少量试验
            tw = dict(sc); tw["I"] = sc["I0"]
            out[(mode, name)] = synth.score(fn(sc, sd), sc["mask"], fn(tw, sd))
    return (sigma, delta, site, size), out

R0_TRIALS = 5

def run_all():
    from multiprocessing import Pool
    jobs = list(itertools.product(SIGMAS, DELTAS, SITES, SIZES, range(TRIALS)))
    acc = {}
    with Pool(8) as pool:
        for cfg, out in pool.imap_unordered(_job, jobs, chunksize=8):
            for (mode, name), (d, f) in out.items():
                acc.setdefault((mode, name) + cfg, []).append((d, f))
    return {k: (float(np.mean([a for a, _ in v])), float(np.mean([b for _, b in v])), len(v)) for k, v in acc.items()}

def table(res, f):
    for mode in MODES:
        f.write(f"\n### S 模式 = {mode}\n\n")
        for name in ROUTES:
            if name.startswith("R0") and mode != "mad5":
                continue
            n = res[(mode, name, SIGMAS[0], DELTAS[0], SITES[0], SIZES[0])][2]
            f.write(f"\n#### {name}（每格试验数 {n}）\n\n| sigma | delta | " + " | ".join(f"{s}/{z}px" for s in SITES for z in SIZES) + " | FP均值（无缺陷区，flat/1px 场景） |\n")
            f.write("|---|---|" + "---|" * (len(SITES) * len(SIZES) + 1) + "\n")
            for sigma in SIGMAS:
                for delta in DELTAS:
                    cells = [f"{res[(mode, name, sigma, delta, s, z)][0]:.2f}" for s in SITES for z in SIZES]
                    fp = res[(mode, name, sigma, delta, 'flat', 1)][1]
                    f.write(f"| {sigma} | {delta} | " + " | ".join(cells) + f" | {fp:.1f} |\n")

if __name__ == "__main__":
    res = run_all()
    with open("calc_01_synthetic.out.txt", "w") as f:
        f.write("# calc_01_synthetic 输出【合成示意，不构成验证结论】\n")
        f.write(f"trials={TRIALS}（R0 为 {R0_TRIALS}）。单元格 = 净检出率（缺陷像素至少一个被标记、且该像素在同噪声的无缺陷孪生图中未被标记的试验比例）。"
                "FP = 32x32 内部区域（1024 px）中缺陷 1 px 膨胀之外被标记的像素数，取 flat/1px 场景的试验平均。\n")
        table(res, f)
    json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open("calc_01_synthetic.json", "w"), ensure_ascii=False)
    print("done", len(res))
