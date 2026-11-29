"""R-001 S3 assessment v1.3：MF-6（C6.2 饱和规则与分支 A 单侧统计量）的计算。

【合成示意】第 2、3 节用 iid 高斯 Monte Carlo 和 synth.py 合成场景，第 4 节的像素值是示意数字，
都不是实测数据，不构成验证结论。第 1 节是解析门限。不重跑 calc_00–calc_06 的任何算例。

1. 分支 A 单侧门限：每侧预算 α/4，t± = Φc⁻¹(α/(8·N±))；两侧都可观察时与 v1.2 的 t_A 相同。
2. 纯噪声 Monte Carlo：单侧统计量的逐像素超限率 ≤ 2Φc(t)（上界核对，取低门限以便观察）。
3. 合成场景：v1.3 单侧（v1.2 的 QF 幅度加符号门）与 v1.2 的 QF 双侧 √A 对照（pool3，tested 分母，t = 5.573）。
4. MF-6 算例：G=150、亮颗粒 +120 DN、I 截到 255，按 v1.2 与 v1.3 规则各走一遍；另附暗侧对称例与 S1/S3 例。
"""
import sys
import numpy as np
from scipy.stats import norm, chi2
from scipy.special import logsumexp

sys.path.insert(0, ".")
import synth
import routes_impl as R

def p(*a):
    print(*a, flush=True)

Phic_inv = lambda q: norm.isf(q)

# ---------------- 1 ----------------
p("== 1. 分支 A 单侧门限（每侧预算 α/4；t± = Φc⁻¹(α/(8·N±))） ==")
N = 1e7
for alpha in (1.0, 0.1):
    tA_v12 = Phic_inv((alpha / 2) / (2 * 2 * N))            # v1.2：Φc⁻¹(α_A/(2·N_side))，N_side = 2N
    t_both = Phic_inv(alpha / (8 * N))
    p(f"α={alpha}: v1.2 t_A={tA_v12:.3f}；两侧都可观察 t+=t-={t_both:.3f}（相同）")
    for frac in (0.9, 0.5, 0.1):
        p(f"    亮侧只有 {frac:.0%} 像素可观察（N+={frac*N:.0e}）：t+={Phic_inv(alpha/(8*frac*N)):.3f}，t-={t_both:.3f}；"
          f"总预算上界 = α/4·(1+1) = {alpha/2:g}（每侧 ≤ α/4）")
    p(f"    全图只有一侧可观察：该侧 t={t_both:.3f}，预算 α/4={alpha/4:g} ≤ α/2；"
      f"若把 α/2 全给这一侧（合并预算方案，备选）：t={Phic_inv(alpha/(4*N)):.3f}")
    # 合并预算方案：单一门限 t = Φc⁻¹(α/(4·N_side))，N_side = N+ + N-
    p(f"    合并预算方案（备选，单一门限）：N_side=2N 时 t={Phic_inv(alpha/(4*2*N)):.3f}；N_side=1.5N 时 t={Phic_inv(alpha/(4*1.5*N)):.3f}")
    # 检出所需 σ_d（20 DN，约 50%）
    p(f"    20 DN 单像素约 50% 检出所需 σ_d ≤ 20/t = {20/t_both:.2f} DN（与 v1.2 相同）")
    q = chi2.isf((alpha / 2) / N, 9)
    p(f"    对照：分支 B q_B={q:.2f}（不变）")

# ---------------- 2 ----------------
p("\n== 2. 纯噪声 Monte Carlo：v1.3 单侧统计量超限率 vs 上界 2Φc(t)（iid 高斯，δ=0，r=1，QF，σ_d 已知） ==")
rng = np.random.default_rng(20261130)
H = W = 1024
I = rng.normal(size=(H, W)); G = rng.normal(size=(H, W)) * np.sqrt(np.pi / 10)   # Var(I-G) = c_M²
sd = np.full((H, W), synth.C_M)
def sign_gate(X, Y, r=1):
    """s(x) = +1：X(x) − Y(x+m) > 0 对窗口内全部 9 个整数偏移成立；−1：全部 < 0；0：符号混合。"""
    D = np.array([(X - R._roll(Y, m, n)) for (m, n) in R.offsets(r)])
    return np.where((D > 0).all(0), 1, np.where((D < 0).all(0), -1, 0))

def one_sided(I, G, sd, r=1, qf=True):
    """v1.3 分支 A 单侧统计量。幅度沿用 v1.2 的 QF √A_f、√A_b（tested 分母），符号门：
    前向 s_f 取 I(x) − G(x+m) 的符号，反向 s_b 取 I(x+m) − G(x) 的符号（正 = I 偏亮）。
    bright = max(√A_f·[s_f=+1], √A_b·[s_b=+1])，dark = max(√A_f·[s_f=−1], √A_b·[s_b=−1])。"""
    af = np.sqrt(R.lcra_dir(I, G, sd, r, qf, "tested"))
    ab = np.sqrt(R.lcra_dir(G, I, sd, r, qf, "tested"))
    sf = sign_gate(I, G, r)
    sb = -sign_gate(G, I, r)          # G(x) − I(x+m) < 0 全成立 ⇔ I 偏亮
    bright = np.maximum(np.where(sf == 1, af, 0), np.where(sb == 1, ab, 0))
    dark = np.maximum(np.where(sf == -1, af, 0), np.where(sb == -1, ab, 0))
    return bright, dark

b, d = one_sided(I, G, sd)
inn = np.zeros((H, W), bool); inn[2:-2, 2:-2] = True
for t in (2.5, 3.0, 3.5):
    p(f"t={t}: P(bright>t)={np.mean(b[inn]>t):.2e}，P(dark>t)={np.mean(d[inn]>t):.2e}，上界 2Φc(t)={2*norm.sf(t):.2e}")

# ---------------- 3 ----------------
p("\n== 3. 合成场景：v1.3 单侧（QF 幅度 + 符号门）与 v1.2 QF 双侧 √A 对照（pool3，tested，t=5.573；平坦 1 px +20 DN，每格 10 个种子） ==")
T = Phic_inv(1.0 / (8 * N))
from scipy.ndimage import uniform_filter
def sd_pool3(sc):
    return np.maximum(np.sqrt(uniform_filter(sc["S"] ** 2, 3, mode="reflect")), 1.0) * synth.C_M
inn48 = synth.interior()
tot = dict(f12=0, f13=0, only13=0, fp12=0, fp13=0, det12=0, det13=0)
for sigma in (2, 4):
    for delta in (0, 1, 2, 3):
        c = dict(f12=0, f13=0, only13=0, fp12=0, fp13=0, det12=0, det13=0)
        for s_ in range(10):
            sc = synth.make_scene(sigma, delta, "flat", 1, 7000 + 100 * sigma + 10 * delta + s_)
            sdm = sd_pool3(sc)
            fa = R.r2_slcra(sc["I"], sc["G"], sdm, 1, qf=True, thr=T, sd_mode="tested")["flag"]
            bb, dd = one_sided(sc["I"], sc["G"], sdm)
            fb = (bb > T) | (dd > T)
            c["f12"] += int((fa & inn48).sum()); c["f13"] += int((fb & inn48).sum())
            c["only13"] += int((fb & ~fa & inn48).sum())
            d12, fp12 = synth.score(fa, sc["mask"]); d13, fp13 = synth.score(fb, sc["mask"])
            c["fp12"] += fp12; c["fp13"] += fp13; c["det12"] += d12; c["det13"] += d13
        p(f"σ={sigma} δ={delta}: 内部标记总数 v1.2 {c['f12']} / v1.3 {c['f13']}（仅 v1.3 标记 {c['only13']}）；"
          f"FP 每幅 v1.2 {c['fp12']/10:.1f} / v1.3 {c['fp13']/10:.1f}；缺陷像素检出 v1.2 {c['det12']}/10，v1.3 {c['det13']}/10")
        for k in tot: tot[k] += c[k]
p(f"合计: {tot}")

# ---------------- 4 ----------------
p("\n== 4. MF-6 算例（示意数字：8-bit，sat_hi=255，sat_lo=0，σ_d=3 DN，k_sat=t=5.573，tol_G=0；噪声取 0，只为说明规则） ==")
SAT_HI, SAT_LO, SD, KSAT = 255.0, 0.0, 3.0, T
def case(name, Gc, true_I_center, Gbg=None):
    Gbg = Gc if Gbg is None else Gbg
    Gw = np.full((5, 5), Gbg); Gw[2, 2] = Gc
    Iw_true = Gw.copy(); Iw_true[2, 2] = true_I_center
    Iw = np.clip(Iw_true, SAT_LO, SAT_HI)
    Isat = (Iw >= SAT_HI) | (Iw <= SAT_LO)
    Gsat_hi = Gw >= SAT_HI; Gsat_lo = Gw <= SAT_LO
    win = (slice(1, 4), slice(1, 4))
    # ---- v1.2 规则：S5 比较对任一值饱和即剔除；中心 ±1 候选有剔除 → 不可观察
    pair_sat_fwd = Isat[2, 2] | ((Gw[win] >= SAT_HI) | (Gw[win] <= SAT_LO)).any()
    v12 = "不可观察（S5 剔除中心候选），mask=0" if pair_sat_fwd else "照常检验"
    # ---- v1.3 规则
    Hp = (SAT_HI - Gc) / SD; Hm = (Gc - SAT_LO) / SD
    df = (Iw[2, 2] - Gw[win]).ravel() / SD
    db = (Iw[win] - Gw[2, 2]).ravel() / SD
    bright = max(df.min(), db.min()); dark = max((-df).min(), (-db).min())   # G 平坦、无噪声时 QF 幅度与整数 min 相同，符号门自动满足
    out = []
    # 亮侧
    if Gsat_hi[win].any():
        out.append("亮侧：S3/S5 不可观察（G 侧饱和），不计入 N+")
    elif Hp < KSAT:
        out.append(f"亮侧：S1 不可观察（H+={Hp:.2f} < k_sat），不计入 N+")
    else:
        lb = " lowerBound（S4）" if Iw[2, 2] >= SAT_HI else ""
        out.append(f"亮侧：检验，z+={bright:.2f} {'>' if bright > T else '≤'} t → {'报缺陷'+lb if bright > T else ('未超限；I 饱和 → 亮侧记不确定（S4），计入 N+' if lb else '不报')}")
    if Gsat_lo[win].any():
        out.append("暗侧：S3/S5 不可观察（G 侧饱和），不计入 N-")
    elif Hm < KSAT:
        out.append(f"暗侧：S2 不可观察（H-={Hm:.2f} < k_sat），不计入 N-")
    else:
        lb = " lowerBound（S4 对称）" if Iw[2, 2] <= SAT_LO else ""
        out.append(f"暗侧：检验，z-={dark:.2f} {'>' if dark > T else '≤'} t → {'报缺陷'+lb if dark > T else '不报'}")
    # 分支 B（3×3，±4；这里 G 平坦，所有偏移 D_j 相同）
    Gp = np.full((11, 11), Gbg); Gp[5, 5] = Gc
    Ip = Gp.copy(); Ip[5, 5] = np.clip(true_I_center, SAT_LO, SAT_HI)
    if ((Gp >= SAT_HI) | (Gp <= SAT_LO)).any():
        outB = "分支 B：S6 不检验（支撑域内有 G 侧饱和像素）"
    else:
        Ds = []
        for u in range(-4, 5):
            for v in range(-4, 5):
                pi = Ip[4:7, 4:7]
                pg = np.roll(np.roll(Gp, -u, 0), -v, 1)[4:7, 4:7]
                Ds.append((((pi - pg) / SD) ** 2).sum())
        lse = logsumexp(-2 * np.array(Ds)); qB = chi2.isf(0.5 / N, 9)
        outB = f"分支 B：检验（I 饱和值保留，S6），min D={min(Ds):.1f}，logΣexp(−2D)={lse:.1f} {'≤' if lse <= -2*qB else '>'} −2q_B={-2*qB:.1f} → {'报' if lse <= -2*qB else '不报'}"
    p(f"[{name}] G={Gc:g}，真实 I={true_I_center:g}，观测 I={Iw[2,2]:g}")
    p(f"    v1.2：{v12}")
    for o in out: p(f"    v1.3 分支 A {o}")
    p(f"    v1.3 {outB}")

case("MF-6 主例：亮颗粒截顶", 150, 270)
case("暗侧对称例：暗颗粒截到 0", 20, -20)
case("S1：G 接近上限", 245, 265)
case("S1+S4：G=240、I=255", 240, 260)
case("S3：G 饱和", 255, 255)
case("S4 下界超限（G=230，真实 I=300，被截到 255，z⁺=8.33）", 230, 300)

# ---------------- 5 ----------------
p("\n== 5. IR-8 核对：M=5 个 N(0,1) 样本中值的精确方差与 c_M（数值积分，非合成数据） ==")
from scipy.integrate import quad
from math import comb
Mm = 5; k = 3
pdf_med = lambda x: Mm * comb(Mm - 1, k - 1) * norm.cdf(x) ** (k - 1) * norm.sf(x) ** (Mm - k) * norm.pdf(x)
v_med = quad(lambda x: x * x * pdf_med(x), -12, 12)[0]
p(f"Var(median_5)={v_med:.4f}σ²（渐近式 π/(2M)={np.pi/10:.4f}σ²）；c_M 精确={np.sqrt(1+v_med):.4f}，渐近={np.sqrt(1+np.pi/10):.4f}，"
  f"相对差 {100*(np.sqrt(1+np.pi/10)/np.sqrt(1+v_med)-1):.2f}%；t=5.573 时等效门限 {5.573*np.sqrt(1+np.pi/10)/np.sqrt(1+v_med):.3f}")
