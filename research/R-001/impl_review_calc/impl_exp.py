# 算法工程师复核用小实验【合成示意】，不是实测，不构成验证结论
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assessment_calc"))
import numpy as np, synth, routes_impl as R
from scipy.ndimage import uniform_filter
def sdp(sc): return np.maximum(np.sqrt(uniform_filter(sc["S"]**2,3,mode="reflect")),1.0)*synth.C_M
print("== (a) Maeda 组合方式：自参考排除区 excl 对 3x3/4x4 缺陷的影响（平坦区, sigma=2, delta=0, pool3, 30 次）==")
for size in (1,2,3,4):
    for excl in (2,4,6):
        det=0; usd=0
        for s in range(30):
            sc=synth.make_scene(2.0,0,"flat",size,1000+s); sd=sdp(sc)
            o=R.r1_maeda(sc["I"],sc["G"],None,sd,excl=excl); o0=R.r1_maeda(sc["I0"],sc["G"],None,sd,excl=excl)
            m=sc["mask"]; det+=bool((o["flag"]&m&~o0["flag"]).any())
            usd+= (o["DIFF2"][m]<3).mean()
        print(f"size={size} excl={excl}: 净检出 {det/30:.2f}, 缺陷像素中 DIFF2<3DN 的比例 {usd/30:.2f}")
print("== (b) 边界带 vs 内部 的误报密度（每像素），无缺陷，sigma=2, delta=2, pool3, 30 次 ==")
inn=synth.interior()
for name,f in [("R3 NFA 3x3 ±4",lambda sc,sd:R.r3_anchor_nfa(sc["I"],sc["G"],sd,3,4)["flag"]),
               ("R4 Bonferroni",lambda sc,sd:R.r4_z(sc["I"],sc["G"],sd)["bonf"]),
               ("R2 QFSLCRA r=1",lambda sc,sd:R.r2_slcra(sc["I"],sc["G"],sd,1,True)["flag"])]:
    fb=fi=0
    for s in range(30):
        sc=synth.make_scene(2.0,2,None,1,2000+s); fl=f(sc,sdp(sc))
        fb+=fl[~inn].mean(); fi+=fl[inn].mean()
    print(f"{name}: 边界带(宽8px) {fb/30:.4f} /px, 内部 {fi/30:.4f} /px")
