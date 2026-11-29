# 算法工程师 v1.2 复核：独立复算（不复用 calc_04/05 代码）。解析部分为[推断]，Monte Carlo 部分为[合成示意]。
import numpy as np
from scipy import stats, optimize
p=print
p("== 1. D1 并行分支门限 ==")
N=1e7
for a in (1.0,0.1):
    tA=stats.norm.isf((a/2)/(2*2*N))           # alpha_A=a/2, N_side=2N
    qB=stats.chi2.isf((a/2)/N,9)
    lam=optimize.brentq(lambda l: stats.ncx2.sf(qB,9,l)-0.5,1e-6,1e4)
    z1=stats.norm.isf(a/(2*N)); q1=stats.chi2.isf(a/N,9)
    lam1=optimize.brentq(lambda l: stats.ncx2.sf(q1,9,l)-0.5,1e-6,1e4)
    p(f"alpha={a}: t_A={tA:.3f}  q_B={qB:.2f}  sqrt(lam_B)={np.sqrt(lam):.3f}  "
      f"sigma_d<= A:{20/tA:.2f} B:{20/np.sqrt(lam):.2f} DN | 单分支: z={z1:.3f} q={q1:.2f} sigma_d<= {20/z1:.2f}/{20/np.sqrt(lam1):.2f}")
p("== 2. MF-5 Σw² 与 σ_d 高估 ==")
M=5; g=np.pi/(2*M); cM=np.sqrt(1+g)
def keys(t,a=-0.5):
    t=abs(t)
    return np.where(t<=1,(a+2)*t**3-(a+3)*t**2+1,np.where(t<2,a*t**3-5*a*t**2+8*a*t-4*a,0))
for fx,fy in [(0,0),(0.5,0),(0.25,0.25),(0.5,0.5)]:
    bl=((1-fx)**2+fx**2)*((1-fy)**2+fy**2)
    kx=keys(np.array([1+fx,fx,1-fx,2-fx])); ky=keys(np.array([1+fy,fy,1-fy,2-fy]))
    kk=(kx**2).sum()*(ky**2).sum()
    r=np.sqrt(1+g*bl)
    p(f"({fx},{fy}): bilinear Σw²={bl:.4f} σd/S={r:.4f} 高估={cM/r-1:.3%} 名义5.33→{5.3267*cM/r:.2f} | Keys Σw²={kk:.4f} minw={min(kx.min(),ky.min()):.4f}")
# Monte Carlo：S² 插值（权重 w）与 G 噪声（权重 w²）分开：直接模拟 die 堆栈在半像素处插值
rng=np.random.default_rng(777); n=400000
dies=rng.normal(0,1,(n,4,M))                     # 4 个源像素（2x2 双线性），各 M 个 die
Gs=np.median(dies,2)                              # 源像素 G
Gres=Gs.mean(1)                                    # (0.5,0.5) 双线性 = 4 点平均
I=rng.normal(0,1,n)
p(f"MC: Var(I-G_res)={np.var(I-Gres):.4f}  理论 1+g·0.25 = {1+g*0.25:.4f}（σ=1）")
p("== 3. S 下限：8-bit, M=5, σ=1 DN, 无下限，P(|z|>5.33) ==")
rng=np.random.default_rng(4242)
for sig in (1.0,2.0,4.0):
    n=1000000
    d=np.round(rng.normal(100,sig,(n,M))); G=np.median(d,1); S=1.4826*np.median(np.abs(d-G[:,None]),1)
    Ii=np.round(rng.normal(100,sig,n)); dd=Ii-G
    with np.errstate(divide="ignore",invalid="ignore"):
        z=dd/(S*cM)
    hit=np.where(S>0,np.abs(z)>5.33,dd!=0)
    zf=dd/(np.maximum(S,1/np.sqrt(12))*cM); zf1=dd/(np.maximum(S,1.0)*cM)
    p(f"σ={sig}: 无下限 {hit.mean():.3f}  max(S,Δ/√12) {(np.abs(zf)>5.33).mean():.3f}  max(S,1DN) {(np.abs(zf1)>5.33).mean():.2e}  P(S=0)={(S==0).mean():.3f}")
p("== 4. C6.1 N 例 ==")
H,W=2448,4096
for h in (2,5): p(f"h={h}: {(H-2*h)*(W-2*h):,}")
p(f"全图 {H*W:,}")
p("== 5. C6.2 算术例 ==")
for Gv,Iv in [(245,None),(230,250),(240,255)]:
    Hp=(255-Gv)/3; p(f"G={Gv}: H+={Hp:.2f}" + ("" if Iv is None else f", z={(Iv-Gv)/3:.2f}"))
