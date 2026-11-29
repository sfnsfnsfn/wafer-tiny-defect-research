#!/usr/bin/env python3
"""从 calc_04_v12.out.txt 第 6 节抽取 assessment v1.2 表 C5-3 的单元格【合成示意】。输出 calc_06_v12_summary.out.txt"""
t = open("calc_04_v12.out.txt").read().split("== 6.")[1]
res = {}
for blk in t.split("### S 模式 = ")[1:]:
    mode = blk.split("\n")[0].strip()
    for rb in blk.split("#### ")[1:]:
        name = rb.split("\n")[0].strip()
        for l in rb.split("\n"):
            if l.startswith("| ") and not l.startswith("| sigma"):
                c = [x.strip() for x in l.strip().strip("|").split("|")]
                res[(mode, name, int(c[0]), int(c[1]))] = c[2:]
COL = {"flat1": 0, "flat2": 1, "space1": 2, "space2": 3, "edge1": 4, "edge2": 5, "fp": 6}
g = lambda m, n, s, d, k: res[(m, n, s, d)][COL[k]]
out = open("calc_06_v12_summary.out.txt", "w")
out.write("| S 模式 | 统计量 | 平坦 1 px σ=2/4（δ=0） | 间隙 1 px σ=2（δ=1） | 平坦 2×2 σ=4，δ=0/2 | 间隙 2×2 σ=4（δ=1） | 边缘 1 px σ=2，δ=0/1/2/3 | FP（σ=4）δ=0/1/2/3 |\n|---|---|---|---|---|---|---|---|\n")
names = [n for (m, n, s, d) in res if m == "mad5" and s == 2 and d == 0]
for m in ["mad5", "pool3", "ideal"]:
    for n in names:
        row = [f"{g(m,n,2,0,'flat1')}/{g(m,n,4,0,'flat1')}", g(m,n,2,1,'space1'), f"{g(m,n,4,0,'flat2')}/{g(m,n,4,2,'flat2')}",
               g(m,n,4,1,'space2'), "/".join(g(m,n,2,d,'edge1') for d in range(4)), "/".join(g(m,n,4,d,'fp') for d in range(4))]
        out.write(f"| {m} | {n} | " + " | ".join(row) + " |\n")
out.close(); print(open("calc_06_v12_summary.out.txt").read())
