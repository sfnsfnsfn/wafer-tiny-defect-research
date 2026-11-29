"""R-001 S3 合成示意场景（不是实测数据，不构成验证结论）。

场景：48x48，8-bit 量级 DN。
- 左侧 (列 0-31) 竖线：线宽 6 px、节距 16 px；行 34-39 一条横条贯穿全图；右上角 (列>=32, 行<34) 为平坦区。
- 背景 60 DN，图案 160 DN；边缘用高斯 PSF（sigma_psf=1.0 px，示意值，非实测）模糊，
  最大梯度约 100/(sqrt(2pi)*1.0) = 39.9 DN/px。
- 多 die：M=5 个 die，各自独立高斯噪声 sigma，水平随机错位 U(-die_jit, die_jit) px。
- G = 5 个 die 的逐像素中值（Maeda 式(1) 的做法；KB/RV 说现场 G 为 MAD 剔除后均值，此处为示意）。
- S = 1.4826 * median_j |D_j - G|（MAD x 1.4826），再取下限 S' = max(S, s_floor)。
- I = 图案水平平移 delta px（残余错位）+ 独立噪声 sigma + 缺陷（加性 +20 DN，1 px 或 2x2，不经 PSF）。
- 噪声 sigma_d 换算：Var(I-G) ~= sigma^2 (1 + pi/(2M))（中值的渐近方差），c_M = sqrt(1+pi/(2M))。
"""
import numpy as np
from scipy.special import erf

H = W = 48
BG, FG = 60.0, 160.0
PSF = 1.0
M = 5
C_M = np.sqrt(1 + np.pi / (2 * M))

def _band(u, a, b, s=PSF):
    k = np.sqrt(2) * s
    return 0.5 * (erf((u - a) / k) - erf((u - b) / k))

def clean(dx=0.0, dy=0.0):
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    x = xx - dx; y = yy - dy
    v = np.zeros_like(x)
    for a in [2, 18]:                       # 线 [2,8) 与 [18,24)；第三条 [34,40) 会进平坦区，不放
        v += _band(x + 0.5, a, a + 6)
    # 竖线只在 x<32、y<34 区域存在（线端在 y=34 处与横条相接）
    v *= 0.5 * (1 - erf((y + 0.5 - 34) / (np.sqrt(2) * PSF)))
    hbar = _band(y + 0.5, 34, 40)
    m = np.clip(v + hbar - v * hbar, 0, 1)
    return BG + (FG - BG) * m

# 缺陷位置（行, 列），列坐标为 clean 图案坐标；I 平移 delta 后缺陷列 = 列 + round(delta)，保证缺陷相对图案的位置不随 delta 改变
DEFECT_SITES = {
    "flat":  (12, 36),   # 平坦区（最近的图案边缘在 x=24）
    "space": (12, 13),   # 两线之间的间隙中部（距两侧边缘 5 px）
    "edge":  (12, 8),    # 线右边缘外第一个像素（I 中）
}

def make_scene(sigma, delta, site, size, seed, die_jit=0.5, s_floor=1.0, amp=20.0):
    rng = np.random.default_rng(seed)
    dies = []
    for j in range(M):
        t = rng.uniform(-die_jit, die_jit)
        dies.append(clean(dx=t) + rng.normal(0, sigma, (H, W)))
    dies = np.array(dies)
    G = np.median(dies, axis=0)
    S = 1.4826 * np.median(np.abs(dies - G), axis=0)
    Sp = np.maximum(S, s_floor)
    I = clean(dx=delta) + rng.normal(0, sigma, (H, W))
    mask = np.zeros((H, W), bool)
    if site is not None:
        r, c = DEFECT_SITES[site]
        c = c + int(round(delta))
        mask[r:r + size, c:c + size] = True
    I0 = I.copy()                 # 无缺陷孪生图（同一噪声实现）
    I = I + amp * mask
    return dict(I=I, I0=I0, G=G, S=S, Sp=Sp, dies=dies, mask=mask, clean_I=clean(dx=delta), clean_G=clean())

MARGIN = 8
def interior():
    m = np.zeros((H, W), bool); m[MARGIN:H - MARGIN, MARGIN:W - MARGIN] = True
    return m

def score(flag, mask, flag_twin=None):
    """返回 (缺陷是否被检出, 误报像素数)。误报 = 内部区域、缺陷 1 px 膨胀之外的标记像素。"""
    from scipy.ndimage import binary_dilation
    inn = interior()
    det = bool((flag & mask).any()) if mask.any() else None
    if flag_twin is not None and mask.any():
        # 净检出：缺陷像素被标记，且同一像素在无缺陷孪生图中未被标记（排除"本来就因错位被标记"的情况）
        det = bool((flag & mask & ~flag_twin).any())
    guard = binary_dilation(mask, iterations=1) if mask.any() else mask
    fp = int((flag & inn & ~guard).sum())
    return det, fp
