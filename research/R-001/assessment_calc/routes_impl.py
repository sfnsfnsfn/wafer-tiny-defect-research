"""R-001 S3 六条路线的示意实现（只用于合成示意算例，不是交付代码）。"""
import numpy as np
from scipy import stats
from scipy.ndimage import uniform_filter, shift as nd_shift
from scipy.special import logsumexp

N_TEST = 1e7                       # 全图检验数口径
Z_BONF = stats.norm.isf(1 / N_TEST / 2)   # 5.33

def _roll(a, dy, dx):
    """返回 b(y,x) = a(y+dy, x+dx)，边界反射。"""
    p = max(abs(dy), abs(dx))
    ap = np.pad(a, p, mode="reflect")
    H, W = a.shape
    return ap[p + dy:p + dy + H, p + dx:p + dx + W]

def _boxsum(a, k):
    return uniform_filter(a, size=k, mode="reflect") * (k * k)

def offsets(r):
    return [(dy, dx) for dy in range(-r, r + 1) for dx in range(-r, r + 1)]

# ---------------- 路线 0：锚点 Zontak & Cohen 2010 Algorithm 1（原判据） ----------------
def r0_anchor(I, G, patch=13, eps=0.04, search=7, scale=255.0):
    """W_i = exp(-rho^2/eps)，rho^2 为像素域 L2（灰度/255，无频率加权）；S_W = sum W_i。
    原判据：S_W < 1e-15 判缺陷。另返回 D(s)=||P^_s - P_s||^2（中心像素重建差，按 /255 归一）。"""
    logw = []
    recon_num = np.zeros_like(I); 
    for dy, dx in offsets(search):
        Gs = _roll(G, dy, dx)
        rho2 = _boxsum(((I - Gs) / scale) ** 2, patch)
        logw.append(-rho2 / eps)
    logw = np.array(logw)
    lsw = logsumexp(logw, axis=0)            # ln S_W
    wn = np.exp(logw - lsw)                   # 归一化权重
    Ihat = np.zeros_like(I)
    for w, (dy, dx) in zip(wn, offsets(search)):
        Ihat += w * _roll(G, dy, dx)
    flag = lsw < np.log(1e-15)
    return dict(lnSW=lsw, Ihat=Ihat, D=((Ihat - I) / scale) ** 2, flag=flag, logw=logw)

# ---------------- 路线 3：锚点 + Ehret 2019 NFA 门限（S 作尺度） ----------------
def r3_anchor_nfa(I, G, sd, patch=3, search=4, N=N_TEST):
    """标准化距离 Dj = sum_u ((I-G_shift)/sd)^2 ~ chi2_k（H0，匹配候选）。
    Ehret §3.4：h=sigma, sigma_d^2 = 2 sigma^2 => 权重 exp(-2 Dj)，tau = exp(-2 q)。
    判缺陷：logsumexp_j(-2 Dj) <= -2 q，q = chi2inv(1-1/N, k)。"""
    k = patch * patch
    q = stats.chi2.isf(1 / N, k)
    terms = []
    for dy, dx in offsets(search):
        e = (I - _roll(G, dy, dx)) / sd
        terms.append(-2 * _boxsum(e ** 2, patch))
    lse = logsumexp(np.array(terms), axis=0)
    return dict(lse=lse, thr=-2 * q, flag=lse <= -2 * q, Dmin=-np.max(terms, axis=0) / 2)

# ---------------- 路线 2：对称 LCRA（Theiler & Wohlberg 2012 式(2)(6)，QF 版式(7)-(10)） ----------------
def _interp_half(a, dy, dx, hy, hx):
    """a 在 (y+dy+hy, x+dx+hx) 处的线性插值值，hy/hx in {0, +-0.5}（式(8)(9)）。"""
    base = _roll(a, dy, dx)
    if hy != 0:
        return 0.5 * (base + _roll(a, dy + int(np.sign(hy)), dx))
    if hx != 0:
        return 0.5 * (base + _roll(a, dy, dx + int(np.sign(hx))))
    return base

def _min1d_quad(f0, fh, f1):
    """过 (0,f0),(0.5,fh),(1,f1) 的二次函数在 [0,0.5] 上的最小值。"""
    # f = a + b t + d t^2
    a = f0; d = 2 * (f1 - 2 * fh + f0); b = f1 - f0 - d
    cand = [np.full_like(f0, 0.0), np.full_like(f0, 0.5)]
    with np.errstate(divide="ignore", invalid="ignore"):
        tv = np.where(d > 0, -b / (2 * d), 0.0)
    tv = np.clip(tv, 0, 0.5)
    cand.append(tv)
    vals = [a + b * t + d * t * t for t in cand]
    return np.min(vals, axis=0) - a     # 返回相对 f0 的增量（<=0）

def _den(sdT, sdN, mode):
    """v1.2（MF-1）分母取法。sd 为 sigma_d = S'*c_M 口径。
    neighbor : v1.0/v1.1 示意实现，sigma_d(x+m)（邻居处，随搜索偏移变化）。
    tested   : v1.2 采用，sigma_d(x)（被测像素处，不随搜索偏移变化）。
    composite: 对照，sqrt(sigma_I(x)^2 + sigma_G(x+m)^2)，sigma_I = S'(x)，sigma_G = S'(x+m)*sqrt(pi/(2M))。"""
    if mode == "neighbor":
        return sdN
    if mode == "tested":
        return sdT
    if mode == "composite":
        return np.sqrt((sdT ** 2 + sdN ** 2 * (np.pi / 10)) / C_M2)
    raise ValueError(mode)

def lcra_dir(X, Y, sdY, r, qf=False, sd_mode="neighbor"):
    """A(x) = min_{|m|,|n|<=r} ((X(x)-Y(x+m))/den)^2；qf=True 时按式(7)-(10)做四象限二次拟合。
    den 由 sd_mode 决定（见 _den）。sd_mode="tested" 时分母为常数，线性插值下 z^2 对 alpha 为精确二次。"""
    offs = offsets(r)
    allA = []
    for i, (m, n) in enumerate(offs):
        A = ((X - _roll(Y, m, n)) / _den(sdY, _roll(sdY, m, n), sd_mode)) ** 2
        allA.append(A)
    allA = np.array(allA)
    idx = np.argmin(allA, axis=0)      # 并列时 argmin 取 offsets 顺序中第一个（确定性）
    best = np.take_along_axis(allA, idx[None], 0)[0]
    if not qf:
        return best
    out = best.copy()
    for i, (m, n) in enumerate(offs):
        sel = idx == i
        if not sel.any():
            continue
        f00 = allA[i]
        def Aat(hy, hx):
            Yi = _interp_half(Y, m, n, hy, hx); Si = _interp_half(sdY, m, n, hy, hx)
            return ((X - Yi) / _den(sdY, Si, sd_mode)) ** 2
        def Aint(mm, nn):
            return ((X - _roll(Y, mm, nn)) / _den(sdY, _roll(sdY, mm, nn), sd_mode)) ** 2
        quad_min = np.zeros_like(f00)
        for sy in (-1, 1):
            for sx in (-1, 1):
                gy = _min1d_quad(f00, Aat(0.5 * sy, 0), Aint(m + sy, n))
                gx = _min1d_quad(f00, Aat(0, 0.5 * sx), Aint(m, n + sx))
                quad_min = np.minimum(quad_min, gy + gx)
        out[sel] = np.maximum(f00[sel] + quad_min[sel], 0)
    return out

def r2_slcra(I, G, sd, r=1, qf=False, thr=Z_BONF, sd_mode="neighbor"):
    fwd = lcra_dir(I, G, sd, r, qf, sd_mode)          # 式(2)：I 像素对 G 窗口
    bwd = lcra_dir(G, I, sd, r, qf, sd_mode)          # 反向：G 像素对 I 窗口
    A = np.sqrt(np.maximum(fwd, bwd))        # 式(6) max-min
    return dict(A=A, fwd=np.sqrt(fwd), bwd=np.sqrt(bwd), flag=A > thr)

# ---------------- 路线 1：Maeda 2013 分层门限 + 自参考 ----------------
C_M2 = 1 + np.pi / 10   # 与 synth.C_M**2 一致（M=5）

def r1_maeda(I, G, dies, sd, n_bins=5, c=Z_BONF, L=2, srange=10, n=3, excl=2):
    """DIFF1 = |I-G|，门限 T1(cat) = c * sqrt(mean_{cat} sd^2)，类别 = G 亮度分位 x sd 分位（n_bins^2 类）。
    [示意替代] 原文门限为直方图裾位置、半值宽与 sqrt(V(cat)) 的线性和，系数由多元回归定，这里无数据可回归。
    自参考：在 G 上沿同行或同列（|offset|>excl，<=srange）找式(4) ds 最小的 L=2 个参照位置（7x7 窗口 n=3）；
    DIFF2 = min(|I(x)-I(x1)|, |I(x)-I(x2)|)；门限用 die 内比较像素间亮度变动：
    dies=None 时（本任务口径）用 sigma2^2 = (sd(x)^2+sd(x')^2)/c_M^2；给 dies 时用原文做法 1.4826*MAD_j(D_j(x)-D_j(x_l))；T2(cat) 同样分层。
    组合（p.329 §3.3）：取 DIFF1、DIFF2 中较小者，用其各自门限判定。"""
    H, W = I.shape
    # 类别
    gq = np.quantile(G, np.linspace(0, 1, n_bins + 1)[1:-1]); sq = np.quantile(sd, np.linspace(0, 1, n_bins + 1)[1:-1])
    cat = np.digitize(G, gq) * n_bins + np.digitize(sd, sq)
    def strat(sig2):
        T = np.zeros_like(sig2)
        for cc in np.unique(cat):
            s = cat == cc
            T[s] = c * np.sqrt(sig2[s].mean())
        return T
    DIFF1 = np.abs(I - G); T1 = strat(sd ** 2)
    # 自参考（学习在 G 上）
    cand = [(0, k) for k in range(-srange, srange + 1) if abs(k) > excl] + \
           [(k, 0) for k in range(-srange, srange + 1) if abs(k) > excl]
    ds = np.array([uniform_filter(np.abs(G - _roll(G, dy, dx)), size=2 * n + 1, mode="reflect") for dy, dx in cand])
    order = np.argsort(ds, axis=0)[:L]
    diffs = []; sig2s = []
    for l in range(L):
        Iref = np.zeros_like(I); s2 = np.zeros_like(I)
        for ci, (dy, dx) in enumerate(cand):
            sel = order[l] == ci
            if not sel.any():
                continue
            Iref[sel] = _roll(I, dy, dx)[sel]
            if dies is not None:      # 原文做法：由多 die 求比较像素间的亮度变动（本任务输入里没有 die 堆栈）
                dd = np.array([d - _roll(d, dy, dx) for d in dies])
                s2[sel] = (1.4826 * np.median(np.abs(dd - np.median(dd, 0)), 0))[sel] ** 2
            else:                     # [工程设想] 只有 I+G+S 时：Var(I(x)-I(x')) ~= S(x)^2 + S(x')^2（假设独立）
                s2[sel] = ((sd ** 2 + _roll(sd, dy, dx) ** 2) / C_M2)[sel]
        diffs.append(np.abs(I - Iref)); sig2s.append(s2)
    diffs = np.array(diffs); sig2s = np.array(sig2s)
    li = np.argmin(diffs, axis=0)
    DIFF2 = np.take_along_axis(diffs, li[None], 0)[0]
    sig2 = np.maximum(np.take_along_axis(sig2s, li[None], 0)[0], 1.0)
    T2 = strat(sig2)
    use2 = DIFF2 < DIFF1
    flag = np.where(use2, DIFF2 > T2, DIFF1 > T1)
    flag1 = DIFF1 > T1
    return dict(DIFF1=DIFF1, T1=T1, DIFF2=DIFF2, T2=T2, use2=use2, flag=flag, flag_strat_only=flag1, cat=cat)

# ---------------- 路线 4：z 图上的检验层 ----------------
def ring_mask(r_in=2, r_out=3):
    yy, xx = np.mgrid[-r_out:r_out + 1, -r_out:r_out + 1]
    rr = np.hypot(yy, xx)
    return ((rr >= r_in) & (rr <= r_out)).astype(float)

def _conv_mean(a, ker):
    from scipy.ndimage import correlate
    return correlate(a, ker / ker.sum(), mode="reflect")

def r4_z(I, G, sd, n_scales=2):
    z = (I - G) / sd
    bonf = np.abs(z) > Z_BONF
    ring = ring_mask()
    m2 = _conv_mean(z, ring); n2 = ring.sum()
    disc1 = np.zeros((3, 3)); disc1[1, :] = 1; disc1[:, 1] = 1     # 半径 1 圆盘（5 像素）
    m1b = _conv_mean(z, disc1)
    T = N_TEST * n_scales * 2
    thr = stats.norm.isf(1 / T)
    s1 = (z - m2) / np.sqrt(1 + 1 / n2)
    s2 = (m1b - m2) / np.sqrt(1 / 5 + 1 / n2)
    gm = (np.abs(s1) > thr) | (np.abs(s2) > thr)
    return dict(z=z, bonf=bonf, gm=gm, s1=s1, s2=s2, thr_gm=thr)

# ---------------- 路线 5a：US11688055B2 白化似然比 + 垂直罚分 ----------------
def r5a_lrt(I, G, sd, c=0.5):
    """u = 3x3 邻域的白化差分（K 取对角 sd^2，Gamma=diag(1/sd)）。
    G_linear/||Gamma s|| = s_hat . u；t = u - (s_hat.u) s_hat；score = s_hat.u - c ||t||（锥面判据，c=tan(alpha)，示意值）。
    核：中心单像素 + 4 个含中心的 2x2 方块；亮暗两极性。门限：Bonferroni N*10。"""
    z = (I - G) / sd
    H, W = z.shape
    U = np.array([_roll(z, dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)])   # 9 x H x W
    SD = np.array([_roll(sd, dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)])
    kers = []
    k = np.zeros(9); k[4] = 1; kers.append(k)
    for cy, cx in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        k = np.zeros((3, 3)); k[cy:cy + 2, cx:cx + 2] = 1; kers.append(k.ravel())
    best = np.full((H, W), -np.inf)
    for k in kers:
        gs = k[:, None, None] / SD                         # Gamma s
        sh = gs / np.sqrt((gs ** 2).sum(0))
        for sgn in (1, -1):
            par = (sgn * sh * U).sum(0)
            perp = np.sqrt(np.maximum((U ** 2).sum(0) - par ** 2, 0))
            best = np.maximum(best, par - c * perp)
    thr = stats.norm.isf(1 / (N_TEST * len(kers) * 2))
    return dict(score=best, thr=thr, flag=best > thr)

# ---------------- 路线 5b：US10043265B2 局部 Range 门限（单 G 退化：R1=R2=G） ----------------
def r5b_kla(I, G, L=5.0, win=33, box=7, minsig=10.0):
    sig = np.abs(I - G)                         # Table 1，R1=R2=G 时 sqrt(|T-R1||T-R2|) = |T-G|
    rng = np.abs(I - G)                         # Table 2，max(T,G,G)-min(T,G,G)
    s_w = _boxsum(rng, win); s2_w = _boxsum(rng ** 2, win)
    s_b = _boxsum(rng, box); s2_b = _boxsum(rng ** 2, box)
    n = win * win - box * box
    mu = (s_w - s_b) / n; var = np.maximum((s2_w - s2_b) / n - mu ** 2, 0)
    Th = mu + L * np.sqrt(var)                   # Table 3
    flag = (sig >= minsig) & (sig >= Th)
    return dict(sig=sig, Th=Th, flag=flag)
