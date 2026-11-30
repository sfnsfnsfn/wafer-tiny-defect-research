# R-001 · S1 基准文献（anchor）

- 需求编号：R-001；阶段 S1；负责人：论文研究员
- 版本：v1.2，2026-11-30（北京时间 UTC+8）。v1.1 按 assessment.md §8 勘误 E1–E3 修订；v1.2 按 2026-11-30 Waffle 裁定改用现行等级定义并更正阅读范围。修订记录见 §8。
- 依据：`requests/R-001/requirement.md`、`anchor-candidates.md`、`source-review.md`（commit 87a5d66）
- 核实方式：Crossref REST API 查 DOI 元数据，Google Patents 查专利号和法律状态，下载全文后用 pdftotext 抽取并对照原文。下载的全文和查询记录在 `research/R-001/sources/`。
- 证据等级：以 GROUP_RULE 第 3 节为准。**A** 为全文中的原句或实验；**B** 为由全文作出的机制推理；**C** 为仅摘要或仅引文，未验证。更正（2026-11-30）：v1.1 及以前的等级定义已被 GROUP_RULE 第 3 节取代，原文已删去（见 git 历史）；§4 表中的等级已按现行定义改记，改动处注明。

## 1. 选定的基准文献

**Zontak, M., Cohen, I. Defect detection in patterned wafers using anisotropic kernels. *Machine Vision and Applications*, 21(2):129–141, 2010.** doi:10.1007/s00138-008-0146-y。2007-04-04 收稿，2008-05-02 接收，2008-06-04 在线发表。

- Crossref 上题名、作者、卷期、页码都和资料一致，资料里没写的期号是 2。Crossref 记录的参考文献有 36 条；OpenAlex 被引次数 43（2026-11-29 查询）。
- 全文：作者主页的公开版本 https://israelcohen.com/wp-content/uploads/2018/05/MVA_Feb2010.pdf，首页印有同一 DOI。本地文件为 `sources/zontak2010_mva.pdf`，共 13 页。
- 证据等级：A。

## 2. 选择理由

1. **问题设定一样。** 原文开篇就指出，晶圆检测依赖源图和相邻 Die 参考图的精确配准，而图案差异使精确配准做不到。作者提出的方法“避免图像配准、对图案变化稳健”（Abstract），§5 实验讨论里也写明对错位稳健（misregistration）。本任务的首要难点正是 1–3 px（极端 4 px）的残余错位。
2. **在资料中分量最大。** 它是 D3/D4 的主线，D1、D5、RV、KB 都引用了它，而且候选里只有它同时满足“有图案晶圆 + 参考图比较 + 同行评审期刊 + 全文可得”。
3. **引用链便于 S2 扩展。** 向后有 36 条带 DOI 的参考文献（§5），其中包括候选 5 的 Xie & Guan 2000 [9]、日立组的 Hiroi 等 1994 [5]（与候选 L03、L10 是同一研究组），以及 NL-means 原文 Buades 等 [30, 36]。向前有 43 次被引，包括同作者的 R3。
4. **其他候选当基准有硬伤**（见 §4），更适合作为 S2 的横向路线。

选这篇**不等于**它的方法能直接用在本任务上，具体差距见 §3.3。

## 3. 核心方法摘要（按原文核对）

### 3.1 思路

把源图（待测图）每个像素周围的 patch 映射到特征空间，在参考图里以同一位置为中心的搜索区 \(N_s\) 内，用相似 patch 的加权和重建它（式 (11)）：
\[
\hat\xi_G(s)=\frac{1}{D(s)}\sum_{s'\in N_s}W(s,s')\,\xi_G(s'),\qquad
W(s,s')=\exp\!\big(-\rho(s,s')^2/\varepsilon\big),\qquad
D(s)=\sum_{s'\in N_s}W(s,s').
\]
其中 \(\rho^2=\|\xi_G(s)-\xi_G(s')\|_2^2\)（式 (12)–(13)），\(\varepsilon\) 是相似度参数。检验假设是式 (9)：H0 下至少存在一个 \(W(s,s')\neq0\)，H1 下所有权重都为 0，也就是缺陷 patch 在参考图里找不到相似者，“不可重建”。

### 3.2 Algorithm 1 要点（原文第 136 页）

逐像素构造 \(s_x\times s_y\) patch，遍历 \(N_s\) 计算权重并求和 \(S_W\)。若 \(S_W=0\)，实际用一个很小的阈值，原文举例 1e−15，就判为缺陷集合 A；否则归一化权重重建 patch 并给出差值 \(D(s)=\|\hat P_s-P_s\|^2\)。原文给出的选参原则是：\(\varepsilon\) 要足够大，才能容忍图案变化；又要足够小，才不会把缺陷也重建出来。实验里取“能让参考图用自身邻域重建”的最小 \(\varepsilon\)。搜索区至少要覆盖一个图案周期，加大搜索区能提高对图案变化的容忍度，代价是计算量。复杂度为 \(O(n\cdot m\cdot d)\)，n 是图像像素数，m 是搜索区大小，d 是特征维数。

实验参数（p.139）：图 8 为 \(\varepsilon=0.04\)，\(N_s=81\times81\)，patch \(13\times13\)；图 9 为 \(\varepsilon=0.03\)，\(N_s=151\times151\)，patch \(13\times13\)。

判据的前提（p.136）：式 (20) 的有效性分析以“先用去噪算子抑制噪声，并假设剩余噪声可忽略”为前提。原文判据针对去噪后的图像，不能直接套到带噪原图上。这和资料里写的一致。合成实验讨论了 5×5 异常配 5×5/7×7/9×9 patch 的情况，结论是 patch 应该大致覆盖异常本身。

### 3.3 与本任务的差距（S3 要逐条评估，这里只记录）

- **模态不同。** 原文是 SEM 图像（图 1），本任务是光学图像，原文的参数和性能不能外推。
- **不用 Sigma 图。** 原文的判决是“权重和是否为 0”，没有逐像素的噪声尺度。本任务的 S（MAD×1.4826）需要从别的路线引入。
- **小缺陷会被 patch 稀释（论文研究员粗估，未经实验）。** 假设背景完全相同，灰度按 [0,1]（原文没有说明灰度归一化范围，[0,1] 是本笔记的假设）、13×13 patch 中只有 1 个像素差 20 DN，则 \(\rho^2=(20/255)^2\approx0.00615\)，在 \(\varepsilon=0.04\) 下权重约为 \(\exp(-0.154)\approx0.86\)，远不是 0。照原参数，1 px 缺陷会被“重建”掉。这正是资料里“整块 patch 平方差淹没 1 px 信号”的定量形式，需要在 S3 讨论 patch 大小、\(\varepsilon\) 和特征设计。
- **输出是不可重建区域或差值 D(s)，不是二值 mask**，阈值化策略需要另行设计。
- **搜索可能吞掉缺陷。** 搜索区要大于残余错位（≥ ±4 px），但搜索区越大，在别处找到“相似”结构、把缺陷解释掉的风险越大。这一点和候选 4（LCRA）的局限同源。

### 3.4 基准文献的参考文献清单（Crossref，共 36 条）

| # | 文献 | DOI |
|---|---|---|
| 1 | Shankar & Zhong 2005, Microelectronic Eng. 77:337–346 | 10.1016/j.mee.2004.12.003 |
| 2 | Tsai & Yang 2005, Q-Q plot pattern matching, Pattern Recognit. Lett. | 10.1016/j.patrec.2005.02.002 |
| 3 | Tsai & Yang 2005, eigenvalue-based similarity, Image Vision Comput. | 10.1016/j.imavis.2005.07.014 |
| 4 | Dom & Brecher 1995, IC pattern defect inspection review, MVA | 10.1007/BF01213634 |
| 5 | Hiroi, Maeda, Kubota, Watanabe, Nakagawa 1994, LSI wafer pattern inspection, ACV | 10.1109/ACV.1994.341284 |
| 6 | Dai, Hunt, Schulze, image registration in semiconductor industry (SPIE) | 10.1117/12.479688 |
| 7 | Hiroi, Shishido, Watanabe 2002, consistency among local registration, ACV | 10.1109/ACV.2002.1182191 |
| 8 | Costa & Petrou 2000, ceramic tile registration, MVA | 10.1007/s001380050105 |
| 9 | Xie & Guan 2000, golden-template self-generating, MVA（即候选 5） | 10.1007/s001380050133 |
| 10 | Guan, Xie, Li 2003, golden-block self-refining, MVA | 10.1007/s00138-002-0086-x |
| 11 | Gleason et al., fractal encoding defect detection (SPIE) | 10.1117/12.475642 |
| 12 | Onishi et al. 2002, parallel grayscale image comparison, IECON | 10.1109/IECON.2002.1185315 |
| 13 | Chang, Lin, Jeng 2005, Hopfield NN wafer（神经网络，排除项，只记录） | 10.1109/COASE.2005.1506786 |
| 14 | Lafon, Diffusion Maps and Geometric Harmonics, PhD thesis, Yale | 无 |
| 15 | Coifman & Lafon 2006, Diffusion maps, ACHA 21(1):5–30 | 10.1016/j.acha.2006.04.006 |
| 16 | Szlam, Non-stationary analysis on datasets, PhD thesis, Yale | 无 |
| 17 | Goldman & Cohen 2004, iterative local statistics anomaly detection, Signal Process. 84(7) | 10.1016/j.sigpro.2004.04.004 |
| 18 | Hamamura et al. 2004, defect-monitoring test structure, IEEE TSM | 10.1109/TSM.2004.826996 |
| 19 | Radke et al. 2005, image change detection survey, IEEE TIP | 10.1109/TIP.2004.838698 |
| 20 | Belbachir et al. 2005, AOI system, IAS | 10.1109/IAS.2005.1518381 |
| 21 | Donoho 1995, soft-thresholding, IEEE TIT 41(3) | 10.1109/18.382009 |
| 22 | Rosin 2002, thresholding for change detection, CVIU 86(2) | 10.1006/cviu.2002.0960 |
| 23 | Rosin & Ioannidis 2003, global thresholding for change detection, PRL | 10.1016/S0167-8655(03)00060-6 |
| 24 | Kelly, adaptive detection, MIT Lincoln Lab report | 无 |
| 25 | Reed & Yu 1990, RX CFAR detection, IEEE TASSP | 10.1109/29.60107 |
| 26 | Kay, Fundamentals of Statistical Signal Processing: Detection Theory（书） | 无 |
| 27 | Poor 1994, An Introduction to Signal Detection and Estimation（书） | 10.1007/978-1-4757-2341-0 |
| 28 | Webb 2002, Statistical Pattern Recognition（书） | 10.1002/0470854774 |
| 29 | Fukunaga 1990, Introduction to Statistical Pattern Recognition（书） | 无 |
| 30 | Buades, Coll, Morel 2005, review of denoising / NL-means, MMS | 10.1137/040616024 |
| 31 | Chang, Wang, Lee 2001, JPEG quantization tables, SPIC | 10.1016/S0923-5965(00)00012-6 |
| 32 | Xianghong et al. 2003, watermarking HVS model, ICNNSP | 10.1109/ICNNSP.2003.1281162 |
| 33 | Rao, Discrete Cosine Transform（书） | 无 |
| 34 | Singer 2006, graph to manifold Laplacian, ACHA 21(1):128–134 | 10.1016/j.acha.2006.03.004 |
| 35 | Goldman, anomaly subspace detection MRF, MSc thesis, Technion | 无 |
| 36 | Buades, Coll, Morel 2005, denoising image sequences without motion estimation, AVSS | 10.1109/AVSS.2005.1577245 |

上表的 DOI 照抄 Crossref 存储的参考文献元数据，S2 收进 refs.bib 前要逐条再查。作者主页 PDF 的文末清单和这张表一致，已抽查 #22–#25 和 #35。

## 4. 全部 9 个候选的核实结果

| 候选 | 核实到的书目 / 号码 | 和资料是否一致 | 全文 | 等级 | 与本任务的贴合度 |
|---|---|---|---|---|---|
| **1 R2** Zontak & Cohen | 见 §1 | 一致（补期号 2） | 作者 PDF | A | 高：参考比较 + 容忍错位；缺 Sigma、SEM 模态 |
| **2 R8** Hamamatsu 等 2006 | 12th A-PCNDT, Auckland, 2006-11；**无 DOI**（CiteSeerX 10.1.1.216.4606 不是 DOI）；PDF https://www.ndt.net/article/apcndt2006/papers/28.pdf | 题名、作者一致。前田俊二的业绩表注明为“Short Abstract 査読”，即只评审了短摘要 | 已获取（4 页） | A（全文，无 DOI；旧记 B（无 DOI），2026-11-30 按现行定义改记。更正（2026-11-30）：「已获取（4 页）」与本地 `sources/hamamatsu2006_apcndt.pdf` 共 8 页不符，以本地文件为准；2026-11-30 重读全部 8 页文字层；按 Waffle 2026-11-30 裁定入两个 bib，键 `hamamatsu2006statistical`） | 中高：暗场光学，逐像素 μ ± kσ；原文确认要用 swath 中多 Die 的差分，去掉最大和最小值，取 3×3 邻域（见 `sources/hamamatsu2006_apcndt.txt` 第 327–338 行）。只有一张 G 时只能借用思想 |
| **3 PAT-14** US10043265B2 | 题名 *System, method and computer program product for identifying fabricated component defects using a local adaptive threshold*；KLA-Tencor Corp；发明人 Tong Huang、Xuguang Jiang、Yong Zhang；申请 2016-07-27，**授权 2018-08-07**，Google Patents 显示 Active，预计 2036-07-27 到期；同族 WO2017161132A1 存在 | 号码、申请人一致；资料里的题名是意译 | 说明书 HTML | S1 阶段只读摘要，按现行定义为 C。更正（2026-11-30）：S2 起阅读范围为摘要加说明书 Table 1–3，权利要求未读，等级 A（限 Table 1–3），见 `routes.md` A-L4 | 中高：差分 → 候选 → 局部窗口阈值。摘要确认“阈值由候选点周围局部区域决定”，双参考图融合的细节未复核 |
| **4 LCRA** Theiler & Wohlberg 2012 | IEEE TGRS 50(8):3107–3116, 2012-08, doi:10.1109/TGRS.2011.2179942 | 一致（Crossref 题名写作 *Coregistration*） | 作者版 PDF（brendt.wohlberg.net） | A | 中高：式 (2) 在半径 r 窗口内取最小异常度，确认为 \((2r+1)^2\) 个候选；非晶圆 |
| **5 L14** Xie & Guan 2000 | MVA 12(3):149–156, doi:10.1007/s001380050133 | **作者写错**：应为 **Pin Xie、Sheng-Uei Guan**，资料写作“Xie, X., Guan, L.” | Springer 付费墙，未获取，仅摘要 | C（旧记 B） | 中：只适合周期阵列 |
| 备选 L03 Matsuyama 等 | 会议版：**Yukio** Matsuyama, H. Iwata, H. Kubota, Y. Nakagawa, *Precise Visual Inspection Algorithm for LSI Wafer Patterns Using Grayscale Image Comparison*, IAPR MVA'88, Tokyo, pp. 401–404（MVA 官方 PDF）。**另有期刊版**：*Precise Visual Inspection of LSI Wafer Patterns by Local Perturbation Pattern Matching Algorithm*, Systems and Computers in Japan 21(9):99–112, 1990, doi:10.1002/scj.4690210910 | **题名错**：资料写的 *Optical Wafer Inspection with Local Perturbation Tolerance* 查不到；作者名首字母也不对 | 会议版已获取；期刊版未获取，仅摘要 | 会议版 A，期刊版 C（旧记 B） | 高（光学、局部扰动比较、0.3 μm @ 0.24 μm/px）。但原文针对 **<1 px** 错位，只做 ±1 px 的 8 方向平移加灰度平移，共 10 幅差图，正负号混合时输出 0，否则取最小绝对值。和 1–3 px 的残余差距较大 |
| 备选 L10 Maeda 等 2013 | 精密工学会誌 79(4):325–331, doi:10.2493/jjspe.79.325；原题名 **背景別しきい値設定による Die-to-Golden Die 比較と画像内自己参照比較に基づく高感度複合欠陥検査**，英文题名 *Highly-Sensitive Combined Inspection Method for LSI Patterns Based on Die-to-Golden Die Comparison with Stratified Thresholding and Self-reference Comparison*；作者 前田俊二、酒井薫、浦野隆浩 | 资料里的英文题名是意译，已按 DOI 更正 | J-STAGE PDF 已获取，但正文是扫描图像，S1 未做文字审读 | S1 阶段按现行定义为 C（旧记 B）。更正（2026-11-30）：本次重读 pp. 325–331 页面图像，等级 A，见 `routes.md` A-L2 | 待 S2：Die-to-Golden + 背景分层阈值，与本任务口径直接相关 |
| 备选 R3 Zontak & Cohen 2009 | Signal Processing 89(8):1511–1520, doi:10.1016/j.sigpro.2009.02.010 | 一致 | Elsevier ARTICLE IN PRESS 版 | A（书目、全文） | 中：多通道 SEM 扩展，本任务是单通道 |
| 备选 PAT-17 | US20220237758A1（公开 2022-07-28）与 US11688055B2（**授权 2023-06-27**，Active，预计 2041-09-17 到期）；Applied Materials Israel；发明人 Guy Shwartz、Ido Almog；题名 *Methods and systems for analysis of wafer scan data* | 一致 | 说明书 HTML | S1 阶段只读摘要，按现行定义为 C。更正（2026-11-30）：阅读范围现为说明书相关段落加权利要求 1–20，等级 A，见 `routes.md` A-L5 | 中：摘要确认是协方差 K 白化 + 缺陷核 s 的似然比近似；需要逐像素协方差，可能和 Sigma 语义对接，S2 再看 |

## 5. 为什么不选其他候选当基准

- **R8（候选 2）：** 没有 DOI，评审只针对短摘要，按 G1 的“DOI 可查”标准过不了。它是 Sigma 阈值语义的最好出处，放进 S2 横向路线。
- **US10043265B2（候选 3）：** 专利说明书没有实验数据，而且原流程需要两张参考图。另外 source-review 的 C17/C18 已经指出，单 Golden 改造会和“禁止用当前滑窗方差定阈值”的规则冲突，也会丢失极性。放进 S2 横向路线。
- **LCRA（候选 4）：** 非晶圆数据，在资料中只出现于 E1。它在错位容忍上与 R2 互补，放进 S2 横向路线，并作为遥感变化检测分支的入口。
- **Xie & Guan（候选 5）：** 本身就是 R2 的参考文献 [9]，全文拿不到，又只适合周期区。放进 S2 向后路线。
- **Matsuyama（L03）：** 期刊版有 DOI，又是光学晶圆，其实很贴合。但它的设计容差是 1 px 以内，引用链很薄（Crossref 记录 10 条参考文献、被引 3 次），期刊版全文也没拿到。它和 R2 的 [5] 属于同一日立研究组，放进 S2 横向路线。

## 6. 资料勘误（需要回写到 RV/KB 时参考）

1. L14 的作者应为 Pin Xie、Sheng-Uei Guan。
2. L03 的题名和作者有误，正确信息见 §4；另有期刊版，doi:10.1002/scj.4690210910。
3. L10 的原题名是日文，英文题名应按 J-STAGE 的写法，见 §4。
4. R8 没有 DOI，A-PCNDT 只评审了短摘要。
5. PAT-14 的正式题名不是 “Local Adaptive Threshold Defect Detection”。

## 7. 未核实与未完成

- Xie & Guan 2000 和 Matsuyama 1990 期刊版的全文没有拿到（付费墙），只核实了书目。
- Maeda 2013 的 PDF 是扫描件，没有 OCR；v1.1 按页面图像核对了 pp. 327–330 的勘误相关段落，其余页没有逐段审读。更正（2026-11-30）：论文研究员已重新打开本地 PDF，按页面图像逐页阅读 pp. 325–331，p.326 式 (1) 已核对，见 `routes.md` A-L2。
- 两件专利只核对了号码、权利人、日期、法律状态和摘要，说明书技术流程没有逐段复核，D2 的转述仍按资料原样对待。更正（2026-11-30）：此条只反映 S1 阶段。现行阅读范围为：US10043265B2 摘要加说明书 Table 1–3，权利要求未读；US11688055B2 说明书相关段落加权利要求 1–20（依据 `research/R-002/literature-log.md` 第 992、1652 行）。见 `routes.md` A-L4、A-L5。
- §3.3 的 0.86 权重是论文研究员的粗估，只用来说明量级，不是实验结果。
- 法律状态是 Google Patents 2026-11-29 页面的显示，不构成法律意见。

## 8. 修订记录

- v1.2（2026-11-30）：论文研究员按 Waffle 对 `reviews-bib/r001-bib-check-v1.md` 的裁定修订：证据等级改用 GROUP_RULE 第 3 节定义，§4 表等级按现行定义改记；§7 Maeda 2013 与两件专利的阅读范围加更正说明。旧等级定义原文删去，注明已被第 3 节取代。Hamamatsu 2006 按 Waffle 2026-11-30 新裁定入 bib，页数更正为 8 页。
- v1.1（2026-11-29）：按数学专家 `assessment.md` §8 勘误，论文研究员对照 `sources/zontak2010_mva` 原文核对后修订。
  - E1：实验参数改为“图 8：ε=0.04、81×81；图 9：ε=0.03、151×151”，两组 patch 都是 13×13（p.139 图注）。
  - E2：§3.3 注明 [0,1] 灰度范围是假设，原文未说明。
  - E3：§3.2 补充式 (20) 以去噪为前提（p.136）。
