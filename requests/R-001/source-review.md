# R-001 · S0 资料审读报告（source-review）

- 需求编号：R-001
- 阶段：S0 需求立项（Waffle）
- 编写日期：2026-11-29（北京时间，UTC+8）
- 审读对象：仓库 `docs/user-provided/` 下 Fengnian 于 2026-11-29 提供的 8 份文档（commit `2e5d1eb`）
- 审读方式：Markdown 直接阅读；HTML 总库用文本提取，并解析其内嵌的 `kb-data` JSON（文献、专利、方案卡片的数据源）。文献清单按文中链接用脚本合并去重，再人工补充只有文字、没有链接的条目。
- 范围限制：本阶段**没有上网**，所有 DOI、专利号、作者、页码都照抄原文，**没有经过核实**，统一标"待 S1 核实"。资料里写的"原文已核查/仅摘要核查"是原作者的说法，本报告无法替他们确认。没给 DOI 的一律写"未给"，没有补写。

## 0. 文档编号

为了和资料自身的叫法一致，沿用评审稿与总库对 D1–D5 的编号；另两份文档单独编号。

| 编号 | 文件名 | 版本/日期（文中自述） | 性质 |
|---|---|---|---|
| D1 | 有图案晶圆1-5px微缺陷检测_五种算法思路与可行性评估.md | 未写版本；总库附录称"2026-11 构想评估稿" | 工程构想 |
| D2 | 国外半导体晶圆检测专利调研与传统算法投产可行性分析.md | Rev.1.0，2026-11-25 | 专利调研 + 可行性 |
| D3 | 有图案晶圆微小缺陷检测_传统算法原理复现手册与优化方案.md | Rev.2.0，2026-11-25 | 文献复现手册（D4 的扩充版） |
| D4 | 有图案晶圆微小缺陷检测_文献资料与算法演进方案.md | Rev.1.0，2026-11-25 | 文献预研（D3 的前序版） |
| D5 | 有图案晶圆微缺陷检测_平移稳定特征局部统计与传统纹理模型.md | 2026-11-27 | 纹理/特征调研 |
| E1 | 残余配准误差下的晶圆微小缺陷检测.md | 2026-11-27 | 额外专稿（不在 D1–D5 名单里） |
| RV | 有图案晶圆微缺陷检测_传统算法综合技术评审稿.md | 2026-11-27 | 对 D1–D5 的综合评审 |
| KB | 有图案晶圆微缺陷检测_算法调研与方案总库.html | Rev 3.2，2026-11-27 | 离线知识库（R1–R8、L01–L25、PAT-01–20、SOL-01–12） |

所有文档都自述"未执行代码复现、真实量产图像验证或吞吐实测"。

## 1. 逐份内容概要

### D1 五种算法思路与可行性评估

**讲什么。** 从一次标定片观察出发："待测图减去 NLM（非局部均值）输出后，小缺陷在差图中保留得较好"。由此提出五条传统检测思路，并讨论怎样合成一张可解释的 mask。

**五条思路（通俗说明）：**
1. **中心留出的同图相似块预测。** 判断某个像素时，先把它和周围一小块"遮住"，只用更外圈的纹理在同一张待测图里找长得像的地方，再用这些地方的灰度预测中心本该多亮。亮度偏移用外围灰度差的中位数估计（例：两处正常结构整体差 15 DN，也能互相预测）。
2. **Golden 预选配对位置，待测图估亮度。** 先在 Golden 上找出"即使整体错位也和中心保持稳定灰度差"的偏移（例如沿同一条金属线前后的点），在线只用待测图在这些位置的灰度来预测中心。
3. **同周期、同相位预测。** 孔阵、栅线阵列里，孔中心就拿别的孔中心比；先估周期和相位，再做亮度校正。
4. **灰度面积开闭残差（Max-tree）。** 文中算例：污染区 150 DN，上面一个 170 DN 的像素；面积开运算把这个小峰削回 150，原图减开运算结果留下 20 DN。暗点用面积闭运算。
5. **外围校正 Golden。** 用外围正常像素估计增益 a 和偏移 b，预测 B(x)=a·G(u)+b，用于孤立线端、拐角，以及大面积异常的内部。

**mask 合成：** 亮、暗两个方向分别判定；不要按"哪个方法中心残差最小"来选预测器；不要删孤立像素，也不要一刀切删大连通域；Sigma 只有和残差同定义时才能直接用。

**引用：** Buades NLM（IPOL）、Ehret 2019（IPOL）、Meijster & Wilkinson 2002、Zontak & Cohen 2010；专利 US6809809B2、US20080101686A1、US20060193507A1、US7274813B2、US20250245815A1。

### D2 国外专利调研与投产可行性（Rev.1.0）

**讲什么。** 从 KLA、Applied Materials（Israel）、Samsung、TSMC、ASTI 等的专利中挑出能转成软件的传统算法，按当前业务条件评估可行性；自述不是 FTO 法律意见。

**它列的业务条件（§0.1）：** 有图案晶圆；缺陷直径约 1–2 px；对比度约 20 DN（**原文注"需确认灰度位深及定义"**）；已有 Golden 与 Sigma；粗对位残差约 1–2 px；不用深度学习；C++、可确定性回归、CPU/SIMD/多线程，必要时 GPU。

**主要方案与优先级（§1.1）：**
- P0：局部亚像素配准与误差协方差、Sigma 归一化差分与局部阈值、PSF 匹配滤波、PSF 拟合与形态复核。
- P1：Patch-to-Patch、多参考 Die、协方差白化与 GLRT。
- P2：Median 自参考、频域周期抑制、多层 Golden。

**关键公式：**
- 配准误差方差的一阶传播：σ_align² = ∇Gᵀ C_δ ∇G，再算 Z = R / sqrt(σ_image² + σ_align² + ε)。
- 20 DN 在不同差分 Sigma 下的 Z 值表：Sigma 为 2/4/5/10/20 DN 时，Z = 20/Sigma = 10/5/4/2/1。

**结构：** §3 逐项拆解 17 个专利条目；§4 可行性；§5 推荐架构（Stage A–F）；§7 研发顺序。§7 的 P0 明确要求先确认位深、Sigma 计算方式、Golden 来源、残差类型、20 DN 定义、PSF。

### D3 传统算法原理复现手册与优化方案（Rev.2.0）

**讲什么。** 以 Zontak–Cohen 的跨参考各向异性核重建（R2）为主线，为 R1–R8 每篇给出原理、伪代码、参数和数值例；之后提出组合方案 CGRR（外围上下文匹配 + 中心留出 + Sigma 加权）以及消融设计。

**R2 的核心（通俗）：** 拿待测图上一块 patch，到 Golden 的搜索范围里逐个候选位置比较平方差 e_j，换算成权重 w_j = exp(−e_j/ε)，加权平均得到重建值。所有候选都不像时，权重之和极小，就判为"不可重建"（异常候选）。

**文中算例（已复算，数字一致）：** e₁=4、e₂=16、ε=8 时，权重为 e^−0.5 和 e^−2，归一化后约 0.8176 和 0.1824；两个候选中心分别为 100、104，重建值约 100.73；测试中心为 120 时残差约 19.27 DN。

**R8（Hitachi 统计阈值）：** 每个像素用多张相邻 Die 差分，去掉最大、最小值后求均值 m 和标准差 s，阈值为 m ± k·s。文中算例 [−20,−2,0,1,3,20] 去掉两端后均值 0.5、总体标准差约 1.803；k=5 时阈值约 −8.51 和 9.51 DN（已复算，一致）。

**R7：** 自述没拿到全文，只写"工程替代方案"（结构张量分型 + 位移信息矩阵动态选窗 + 分桶分位数阈值），并明确不称为 DLA 复现。

**未定义项：** 文中写明 20 DN 是峰值还是区域平均、Sigma 生成过程、光学 PSF、生产节拍、误报预算都"尚未提供"。

### D4 文献资料与算法演进方案（Rev.1.0）

D3 的前序版本，共用 R1–R8 主线和 CGRR 主体，深度不如 D3。总库附录称它独有两处：PatchMatch 随机搜索公式，以及"1 px / 20 DN 脉冲平方能量仅 400 DN²"的说明。D4 开头说"收录此前讨论的 6.1 节全部六篇论文"，但那份"此前讨论"不在提供的资料里。

### D5 平移稳定特征、局部统计与传统纹理模型

**讲什么。** 讨论平移不变/等变特征、局部条件统计、纹理模型怎样用于单像素打分，给出 A–F 六条路线和若干辅助描述子：
- A：外围分型 + 条件共生查表，即已知外围结构时，中心灰度有多罕见。
- B：DTCWT 复小波相位估计共享位移，再算像素残差。
- C：局部频谱选带 + 保留待测图相位的重建。
- D：非整数周期斜晶格预测缺失图元（例：4.31 px 节距被截成 4 px，跨 10 个周期累积约 3 px 误差）。
- E：TEXEMS 纹理样元 / 稀疏重建。
- F：扩散映射。

**解析例（已复算，一致）：**
- 15×15 窗、向右 1 px 的位移共有 W(W−1)=210 个灰度对；改动一个像素最多改两对，总变差上界 2/210≈0.95%。
- 线内点算例：外围参考 143、145、146、147，中位数 145.5；中心 126，残差 −19.5 DN；若直接与 Golden 的 130 相减只有 −4 DN（文中注明是"构造的算例"）。
- Matsuyama 1988：0.3 μm / 0.24 μm/px ≈ 1.25 px。

### E1 残余配准误差下的晶圆微小缺陷检测（额外专稿）

**讲什么。** 专讲"粗配准后残余位移与缺陷同尺度、造成边缘虚警"的问题。
- **它写的条件：** 缺陷直径约 1–4 px；对比度"约 20"（**没写单位**）；残余平移 1–3 px，极端时 4 px。自述"这是实验设计条件，不是已验证能力"。
- **观测模型：** I(x) = G(x+δ) + D(x) + n(x)。

**方法：**
- LCRA：逐像素在搜索域里取最小异常度。半径 R 的方形搜索域有 (2R+1)² 个候选，R=1/2/3 时为 9/25/49。
- 改进版：局部共位移匹配，外围用 Huber 鲁棒拟合共同位移，中心留出评分。
- 其他：切空间距离、配准不确定性传播、匹配子空间检测（MSD/GLRT）、形态学灰度包络、双向 Chamfer、CW-SSIM、小波散射、MIND、Census/Rank、NGF、相位一致性/FSIM。

**引用：** 22 条，见 §3.2。自述只核对过 LCRA 原文正文；其余文献"主要依据出版社、作者主页、机构条目或公开摘要核对题名、来源与研究方向"。

**评审稿和总库都没有收录 E1 的方法和文献**（见 §4）。

### RV 综合技术评审稿

**讲什么。** 交叉整合 D1–D5，统一术语和坐标方向（位移一律从待测图指向参考），给全部论断打三级证据标签：【标定片观察】【文献/专利结果】【工程建议】。按五大问题（P1 错位、P2 亮度/多模态、P3 周期阵列、P4 弱信号阈值、P5 大缺陷共存/过曝/mask）重写正文。

**"已对齐的 8 项约束"（§1.1.1）：**
1. 8-bit，20 DN 为扣除背景后的单像素峰值差。
2. Golden = 多 Die 经 MAD 剔除异常后平均；在线只用单张 Golden+Sigma，不改离线训练。
3. Sigma = 多 Die 整体亚像素对位后的逐像素 MAD/截尾标准差，已含残余位移、拼图误差、工艺波动。
4. 混合图案，且有 >1 px 局部/拼图错位、亮度漂移和偶发过曝。
5. 光学 PSF 方案不可行。
6. 输出与待测图同尺寸的二值 mask。
7. 有 CUDA GPU。
8. 有标定片与部分产线图，评估以固定误报下的 FROC 为主。

**结论（§9.0）：** 首轮必测 5 个方案（CGRR 外围配准、Golden 稳定配对、中心留出 NLM、DTCWT 相位、Max-tree）、按需补充 4 个、裁剪若干。§10 是统一文献与专利索引。

### KB 算法调研与方案总库（HTML，Rev 3.2）

内容和 RV 基本一致，做成可检索的卡片：33 篇文献（R1–R8、L01–L25）、20 个专利条目（27 个公开号）、12 个工程方案（SOL-01–12），附源稿溯源台账（附录 A）和扩充模板（附录 B）。

它还给了一张 Z 值参考表：20 DN 在 S_D = 2/4/5/10/20 时 |Z| = 10/5/4/2/1；双侧 |Z|>5 的高斯尾概率约 5.73×10⁻⁷，即每 10⁸ 像素约 57 个超阈像素（已复算，一致）。文中自己也强调这个数不能当作缺陷级误报保证。

## 2. 资料中的算法思路汇总（按问题归类）

下表"出处"栏写的是原始文献或专利编号；"工程方案"指资料作者针对本项目做的改写，不是文献原文结论。

| 类别 | 思路 | 主要出处 | 性质 |
|---|---|---|---|
| 参考差分 + 统计阈值 | 每像素正常残差均值/标准差，Z 分数双侧阈值 | R8；PAT-14/15；D2 §4.1；D3 §9.2.3 | 文献/专利 + 工程改写 |
| 跨图核重建 | Golden 中搜索相似 patch 加权重建，不可重建即异常 | R2、R3、R1 | 文献 |
| 外围定参考、中心留出 | 外围估位移/亮度，中心只用于打分（CGRR、SOL-01、E1 局部共位移） | D3 §10、D1 ⑤、E1 §2.2 | 工程方案 |
| 配准容忍 | LCRA 逐点最小化；形态学灰度包络；Matsuyama 局部扰动容忍 | E1 [4]、L03 | 文献 + 工程改写 |
| 配准误差建模 | σ_align² 一阶传播；切空间距离；位移干扰正交投影 | D2 §4.2、E1 §3–5、PAT-17 | 工程方案 + 理论文献 |
| 同图自参考 | NLM 残差、中心留出相似块、Median 自参考 | R1、L01、PAT-11、D1 ① | 文献 + 工程方案 |
| Golden 配对 | 预选位移稳定配对，在待测图取亮度 | PAT-03、D1 ② | 工程方案 |
| 周期结构 | 频谱估周期、模板重建、斜晶格、cell-to-cell | R6（仅传统前端）、L12–L15、PAT-12/13 | 文献/专利 |
| 相位/多尺度 | DTCWT 复相位共享位移、CW-SSIM | L07–L09、E1 [14] | 文献 + 工程改写 |
| 弱信号增强 | 匹配滤波、协方差白化、GLRT、匹配子空间 | PAT-16/17、E1 [11][12] | 专利/理论 |
| 形态学 | 灰度面积开闭（Max-tree） | L02、D1 ④ | 文献 + 工程改写 |
| 纹理/统计描述 | GLCM 条件查表、Bui & Apley 残差监控、TEXEMS、扩散映射、LBP、Census、MIND、Gabor、Texton、散射 | L04–L06、L16–L25 | 文献（多为非晶圆领域） |
| 复核/定位 | 亚像素定位、PSF 拟合分类、版图边界过滤 | PAT-18/19/20 | 专利 |
| 多参考 | 多 Die、层级 Golden、双参考融合 | PAT-08/09/10/14 | 专利；超出单 Golden 条件 |

**所有算法都是非深度学习方法。** R6 原文含 Faster R-CNN，资料声明只取其传统前端。

## 3. 引用文献与专利清单（合并去重）

**说明。**
- "出现于"一栏用脚本按文中链接匹配得出，只用文字提到、没有附链接的引用可能漏计。
- "DOI（原文给出）"照抄原文，没给就写"未给"。
- "资料自述核查级别"是 KB 卡片里原作者的标注，**本阶段未复核**，全部待 S1 核实。

### 3.1 学术文献：KB 已收录的 33 篇（R1–R8、L01–L25）

| 编号 | 作者 | 年份 | 题名 | 出处 | DOI（原文给出） | 出现于 | 资料自述核查级别 |
|---|---|---|---|---|---|---|---|
| R1 | Buades, A., Coll, B., Morel, J.-M. | 2005 / 2010 / 2011 | A Non-Local Algorithm for Image Denoising（含 SIAM Review 2010 / IPOL 2011 变体） | CVPR 2005; SIAM Review 52(1):113–147 (2010); IPOL 2011 | 10.1109/CVPR.2005.38；10.1137/090773908；10.5201/ipol.2011.bcm_nlm | D1、D3、D4、RV、KB | 原文已核查 |
| R2 | Zontak, M., Cohen, I. | 2008 online / 2010 | Defect Detection in Patterned Wafers Using Anisotropic Kernels（含 Zontak 2008 硕士论文 R2a） | Machine Vision and Applications 21:129–141 | 10.1007/s00138-008-0146-y | D1、D3、D4、D5、RV、KB | 原文已核查 |
| R3 | Zontak, M., Cohen, I. | 2009 | Defect Detection in Patterned Wafers Using Multichannel Scanning Electron Microscope | Signal Processing 89(8):1511–1520 | 10.1016/j.sigpro.2009.02.010 | D3、D4、RV、KB | 原文已核查 |
| R4 | Barnes, C., Shechtman, E., Finkelstein, A., Goldman, D. B. | 2009 / 2010 | PatchMatch: A Randomized Correspondence Algorithm（含 Generalized PatchMatch R4a） | ACM TOG 28(3) (2009); ECCV 2010 (R4a) | 10.1145/1576246.1531330 | D3、D4、RV、KB | 原文已核查 |
| R5 | He, K., Sun, J., Tang, X. | 2010 / 2013 | Guided Image Filtering（导向图像滤波） | ECCV 2010; IEEE TPAMI 35(6) (2013) | 10.1109/TPAMI.2012.213 | D3、D4、RV、KB | 原文已核查 |
| R6 | Zheng, Zhang | 2023 | Wafer Surface Defect Detection Based on Background Subtraction and Faster R-CNN（仅取传统前端） | Micromachines 14(5), 905 | 10.3390/mi14050905 | D3、D4、RV、KB | 原文已核查 |
| R7 | Cai, X., Chen, Y., Yao, Z., Wang, Y. | 2025 | Defect Detection in Patterned Wafers Using Dynamic Local Adaptive Sensitivity Adjustment | IEEE Transactions on Instrumentation and Measurement 74 | 10.1109/TIM.2025.3604128 | D3、D4、RV、KB | 仅摘要核查 |
| R8 | Hamamatsu, A., Shibuya, H., Oshima, Y., Maeda, S., Nishiyama, H., Noguchi, M. | 2006 | Statistical Threshold Method for Semiconductor Inspection（Hitachi 暗场统计阈值） | 12th Asia-Pacific Conference on NDT (APCNDT), Auckland | 未给 | D3、D4、D5、RV、KB | 原文已核查 |
| L01 | Ehret, T. et al. | 2019 | Image Anomaly Detection Using Residuals | Image Processing On Line (IPOL) 2019/263 | 未给 | D1、RV、KB | 原文已核查 |
| L02 | Meijster, A., Wilkinson, M. H. F. | 2002 | A Comparison of Algorithms for Connected Set Openings and Closings（Max-tree） | IEEE TPAMI | 未给 | D1、RV、KB | 原文已核查 |
| L03 | Matsuyama, T. et al. | 1988 | Optical Wafer Inspection with Local Perturbation Tolerance | IAPR Workshop on Machine Vision Applications (MVA 1988) | 未给 | D5、RV、KB | 原文已核查 |
| L04 | Haralick, R. M., Shanmugam, K., Dinstein, I. | 1973 | Textural Features for Image Classification（灰度共生矩阵 GLCM） | IEEE TSMC 3(6):610–621 | 10.1109/TSMC.1973.4309314 | D5、RV、KB | 原文已核查 |
| L05 | Bui, A. T., Apley, D. W. | 2018 | A Monitoring and Diagnostic Approach for Stochastic Textured Surfaces | Technometrics 60(1):1–13 | 10.1080/00401706.2017.1302362 | D5、RV、KB | 原文已核查 |
| L06 | Bourgeat, P. et al. | 2004 | Optical Wafer Texture Segmentation（光学晶圆小波纹理分区） | Journal of Electronic Imaging | 10.1117/1.1762518 | D5、RV、KB | 原文已核查 |
| L07 | Kingsbury, N. | 2001 / 2014 | Complex Wavelets for Shift Invariant Analysis and Filtering of Signals（双树复小波 DTCWT） | Applied and Computational Harmonic Analysis 10:234–253 | 10.1006/acha.2000.0343 | D5、RV、KB | 原文已核查 |
| L08 | Sampat, M. P. et al. | 2009 | Complex Wavelet Structural Similarity (CW-SSIM) | IEEE Transactions on Image Processing | 10.1109/TIP.2009.2025923 | D5、RV、KB | 原文已核查 |
| L09 | Fleet, D. J., Jepson, A. D. | 1990 | Computation of Component Image Velocity from Local Phase Information | IJCV 5(1):77–104 | 未给 | D5、RV、KB | 原文已核查 |
| L10 | Maeda, S. et al. | 2013 | 暗场 LSI 逐像素自适应切换同图自参考与 Golden 检测 | Journal of the Japan Society for Precision Engineering (JJSPE) 79(4):325 | 10.2493/jjspe.79.325 | D5、RV、KB | 原文已核查 |
| L11 | Yeh, C.-H. et al. | — | A Wavelet-Based Approach in Detecting Visual Defects on Semiconductor Wafers | Semiconductor Wafer Inspection Research | 未给 | D5、RV、KB | 原文已核查 |
| L12 | Tsai, D.-M., Huang, C.-K. | 2019 | Defect Detection in Electronic Surfaces Using Template-Based Fourier Image Reconstruction | IEEE TCPMT 9(1) | 10.1109/TCPMT.2018.2873744 | D5、RV、KB | 原文已核查 |
| L13 | Tsai, D.-M., Perng, C.-Y. | 2013 | Two-Dimensional Periodic Pattern Multi-Passband Fourier Filtering | Machine Vision and Applications | 未给 | D5、RV、KB | 原文已核查 |
| L14 | Xie, X., Guan, L. | 2000 | A Golden-Template Self-Generating Method for Patterned Wafer Inspection | Machine Vision and Applications 12:149–156 | 10.1007/s001380050133 | D5、RV、KB | 原文已核查 |
| L15 | Hays, J., Leordeanu, M., Efros, A. A., Liu, Y. | 2006 | Discovering Texture Regularity as a Higher-Order Correspondence Problem（近规则斜晶格） | ECCV 2006 | 未给 | D5、RV、KB | 原文已核查 |
| L16 | Xie, X., Mirmehdi, M. | 2007 | TEXEMS: Texture Exemplars for Defect Detection on Random Textured Surfaces | IEEE TPAMI 29(8):1454–1464 | 10.1109/TPAMI.2007.1038 | D5、RV、KB | 原文已核查 |
| L17 | Tong, L. et al. | — | Fabric Defect Detection Using Nonlocal Sparse Representation | Hong Kong PolyU Publication | 未给 | D5、RV、KB | 原文已核查 |
| L18 | Coifman, R. R., Lafon, S. | 2006 | Diffusion Maps（扩散映射理论基础） | Applied and Computational Harmonic Analysis 21(1):5–30 | 10.1016/j.acha.2006.04.006 | D5、RV、KB | 原文已核查 |
| L19 | Mishne, G., Cohen, I. | 2013 / 2014 | Multiscale / Multi-Channel Wafer Defect Detection Using Diffusion Maps | IEEE JSTSP (2013); IEEEI 2014 | 10.1109/EEEI.2014.7005897 | D5、RV、KB | 原文已核查 |
| L20 | Zabih, R., Woodfill, J. | 1994 | Non-parametric Local Transforms for Computing Visual Correspondence（Census / Rank） | ECCV 1994 | 未给 | D5、RV、KB | 原文已核查 |
| L21 | Ojala, T., Pietikäinen, M., Mäenpää, T. | 2002 | Multiresolution Gray-Scale and Rotation Invariant Texture Classification with LBP | IEEE TPAMI 24(7):971–987 | 10.1109/TPAMI.2002.1017623 | D5、RV、KB | 原文已核查 |
| L22 | Heinrich, M. P. et al. | 2012 | MIND: Modality Independent Neighbourhood Descriptor for Multi-Modal Deformable Registration | Medical Image Analysis 16(7):1423–1435 | 10.1016/j.media.2012.05.008 | D5、RV、KB | 原文已核查 |
| L23 | JOSA A Texture Inspection Study | 2009 | Gabor 多方向带通滤波纹理异常分割 | Journal of the Optical Society of America A 26(9):1967 | 10.1364/JOSAA.26.001967 | D5、RV、KB | 原文已核查 |
| L24 | Varma, M., Zisserman, A. | 2005 | A Statistical Approach to Texture Classification from Single Images（Texton） | IJCV 62(1–2):61–81 | 未给 | D5、RV、KB | 原文已核查 |
| L25 | Portilla, J., Simoncelli, E. P. (2000); Mallat, S. (2012) | 2000 / 2012 | Parametric Texture Model Based on Joint Statistics（Portilla–Simoncelli）与 Group Invariant Scattering（Mallat） | IJCV 40(1):49–70 (2000); CPAM (2012) | 10.1023/A:1026553619983 | D5、RV、KB | 原文已核查 |
**对上表的补充说明：**
- L13 没有 doi.org 链接，但出版社链接路径里含 `10.1007/s00138-012-0425-5`，待 S1 确认是不是它的 DOI。
- L20（Zabih & Woodfill 1994）在 KB 里没给 DOI，E1 [18] 给了 `10.1007/BFb0028345`。
- L22（MIND）在 E1 [17] 里也被引用，E1 只给了 PubMed 链接。
- L25 的 Mallat 2012 在 KB 里只给了预印本链接，E1 [15] 给了 DOI `10.1002/cpa.21413`。
- R2 包含 R2a（Zontak 2008 硕士论文），D3 自述"未逐章审核"。
- R4 包含 R4a（Generalized PatchMatch 2010），只给了项目页，没有 DOI。
- R1 合并了三个版本：CVPR 2005、SIAM Review 2010（题名为 *Image Denoising Methods. A New Nonlocal Principle*）、IPOL 2011（题名为 *Non-Local Means Denoising*）。

### 3.2 学术文献：只在 E1 中出现、KB/RV 未收录的 16 篇

E1 共有 22 条引用，其中 [2][3][5] 是专利，列在 §3.4。[15][17][18] 与 KB 的 L25、L22、L20 重叠，不在本表重复。

| E1 编号 | 作者 | 年份 | 题名 | 出处 | DOI（原文给出） |
|---|---|---|---|---|---|
| [1] | Townshend, Justice, Gurney, McManus | 1992 | The Impact of Misregistration on Change Detection | IEEE TGRS 30(5):1054–1060 | 10.1109/36.175340 |
| [4] | Theiler, Wohlberg | 2012 | Local Co-Registration Adjustment for Anomalous Change Detection | IEEE TGRS 50(8):3107–3116 | 10.1109/TGRS.2011.2179942 |
| [6] | Simard, LeCun, Denker, Victorri | 2000 | Transformation Invariance in Pattern Recognition: Tangent Distance and Propagation | Int. J. Imaging Systems and Technology 11(3):181–197 | 未单独给出（出版社链接路径含 `10.1002/1098-1098(2000)11:3<181::AID-IMA1003>3.0.CO;2-E`） |
| [7] | Vural, Frossard | 2014 | Analysis of Image Registration with Tangent Distance | SIAM J. Imaging Sciences（卷期未给） | 10.1137/140974559 |
| [8] | Lucas, Kanade | 1981 | An Iterative Image Registration Technique with an Application to Stereo Vision | IJCAI, 674–679 | 未给 |
| [9] | Baker, Matthews | 2004 | Lucas-Kanade 20 Years On: A Unifying Framework | IJCV 56:221–255 | 10.1023/B:VISI.0000011205.11775.FD |
| [10] | Theiler | 2008 | Sensitivity of Anomalous Change Detection to Small Misregistration Errors | Proc. SPIE 6966, 69660X | 未给 |
| [11] | Scharf, Friedlander | 1994 | Matched Subspace Detectors | IEEE TSP 42(8):2146–2157 | 10.1109/78.301849 |
| [12] | Harsanyi, Chang | 1994 | Hyperspectral Image Classification and Dimensionality Reduction: An Orthogonal Subspace Projection Approach | IEEE TGRS（卷期未给） | 未给 |
| [13] | Borgefors | 1988 | Hierarchical Chamfer Matching | IEEE TPAMI 10(6):849–865 | 10.1109/34.9107 |
| [14] | Wang, Simoncelli | 2005 | Translation Insensitive Image Similarity in Complex Wavelet Domain | ICASSP, II-573–576 | 未给 |
| [16] | Andreux et al. | 2020 | Kymatio: Scattering Transforms in Python | JMLR 21(60):1–6 | 未给 |
| [19] | Haber, Modersitzki | 2007 | Intensity Gradient Based Registration and Fusion of Multi-modal Images | Methods of Information in Medicine 46(3):292–299 | 未给 |
| [20] | Kovesi | 1999 | Image Features from Phase Congruency | Videre 1(3) | 未给 |
| [21] | Zhang, Zhang, Mou, Zhang | 2011 | FSIM: A Feature Similarity Index for Image Quality Assessment | IEEE TIP 20(8):2378–2386 | 未给 |
| [22] | Ledoit, Wolf | 2004 | A Well-conditioned Estimator for Large-dimensional Covariance Matrices | J. Multivariate Analysis 88(2):365–411 | 10.1016/S0047-259X(03)00096-4 |

（共 16 行。E1 自述只读过 [4] 的正文，其余按出版社、作者主页、机构条目或摘要核对题名。）

### 3.3 其他仅以链接出现的资料

- D5 另附三个链接：arXiv 1702.02966（Bui & Apley 预印本，即 L05）、布里斯托大学 TEXEMS 条目（即 L16）、CMU texture_matching.pdf（Hays 等，即 L15）。它们只是同一文献的不同入口，不算新文献。
- D1、D5 里的站内链接指向英文文件名，例如 `./Wafer_MicroDefect_Traditional_Algorithm_Reproduction_Rev2.md`、`./Patterned_Wafer_NonDL_Patent_Feasibility_Review_Rev1.md`、`./晶圆微缺陷检测_算法构想与可行性评估.md`。仓库里的文件已改成中文可读名，这些链接在仓库内都失效。

### 3.4 专利：KB 已收录的 20 个条目（27 个公开号）

| 编号 | 公开号（原文给出） | 申请人（原文写法） | 题名/主题 | 出现于 |
|---|---|---|---|---|
| PAT-01 | US20030063190A1 / WO1997013370A1 | KLA | Alignment Correction Prior to Image Sampling | D2、RV、KB |
| PAT-02 | US11049745B2 | KLA | Defect-Location Determination Using Correction Loop for Pixel Alignment | D2、RV、KB |
| PAT-03 | US20080101686A1 | 半导体检测相关 | 晶圆相对灰度、方向斜率与非相邻像素比较 | D1、D5、RV、KB |
| PAT-04 | US9367911B2 / JP6420529B2 | Applied Materials Israel | Patch-to-Patch Defect Detection | D2、RV、KB |
| PAT-05 | US9235885B2 | Applied Materials Israel | Patch-Based Defect Detection（Golden 内搜索相似上下文参考群） | D2、RV、KB |
| PAT-06 | US7274813B2 | 半导体检测相关 | 晶圆比对前局部亮度增益与偏移匹配校正 | D1、RV、KB |
| PAT-07 | US20250245815A1 | 半导体检测相关 | 大缺陷与错位共存时的分块判断架构 | D1、RV、KB |
| PAT-08 | US7200258B2 | Samsung | Method for Selecting Reference Images and Inspecting Wafer Patterns（晶圆分区多参考） | D2、RV、KB |
| PAT-09 | US8401272B2 | ASTI / Semiconductor Tech and Instruments | Patterned Wafer Defect Inspection System and Method（三层层级 Golden） | D2、RV、KB |
| PAT-10 | US11803961B2 | Applied Materials Israel | Die-to-Multi-Die Wafer Inspection | D2、RV、KB |
| PAT-11 | US6809809B2 | 光学检测设备相关 | Optical Method and Apparatus for Inspecting Large Area Planar Objects | D1、D2、RV、KB |
| PAT-12 | US20060193507A1 | 半导体检测相关 | 晶圆 Cell-to-Cell 同周期重复单元比较 | D1、D5、RV、KB |
| PAT-13 | CN118918059A | 晶圆检测相关（中国公开） | 晶圆分区频谱与自适应频域滤波因子 | D5、RV、KB |
| PAT-14 | US10043265B2 / WO2017161132A1 | KLA | Local Adaptive Threshold Defect Detection | D2、RV、KB |
| PAT-15 | US10535131B2 | KLA | Region-Adaptive Defect Detection | D2、RV、KB |
| PAT-16 | US9734422B2 / WO2016077487A1 | KLA | Digital Matched Filter | D2、RV、KB |
| PAT-17 | US20220237758A1 / US11688055B2 | Applied Materials Israel | Methods and Systems for Analysis of Wafer Scan Data（协方差白化与正交形态评分） | D2、RV、KB |
| PAT-18 | US9875536B2 / WO2016161181A1 | KLA | Sub-pixel and Sub-resolution Localization of Defects on Patterned Wafers | D2、RV、KB |
| PAT-19 | US10957035B2 / WO2020112922A1 | KLA | Defect Classification by Fitting Optical Signals to a PSF | D2、RV、KB |
| PAT-20 | US9057965B2 | TSMC | Method of Generating a Set of Defect Candidates for Wafer（版图/拼接边界过滤） | D2、RV、KB |
**只在 E1 中出现、KB 未收录的 3 个专利：**

| E1 编号 | 公开号 | 题名（原文） | 申请人 |
|---|---|---|---|
| [2] | JP4060558B2 | Defect inspection method and apparatus | 原文未写 |
| [3] | JP4013510B2 | Defect inspection method and apparatus | 原文未写 |
| [5] | US20060193506A1 | Method and apparatus for detecting defects in wafers including alignment of the wafer images so as to induce the same smear in all images | 原文未写 |

**合计（去重后）：** 学术文献 33 + 16 = 49 条（其中 R1、R2、R4 各含多个版本或附属资料）；专利 20 + 3 = 23 个条目，30 个公开号。这些都没有核实。

## 4. 文档之间的重叠与矛盾

### 4.1 重叠

- **D3 ⊃ D4。** D3 是 D4 的扩充版，共用 R1–R8 主线、CGRR 主体和大段文字。
- **RV 与 KB 内容基本相同。** 二者都整合了 D1–D5，KB 是 RV 的卡片化版本，文献编号相同。
- **同一组业务假设在各稿反复出现。** 包括：有 Golden/Sigma、粗对位后仍有残差、约 20 DN、不用深度学习。
- **唯一的现场证据被多稿引用。** D1、D5、RV、KB 都引用同一条"标定片 I − NLM(I) 保留小缺陷"的定性观察。
- **"外围定参考、中心留出打分"是共识主线。** D1 ①⑤、D3 CGRR、D5 A、E1 §2.2、RV §5.1 都这样主张。
- **E1 与 RV"问题一"（错位误报）主题重叠，但方法互不引用。** RV/KB 没有收录 LCRA、切空间距离、匹配子空间检测；E1 也没有引用 D1–D5。

### 4.2 矛盾或口径不一致

| # | 事项 | 各稿说法 | 影响 |
|---|---|---|---|
| C1 | 缺陷尺寸 | D2/D3/D4：直径约 1–2 px；D1/D5/RV/KB：bbox 1–5 px，重点是 1 px 孤点；E1：直径约 1–4 px | 决定中心保护区大小、模板尺度和验证分层，需要 Fengnian 确认 |
| C2 | 残余配准误差 | D2/D3/D4：约 1–2 px，以平移为主；RV/KB：>1 px 局部/拼图错位加非刚性形变；E1：1–3 px，极端 4 px | 决定搜索半径（E1：R=1/2/3 对应 9/25/49 个候选）和形变模型 |
| C3 | 20 DN 的定义与位深 | D2：需确认位深及定义；D3/D4：暂按 8-bit 等效，峰值还是区域平均未定；RV/KB：已对齐为 8-bit、扣背景后的单像素峰值差；E1："约 20"，没写单位 | RV/KB 说"已对齐"，但没说是谁、什么时候确认的，见 §5 I1 |
| C4 | Sigma 的含义 | D2/D3/D4：计算方式待确认；RV/KB：多 Die 整体亚像素对位后逐像素 MAD/截尾标准差，已含配准残差、拼图误差和工艺波动；E1："标准差图" | 直接决定 Z 分数能不能用 Sigma 计算，见 §5 I2 |
| C5 | 要不要叠加配准方差 σ_align² | D2 §4.2：建议优先实现的工程模型（同时注明 Sigma 已含配准残差时不应重复叠加）；RV §9.0：裁剪，禁止叠加 | 两种说法在"Sigma 已含配准残差"这个前提下其实一致，但这个前提本身没有核实 |
| C6 | PSF 方案 | D2：PSF 匹配滤波和 PSF 拟合列为 P0、可行性"高"；RV/KB：光学 PSF 方案当前不可行，移出主线；E1：匹配子空间检测"基于 PSF" | 前提变了，D2 的优先级排序需要按新前提重排 |
| C7 | 输出形式 | D2/D3/D4：缺陷级结果（位置、极性、幅值、分数、状态）；D1/D5/RV/KB：与待测图同尺寸的二值 mask | 本需求定为输出 mask，和 D1/D5/RV/KB 一致 |
| C8 | 算力 | D2：CPU/SIMD/多线程，必要时 GPU；RV/KB：有独立 CUDA GPU | 影响搜索规模；吞吐目标各稿都没给 |
| C9 | 优先方案 | D2 最终建议：配准误差建模 → Sigma 自适应 → 匹配滤波 → PSF 复核；D3：先复现 R2、R8；RV/KB：首轮必测 SOL-01–05 | 不同时间、不同前提下写的稿子，RV 是最新的综合版 |
| C10 | Golden 生成方式 | D2 §7：单 Die、多 Die 平均还是多片统计，待确认；RV/KB：多 Die MAD 剔除后平均；E1：多个正常 Die 的均值图 | 参与平均的 Die 数和对位方式未知 |

## 5. 审核发现的问题

### 5.1 未定义或口径未确认的指标

- **I1 "已对齐的 8 项约束"没有出处。** RV §1.1.1 和 KB §2.1 写"已对齐"，但资料里没有记录是谁确认的、在什么场合、依据什么数据。而同期的 D2/D3/D4（都是 2026-11-25）明确写着这些项"尚未提供"。本报告把它们当作"资料声称、待 Fengnian 确认"，不当作已知事实。
- **I2 Sigma 的统计含义不清楚。**
  - "MAD/截尾标准差"是两种不同的估计方法，没说用的是哪种。
  - 如果用 MAD，没说有没有乘 1.4826 换算成标准差。D3 §9.2.3 提到这个系数，但只是作为可选方法。
  - 参与统计的 Die 数、截尾比例、对位插值方式都没给。
  - Sigma 描述的是"单幅图对 Golden 的残差"还是"单幅图本身的波动"，只有 RV/KB 一句话断言。
- **I3 20 DN 和噪声水平的关系未知。** 各稿都正确指出，20 DN 能不能检出取决于同链路残差标准差 S_D（|Z| = 20/S_D）。但资料里没有任何实测 S_D 的分布，Z 值表只是假设性示例。
- **I4 误报/漏检目标没有数值。** KB/RV 说以"固定误报下的缺陷级 Recall（FROC）"为主，但误报预算和各尺寸的 Recall 下限都写着"待业务确认"。
- **I5 吞吐和延迟目标没有。** 各稿都没给节拍、图像尺寸或单片时限。
- **I6 光学条件未知。** 采样尺度（μm/px）、明场还是暗场、成像模态都没有交代。RV/KB 说"光学 PSF 不可行"，但没说是测不到还是不允许用。
- **I7 缺陷类型没有清单。** 亮/暗点之外，有没有缺失图元、桥连、划伤等类型，以及它们的尺寸分布，资料只零散提到。

### 5.2 没有实验支撑的结论

- 全部 8 份资料都自述没有代码复现、真实图像测试或吞吐测试。所有"首轮必测""P0""可行性高"之类的排序都是作者的工程判断。
- 唯一的现场证据是一次标定片 I − NLM(I) 的**定性**观察，参数、峰值保留率、误报率都未知（各稿自己也这样说明）。
- D2 §1.1 给出"可行性：高"一类评级，但没有任何量化依据。
- 各方案的复杂度和计算代价（"低至中""O(NK)"等）只是估算，没有测过。
- 所有数值算例（D1 的 150/170 DN、D3 的 100.73、D5 的 145.5 等）都是构造的说明性例子，不是实测。我复算过，算术都正确。

### 5.3 引用信息不全

- **R7（Cai 等 2025，IEEE TIM）** 只核查过摘要。D3 和 RV 都正确声明不复现原算法。这是 Fengnian 此前已知的缺口。
- **R8（Hamamatsu 等 2006）** 是会议论文，只给了 NDT.net 的 PDF 链接，**没有 DOI**，同行评审情况不明。
- **以下文献没给 DOI：** L01、L02、L03、L09、L11、L13（只有出版社链接）、L15、L17、L20、L24，以及 E1 的 [8][10][12][14][16][19][20][21]。
- **以下文献书目信息不全：**
  - L11（Yeh 等）没写年份，出处写成"Semiconductor Wafer Inspection Research"，不是期刊名。
  - L17（Tong 等）没写年份，出处是"Hong Kong PolyU Publication"。
  - L23 作者写成"JOSA A Texture Inspection Study"，实际**没有作者名**。
  - L10（Maeda 等 2013）只有中文意译题名，没给原题名。
  - R6 作者只写了"Zheng, Zhang"，没有名的缩写。
  - L06、L08 作者只写到"et al."。
  - L19 的 JSTSP 2013 版没给 DOI，只给了 IEEEI 2014 版的 DOI。
  - E1 [7] 和 [12] 没写卷期。
- **专利申请人信息不全：** PAT-03/06/07/11/12 写的是"半导体检测相关""光学检测设备相关"，PAT-13 写的是"晶圆检测相关（中国公开）"，都没写申请人；E1 的 3 个专利也没写申请人。
- **公开号相邻、需要区分：** D1 引用 US20060193507A1（cell-to-cell 比较，图 14A–14B），E1 引用 US20060193506A1（对齐以产生相同 smear）。两个号码只差 1、题名不同，需要在 S1 分别核实。
- **"原文已核查"标签没法复核。** KB 给 32/33 篇标了"原文已核查"，但有些条目连作者或年份都缺（L11、L17、L23），和"原文已核查"的说法对不上。S1 需要重新核实。

### 5.4 可疑、需要谨慎的说法

- **跨模态外推。** R2、R3、L19 是 SEM 图像，L12 是电子基板，L17 是织物，L22 是医学影像。资料本身已提醒不能外推检出率，S1/S3 需要继续遵守。
- **"光学 PSF 方案不可行"与 E1 的 MSD/GLRT、D2 的匹配滤波需要模板这一点有冲突。** 如果 PSF 确实拿不到，这些方法只能用数据反推的等效模板（RV/KB SOL-09 的写法），可行性要重新评估。
- **D2 有重复章节。** §3.9 与 §3.14 都是 US9734422B2，§3.8 与 §3.15 都是 US20220237758A1，内容有重叠，不是矛盾。
- **D4 引用了不在资料里的"此前讨论的 6.1 节"。**
- **D1/D5 的站内链接失效**（见 §3.3）。
- **高斯尾概率的用法。** KB/RV 给的双侧 |Z|>5 尾概率 5.73×10⁻⁷ 我复算过是对的；文中也已说明它不是缺陷级误报率。没发现与常识不符的计算错误。
- **不涉及深度学习。** 资料范围与需求一致，唯一含深度学习的 R6 已声明只取传统前端。

## 6. 对后续阶段的提示（S0 结论，不是调研）

1. 需求定义采用 RV/KB 最新的"单张 I + G + S → 同尺寸二值 mask"口径，和 Fengnian 本次的要求一致。C1–C10 中仍有冲突的项写进 requirement.md 的"待定义"。
2. S1 必须重新核实全部 DOI 和专利号；资料里的"原文已核查"不能直接沿用。
3. E1 的配准容忍类文献（LCRA、匹配子空间等）没有进入 RV/KB，S2 扩展时应当一并纳入比较。
