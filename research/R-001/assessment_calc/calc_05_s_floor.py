#!/usr/bin/env python3
"""R-001 S3 v1.2：S 池化尺寸 n 与纯噪声尾部概率（M=5，连续值 / 8-bit 整数），iid 高斯 Monte Carlo。
【合成示意】不是实测，不构成验证结论。Monte Carlo 次数 6e4–2e5，分辨不了 1e-7 量级，只看 P(|z|>4) 相对高斯值 6.3e-5 的倍数。
S_pool = sqrt(n 个同分布像素 S^2 的均值)，再取 1/sqrt(12) DN 下限；z = |I-G| / (S_pool * c_M)。
输出：calc_05_s_floor.out.txt
"""
import numpy as np, sys
import numpy as np
rng = np.random.default_rng(3)
out = open("calc_05_s_floor.out.txt", "w")
rng=np.random.default_rng(3)
for quant in [False, True]:
  for sig in [1,2,4]:
    for n in [1,9,25,49,100]:
        nrep=200000 if n<=25 else 60000
        x=rng.normal(100,sig,(nrep,n,5)); 
        I=rng.normal(100,sig,nrep)
        if quant: x=np.round(x); I=np.round(I)
        G=np.median(x,2); S=1.4826*np.median(np.abs(x-G[...,None]),2)
        Sp=np.sqrt((S**2).mean(1)); d=I-G[:,0]; cM=np.sqrt(1+np.pi/10)
        z=np.abs(d)/(np.maximum(Sp,1/np.sqrt(12))*cM)
        out.write(f"quant={quant} sigma={sig} n={n}: E[Sp]/sig={Sp.mean()/sig:.3f} sd(Sp)/sig={Sp.std()/sig:.3f} P(|z|>5.33)={np.mean(z>5.33):.1e} P(|z|>4)={np.mean(z>4):.1e} (gauss 6.3e-5)\n")
