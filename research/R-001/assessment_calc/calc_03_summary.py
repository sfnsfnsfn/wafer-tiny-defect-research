#!/usr/bin/env python3
"""从 calc_01_synthetic.json 抽取 assessment.md 用的紧凑表。【合成示意，不构成验证结论】"""
import json
r = json.load(open("calc_01_synthetic.json"))
def g(mode, name, s, d, site, z): return r["|".join(map(str, [mode, name, s, d, site, z]))]
names = sorted({k.split("|")[1] for k in r})
lines = []
for mode in ["mad5", "pool3", "ideal"]:
    lines.append(f"\n### S 模式 {mode}\n")
    lines.append("| 路线 | 检出 flat 1px σ=2/4/6 (δ=0) | 检出 flat 1px σ=2/4/6 (δ=2) | 检出 edge 1px σ=2 δ=0/1/2/3 | 检出 flat 2x2 σ=4 δ=0/2 | FP(σ=4) δ=0/1/2/3 |")
    lines.append("|---|---|---|---|---|---|")
    for n in names:
        key = "|".join([mode, n, "2", "0", "flat", "1"])
        if key not in r: continue
        a = "/".join(f"{g(mode,n,s,0,'flat',1)[0]:.2f}" for s in [2,4,6])
        b = "/".join(f"{g(mode,n,s,2,'flat',1)[0]:.2f}" for s in [2,4,6])
        c = "/".join(f"{g(mode,n,2,d,'edge',1)[0]:.2f}" for d in [0,1,2,3])
        e = "/".join(f"{g(mode,n,4,d,'flat',2)[0]:.2f}" for d in [0,2])
        f = "/".join(f"{g(mode,n,4,d,'flat',1)[1]:.1f}" for d in [0,1,2,3])
        lines.append(f"| {n} | {a} | {b} | {c} | {e} | {f} |")
open("calc_03_summary.out.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
