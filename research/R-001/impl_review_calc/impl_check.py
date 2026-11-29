# 算法工程师独立复核：C1 解析数、C3 Monte Carlo（不同种子）、8-bit 量化下 MAD=0 概率
import numpy as np
from scipy import stats
print("== C1 ==")
for eps,m in [(0.04,81**2),(0.03,151**2)]:
    print(eps, "w=%.3f"%np.exp(-(20/255)**2/eps), "eq20=%.1f"%(np.sqrt(eps)*255),
          "nec=%.1f"%(np.sqrt(eps*np.log(1e15))*255), "suf=%.1f"%(np.sqrt(eps*(np.log(1e15)+np.log(m)))*255))
print("z_bonf", stats.norm.isf(0.5e-7))
print("== C3 (seed 12345, 1e6) ==")
rng=np.random.default_rng(12345)
for M in [5,7,11,21]:
    x=rng.normal(0,1,(1000000,M)); med=np.median(x,1)
    S=1.4826*np.median(np.abs(x-med[:,None]),1)
    d=rng.normal(0,1,1000000)-med
    z=d/np.maximum(S,1e-12)/np.sqrt(1+np.pi/(2*M))
    print(M,"E[S]=%.3f P(S<.5)=%.3f P(|z|>5.33)=%.4f"%(S.mean(),(S<.5).mean(),(np.abs(z)>5.33).mean()))
print("== 8-bit 量化：整数 DN 下 M=5 的 MAD=0 概率与 E[S] ==")
for sig in [0.5,1,2,3,4]:
    x=np.round(rng.normal(100,sig,(400000,5))); med=np.median(x,1)
    S=1.4826*np.median(np.abs(x-med[:,None]),1)
    print("sigma=%.1f DN: P(S=0)=%.3f  E[S]/sig=%.3f  P(S<1DN)=%.3f"%(sig,(S==0).mean(),S.mean()/sig,(S<1).mean()))
