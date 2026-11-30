# R-001 S2 扩展检索：方法路线清单

- 版本：v1.4（v1.1 按 assessment.md §8 勘误 E3–E10 修订；v1.2 补 E11 与 Matsuyama 1988 bib 条目；v1.3 按 2026-11-30 Waffle 对文献核对报告的裁定，证据等级改用 GROUP_RULE 第 3 节现行定义并更正阅读范围；v1.4 按 review-v4 第七节 M2、S7–S9、S11 修改 A-B6、A-B12、A-F4、A-L4、B6-2，见 §8 修订记录）
- 日期：2026-11-29（北京时间 UTC+8）
- 角色：论文研究员（S2）
- 前置：G1 已通过。数学专家确认锚点为 Zontak & Cohen 2010，*Machine Vision and Applications* 21(2):129–141，doi:10.1007/s00138-008-0146-y。基线编号沿用 `anchor.md`（R1–R8、L01–L25、E1 [1]–[22]、PAT-01–20）。
- 任务口径：输入为待检图 I、参考/金标准图 G、多 die 鲁棒标准差图 S（MAD×1.4826），输出为缺陷掩膜。缺陷 1–4 px，残余错位 1–3 px（极端 4 px），对比度约 20 DN。**不收深度学习**；混合方法只取传统部分并注明。

## 0. 阅读约定

### 证据等级
等级定义以 GROUP_RULE 第 3 节为准（2026-11-30 起，本文件不再使用其他定义）：
- **A**：全文中的原句或实验。阅读范围只到部分页或部分段落时，A 只覆盖已读部分。
- **B**：由全文作出的机制推理。
- **C**：仅摘要或仅引文，未验证。

只有题录（未读到摘要）或题录本身未核实的文献不评等级，不进 refs.bib。全文版本（期刊版、预印本、作者稿等）记录里有的照写，没有的写「版本未记录」。

更正（2026-11-30）：本文件 v1.2 及以前的等级定义已被 GROUP_RULE 第 3 节取代，原文已删去（见 git 历史）。按现行定义，原记为 B 的条目都是仅摘要，一律改记 C；原「等级 C，不入 bib」改称「题录未核实，不入 bib」；原记为 A 的全文文献仍为 A，但只读了首页的 Rousseeuw 1993 改记 C（见 B1-4）；Huttenlocher 1993 已读完全文 14 页，为 A（见 B3-1）。

### 三类陈述
每条文献的内容分三类写，不混在一起：
- **[事实]**：原文里写的内容，附页码、节号或式号。
- **[推断]**：我根据原文做的推论，包括计算。
- **[工程设想]**：落到 I/G/S → mask 时的做法建议，未经实验。

### 记号
- d = I − G；z = d / S（S 加一个下限，防止除零）。
- 页码：期刊版按期刊页码。预印本或接受稿注明"预印本页"或"稿件页"。

### 共用推断：patch 稀释（贯穿 A 线）
**[推断，本人计算]** 用 k 像素的 patch 做 χ² 型平方和检验时，若只有 1 个像素有缺陷，信号被平均到 k 个像素上。

计算口径：
- 场景：N = 10⁷ 个像素检验，全图期望误报 1 个（逐像素 α = 1/N），高斯白噪声。
- 门限：χ²_k 的上分位 q = chi2inv(1 − 1/N, k)。
- "约 50% 检出"所需幅度用非中心 χ² 的均值近似：Δ/σ_d ≈ √(q − k)，σ_d 为差分图的噪声标准差。

结果：

| patch 边长 | k | q | 所需 Δ/σ_d |
|---|---|---|---|
| 1×1 | 1 | 28.4 | ≈5.2 |
| 3×3 | 9 | 50.2 | ≈6.4 |
| 5×5 | 25 | 80.4 | ≈7.4 |
| 7×7 | 49 | 118.8 | ≈8.4 |
| 13×13 | 169 | 282.5 | ≈10.7 |

双侧 Bonferroni 逐像素 z 门限：期望误报 1 个时为 5.33，0.1 个时为 5.73。

对 20 DN 的缺陷而言：
- 逐像素 z 检验要求 σ_d ≲ 3.75 DN；
- 13×13 patch 要求 σ_d ≲ 1.87 DN。

结论：patch 越大，越压制 1 px 缺陷。这是 Ehret 2019 §3.4 NFA 门限公式在本口径下的直接后果，见 A-F3。

### 共用推断：最小值包络"吞缺陷"机制
**[推断]** 凡是"在 G 的 ±r 邻域里取最接近 I 的值"的方法（LPPM、LCRA、Onishi 灰度膨胀容差、E1 包络 D = max(0, I−U, L−I)），只要 G 的邻域里有任何一个值 ≥ 亮缺陷的灰度，该缺陷的差分就被置零（暗缺陷同理）。

这类方法用"r 覆盖错位"换"在高梯度区漏检"：
- r 必须 ≥ 残余错位（1–3 px），才能抑制边缘误报；
- 在线宽或间距只有几个像素的图案边缘附近，邻域里同时有亮值和暗值，这时 1–4 px 的缺陷最容易被吞掉。

Zontak 2009 SigPro 的 Fig. 3（p.1513）给出了这个权衡的直接图示，见 A-F1。

---

## 1. A 线·向后（锚点引用的前序工作）

### A-B1 Hiroi, Maeda, Kubota, Watanabe, Nakagawa 1994
- **题录**：Precise visual inspection for LSI wafer patterns using subpixel image alignment，*Proc. IEEE Workshop ACV*，pp. 26–34，doi:10.1109/ACV.1994.341284。
- **与锚点关系**：Zontak 2010 引用的"先精确配准再比对"路线代表。
- **[事实]（摘要）**
  - 估计两幅图的采样位置并重采样，实现亚像素对准，对准精度 ≤ 0.16 px。
  - 在 0.25 µm/px 下检出 0.18 µm 缺陷，速度 25 s/cm²。
- **映射**：属于 G 的预处理（把 G 重采样到 I 的网格），本身不产生 mask；产生 mask 仍要靠 d 和门限。
- **影响 [推断]**
  - 若能把 1–3 px 的残余错位压到约 0.16 px，后续逐像素 z 检验的边缘误报会大幅减少。
  - 但本任务的残余错位是"已配准后仍剩下的"，说明全局配准已到瓶颈（局部畸变或图案变形），这种全局亚像素方法未必够用。
- **全文**：无，仅摘要。**等级 C**。

### A-B2 Hiroi, Shishido, Watanabe 2002
- **题录**：Pattern alignment method based on consistency among local registration candidates for LSI wafer pattern inspection，*Proc. 6th IEEE WACV*，pp. 257–263，doi:10.1109/ACV.2002.1182191。
- **[事实]（摘要）**
  - SEM 检测的两层对准：先在每个块内求若干配准候选；
  - 再在块间选出一致的配准路径，用来处理重复或无特征区域的误配。
- **映射**：G 的分块局部配准。可在算 d 之前把局部错位降下来。
- **影响 [推断]**
  - 对"局部 1–3 px"的错位比全局配准更对症。
  - 但块尺度以下的形变仍会残留。
- **全文**：无，仅摘要。**等级 C**。

### A-B3 Xie & Guan 2000
- **题录**：A golden-template self-generating method for patterned wafer inspection，*MVA* 12(3):149–156，doi:10.1007/s001380050133。
- **[事实]（Springer 摘要页）**
  - 用频谱估计图案周期，构造亚像素精度的"基本块"；
  - 由待检图自身拼出无缺陷模板，再逐像素比较。
- **映射**：属于"自参考 G"的生成方式。本任务已有 G，可作为 G 失效区（无多 die 参考）的备选。
- **影响 [推断]**
  - 自生成模板与 I 在同一张图上，不存在 die 间错位；
  - 但要求图案严格周期，对一般逻辑区不适用。
- **全文**：Brunel 机构库有公开稿，但下载时 TLS 中断，未取得。仅摘要。**等级 C**。

### A-B4 Guan, Xie, Li 2003
- **题录**：A golden-block-based self-refining scheme for repetitive patterned wafer inspections，*MVA* 13(5–6):314–321，doi:10.1007/s00138-002-0086-x。
- **[事实]（摘要）**：维护一个"golden block"库，检测中自我更新和精炼。
- **映射与影响**：同 A-B3，局限于重复图案。
- **全文**：同上未取得，仅摘要。**等级 C**。

### A-B5 Onishi, Sasa, Nagai, Tatsumi 2002
- **题录**：A pattern defect inspection method by parallel grayscale image comparison without precise image alignment，*IECON 02*，vol. 3，pp. 2208–2213，doi:10.1109/IECON.2002.1185315。
- **与锚点关系**：Zontak 2010（p.130）和 Zontak 2009 SigPro（p.1513）把它作为"不精确配准"的对照方法。两处都描述为"在膨胀范围内取最小距离，只能容忍轻微错位"（转述自 Zontak 原文）。
- **[事实]（摘要）**：用灰度形态学的"动态容差"（灰度膨胀和腐蚀形成上下界）做比较，不需要精确对准，并声称能检出亚像素缺陷。
- **映射**：
  - U = G ⊕ B_r（灰度膨胀），L = G ⊖ B_r（灰度腐蚀）；
  - D = max(0, I − U − t·S, L − I − t·S)。
  - 与 E1 基线包络同构。
- **影响 [推断]**：见 §0 的"吞缺陷"机制。r = 1 时对 1 px 错位有效；r = 3 时会吞掉高梯度区的 1–4 px 缺陷。
- **全文**：无，仅摘要。期刊扩展版（IEICE Trans. Inf. & Syst. E86-D(11):1531–1545, 2003）出版方页面有验证码，**书目未核实，未入 bib**。**等级 C**（IECON 版，仅摘要）。

### A-B6 Buades, Coll, Morel 2005（MMS）
- **题录**：A review of image denoising algorithms, with a new one，*Multiscale Model. Simul.* 4(2):490–530，doi:10.1137/040616024。
- **与锚点关系**：Zontak 核权重 W = exp(−ρ²/ε) 的来源（NL-means）。
- **[事实]**（HAL 预印本 hal-00271141v1，PDF 共 42 页，首页为 HAL 封面；下文页码为预印本页眉页码）
  - §5.1「Description」（预印本 p.22–23，式无编号）：NL(v)(i) = Σ_j w(i,j) v(j)（p.22），其中 w(i,j) = exp(−‖v(N_i) − v(N_j)‖²_{2,a} / h²) / Z(i)（p.23）。更正（2026-11-30）：原写「§1.4」，§1.4 实为「Which methods to compare ?」。
  - §5.3 实验参数：7×7 相似窗、21×21 搜索窗、h 取 10–15σ 量级。
  - §5.4：非重复结构会被平均掉或模糊，"方法噪声"里会出现这些结构，需要另设检测环节。
- **映射 [工程设想]**
  - 把 G（或多 die 堆栈）当作搜索库，用 NL 权重重建 Î；
  - 残差 I − Î 除以 S 得到 z；权重和 Σw 太小时视为"无相似 patch"，即 Zontak 判据。
- **注意 [事实]**：Zontak 2010 的判据（式 (20)）以先去噪、剩余噪声可忽略为前提（Zontak p.136），把它和 NL 权重直接用于带噪原图时，这个前提不成立。
- **影响 [推断]**
  - 搜索窗 ≥ 2×错位 + 1 时，错位被"吸收"；
  - 但 patch 越大，单像素缺陷越被稀释（§0 计算）；
  - h 用 10–15σ 时 1 px、20 DN 的缺陷几乎不改变权重，所以 h 必须与 S 挂钩，并用小 patch。
- **全文**：有（HAL 预印本 hal-00271141v1，2026-11-30 重新核对 §5.1）。**等级 A**。

### A-B7 Buades, Coll, Morel 2005（AVSS）
- **题录**：Denoising image sequences does not require motion estimation，*Proc. IEEE AVSS*，pp. 70–74，doi:10.1109/AVSS.2005.1577245。
- **[事实]（摘要）**：利用孔径问题，NL-means 可直接在时空邻域里找相似 patch，不必先估计运动。
- **映射**：为"不配准、用搜索窗吸收错位"提供原理依据，把多 die 当作"序列帧"。
- **影响 [推断]**：与 A-B6 相同的利弊。
- **全文**：无，仅摘要。**等级 C**。

### A-B8 Goldman & Cohen 2004
- **题录**：Anomaly detection based on an iterative local statistics approach，*Signal Processing* 84(7):1225–1229，doi:10.1016/j.sigpro.2004.04.004。
- **与锚点关系**：Zontak 2009 MLSP 比较的 SHT 基线，与 Zontak 同组。
- **[事实]**
  - 式 (3)–(6)：对局部特征向量做单假设 Mahalanobis 检验，门限取自 χ²/Gamma 分布。
  - 迭代把集合划分为 A_{k−1} = B_k ∪ A_k，配合形态学后处理；应用于声呐图像。
- **映射 [工程设想]**：多 die 构成像素级样本，S 给出方差，(I − G)²/S² 即一维 Mahalanobis。若扩展到 3×3 邻域向量，需要协方差估计。
- **影响 [推断]**：协方差模型不显式考虑错位，边缘处方差被低估，会误报；它适合作 z 检验的统计门限框架。
- **全文**：有（版本未记录）。**等级 A**。

### A-B9 Radke, Andra, Al-Kofahi, Roysam 2005
- **题录**：Image change detection algorithms: a systematic survey，*IEEE TIP* 14(3):294–307，doi:10.1109/TIP.2004.838698。
- **[事实]**（作者接受稿，2004-08-19）
  - §III-A（预处理/配准）：引用 Dai & Khorram，要使变化检测误差 < 10%，配准精度需 < 1/5 像素；也讨论了 Bruzzone & Cossu 的配准噪声处理。
  - §V-A 显著性检验，式 (3)：H0 下差分服从高斯，σ0 离线估计，门限由虚警率 α 决定。
- **映射**：S 正是"σ0 离线估计"的多 die 版本，z = d/S 的阈值化直接对应式 (3)。
- **影响 [推断]**：1/5 px 的要求说明本任务的 1–3 px 错位若不处理，逐像素检验在边缘处必然大量误报。
- **全文**：有（接受稿）。**等级 A**。

### A-B10 Rosin 2002
- **题录**：Thresholding for change detection，*CVIU* 86(2):79–95，doi:10.1006/cviu.2002.0960。
- **[事实]**（作者主页摘要与 ICCV 1998 会议版）
  - 比较四类门限：正态噪声模型（LMedS/MAD 估计）、强度分布、Poisson 空间模型、稳定 Euler 数；
  - 空间类方法表现最好。
- **映射**：MAD 噪声模型即 S 的来源。空间类（Euler 数、Poisson）门限面向团块，对 1 px 目标的适用性存疑 [推断]。
- **全文**：期刊版无公开全文，只读了会议版。按"期刊版仅摘要"计。**等级 C**。

### A-B11 Rosin & Ioannidis 2003
- **题录**：Evaluation of global image thresholding for change detection，*Pattern Recognition Letters* 24(14):2345–2356，doi:10.1016/S0167-8655(03)00060-6。
- **[事实]**：在 4000 多张监控图上比较 8 种全局门限，Kapur、Yager、Rosin 等表现较好；评测时用了 [20, 1000] px 的目标尺寸过滤。
- **影响 [推断]**：评测口径（≥ 20 px 的目标）与 1–4 px 缺陷不符，结论不能直接迁移。只作"全局门限不适合微小目标"的旁证。
- **[原文判定步骤]**（2026-11-30 论文研究员核对本地 `sources/rosin2003_prl.pdf`，Elsevier 排版 PDF，12 页，pp. 2345–2356，sha256 47fceda5…6ced1，文字层）：
  - p.2345 摘要：“we test the performance of eight different thresholding algorithms using more than 4000 images”。
  - p.2347：逐一列出 8 种算法，例如 “The Ridler and Calvard (1978) algorithm uses an iterative clustering approach. … Pixels above and below the threshold are assigned to the white and black classes respectively.”；Kapur 等 “to converge to a single threshold value”。
  - p.2348：“Thresholding was applied to the difference image”；§3.1 “Performance will be evaluated quantitatively by comparing the thresholded result against a ground truth image which specifies the true areas of change.”
- **全文**：有（版本未记录）。**等级 A**。

### A-B12 Reed & Yu 1990
- **题录**：Adaptive multiple-band CFAR detection of an optical pattern with unknown spectral distribution，*IEEE TASSP* 38(10):1760–1770，doi:10.1109/29.60107。
- **[事实]（摘要，IEEE Xplore 摘要文本，经 OpenAlex 2026-11-30 取得）**：把 Chen 与 Reed（1987）的恒虚警（CFAR）检测推广为多波段检验，用来检测在多个「信号加噪声」波段中相对强度未知的已知光学信号图样；理论与仿真都表明，多波段相对单幅最大 SNR 图像的 SNR 改善可以很大；仿真数据取自实际图像场景。更正（2026-11-30）：原写「在局部均值和协方差未知时构造广义似然比」，摘要未写，已删。
- **映射**：单通道（p = 1）时该统计量等于 z²（推导）：(x − μ)ᵀΣ⁻¹(x − μ) = (x − μ)²/σ² = z²。[推断] 若 I 有多通道（多焦面、多照明），可做多通道 CFAR 检验，参考 Zontak 2009 SigPro 的多通道联合。
- **全文**：无，仅摘要。Academia.edu 有第三方上传的 PDF，来源不合规，未使用。**等级 C**。

### A-B13 Dom & Brecher 1995
- **题录**：Recent advances in the automatic inspection of integrated circuits for pattern defects，*MVA* 8(1):5–19，doi:10.1007/BF01213634。
- **[事实]（摘要）**：IC 图案缺陷检测综述，涵盖参考比较、设计规则等路线。
- **映射**：只作背景，不提供具体算子。
- **全文**：无，仅摘要。**等级 C**。

---

## 2. A 线·向前（引用锚点的后续工作）

### 筛选过程
- 用 OpenAlex 取得引用 Zontak 2010 的工作 43 篇（`sources/openalex_citing_zontak2010.json`），并用 S2 批量接口补摘要。
- 剔除：深度学习（CycleGAN、CNN、KAN 等）；与晶圆或参考比较无关的工作。
- 已看但剔除的两篇：
  - Artola 2021 ICIP（doi:10.1109/ICIP42928.2021.9506742）：主要贡献是 DL 归一化，按规则不收。
  - Mousazadeh & Cohen 2014 SigPro 98:322–336：声呐 AR-ARCH 模型，相关性低。
- Ehret IPOL 2019 为基线 L01，只提及。

### A-F1 Zontak & Cohen 2009（SigPro，即 R3）
- **题录**：Defect detection in patterned wafers using multichannel scanning electron microscope，*Signal Processing* 89(8):1511–1520，doi:10.1016/j.sigpro.2009.02.010。
- **与锚点关系**：同组，锚点的多通道前身或姊妹篇。
- **[事实]**
  - Fig. 3（p.1513）：对 Onishi 类"邻域内最小差"做了邻域 [−1,1] … [−5,5] 的对比。邻域越大，图案变化引起的误报越少，但缺陷也被抑制。
  - 式 (7)：多通道联合相似度。
- **[原文判定步骤]**（2026-11-30 论文研究员核对本地 `sources/zontak2009_sigpro.pdf`，Elsevier 排版 PDF，页眉 ARTICLE IN PRESS，10 页，sha256 75975450…8ace3d；Algorithm 1 与脚注按页面图像核对，其余按文字层）：
  - Algorithm 1（p.1516，§3.2）第 6–9 步原文：“6: 𝒲^{s′}_{ch} ⇐ exp(−ρ(p^{s}_{ch}, p^{s′}_{ch})² / 2ε_{ch}) {ρ—Euclidean metric; 𝒲^{s′}_{ch} refers to k(x, x_i), k(y, y_i) and k(z, z_i)} 7: J_s = Σ_{∀s′} Π_{∀ch} 𝒲^{s′}_{ch} 8: if log(J_s) < τ then 9: s ∈ 𝒜 {𝒜 is a set of defect}”。第 1、4 步：s 取遍源图像素，s′ 取遍参考图中 s 的搜索邻域 𝒩_s；第 3、5 步的 patch 为 [s_x × s_y] 邻域窗。
  - p.1516 正文：“Finally, the detection is performed by thresholding the log likelihood values (steps 8 and 9). In our experiments the threshold was set to detect the outliers of the log-likelihood values. It should be noticed that the parameter that controls the trade-off between miss-detection and false detection rates is not the threshold, but the choice of similarity parameter, as will be discussed in Section 4.”
  - p.1517 脚注 1：“In our experiments we used the following procedure: the likelihood image is normalized in the range of [0,1] and pixels with likelihood values above 0.95 are considered to be defects (this value was empirically chosen to achieve the best PD-FAR ratio for all the algorithms).”
  - 注：脚注 1 的「above 0.95」与 Algorithm 1 的「log(J_s) < τ」方向如何对应，原文未写（全文 normaliz 1 处、0.95 1 处，均在此脚注）。
- **映射**：多通道 SEM 联合核权重。若本任务只有单通道 I，可只取其单通道形式。
- **影响 [推断]**：Fig. 3 是"最小值包络邻域 r 与 1–4 px 缺陷检出"之间权衡的直接实证，支持 §0 的"吞缺陷"判断。
- **全文**：有（Elsevier ARTICLE IN PRESS 版，本地 `sources/zontak2009_sigpro.pdf`，首页印「ARTICLE IN PRESS」，PDF Creator 为 Elsevier）。**等级 A**。

### A-F2 Zontak & Cohen 2009（MLSP）
- **题录**：Kernel-based detection of defects on semiconductor wafers，*IEEE MLSP 2009*，pp. 1–6，doi:10.1109/MLSP.2009.5306256。
- **[事实]**
  - 式 (1)–(6)：核权重重建和权重和判据。
  - 对照方法为 SHT Mahalanobis（A-B8）和 Onishi（A-B5）。
  - 复杂度 O(n·m·d)。CUDA 实现在 GeForce 8800 GT 上约 75 kpps（d = 11×11，m = 49×49）。
- **影响 [推断]**：11×11 patch 对 1 px 缺陷稀释严重（k = 121，所需 Δ/σ_d ≈ 10.0（精确非中心 χ²），按 §0 方法计算）。
- **[原文判定步骤]**（2026-11-30 论文研究员核对本地 `sources/zontak2009_mlsp.pdf`，6 页，sha256 b14ea5c8…b488，文字层；会议论文 pp. 1–6，PDF 页即页码）：
  - 式 (2)（p.1）：“a reconstructed source image is obtained by” Î_src(s) = Σ_{s′∈N_s} W(s, s′) I_ref(s′) / Σ_{s′∈N_s} W(s, s′)，N_s 为 s 的 k 个空间近邻。
  - 式 (3)（p.2）：W(s, s′) = exp(−ρ(s, s′)²/ε)，ρ² = ‖ξ_G(s) − ξ_G(s′)‖²。
  - p.2：“Features originated form defects will have low similarity to the pattern and hence can be identified.” “Thus, the detection is obtained according to the total similarity measure:” 式 (6)：Σ_{s′∈N_s} W(s, s′) ≠ 0 ⇒ s ∉ A；Σ_{s′∈N_s} W(s, s′) → 0 ⇒ s ∈ A，“where A denotes a set of defect regions.”
  - p.6 图 5 图注：“The same threshold was used for all the cases above to detect outliers.” 门限数值原文未写（全文检索 threshold 2 处、outlier 1 处、τ 0 处）。
  - p.3：“η is a distance threshold, which could be determined statistically according to the desired false detection rate [13].” 这是对照方法 SHT 对差分图做的马氏距离检验 d²(X) = (X − M)ᵀΣ⁻¹(X − M) ≶ η² 的门限，不是本文核方法的门限。
- **全文**：有（版本未记录）。**等级 A**。

### A-F3 Ehret, Davy, Morel, Delbracio 2019（JMIV）
- **题录**：Image anomalies: a review and synthesis of detection methods，*JMIV* 61(5):710–743，doi:10.1007/s10851-019-00885-0。
- **与锚点关系**：综述并重新实现了 Zontak 方法，给它补上 NFA 门限。
- **[事实]**（arXiv 1808.02564v2）
  - §1.1：多重检验，Bonferroni/NFA 框架。
  - §3.4（预印本 p.20）：Zontak 的 NFA 门限 τ_ε = exp(−(2σ²/h²)·chi2inv(1 − ε/N))。
  - 实验中 Zontak 用 8×8 patch、160×160 搜索区、h = σ。
  - Fig. 9：参数对 Zontak 结果影响显著。
  - Table 2（预印本 p.24）：在随机均匀纹理加单个异常的合成数据集上，NFA = 10⁻² 时 Zontak 方法的 TP pixels、TP anomalies 均为 0%（FP 也为 0）。数据集不是晶圆图像，只作为锚点按原参数灵敏度不足的旁证。
- **映射 [工程设想]**：取 σ = S（逐像素）或 S 的局部中位数，h ∝ σ，按 τ_ε 设门限。这样锚点方法就有了以 S 为尺度、可控误报数的门限。
- **影响 [推断]**：见 §0。8×8 patch（k = 64）时，1 px 缺陷需要约 9σ_d，所以应配合小 patch（3×3）或缺陷形状核。
- **全文**：有（预印本 arXiv 1808.02564v2，见上方「[事实]」行）。**等级 A**。

### A-F4 Tsai, Chiang, Tsai 2012
- **题录**：A shift-tolerant dissimilarity measure for surface defect detection，*IEEE TII* 8(1):128–137，doi:10.1109/TII.2011.2166797。
- **[事实]（摘要，IEEE Xplore 摘要文本，经 OpenAlex 2026-11-30 取得）**
  - 基于光流构造逐像素相异度；摘要写明它不代表真实平移距离，但足以表示两幅图的差异程度，对错位和产品随机变化有容忍；
  - 指出 Lucas–Kanade 光流用于缺陷检测时存在问题（pitfall），并提出交换步骤（swapping process）应对；
  - 在 357 张 LED 晶粒图的测试集上报告 100% 识别率。
  - 更正（2026-11-30）：原写「用光流估计位移」「会把缺陷"流走"」「交换参考与待检」，摘要均未写，已按摘要改写；pitfall 的具体内容和交换的对象原文未读，未验证。
- **映射**：局部位移场 → 按位移补偿 G → d。见 B6。
- **影响 [推断]**：光流可能把 1–4 px 缺陷当作局部位移吸收，可能需要交换步骤或位移平滑约束；这是推断，摘要只写 pitfall，未写其机理（未验证）。
- **全文**：无，仅摘要。**等级 C**。

### A-F5 Kim & Yoo 2014
- **题录**：Defect detection using feature point matching for non-repetitive patterned images，*Pattern Analysis and Applications* 17(2):415–429，doi:10.1007/s10044-012-0305-7。
- **[事实]（摘要）**：在晶圆 SEM 非重复图案上，用角点特征匹配替代像素比较，对对准误差不敏感。
- **影响 [推断]**：角点稀疏，对 1 px 点缺陷的定位分辨率不足，更适合作为局部配准的特征来源。
- **全文**：无，仅摘要。**等级 C**。

### A-F6 Mishne & Cohen 2013（L19）
- **题录**：Multiscale anomaly detection using diffusion maps，*IEEE JSTSP* 7(1):111–123，doi:10.1109/JSTSP.2012.2232279。
- **[事实]（摘要）**：基于扩散映射的多尺度异常检测，同组。
- **影响**：只作基线记录。
- **全文**：无，仅摘要。**等级 C**。

### A-F7 Cai et al. 2025（R7）
- **题录**：doi:10.1109/TIM.2025.3604128，*IEEE TIM* 74:1–11。
- **[事实]（摘要）**：动态窗口加噪声感知门限。
- **影响**：只作基线记录。
- **全文**：无，仅摘要。**等级 C**。

**向前补记**：Maeda 2013（A-L2）也引用了 Zontak，列在横向。

---

## 3. A 线·横向（同问题的平行路线）

### A-L1 LCRA，Theiler & Wohlberg 2012（E1 [4]）
- **题录**：Local coregistration adjustment for anomalous change detection，*IEEE TGRS* 50(8):3107–3116，doi:10.1109/TGRS.2011.2179942。
- **[事实]**
  - 式 (2)：非对称 LCRA，在 y 的窗口 W 内取使异常度最小的位移，|W| = (2r + 1)²。
  - 式 (6)：对称的 max–min 形式。
  - 仿真错位最高 3 px；r = 1 已显著改善。r 增大在低虚警率端更好、高虚警率端更差，计算量也更大；并会发生"偶然匹配"，导致目标漏检。
  - 式 (7)–(10)：二次拟合亚像素版 QFLCRA。
  - 附录仿真用空间孤立的单像素异常。
  - 用于变化检测时，即使没有恢复配准，方法依然有效。
- **映射 [工程设想]**
  - A(x) = min_{|δ|≤r} |I(x) − G(x + δ)| / S(x + δ)，δ 可为亚像素（二次拟合）。
  - 对称版：再取 G 对 I 的 min，两者取 max。
- **影响 [推断]**
  - 文献唯一明确用孤立单像素异常做评估的错位容忍方法，与本任务最贴近；
  - r = 1 对应 1 px 错位；
  - 3 px 错位要求 r = 3，"偶然匹配"即 §0 的"吞缺陷"，应配合 QFLCRA 亚像素以减小所需 r。
- **全文**：有（作者版 PDF，brendt.wohlberg.net，见 `anchor.md` §4）。**等级 A**。

### A-L2 Maeda, Sakai, Urano 2013
- **题录**：Highly-sensitive combined inspection method for LSI patterns based on die-to-golden die comparison with stratified thresholding and self-reference comparison，*精密工学会誌* 79(4):325–331，doi:10.2493/jjspe.79.325。
- **[事实]**（扫描版，逐页看图，pp. 325–330）
  - 更正（2026-11-30）：v1.1 修订记录与 `anchor.md` §7 曾写「只核对了 pp. 327–330 的勘误相关段落」，与本行不一致。2026-11-30 论文研究员重新打开本地 `sources/maeda2013_jjspe.pdf`（J-STAGE 扫描版，7 页，sha256 9f4942427dd0…6d04），按页面图像逐页阅读 pp. 325–331；其中 p.326 式 (1)（GoldenI(x,y) = median{D₁(x,y), D₂(x,y), …, D_{2K+1}(x,y)}）与 K = 2、p.328 式 (3)、p.329 Fig. 8 与 §4.1 实验条件（8bit、700 nm、512×1024、2n+1 = 7、270 nm 划痕）放大核对，与本节转述一致。p.331 为结言末段与参考文献。

  **Golden die 与变化量**
  - 式 (1)（p.326）：golden die 取 2K + 1 个 die 的中值，K = 2。
  - 式 (2)（p.327）：V(x, y) = Σ(g_i − ḡ)² / 2K。为保证数据量，把 (x, y) 的 8 邻域像素也纳入统计；考虑到缺陷存在，去掉绝对值最大的差**及其 8 邻域的差**后再求变化量（原文“絶対値が最大になる差とその8近傍の差の値を除いて”）。

  **分层门限**
  - 在（golden 亮度, V）上划分约 50 个类别。
  - 式 (3)（p.328）只定义类别方差 V(cat) = Σ_{(x,y)∈cat} Σ_i (g_i − ḡ)² / (2K × N_cat)。
  - 门限写在正文里（pp. 327–328）：直方图裾的位置**和**半值宽，加上该类标准差 √V(cat) 的线性和；系数用文献 18 的多元回归分析求得，文中没有给出数值。

  **自参考比较**
  - 在 G 的同行或同列上搜索与当前像素相似的 L = 2 个像素，相似度用 ds，式 (4)，窗口 2n + 1 = 7。
  - 在 I 上取对应位置的差 A_i、B_i，结果 = min(|A_i|, |B_i|)。

  **组合**：逐像素取 DIFF1（die-to-golden）与 DIFF2（自参考）中较小者，各用自己的门限（Fig. 8，p.329）。

  **实验条件与结果**
  - 8 bit 图像，像素 700 nm，512×1024，缺陷为 270 nm 划痕。
  - golden 相对相邻 die：噪声约降到 1/√2，S/N 从 2.2 提到 3.0。
  - 一个示例的 S/N 依次为 21/180 → 26/69 → 26/13。
  - 以上示例 S/N 中，N 是非缺陷部的最大差（p.327 Fig. 5、p.329）。
  - §4.2（p.329，正文印刷文字）：16 个亚像素缺陷，**分层门限（背景別しきい値設定法）**使最小 S/N 从 0.12 升到 2.0，检出 14/16；固定门限的传统方法只检出 3/16。这组数字属于分层门限，不属于“分层门限 + 自参考”的组合方式。
  - p.330 Fig. 12 与正文：自参考比较示例。正文印刷为 S/N = 59/94 = 0.63（Golden 比较）→ 36/31 = 1.16（自参考）；图中横幅标注为 S/N = 1.16、only golden S/N < 0.63；但 Fig. 12(f) 图注写 S/N = 35/28。原文内部不一致（E11），不影响结论，引用时以正文 36/31 = 1.16 为准并注明图注差异。
  - §4.3 大量评估（p.330）：8 英寸晶圆 5 片。相对传统 die 比较，采用 Golden 图像比较后缺陷检出数增加约 20%；非周期图案中 75–85% 的面积可做图像内自参考比较，这是自参考比 Golden 比较灵敏度更高的面积比例。两个数值都依赖缺陷种类、图案布局等，原文已注明。
- **映射**：几乎一一对应。G = 多 die 中值，V ≈ S²（Maeda 用方差，本任务用 MAD 尺度）。
  - [工程设想] 分层门限 T(G, S) 可以直接用 S 实现，类别在（G 亮度, S）二维直方图上划分。
  - [工程设想] 自参考比较可以作为错位或图案变化区的第二判据。
- **影响 [推断]**
  - 分层门限让高 V（边缘或错位区）自动提高门限，平坦区保持高灵敏度。这正是 1–3 px 错位下的主要矛盾。
  - 代价是边缘处的 1–4 px 缺陷灵敏度下降；自参考比较在一定程度上补回。
  - 注意：Maeda 的 V 包含错位贡献，因为它取自多 die 差异；本任务的 S 若取自已配准的多 die，同样会含错位贡献。这是好事，但 S 必须与检测时同等配准条件下估计。
- **全文**：有（J-STAGE 扫描版，看图阅读，无 OCR；2026-11-30 本次阅读 pp. 325–331，见上方更正）。**等级 A**。

### A-L3 Matsuyama, Iwata, Kubota, Nakagawa 1988 与 1990
- **1988 题录**：MVA'88 pp. 401–404，**无 DOI**；v1.2 起入 bib（`matsuyama1988precise`，书目据官方 PDF 核实）；全文已在 `sources/`。
- **1990 题录**：Precise visual inspection of LSI wafer patterns by local perturbation pattern matching algorithm，*Systems and Computers in Japan* 21(9):99–112，doi:10.1002/scj.4690210910。
- **[事实]**（1988 全文）
  - LPPM：对参考图做 ±1 px 的 8 个方向平移加灰度偏移，得到 10 幅差分图；
  - 若符号混合则输出 0，否则输出最小绝对值；
  - 在 0.24 µm/px 下检出 0.3 µm 缺陷。
- **映射**：即 r = 1 的 LCRA 或包络，加上"符号一致性"条件。
- **影响 [推断]**
  - 符号一致性条件比单纯取 min 更严格：只要有一个平移方向反号就判 0，所以更抑制误报，也更易漏检；
  - 只覆盖 ±1 px，对 2–3 px 错位不足。
- **全文**：1988 有（无 DOI）；1990 仅摘要。**1988 等级 A**（v1.2 起入 bib，`matsuyama1988precise`；阅读范围：全文 4 页正文与图，MVA 官方存档 PDF）；**1990 等级 C**（仅摘要）。

### A-L4 US10043265B2（KLA）
- **题录**：System, method and computer program product for identifying fabricated component defects using a local adaptive threshold。Huang, Jiang, Zhang；授权 2018-08-07；Google Patents 已核。
- **[事实]**（说明书）
  - 阅读范围（2026-11-30 更新，按 review-v4 第七节 S11）：摘要、说明书 Table 1–3、说明书段 [0036]、[0037]、[0041]、[0042]、[0051]–[0053]、权利要求 1、8、9、11、12（Google Patents 实时页，2026-11-30 取得，HTTP 200；段号为该页 num 属性）。原「摘要加说明书 Table 1–3，权利要求未读」作废。
  - Table 1：Signal = sqrt(|T − R1| · |T − R2|)，T 为待检，R1、R2 为两个参考。
  - 候选像素需超过预定的最小信号水平（[0041]：“that signal may be identified as a defect candidate when it exceeds a predefined minimum signal level”）。
  - 局部区域由预定窗口尺寸确定，可以以候选为中心，示例 33×33（[0036]：“the local area may be of the predefined window size, and may further be centered on the defect candidate. In one exemplary embodiment, the predefined window size may be 33 by 33 pixels”；权利要求 8、9）。
  - 局部区域可以排除候选，或再排除候选周围一个更小的方框（[0042]：“The local area may exclude the defect candidate, or may further exclude a box of another predefined size surrounding the defect candidate.”；[0037]：“the local area excludes the defect candidate. As a further option, the local area may surround a signal box centered on the defect candidate. … the signal box size may be 7 by 7 pixels”；权利要求 11：“wherein the local area excludes the defect candidate”，权利要求 12：“wherein the local area surrounds a signal box centered on the defect candidate”）。说明书写的是可选实施方式（may），权利要求 11、12 是从属权利要求。
  - Table 2：Range = max(T, R1, R2) − min(T, R1, R2)。
  - Table 3：Th = μ_Range + L·σ_Range。
  - 多通道时各通道噪声按 Table 4 组合（[0053]）；Table 4 的公式未读，原记「按几何均值或立方根组合」未验证。
- **映射 [工程设想]**
  - 若用两个参考（如 G 和相邻 die，或 G 的两种配准版本），几何均值信号要求 I 同时偏离两个参考，可以抑制单参考的错位误报。
  - 局部 Range 门限是 S 的"空间局部版"。
- **影响 [推断]**：几何均值对 1 px 缺陷无稀释，是逐像素操作；若采用排除候选（或 7×7 信号框）的选项（[0037]、[0042]，权利要求 11、12），局部统计不含候选区，避免缺陷自身抬高门限。
- **全文**：摘要、说明书 Table 1–3 与段 [0036]、[0037]、[0041]、[0042]、[0051]–[0053]、权利要求 1、8、9、11、12（Google Patents 实时页，2026-11-30）；其余段落和权利要求未读。（更正 2026-11-30：v1.3 写「摘要加说明书 Table 1–3，权利要求未读」。）**等级 A**（限上述已读部分原文）。

### A-L5 US11688055B2（AMAT Israel）
- **题录**：Methods and systems for analysis of wafer scan data。Shwartz, Almog；授权 2023-06-27；Google Patents 已核。
- **[事实]**（说明书相关段落：Summary 与 FIG. 2–4E 段落）
  - 更正（2026-11-30，按 Waffle 裁定）：原写「未通读权利要求」。按 `research/R-002/literature-log.md` 第 992 行、第 1652 行的后续阅读，阅读范围更新为：说明书 Summary 与 FIG. 2–4E 段落（本节），说明书中含 registration、die-to-die registration、cell-to-cell registration 的段落，以及权利要求 1–20。不是通读说明书全文。
  - 用噪声协方差 K 白化；
  - 线性 LRT：G_linear 为白化差分向量 d 在白化缺陷核 s 上的投影；
  - 对偏离 s̃ 轴的垂直距离加罚分；
  - 噪声描述为高斯核心加指数尾，只需二阶矩。
- **映射 [工程设想]**
  - 在 3×3 或 5×5 邻域内，d 按 S 标准化，s 取 1–4 px 缺陷的光学点扩散形状，得到匹配滤波 LRT；
  - 垂直罚分用来抑制"形状不像缺陷"的错位残差（错位残差呈边缘状的正负对）。
- **影响 [推断]**
  - 匹配滤波按缺陷形状聚能，避免 §0 的 patch 稀释；
  - 罚分项正好区分"错位导致的正负对"和"单极性点缺陷"。
- **全文**：说明书相关段落加权利要求 1–20（Google Patents 页面，见上方更正）。**等级 A**（限已读段落与权利要求）。

### A-L6 R8 Hamamatsu 2006（APCNDT）
- **[事实]**：内容见 `anchor.md`。**无 DOI**。
- **全文**：本地 `sources/hamamatsu2006_apcndt.pdf` 共 8 页（sha256 444693b4…6731350）。2026-11-30 重读全部 8 页文字层（图只看到文字残留，未看图像）。**等级 A**。bib 键 `hamamatsu2006statistical`。
- 更正（2026-11-30）：原记「未入 bib」；按 Waffle 2026-11-30 新裁定（总表每一行都要有 bib 条目）补入两个 bib。anchor §4 原记「已获取（4 页）」，与本地文件 8 页不符，以本地文件为准；版本未记录（文件由 NDT.net 生成，PDF 元数据题名多一个 Wafer、作者列 5 人，与首页 6 人不一致，著录按首页）。

---

## 4. B 线（按方向）

### B1 z 检验、FDR、BH 与多重检验

**B1-1 Benjamini & Hochberg 1995**
- **题录**：*JRSS-B* 57(1):289–300，doi:10.1111/j.2517-6161.1995.tb02031.x。
- **[事实]**：step-up 规则。取最大的 i 使 P_(i) ≤ (i/m)·q*，拒绝 P_(1) … P_(i)。
- **映射**：z = d/S → 双侧 p → BH → mask。
- **影响 [推断]**
  - 缺陷占比极小时，BH 门限接近 Bonferroni（z ≈ 5.3 量级），对 20 DN 缺陷要求 S ≲ 3.8 DN；
  - 错位造成的边缘大 z 会占满"发现"名额，必须先做错位处理（A-L1 或 A-L2）。
- **全文**：有（版本未记录）。**等级 A**。

**B1-2 Genovese, Lazar, Nichols 2002**
- **题录**：*NeuroImage* 15(4):870–878，doi:10.1006/nimg.2001.1037。
- **[事实]**：在独立或正相关条件下 c(V) = 1；否则 c(V) = Σ1/i。
- **映射**：S 由多 die 估计，相邻像素 z 有空间相关（光学 PSF），可用 c(V) = 1，或保守地用 Σ1/i。
- **全文**：有（版本未记录）。**等级 A**。

**B1-3 Grosjean & Moisan 2009（a contrario 斑点检测）**
- **题录**：*JMIV* 33(3):313–337，doi:10.1007/s10851-008-0111-4。
- **[事实]**（预印本）
  - Definition 4 / Proposition 2：NFA = n·P。
  - Model 2（§3.7，Proposition 4）式 (14)：NFA = |T| · Φc((m1 − m2) / (σ‖φ1 − φ2‖))，m1、m2 为圆盘与外环的均值。
  - 式 (22)（§4.1.1 无上下文模型，预印本 p.17）：log(c/σ) = −log R + const，即可检出对比度 c/σ ∝ 1/R。§4.1.2（pp. 17–18）说明对“相对上下文对比度”模型，该关系以相对对比度仍成立；Model 2 属于后者。
- **映射 [工程设想]**：在 z 图上用半径 R = 0.5–2 px 的圆盘减圆环核，NFA < 1 判缺陷；|T| = 像素数 × 尺度数。
- **影响 [推断]**
  - 圆环把局部偏置（例如错位造成的大块偏移）减掉，但边缘的正负对仍会响应；
  - 式 (22) 说明 1 px 缺陷可检出的对比度最高，是最难的尺度。
- **全文**：有（预印本，40 页；首页第 1 行为「This is a preprint version. The original publication is available at www.springerlink.com」，全文未标版本号，每页页脚为期刊题录「J. Math. Imaging Vision, vol 33:3, pp. 313-337, 2009」）。**等级 A**。（更正（2026-11-30，按 Waffle 13:40 对 review-v5 B3 的裁定）：原记「版本号未记录」改为可核对的事实。依据本地 `sources/grosjean2009_jmiv_preprint.pdf`（40 页，sha256 ec52a631…e007f9）的 pdftotext 全文：「version」共 5 处，第 1 处即首页「This is a preprint version」，其余 4 处是「rescaled version(s)」（Theorem 1、2）和「electronic version / printed versions of this paper」，都不是版本号；无 HAL、arXiv 编号。）

**B1-4 Rousseeuw & Croux 1993（鲁棒尺度）**
- **题录**：*JASA* 88(424):1273–1283，doi:10.1080/01621459.1993.10476408。
- **[事实]**（p.1，看图阅读）
  - MAD（b = 1.4826）的高斯效率为 37%，且隐含对称假设；
  - Sn = 1.1926·med_i med_j |x_i − x_j|，效率 58%；Qn 效率 82%。
- **映射**：S 的估计器选择。die 数少时 MAD 方差大，Qn 或 Sn 更稳 [推断]。
- **全文**：扫描版，只看了首页。**等级 C**（只看首页，首页以外未读）。更正（2026-11-30）：原记「等级 A（限首页原句）」；Waffle 裁定 Huttenlocher 1993 只看首页记 C，本条阅读范围相同，按同一理由改 C，待 Waffle 确认。

### B2 局部 min/max 包络
- 代表文献已在 A 线：LCRA（A-L1）、LPPM（A-L3）、E1 基线。
- 本方向不再重复收录。

### B3 形态学容差与灰度膨胀/腐蚀带

**B3-1 Huttenlocher, Klanderman, Rucklidge 1993**
- **题录**：Comparing images using the Hausdorff distance，*IEEE TPAMI* 15(9):850–863，doi:10.1109/34.232073。
- **[事实]**（2026-11-30 论文研究员读完全文 14 页 pp. 850–863：本地 `sources/huttenlocher1993_tpami.pdf`，扫描版无文字层，sha256 429dd2b9…4478，按 300 dpi 页面图像加 OCR 逐页阅读）
  - 式 (1)–(2)（p.850）：对两个有限点集 A、B，H(A, B) = max(h(A, B), h(B, A))，h(A, B) = max_{a∈A} min_{b∈B} ‖a − b‖，‖·‖ 为某一范数；
  - 对小的位置误差有容忍（p.850 摘要 “quite tolerant of small position errors such as those that occur with edge detectors”；p.855 “very insensitive to small errors in pixel locations”）；
  - 平移下的最小 Hausdorff 距离 M_T(A, B) = min_t H(A, B ⊕ t)（式 (3)，p.851）；部分距离取第 K 名而不取最大值（式 (4)，p.853，K = ⌊f₁q⌋）；
  - 栅格实现：二值数组 A[k, l]、B[k, l] 与距离变换 D、D′，F[x, y] 为平移下的 Hausdorff 距离（式 (6)，p.854）；Algorithm 1（pp. 857–858）列出 F[x, y] ≤ τ 的平移；
  - 原文对测试图 1（p.858）和积木图（p.861）写明用边缘算子得到二值边缘图；其他二值图本文未单独分析，未验证。
- **映射**：二值版本只能用于边缘图比较，与灰度 I/G 不直接对应。
- **影响 [推断]**：可作为"错位容忍"的理论框架；灰度版即 Onishi 包络（A-B5）。
- **全文**：有（IEEE 扫描版 14 页，pp. 850–863，无文字层，按页面图像加 OCR 读完全文）。**等级 A**。

**B3-2** Onishi 2002，见 A-B5。

### B4 亚像素与相位相关配准

**B4-1 Foroosh, Zerubia, Berthod 2002**
- **题录**：Extension of phase correlation to subpixel registration，*IEEE TIP* 11(3):188–200，doi:10.1109/83.988953。
- **[事实]**：基于多相分解模型，给出相位相关峰的闭式 sinc/Dirichlet 解析，要求无混叠。
- **映射**：分块估计 I 与 G 的亚像素位移 → 重采样 G → d。
- **影响 [推断]**：分块配准能把块内的平移错位降到亚像素；块内的非刚性形变和图案本身的差异不受影响。
- **全文**：有（版本未记录）。**等级 A**。

**B4-2 Guizar-Sicairos, Thurman, Fienup 2008**
- **题录**：Efficient subpixel image registration algorithms，*Opt. Lett.* 33(2):156–158，doi:10.1364/OL.33.000156。
- **[事实]**
  - 先用 FFT 上采样 κ0 = 2 得初值；一步法在初值周围 1.5×1.5 px 区域上用矩阵乘 DFT 按 κ 上采样，复杂度 O(MNκ)；两步法先在 1.5×1.5 px 区域按 κ1 ≈ κ^{1/2} 上采样，再在 (3/κ1)×(3/κ1) px 的更小区域按 κ 上采样，复杂度降为 O(MNκ^{1/2})；三种做法精度都是 1/κ，精度最终受噪声限制。
  - 出处（2026-11-30 论文研究员对照本地 `sources/guizar2008_ol.pdf` 核对，文件在 `/workspace/wafer-tiny-defect-research/research/R-001/sources/`，未入库）：κ0 = 2、一步法（1.5×1.5 px、O(MNκ)）、两步法（κ1 ≈ κ^{1/2}、3/κ1 × 3/κ1、O(MNκ^{1/2})）、精度 κ^{−1} 对 FFT 法与一步、两步 DFT 法相同、“Ultimately the registration accuracy will be limited by noise.” 均在 p.157；p.156 为传统 FFT 上采样法的步骤与复杂度。
- **映射**：同 B4-1，计算更省。
- **全文**：有（*Opt. Lett.* 期刊版 PDF，3 页，`sources/guizar2008_ol.pdf`，sha256 87fb62c4…7091）。**等级 A**（阅读范围：pp.156–158 全文）。

**旁证**：Hiroi 1994、2002（A-B1、A-B2）。

### B5 光流与局部位移

**B5-1 Farnebäck 2003**
- **题录**：Two-frame motion estimation based on polynomial expansion，*SCIA 2003*（LNCS），pp. 363–370，doi:10.1007/3-540-45103-X_50。
- **[事实]**
  - 式 (2)–(8)：局部二次多项式展开，d = −½A⁻¹(b2 − b1)；
  - 式 (11)–(14)：邻域加权最小二乘，带置信度 e(x)；
  - 假设位移缓变。
- **映射**：稠密位移场 → warp G → d。
- **影响 [推断]**：位移缓变假设下，1–4 px 缺陷不足以单独形成位移，但邻域窗口小时会被部分吸收。应用大窗口或强平滑，并在 warp 后再做 B1 检验。
- **全文**：有（版本未记录）。**等级 A**。

**B5-2** Tsai 2012，见 A-F4。

### B6 匹配滤波与红外小目标 CFAR

**B6-1 Deshpande, Er, Venkateswarlu, Chan 1999**
- **题录**：Max-mean and max-median filters for detection of small targets，*Proc. SPIE* 3809:74–83，doi:10.1117/12.364049。
- **[事实]（摘要）**：用 max-mean 或 max-median 滤波估计背景，相减后阈值化，目标只有几个像素。
- **映射 [工程设想]**：在 d 或 z 上再做一次方向中值背景去除，用来抑制错位残差的线状结构。
- **全文**：无，仅摘要。**等级 C**。

**B6-2 Chen, Li, Wei, Xia, Tang 2014（LCM）**
- **题录**：A local contrast method for small infrared target detection，*IEEE TGRS* 52(1):574–581，doi:10.1109/TGRS.2013.2242477。
- **[事实]（摘要，IEEE Xplore 摘要文本，经 OpenAlex 2026-11-30 取得）**：提出的局部对比度度量衡量当前位置与其邻域的相异度，同时实现目标信号增强和背景杂波抑制；第二阶段用自适应阈值分割目标。更正（2026-11-30）：原写「中心块与 8 个周边块比较」，摘要未写，已删（未验证）。
- **影响 [推断]**：单幅图方法没有利用 G，作为对 z 图的后处理可能有益；单独用于有图案的晶圆背景会大量误报。
- **全文**：无，仅摘要。**等级 C**。

**旁证**：匹配滤波的传统形式见 A-L5 白化 LRT；Reed–Yu CFAR 见 A-B12。

### B7 遥感变化检测中的错位容忍

**B7-1 Dai & Khorram 1998**
- **题录**：The effects of image misregistration on the accuracy of remotely sensed change detection，*IEEE TGRS* 36(5):1566–1577，doi:10.1109/36.718860。
- **[事实]（摘要）**：要使变化检测误差 < 10%，需要配准误差 < 1/5 px。
- **影响 [推断]**：定量说明 1–3 px 错位远超可忽略范围。
- **全文**：无，仅摘要。**等级 C**。

**B7-2 Bovolo, Bruzzone, Marchesi 2009**
- **题录**：Analysis and adaptive estimation of the registration noise distribution in multitemporal VHR images，*IEEE TGRS* 47(8):2658–2671，doi:10.1109/TGRS.2009.2017014。
- **[事实]**：性质 1–4 指出：
  - 配准噪声集中在边界和细节处，在更粗的尺度上消失；
  - 真实变化随尺度变化缓慢。
- **[原文判定步骤]**（2026-11-30 论文研究员核对本地 `sources/bovolo2009_tgrs.pdf`，IEEE Xplore 出版版，14 页，sha256 ba564b8e…6c4690，文字层）：
  - p.2659 脚注 1：“It is worth noting that in this paper, we do not present a change-detection technique, but we focus the analysis on the RN properties and on the definition of a method for an adaptive estimation of it.”
  - p.2659 §II（所沿用的文献 [14] CVA 极坐标框架）：式 (1) “XD = X2 − X1”；式 (4) “Cn = {ρ, ϑ : 0 < ρ ≤ T and 0 ≤ ϑ < 2π}”，“This circle is centered at the origin and has a radius equal to the optimal (in the sense of the theoretical Bayesian decision theory) threshold T that separates unchanged from changed pixels.”；式 (5) “Ac = {ρ, ϑ : T ≤ ρ < ρmax and 0 ≤ ϑ < 2π}”；“different kinds of change can be isolated with a pair of threshold values (ϑk1 and ϑk2) in the direction domain”，式 (6) “Sk = {ρ, ϑ : ρ ≥ T and ϑk1 ≤ ϑ ≤ ϑk2, 0 ≤ ϑk1 < ϑk2 ≤ 2π}”。
  - p.2666 §V（式 (9) 后）：T “can be retrieved either manually or in an automatic way through one of the algorithms proposed in the literature [21], [22]”；p.2666 §VI：“a proper threshold value T on the magnitude variable was retrieved according to a trial-and-error procedure.”
  - p.2667 §VI：“such a distribution was thresholded, and the direction intervals in Ac, where p̂RN(ϑ|ρ ≥ T) was higher than a given threshold, were recognized as dominated from RN. Then, the RN maps were derived on the basis of the results obtained by thresholding p̂RN(ϑ|ρ ≥ T)”。
- **影响 [推断]**：1–4 px 缺陷在粗尺度上同样消失，所以多尺度区分法**不适用**于本任务。只取"配准噪声集中在边缘"这一结论，可用来支持按梯度或 S 分层的门限（A-L2）。
- **全文**：有（IEEE Xplore 版，本地 `sources/bovolo2009_tgrs.pdf`，页脚印「Downloaded … from IEEE Xplore」）。**等级 A**。

**B7-3 Bruzzone & Prieto 2000**
- **题录**：Automatic analysis of the difference image for unsupervised change detection，*IEEE TGRS* 38(3):1171–1182，doi:10.1109/36.843009。
- **[事实]**：用 EM 估计差分图的两类分布，得到贝叶斯门限，再用 MRF 加入空间上下文。
- **影响 [推断]**：MRF 的平滑倾向会删除孤立的 1 px 缺陷；EM 的两类分布在缺陷占比极小时难以估计。不推荐作为主要方案。（更正 2026-11-30，按 Waffle 15:40 对 review-v6 M3 的裁定改写末句。）
- **全文**：有（版本未记录）。**等级 A**。

**旁证**：LCRA（A-L1）原本即遥感方法；Townshend 1992 为 E1 [1]。

### B8 工业参考比较
代表已在上文：
- Maeda 2013（A-L2）；
- KLA US10043265B2（A-L4）；
- AMAT US11688055B2（A-L5）；
- Tsai 2012（A-F4）；
- Kim & Yoo 2014（A-F5）；
- Hiroi（A-B1、A-B2）。

不另行补充。

---

## 5. 汇总表

| 编号 | 文献 | 线 | 方向 | 输入可映射 | 1–3 px 错位 | 1–4 px 缺陷 | 全文 | 等级 |
|---|---|---|---|---|---|---|---|---|
| A-B1 | Hiroi 1994 | A 向后 | 亚像素配准 | G 预处理 | 改善（全局） | 中性 | 仅摘要 | C |
| A-B2 | Hiroi 2002 | A 向后 | 局部配准 | G 预处理 | 改善（局部） | 中性 | 仅摘要 | C |
| A-B3 | Xie 2000 | A 向后 | 自生成模板 | 替代 G | 无错位，限周期图案 | 可 | 仅摘要 | C |
| A-B4 | Guan 2003 | A 向后 | golden block | 替代 G | 同上 | 可 | 仅摘要 | C |
| A-B5 | Onishi 2002 | A 向后 | 灰度形态容差 | I,G,S | r ≥ 错位时容忍 | r 大时吞缺陷 | 仅摘要 | C |
| A-B6 | Buades 2005 MMS | A 向后 | NL 权重 | I,G,S | 搜索窗吸收 | patch 稀释 | 有（HAL 预印本 v1） | A |
| A-B7 | Buades 2005 AVSS | A 向后 | 无运动估计 | I, 多 die | 同上 | 同上 | 仅摘要 | C |
| A-B8 | Goldman 2004 | A 向后 | Mahalanobis SHT | I,G,S | 不处理 | 可 | 有 | A |
| A-B9 | Radke 2005 | A 向后 | 综述/显著性检验 | I,G,S | 要求 < 1/5 px | 可 | 有（接受稿） | A |
| A-B10 | Rosin 2002 | A 向后 | 门限 | S | 不处理 | 空间法存疑 | 期刊仅摘要 | C |
| A-B11 | Rosin 2003 | A 向后 | 全局门限评测 | d | 不处理 | 评测口径不符 | 有 | A |
| A-B12 | Reed & Yu 1990 | A 向后 | 多波段 CFAR | I,G,S | 不处理 | 可 | 仅摘要 | C |
| A-B13 | Dom 1995 | A 向后 | 综述 | — | — | — | 仅摘要 | C |
| A-F1 | Zontak 2009 SigPro (R3) | A 向前 | 多通道核 | I,G | 搜索窗 | Fig. 3 权衡 | 有 | A |
| A-F2 | Zontak 2009 MLSP | A 向前 | 核检测 | I,G | 搜索窗 | 11×11 稀释 | 有 | A |
| A-F3 | Ehret 2019 | A 向前 | NFA 门限 | I,G,S | 继承 Zontak | patch 稀释可量化 | 有（预印本） | A |
| A-F4 | Tsai 2012 | A 向前 | 光流相异度 | I,G | 容忍错位（摘要） | LK 有 pitfall，机理未验证 | 仅摘要 | C |
| A-F5 | Kim & Yoo 2014 | A 向前 | 特征点匹配 | I,G | 不敏感 | 分辨率不足 | 仅摘要 | C |
| A-F6 | Mishne 2013 (L19) | A 向前 | 扩散映射 | — | — | — | 仅摘要 | C |
| A-F7 | Cai 2025 (R7) | A 向前 | 动态窗口 | — | — | — | 仅摘要 | C |
| A-L1 | LCRA 2012 | A 横向 | min 包络 + 亚像素 | I,G,S | r = 1 显著改善，至 3 px 有仿真 | 孤立单像素已仿真；r 大时偶然匹配 | 有 | A |
| A-L2 | Maeda 2013 | A 横向 | 分层门限 + 自参考 | I,G,S 直接对应 | 高 V 区自动提门限 | 分层门限：亚像素缺陷 14/16 | pp. 325–331（扫描，2026-11-30 重读） | A |
| A-L3 | Matsuyama 1990 | A 横向 | LPPM | I,G | ±1 px | 符号一致条件 | 仅摘要（1988 有全文） | C |
| A-L4 | US10043265B2 | A 横向 | 几何均值 + 局部 Range | I,G,(R2) | 双参考抑制 | 逐像素无稀释 | 摘要＋Table 1–3＋说明书 [0036]–[0053] 中 7 段＋权利要求 1、8、9、11、12 | A（限已读部分） |
| A-L5 | US11688055B2 | A 横向 | 白化 LRT + 罚分 | I,G,S | 罚分抑制边缘对 | 形状匹配聚能 | 说明书相关段落＋权利要求 1–20 | A |
| B1-1 | BH 1995 | B | FDR | z | 不处理 | 门限约 5σ | 有 | A |
| B1-2 | Genovese 2002 | B | FDR 相关性 | z | 不处理 | — | 有 | A |
| B1-3 | Grosjean 2009 | B | a contrario 斑点 | z | 环减偏置 | 1 px 最难（式 22） | 有（预印本） | A |
| B1-4 | Rousseeuw 1993 | B | 鲁棒尺度 | S | — | — | 首页 | C（仅首页） |
| B3-1 | Huttenlocher 1993 | B | Hausdorff | 二值 | 容忍 | — | 有（全文 14 页） | A |
| B4-1 | Foroosh 2002 | B | 相位相关 | G 预处理 | 改善 | 中性 | 有 | A |
| B4-2 | Guizar 2008 | B | 亚像素 DFT | G 预处理 | 改善 | 中性 | 有 | A |
| B5-1 | Farnebäck 2003 | B | 稠密位移 | G 预处理 | 改善 | 可能被吸收 | 有 | A |
| B6-1 | Deshpande 1999 | B | max-median | z 后处理 | — | 小目标 | 仅摘要 | C |
| B6-2 | Chen 2014 LCM | B | 局部对比 | z 后处理 | — | 小目标 | 仅摘要 | C |
| B7-1 | Dai 1998 | B | 错位影响 | — | 定量要求 | — | 仅摘要 | C |
| B7-2 | Bovolo 2009 | B | 配准噪声 | 分层依据 | 边缘集中 | 多尺度法不适用 | 有 | A |
| B7-3 | Bruzzone 2000 | B | EM + MRF | d | 不处理 | MRF 删孤点 | 有 | A |

**计数**（v1.2 起 refs.bib 共 40 条，含锚点 Zontak 2010 和 2 件专利）：
- 按线：
  - 锚点 1；
  - A 向后 13；
  - A 向前 7；
  - A 横向 6 条记录入 bib（LCRA、Maeda、Matsuyama 1988、Matsuyama 1990、2 件专利）；
  - B 线 13（B1 4、B3 1、B4 2、B5 1、B6 2、B7 3）。
- 按等级（入 bib 的 41 条，GROUP_RULE 第 3 节现行定义）：A 23（含锚点、2 件专利、v1.2 新增的 Matsuyama 1988、2026-11-30 新增的 Hamamatsu 2006 和读完全文的 Huttenlocher 1993；其中 US10043265B2 限已读部分），B 0，C 18（仅摘要 17，仅首页 1：Rousseeuw 1993）。更正（2026-11-30）：v1.2 按旧定义记为 40 条「A 23，B 17，C 0」，旧 B 即现行 C；本次新增 Hamamatsu 2006，并把仅首页的 2 条改 C。`sources/refs_check.log` 记的是 40 条时的结果（PASS 40 / FAIL 0），Hamamatsu 无 DOI，未进该脚本。

---

## 6. 未覆盖与未核实

### 题录未核实（不评等级，不入 bib）
- Onishi 等 2003，IEICE Trans. Inf. & Syst. E86-D(11):1531–1545：出版方页面有验证码，题录未能核实。

### 书目已核 Crossref，但未读到摘要或全文，未入 bib、未作方法分析

| 文献 | DOI | 原因 |
|---|---|---|
| Olivo-Marin 2002（多尺度积斑点提取，*Pattern Recognition*） | 10.1016/S0031-3203(01)00127-3 | 未取得摘要 |
| Moganti et al. 1996（PCB 检测综述，*CVIU*） | 10.1006/cviu.1996.0020 | 未取得摘要 |
| Bai & Zhou 2010（红外小目标 top-hat，*Pattern Recognition*） | 10.1016/j.patcog.2009.12.023 | 未取得摘要；我最初拿到的 DOI 有误，已更正 |
| Kelly 1986（自适应检测，*IEEE TAES*） | 10.1109/TAES.1986.310745 | 未读 |
| Horn & Schunck 1981（光流，*Artificial Intelligence*） | 10.1016/0004-3702(81)90024-2 | 无摘要或全文，删去 |

### 仅摘要（等级 C，均已在上文标明）
- A 向后：Hiroi 1994、Hiroi 2002、Xie 2000、Guan 2003、Onishi 2002、Buades AVSS 2005、Rosin 2002（期刊版）、Reed & Yu 1990、Dom 1995。
- A 向前：Tsai 2012、Kim & Yoo 2014、Mishne 2013、Cai 2025。
- A 横向：Matsuyama 1990。
- B 线：Deshpande 1999、Chen 2014、Dai & Khorram 1998。

### 全文只部分阅读
- Rousseeuw & Croux 1993：扫描版，只看首页。
- US11688055B2：说明书只读相关段落（Summary、FIG. 2–4E，以及含 registration 的段落）；权利要求 1–20 已读（更正 2026-11-30，原写「未通读权利要求」，依据 R-002 literature-log 第 992、1652 行）。
- US10043265B2：摘要、说明书 Table 1–3 与段 [0036]、[0037]、[0041]、[0042]、[0051]–[0053]、权利要求 1、8、9、11、12；其余未读（更正 2026-11-30，v1.4）。
- Maeda 2013：看图阅读，无 OCR；2026-11-30 重读 pp. 325–331，全部页面已读。

### 未覆盖方向
- 光学 PSF 建模的严格匹配滤波（需要本任务的成像参数，留给 S3）。
- 遥感"错位容忍"方向只收了 3 篇，未收 Townshend 1992（已是 E1 [1]）。

### 规则剔除
- 深度学习类引用工作：CycleGAN、CNN、KAN 等。
- Artola 2021（DL 归一化为主体）。

---

## 7. 给 S3 的建议评估顺序（仅建议，不做采纳结论）

1. **Maeda 2013 分层门限 + 自参考（A-L2）**
   - 与 I/G/S 的结构几乎一一对应（G = 多 die 中值，V ≈ S²）。
   - 有亚像素缺陷的定量结果（分层门限 14/16 对固定门限 3/16；组合方式只有 §4.3 的约 20% 和 75–85% 两个汇总数字）。
   - 它解决的是"错位使边缘方差变大"，与本任务的主要矛盾一致。
   - 建议先复现 T(G 亮度, S) 分层门限，再加自参考的 min 组合。
2. **LCRA / 对称 LCRA，r = 1 加 QFLCRA 亚像素，用 S 归一化（A-L1）**
   - 唯一用孤立单像素异常评估过的错位容忍方法；
   - 错位仿真至 3 px；
   - 可直接评估 r = 1、2、3 时的"吞缺陷"率。
3. **Zontak 加 Ehret NFA 门限（A-F3），并以 S 作为 σ**
   - 锚点本身的可控误报版本。
   - 建议 S3 同时比较 patch 3×3、5×5、8×8，用 §0 的稀释计算作为预期。
4. **a contrario / FDR（B1-1 至 B1-3）作用于 z = d/S**
   - Grosjean 式 (14) 圆盘减圆环核，配合 BH 或 Genovese c(V)；
   - 统计意义清楚，可以作为其他路线的统一门限层。
5. **白化 LRT 加缺陷核与垂直罚分（US11688055B2），以及局部 Range 门限（US10043265B2）**
   - 按缺陷形状聚能，避免 patch 稀释；
   - 罚分可区分错位产生的边缘正负对。
   - 需要 S3 给出缺陷核和邻域协方差的估计方式。

### 辅助评估项
- 最小值包络邻域 r 的权衡曲线，以 Zontak 2009 Fig. 3 为参照，E1 包络与 Onishi 同构。
- 分块亚像素配准作为所有路线的前处理，是否能把 1–3 px 降到 ≤ 1 px（B4-1、B4-2）。
- Bovolo 多尺度法、Bruzzone MRF、Rosin 全局门限按上文推断不适合作主路线，可在 S3 中作为反例快速验证。

## 8. 修订记录

- v1.1（2026-11-29）：按数学专家 `assessment.md` §8 勘误，论文研究员对照 `sources/` 原文逐条核对后修订（Maeda 2013 为扫描件，核对方式是看 pp. 327–330 的页面图像）。
  - E3：A-B6 补充 Zontak 式 (20) 的去噪前提（Zontak p.136）。
  - E4：A-L2 式 (2) 的剔除规则按原文改为“去掉绝对值最大的差及其 8 邻域的差”。
  - E5：A-L2 区分式 (3)（只定义 V(cat)）与门限（正文中的线性和），“或”改为“和”。
  - E6：A-L2、§5 总表和 §7 注明 14/16、3/16 属于分层门限；补充 S/N 中 N 的定义。另：14/16 是 p.329 正文印刷文字，不是看图估读。
  - E7：A-L2 补充 p.330 的 Fig. 12 和 §4.3 大量评估。
  - E8：B1-3 注明式 (22) 的出处小节。
  - E9：§0 改为精确值 3.75 DN、1.87 DN。
  - E10：A-F3 补充 Ehret Table 2，并注明数据集为合成纹理而非晶圆。
- v1.2（2026-11-29）：
  - E11：A-L2 补注 Maeda p.330 正文（59/94 = 0.63 → 36/31 = 1.16）与 Fig. 12(f) 图注（35/28）不一致。论文研究员看 p.330 页面图像核实。
  - `refs.bib` 新增 `matsuyama1988precise`（无 DOI，URL 指向 MVA 官方 PDF）；`refs_check.py` 增加无 DOI 条目的 URL 检查（下载 PDF、首页含题名即 PASS）。
  - 勘误 E18（v1.2 文字修正，技术文档工程师 S4 报告，论文研究员确认）：A-L3 的“全文”行原写 1988“不入 bib”，与同节题录行和 refs.bib 矛盾，已改为入 bib、等级 A。
- v1.3（2026-11-30，论文研究员，按 Waffle 对 `reviews-bib/r001-bib-check-v1.md` 的裁定）：
  - §0 证据等级改用 GROUP_RULE 第 3 节现行定义，旧定义原文删去，注明已被第 3 节取代；仅摘要文献（17 条）由旧 B 改记 C，§5 汇总表与计数同步。
  - A-B2 Hiroi 2002 等级改为 C（裁定 1）。
  - A-L2 Maeda 2013：重新打开原文，2026-11-30 本次阅读 pp. 325–331（裁定 2）。
  - A-L5 US11688055B2：阅读范围按 R-002 记录更新为说明书相关段落加权利要求 1–20（裁定 3）。
  - A-L4 US10043265B2：阅读范围写为摘要加 Table 1–3，权利要求未读；Table 以外的转述标为未核实（裁定 4）。
  - 全文版本：记录中查得到的补上（Theiler 作者版、Zontak 2009 SigPro 作者 PDF、Ehret arXiv v2），查不到的写「版本未记录」（裁定 5）。
  - §6 删除「Matsuyama 1988 无 DOI、未入 bib」一条，A-L3 补 1988 阅读范围（裁定 6）。
  - Huttenlocher 1993 只看首页，按 Waffle 2026-11-30 裁定改 C；Rousseeuw 1993 阅读范围相同，按同一理由改 C，待 Waffle 确认。
  - A-L6 Hamamatsu 2006：按 Waffle 2026-11-30 新裁定补入两个 bib（键 `hamamatsu2006statistical`，无 DOI），2026-11-30 重读本地全文 8 页文字层；删去 §6「无 DOI、未入 bib」一条。
  - 计数改为 41 条：A 22，B 0，C 19。
- 2026-11-30（论文研究员，审稿意见 review-v4 第七节 S6）：B4-2 Guizar-Sicairos 2008 的 [事实] 改为与 `reviews-mech/sec9-classification-math.md` 第 2 种原理（数学专家 7701805）逐字一致，把一步法 O(MNκ) 与两步法 O(MNκ^{1/2}) 分开写；出处页码核为 p.157；全文版本补为期刊版。等级不变。
- 2026-11-30（论文研究员，按 Waffle 对 M1 对照表第五节第 6 项的裁定）：A-F1 Zontak & Cohen 2009 SigPro 补 [原文判定步骤]（Algorithm 1 第 6–9 步 p.1516、p.1516 门限说明、p.1517 脚注 1）；B7-2 Bovolo 等 2009 补 [原文判定步骤]（p.2659 脚注 1 与式 (1)、(4)–(6)，p.2666 的 T 取法，p.2667 的 RN 方向区间门限）。逐字摘录，注明页码、版本与核对日期；等级不变（A）。
- v1.4（2026-11-30，论文研究员，按 `reviews/R-001/review-v4.md` 第七节）：
  - M2：A-B6 NL-means 定义出处「§1.4」改为 §5.1「Description」（HAL 预印本 hal-00271141v1 p.22–23，式无编号）；版本号补 v1。
  - S7：A-F4 Tsai 2012 按摘要改写，删去「估计位移」「流走」「交换参考与待检」；§5 汇总表同步。仍仅摘要、等级 C。
  - S8：A-B12 Reed & Yu 1990 按摘要改写，删去「局部均值和协方差未知时构造广义似然比」；「RX」名称标未验证，汇总表「CFAR/RX」改「多波段 CFAR」。仍仅摘要、等级 C。
  - S9：B6-2 Chen 2014 删去「中心块与 8 个周边块」，按摘要改写。仍仅摘要、等级 C。
  - S11：A-L4 US10043265B2 重读 Google Patents 实时页，阅读范围扩大到说明书 [0036]、[0037]、[0041]、[0042]、[0051]–[0053] 与权利要求 1、8、9、11、12；以候选为中心、33×33 示例、排除候选或 7×7 信号框三点改为已核，附原句；多通道噪声组合（Table 4）仍未验证。§5 汇总表、计数说明与 §6 同步；两个 bib 的 note 同步。
- 2026-11-30（论文研究员，随归类文件 4c565e5、ef12a75）：B4-2 [事实] 去掉「约」，写 (3/κ1)×(3/κ1) px，与归类文件第 2 种原理逐字一致；出处页码仍为 p.157。
- 2026-11-30（论文研究员，按 Waffle 11:46 裁定第 5 项）：A-B12 Reed & Yu 1990「全文」行补「Academia.edu 有第三方上传的 PDF，来源不合规，未使用」。等级不变。
- 2026-11-30（论文研究员，按 Waffle 11:46 裁定第 1 项）：A-B12 映射行「可做多通道 RX」改为「可做多通道 CFAR 检验」，[事实] 行删去「RX 检测器」名称一句，摘要里没有的名称不再使用；同一行「单通道退化为局部 z 检验」待 Waffle 与数学专家定，未动。
- 2026-11-30（论文研究员）：A-F1 注中检索计数 normaliz 由 2 处改为 1 处（pdftotext 全文复核：normalized 1 处）。
- 2026-11-30（论文研究员，按 Waffle 11:52 裁定第 4 项）：A-F1 Zontak 2009 SigPro 全文版本由「作者 PDF，technion」改为「Elsevier ARTICLE IN PRESS 版」，B7-2 Bovolo 2009 由「版本未记录」改为「IEEE Xplore 版」，均按本地文件首页与页脚确认；两份 R-001 bib 的 note 同步。
- 2026-11-30（论文研究员，按 Waffle 11:52 裁定）：A-B12 映射行「单通道退化为局部 z 检验」是恒等式，改写为「单通道（p = 1）时该统计量等于 z²（推导）」并写出式子，去掉「推断、未验证」标注；多通道一句仍标 [推断]。
- 2026-11-30（论文研究员，按 Waffle 11:52 裁定第 1 项）：A-F2 Zontak & Cohen 2009 MLSP、A-B11 Rosin & Ioannidis 2003 补 [原文判定步骤]（MLSP 式 (2) p.1、式 (3)(6) p.2、p.6 图 5 图注、p.3 SHT 的 η；Rosin p.2345、p.2347、p.2348），均对本地 PDF 核对。
- 2026-11-30（论文研究员，按 Waffle 11:52 裁定第 2 项）：B3-1 Huttenlocher 等 1993 读完全文 14 页，等级 C 升 A，阅读范围改为全文；[事实] 页码由「p.1」改为 p.850，补式 (3)、(4)、(6) 与 Algorithm 1 的出处；两份 R-001 bib 的 note 同步。
- 2026-11-30（论文研究员）：补齐 Huttenlocher 1993 升 A（`46170f0`）后漏改的四处：第 19 行等级定义说明、§5 汇总表 B3-1 行、按等级计数（A 22→23，C 19→18，仅首页 2→1）、§6「全文只部分阅读」列表。
- 2026-11-30（论文研究员，按 Waffle 12:05 定稿）：B3-1 [事实] 第 444 行「实验均为由边缘算子得到的二值图（p.858–859、p.861）」收窄为定稿句，不再引 p.859，与归类文件第 14 种 L214（`bd831a4`）一致。
