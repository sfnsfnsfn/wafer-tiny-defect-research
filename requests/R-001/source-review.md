# R-001 · S0 资料审读报告（source-review）

- 需求编号：R-001
- 阶段：S0 需求立项（Waffle）
- 编写日期：2026-11-29（北京时间，UTC+8）
- 审读对象：仓库 `docs/user-provided/` 下 Fengnian 于 2026-11-29 提供的 8 份文档（commit `2e5d1eb`）
- 审读方式：**8 份资料全文已逐段读完**（第一轮先读了结构和要点；2026-11-29 第二轮补读了 D2 §2–§9 每个专利的细节、D3 和 D4 的其余章节、D5 路线 B–F、E1 §3–§12、RV §3–§10，以及 KB 的 12 张方案卡片全文）。Markdown 直接阅读；HTML 总库用文本提取，并解析其内嵌的 `kb-data` JSON。D4 与 D3 用脚本逐行比对，只细读了 D4 独有的 84 行。文献清单先按文中链接用脚本合并去重，再用正则全文搜索补上只以文字出现的引用（§3.5）。文中算例都已复算。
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

**补读要点（§2–§9 全文，2026-11-29 补）：**
- **§3.1 US20030063190A1。**
  - 原专利是采集设备侧的采样前/中对位修正。软件侧迁移是作者的工程方案：在 [−2,2]×[−2,2] 范围内用加权 SSD 搜索整数位移，再做亚像素细化。
  - 原文提醒：插值后 Sigma 和噪声相关性都会改变，不能继续无条件使用原 Sigma。
  - 可行性评"高"，没有数据支撑。
- **§3.2 US11049745B2。** 扫描时用 Premap Swath 偏移反馈环补偿热漂移和机械漂移。软件侧迁移为 Tile 之间传递偏移、做平滑，超过物理范围时报警。
- **§3.3 US9875536B2（候选定位，不是主检测器）。** 三种亚像素定位方法：
  - 截断质心，权重 w = max(0, |D| − T₀)；
  - 模板 NCC 或 SSD；
  - 局部 DFT 带限上采样。
- **§3.4 US7200258B2。** 多参考 Die 之间的差异 d_ij = a|μ_i−μ_j| + b|s_i−s_j| + c·d_pattern，用来对晶圆分区。需要多张参考 Die。
- **§3.5 US8401272B2。** Region/Group/Master 三层 Golden 级联。作者提醒不要做成"任一层通过就放行"。
- **§3.6 US10043265B2，单 Golden 改造（工程扩展）。**
  - Z = |I−G| / sqrt(σ_D² + ε)；
  - 阈值 Th = max(T_floor, k₁σ_D, μ_local + k₂σ_local)。
  - 原文强调 σ_D 必须是 Golden 与 Inspection 的差分标准差，单图 Sigma 不能直接当差分 Sigma 用。
- **§3.7 US11803961B2。** 多参考差分向量；工程上先用 median 和 1.4826·MAD 剔除异常参考。
- **§3.8 US20220237758A1 / US11688055B2。**
  - 白化后计算 g = sᵀK⁻¹d 和正交剩余 t = d_Γ − (g/‖s_Γ‖²)·s_Γ。由于 g = s_Γᵀd_Γ，t 正好是 d_Γ 去掉模板方向后的分量，推导自洽。
  - 收缩正则 K_λ = (1−λ)K + λ·diag(K) + εI 是作者的工程建议。
- **§3.9 / §3.14 US9734422B2。**
  - 匹配滤波器 w = M⁻¹h，其中 h 由**真实同类缺陷样本**亚像素对齐后平均得到，M 在 9×9 噪声窗口内估计。
  - 对角版本 w_i = h_i / (σ_i² + ε)。
  - 原文说"窗口内像素对乘积平均"得到相关矩阵，没说要不要先去均值，所以是相关矩阵还是协方差矩阵不明确。
- **§3.10 US9367911B2。**
  - 流程：Funnel 候选 → 带中心 Hole 的 Patch → 相似 Patch → Optimal Similar Region → 局部最小二乘线性滤波 → SNR 判决；参考不足时输出 Unresolved。
  - 实施例参数：相似区域 ≥200 px、边长 ≥7 px，SNR 门限约 2–3。作者声明这些不能套用到 1–2 px 缺陷。
  - 提到"不建议整张 **100 MP** 图像暴力搜索"。
- **§3.11 US9235885B2。** 只在 Golden 内部找相似 Patch（实施例 <100 px，甚至 <40 px），再映射到待测图，用对应像素的分布定阈值。这样相似度检索不受跨图错位影响。
- **§3.12 US10535131B2。** 用 LSH / Kernelized LSH 在 Golden 中检索相似上下文；阈值取 μ + kσ 或经验分位数 Q₀.₉₉₇。
- **§3.13 US10957035B2。** 用 PSF 拟合差分响应，特征包括最大梯度间距、过峰截面积、归一化面积、拟合残差，用来区分点状 DOI 和扩展型 nuisance。
- **§3.16 US6809809B2。** Median 自参考、Laplacian 增强、周期 FFT 滤波，再做 Blob 几何筛选；只建议作为辅助通道。
- **§3.17 US9057965B2。** 需要版图或曝光场的拼接边界先验；没有先验时不要凭差分图猜边界。
- **§5 推荐架构。** 候选驱动流程：粗对位 → ±2 px 整数搜索 → 亚像素配准 → Sigma 归一化 → **初始候选生成** → Patch-to-Patch → PSF 匹配滤波/白化 → PSF 拟合 → 连通域 → 输出缺陷级结果。
- **Stage B 列出 Sigma 的四种可能定义：**
  1. Inspection 噪声的标准差；
  2. Golden 噪声的标准差；
  3. Golden 与 Inspection 差分的经验标准差；
  4. 包含工艺变化和配准误差的经验波动范围。

  原文要求不能混用。
- **§8 验证设计。**
  - 注入维度：直径 1/2 px；对比度 10–30 DN；位移 0–2 px；亚像素相位 0/0.25/0.5/0.75。
  - 消融编号 A0–A9。
  - 指标：固定 False Calls 下的缺陷级 Recall、Unresolved 比例、吞吐等；明确不要只看像素级 Precision/Recall。
  - §8.4 的注入模型 I_defect = I_normal + a(h_PSF * m) + n，要求**实测 PSF**。
- **§9 方案 A。** 配准 → 不确定性方差传播 → Sigma 差分 → 局部阈值 → PSF 匹配滤波 → PSF 复核，被描述为"依赖数据最少"。但其中两步需要缺陷模板或 PSF，这个说法内部不一致，见 §4.2 C13。


### D3 传统算法原理复现手册与优化方案（Rev.2.0）

**讲什么。** 以 Zontak–Cohen 的跨参考各向异性核重建（R2）为主线，为 R1–R8 每篇给出原理、伪代码、参数和数值例；之后提出组合方案 CGRR（外围上下文匹配 + 中心留出 + Sigma 加权）以及消融设计。

**R2 的核心（通俗）：** 拿待测图上一块 patch，到 Golden 的搜索范围里逐个候选位置比较平方差 e_j，换算成权重 w_j = exp(−e_j/ε)，加权平均得到重建值。所有候选都不像时，权重之和极小，就判为"不可重建"（异常候选）。

**文中算例（已复算，数字一致）：** e₁=4、e₂=16、ε=8 时，权重为 e^−0.5 和 e^−2，归一化后约 0.8176 和 0.1824；两个候选中心分别为 100、104，重建值约 100.73；测试中心为 120 时残差约 19.27 DN。

**R8（Hitachi 统计阈值）：** 每个像素用多张相邻 Die 差分，去掉最大、最小值后求均值 m 和标准差 s，阈值为 m ± k·s。文中算例 [−20,−2,0,1,3,20] 去掉两端后均值 0.5、总体标准差约 1.803；k=5 时阈值约 −8.51 和 9.51 DN（已复算，一致）。

**R7：** 自述没拿到全文，只写"工程替代方案"（结构张量分型 + 位移信息矩阵动态选窗 + 分桶分位数阈值），并明确不称为 DLA 复现。

**未定义项：** 文中写明 20 DN 是峰值还是区域平均、Sigma 生成过程、光学 PSF、生产节拍、误报预算都"尚未提供"。

**补读要点（§3、§4.5–§8、§11–§13 全文）：**
- **§3 R1 NLM。**
  - 公式：高斯加权 patch 距离 D，权重 w = exp(−D/h²)。D 的单位是 DN²，h 的单位是 DN。
  - 自权重采用"最大非自身权重"的约定；另设"自权重 = 1"的对照版本。
  - IPOL 噪声修正版：w = exp[−max(D − 2s_n², 0)/h²]。
  - 算例：三个候选中心 100/102/180，距离 0/4/6400，h=10。权重 1、0.9608、1.6×10⁻²⁸，预测 100.98；普通平均是 127.33。已复算，一致。
  - 初始扫参：patch 3/5/7，搜索 5/11/21，h/s_n = 0.8–2.0。作者注明不是原文最优参数。
- **§4.5 DCT 加权。** 全通权重下，由 Parseval 恒等式与 SSD 等价；低通权重会削弱微缺陷在距离中的贡献。
- **§5 R3 多通道联合似然。**
  - J = (1/K)·Σ_j Π_c w_cj。
  - 算例：两通道权重都是 [0.9, 0.1] 时联合值 0.41；改成 [0.9, 0.1] 和 [0.1, 0.9] 时联合值 0.09。已复算，一致。
  - 单相机上作者给的变体是"灰度 + Sobel 梯度"的联合代价，并声明不是 R3 原算法。
- **§6 R4 PatchMatch。**
  - 确定性伪代码：固定随机种子 12345，平局按字典序。
  - ±2 px 只有 25 个候选，建议直接穷举。
  - 每轮复杂度 O(NP(2 + log R₀))。
- **§7 R5 导向滤波。**
  - 推导 a_k = cov/(var + ε)。
  - 算例 a = 360/425 ≈ 0.8471，b ≈ 17.294，引导值 110 时预测 110.47。已复算，一致。
  - 中心留出回归是作者的工程变体，会把斜率向 0 正则化。
- **§8 R6 周期背景。**
  - 原文流程：二次频谱估周期、在 1.2 倍周期的窗口里做 Sobel 余弦匹配（示例阈值 0.9）、总最小二乘求行列交点、平铺模板。
  - 作者补全的工程约定把**合法周期限定在 [8, 128] px**（RV §6.1 照搬了这个范围），与 D5/L14 的 4.31 px 节距冲突，见 C14。
  - 算例：宽 1200、周期 20 时，一次频谱峰间隔 60 bins。已复算，一致。
- **§11–§12 实施与复杂度。**
  - 消融编号 B0–B9、V0–V7。
  - 7×7 去掉 3×3 后外环有 40 个像素，25 个位移，每个中心 1000 个距离项；**100 MP** 全图约 10¹¹ 项（作者注明不是实测性能）。
  - 用外窗 BoxSum 减中心 BoxSum，可以做到 O(NK)。
  - 主流程（§11.3）最后输出的是**缺陷级属性列表**（位置、极性、幅值、分数、来源、状态），不是 mask。
- **§13 验证。**
  - 要求用实测 PSF 注入缺陷；直径 1/2 px，另加 0.5/3/4 px；对比度 ±10 到 ±30 DN。
  - 主指标：固定每 Die 或每 10⁸ 像素误报下的缺陷级 Recall（FROC）。
- **实现依赖。** 多处写"C++17/OpenCV"（cv::dct、matchTemplate）。本需求没有规定是否允许用 OpenCV，见 requirement U15。


### D4 文献资料与算法演进方案（Rev.1.0）

D3 的前序版本，共用 R1–R8 主线和 CGRR 主体，深度不如 D3。总库附录称它独有两处：PatchMatch 随机搜索公式，以及"1 px / 20 DN 脉冲平方能量仅 400 DN²"的说明。D4 开头说"收录此前讨论的 6.1 节全部六篇论文"，但那份"此前讨论"不在提供的资料里。

**补读要点。** D4 全文 459 行已读完。我用脚本逐行比对 D3，D4 只有 84 行不在 D3 中，其余与 D3 相同。独有内容：
- 章节较短的原文摘要版 R1–R8。
- PatchMatch 随机搜索式 u_i = f(x) + wα^i R_i。
- "1 px / 20 DN 脉冲平方能量 400 DN²，Patch 变大时白噪声 SSD 的期望和方差都会增大"的说明。
- R7 摘要称"在标准晶圆数据上进行了验证"，这一句 D3 没有。
- 导向滤波目标函数写成 |ω|·εa² 的形式，与 D3 归一化后的写法等价。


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

**补读要点（路线 B–F 与辅助描述子全文）：**
- **B（DTCWT 相位）。**
  - CW-SSIM 的模长抹掉了共同相位，所以只存 S 无法恢复位移。
  - 用 q_m = Σ c·g* 的辐角估位移：在 D5 自己的约定 I(x) = G(x−δ) 下，arg q_m ≈ −k_mᵀδ。这个约定与 D2/D3/E1 的 G(x+δ) **符号相反**；RV §3.2 已用 t = −δ 统一。
  - 单条直线只能约束法向；周期纹理会有相位绕回。
- **C（频谱选带）。**
  - Tsai & Huang 原文的选频规则：待测谱在该半径上成局部峰、模板不成峰，且功率比超过 C > 1；保留功率较强一方的系数。
  - 实验：40 张无缺陷 + 55 张有缺陷的**电子产品**图像，检出宽 1 px、最短 5 px 的线状缺陷和面积 9 px 的斑点；没有孤立 1×1 px 的证据。
  - 两个工程变体：r_I（只用待测相位）和 r_Δ（用校正后的差分谱）。
- **D（斜晶格）。** u = V⁻¹(x − o)，整数部分是单元号，分数部分是相位；被检单元退出拟合。小图只剩一两个周期时，改用配方里的节距。
- **E（TEXEMS / 稀疏字典）。**
  - 算例：两类合法中心 80/150 DN 各占一半，均值 115 DN。合法的 80 偏离均值 35 DN，而异常的 115 恰好命中均值。已复算，一致。
  - 前提是有离线良品库。
- **F（扩散映射）。**
  - Mishne & Cohen 在 **36 张 200×200 SEM 图**上评估；文中的 5 px 和 20 px 是连通域面积筛选参数，不是最小可检尺寸。
  - 子采样建图后延拓可能把稀有孤点拉回正常簇（原文 §III 讨论过）。
- **辅助描述子。** Census/LBP、MIND、局部自相关、Gabor、Texton、Portilla–Simoncelli、散射。D5 的定位是"外围分型和匹配用"，最后判定仍用灰度残差。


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

**补读要点（§3–§12 全文）：**
- **§3 切空间距离。**
  - 加权最小二乘 A·δ = b，其中 A = JᵀWJ，W = diag(1/V)。
  - 逐点补偿残差 e = r − Jδ̂；配合 Lucas–Kanade 迭代。
  - 一阶近似误差 ≤ ½·sup‖H_G‖·‖δ‖²。PSF σ ≈ 1 px 时，建议在 0.25/0.5/0.75 px 测试线性化是否有效。
- **§4 配准不确定性。**
  - V_shift = ∇GᵀC_δ∇G，Z = |e| / sqrt(V₀ + V_shift)。
  - 算例：V₀ = 4，梯度 50，σ_δ = 0.3 px 时，分母 = sqrt(4 + 0.09×2500) = sqrt(229) ≈ 15.13，20 灰度的差异只得 Z ≈ 1.32；平坦区同样的差异得 Z = 10。已复算，一致。
  - 这个例子说明：方差吸收法压制边缘误报的同时，**也让边缘上的真实缺陷几乎检不出来**。
  - 局部相关用 C_r = C₀ + J·C_δ·Jᵀ，可用 Woodbury 公式求逆。
  - 原文提醒：C_δ 要从独立正常 Die 统计，不能拿搜索半径代替；Sigma 已包含配准扰动时不能重复叠加（与 RV 的结论一致）。
- **§5 匹配子空间检测（MSD/GLRT）。**
  - 白化后去掉位移子空间，T = p_⊥ᵀr_⊥ / ‖p_⊥‖。理想 H₀ 下 T ~ N(0,1)。
  - 模板保留率 η = ‖p_⊥‖² / ‖p_w‖²；η 接近 0 时标"不可判定"。
  - 对角版闭式 T = (d − cᵀA†b) / sqrt(q − cᵀA†c)。我核对过，推导自洽。
  - 模板 p = vec(h * d_k) **需要 PSF**。E1 写"优先实测 PSF，可先用高斯 PSF"。
- **§6 灰度包络（直接用到 I、G、S 三张图）。**
  - 上包络 U = max_d [G(x+d) + k·S(x+d)]，下包络 L = min_d [G(x+d) − k·S(x+d)]，响应 D = max(0, I − U, L − I)。
  - 算例：候选灰度 50 和 150、检测值 100 时，逐点最小差是 50，包络响应却是 0。已核对。
  - 建议半径 1–2 px，只用于平坦区辅助。
- **§7 双向 Chamfer。** 容差 2 px 会把小于 2 px 的边缘缺口掩盖掉；只适合做轮廓复核。
- **§8 不变特征。**
  - CW-SSIM 工程变体：中心复系数残差，中心频率 0.12/0.20/0.30 cycles/px。
  - 散射：Kymatio 默认输出会降采样。
  - MIND、Census、NGF、FSIM：只用作匹配代价，最后仍用灰度残差判定。
- **§10 Golden/Sigma 的构建。**
  - G = 均值，S² = 样本方差（除以 M−1）；新 Die 的预测方差为 (1 + 1/M)σ²。
  - 未知方差时，标准化残差服从**自由度 M−1 的 t 分布**；"M = 5 或 6 时用 3σ 推断低误报不可靠"。§10.2 也以"6 个样本、5×5 协方差秩至多为 5"举例。
  - **但实际参与的 Die 数资料没有给出**，见 U4。
- **§10.3 PSF 线索。** 原文："之前亮斑截图得到的等效高斯标准差约 1.1 px，包含目标尺寸及采样影响，只能作为初始模拟值"。这张截图**不在提供的资料里**；这个数值和 RV/KB"光学 PSF 不可行"的结论相冲突，见 C15。
- **§11 实现。** 在线流程最终输出位置、对比度、尺度、极性、置信度（缺陷列表）；使用 OpenCV 和 Eigen；不允许包络或最小差分成为不可逆的全图过滤门槛。
- **§12 验证。**
  - 消融 A0–A10；缺陷直径 1–4 px；对比度 ±5 到 ±30；初始平移 0–4 px；模拟 PSF σ = 0.6–1.2 px；噪声 σ = 1/2/3/5 灰度。
  - **误报单位是"每百万有效像素的误报对象数"**，与 D3/RV/KB 的"每 Die 或每 10⁸ 像素"不同，见 U6。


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

**补读要点（§3–§8、§9.1–§9.4、§10 全文）：**
- **§3 术语。** 把"残差标准差图 S_D"定义为"经与线上**完全相同**配准/重建链路后的正常残差标准差"。但 §1.1.1 说现有 Sigma 来自 Golden 生成链路（多 Die 整体对位后的 MAD/截尾标准差），两者不是同一条链路。RV §7.1 自己也要求新残差重新标定。术语和现有 Sigma 图存在偏差，见 C16。
- **§4 问题一（错位）。**
  - 三条禁忌：不用形态学容差、不把平移不变描述当成像素定位、不重采样待测图。
  - 路线 1A：CGRR 外围加权似然 E_A(t)，方差随候选变化时必须保留 log V 项。
  - 路线 1B：DTCWT。
  - 路线 1C：σ_align² 传播和正交投影。
  - 路线 1D：Golden 预选稳定配对。
  - 另有 R3 多特征共享位移。
- **§5 问题二（亮度/背景）。**
  - NLM 两种自权重约定；中心留出同图预测（加性偏移 b = 外围灰度差的中位数）。
  - Median 自参考只作辅助。
  - R2 三态（noCoverage / unreconstructible / valid）。
  - US9367911B2 / US9235885B2；CGRR 的 P1–P4 四种预测；全方差公式。
  - PatchMatch 不作为首选；导向滤波中心留出；外围锚点校正 Golden。
  - TEXEMS、稀疏字典、扩散映射需要良品库；多参考 Die 需要多张参考。
- **§6 问题三（周期）。** R6 前端照搬了 [8, 128] px 的周期范围；非整数周期 4.31 px；斜晶格；频谱选带（Tsai & Huang 40 + 55 张电子产品图）。
- **§7 问题四（弱信号）。** Z 值表；R8 截尾；US10043265B2 单 Golden 改造阈值（含 μ_local + k₂σ_local）；US10535131B2；R7 替代方案；条件共生；匹配滤波（"无足量真缺陷时可用**实测 PSF** 建初始模板"）；白化；PSF 拟合复核；版图边界。
- **§8 问题五（大缺陷/过曝/mask）。**
  - Max-tree 用 bbox 属性；大片均匀变暗靠外部锚点。
  - 饱和像素退出拟合，只保留暗侧判定。
  - **建议在二值 mask 之外，再输出有效范围/质量状态图**（valid、brightSaturatedOnlyDarkValid、noCoverage、unreconstructible、unresolved），用来解决"0 是正常还是不可观察"的歧义，见 U13。
  - 六条 mask 合成规范，其中第 3 条禁止用当前待检滑窗的方差定阈值。
- **§9.1 全景路线矩阵。** 第一行仍包含"配准不确定性传播 + 匹配滤波 + PSF 复核"。
- **§9.3 阶段 1 的 V4 加入了"配准不确定性方差 A2"**；§9.4 要求用**实测光学 PSF** 注入缺陷。这两点与同一文档 §9.0 的裁剪结论（不叠加 σ_align²、光学 PSF 不可行）冲突，见 C12。
- **§10 文献索引。** 与 KB 的题名和核查级别有出入，见 §5.3。


### KB 算法调研与方案总库（HTML，Rev 3.2）

内容和 RV 基本一致，做成可检索的卡片：33 篇文献（R1–R8、L01–L25）、20 个专利条目（27 个公开号）、12 个工程方案（SOL-01–12），附源稿溯源台账（附录 A）和扩充模板（附录 B）。

它还给了一张 Z 值参考表：20 DN 在 S_D = 2/4/5/10/20 时 |Z| = 10/5/4/2/1；双侧 |Z|>5 的高斯尾概率约 5.73×10⁻⁷，即每 10⁸ 像素约 57 个超阈像素（已复算，一致）。文中自己也强调这个数不能当作缺陷级误报保证。

**补读要点（12 张方案卡片全文）：**
- SOL-01 至 SOL-05 的逻辑、边界和复杂度与 RV §9.0 一致。SOL-01 写明"现有 Sigma 用作外围不稳定权重和参考基准，不再重复叠加 σ_align²"。
- **SOL-09 写"缺少可靠经验模板时不能臆造圆形高斯 PSF"**，与 E1 §5.3"可先使用高斯 PSF"相反。
- SOL-10 的裁剪理由写的是"已确认当前业务**不具备光学 PSF 标定条件**"，比 RV 的"不可行"具体一些。
- SOL-11 同时裁剪了"叠加 σ_align²"；SOL-12 裁剪了 TEXEMS、稀疏字典、扩散映射和 PatchMatch。
- 各卡片的复杂度一栏都按 CUDA GPU 撰写。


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

### 3.5 只以文字出现、没有链接的引用（全文文本搜索补充）

**搜索方法。**
- 用正则在 8 份资料和 KB 全文中检索"作者 + 年份"和"刊名 + 年份"。命中的作者年份引用**都能对应到 §3.1–§3.4 已列的条目**，没有发现新的文献。
- 另外检索了一批方法名和工具名。下面这些只以名字出现，资料没有给对应文献或链接，S1 需要时再补出处（我**没有补写任何书目信息**）：

| 名称 | 出现位置 | 用途 | 备注 |
|---|---|---|---|
| Anderson–Darling 检验、Box–Pierce 检验 | D5、RV §7.2、KB | 移动统计 | 通过 L05 Bui & Apley 间接引用 |
| Welford 递推 | D3、RV §7.2/§9.2、KB | 方差的数值稳定累加 | 无出处 |
| Woodbury 公式 | E1 §4 | 低秩协方差求逆 | 无出处 |
| LSH / Kernelized LSH | D2 §3.12、RV §7.2、KB | 上下文检索 | 只经专利 US10535131B2 引用 |
| Huber 损失 | D3、D4、RV、E1 | 稳健拟合 | 无出处 |
| Student t 分布 | E1 §10 | 小样本 Sigma 推断 | 无出处 |
| Parseval 恒等式 | D3 §4.5、RV、KB | DCT 距离等价 | 无出处 |
| FROC | D3、D4、RV、KB | 主评价指标 | 无出处 |
| Fisher 信息、结构张量 | 结构张量：D3、D4、RV；Fisher 信息：RV §7.2、KB | R7 替代方案 | 无出处 |
| Log-Gabor | E1 | 相位描述子 | 无出处（E1 [16] 是 Kovesi 相位一致性，可能相关，未核实） |
| 斜边法（PSF 测量） | E1 | PSF 估计 | 无出处 |
| Faster R-CNN | D3、D4、RV、KB | R6 的深度学习后端 | 已声明剔除；本需求不涉及 |
| Max-tree | D1、RV、KB | 已有 L02 Meijster & Wilkinson | — |
| OpenCV、Eigen、Kymatio、Google Benchmark、cuFFT | D3、E1、KB | 实现工具 | 工具，不是文献 |

**提到了但资料里没有的来源：**
- D4 "此前讨论的 6.1 节"；
- E1 §10.3 "之前亮斑截图"；
- 标定片 I − NLM(I) 的观察记录；
- RV/KB 里"已对齐的 8 项约束"的确认记录。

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
| C11 | 候选预筛（硬门控）| D2 §5：先生成初始候选，再在候选上做 Patch-to-Patch 和 PSF；D3 §11.3：先出"permissive candidates"；RV §9.2：精细步骤放在宽松预筛的 ROI 上做，但**必须验证预筛不丢真缺陷**；KB SOL-01："无需硬门控预筛"，可全图 O(NK)；RV §8.4 第 3 条和 E1 §11 都禁止不可逆的硬门控 | 输出是全图 mask，如果预筛漏掉一个 1 px 点就无法恢复。S2/S3 必须把"预筛召回率"作为单独指标 |
| C12 | RV 内部前后不一致 | RV §9.0 裁剪：不叠加 σ_align²，光学 PSF 不可行；同一文档 §9.1 第一行、§9.3 阶段 1 的 V4（加入"配准不确定性方差 A2"）、§9.4（"必须结合实测光学 PSF 注入"）仍在用这两项 | §9.1–§9.4 看起来是在裁剪之前写的，没有同步更新。以 §9.0 和 KB 的裁剪结论为准，但验证用的缺陷注入模型要另外定义，见 U10 |
| C13 | D2 方案 A"依赖数据最少" | D2 §9 推荐方案 A 的理由是依赖数据最少，但流程中的 PSF 匹配滤波和 PSF 复核需要缺陷模板或实测 PSF（D2 §3.9 要求真实缺陷样本） | D2 内部不一致。在 RV/KB 的前提下，方案 A 的后半段不可行 |
| C14 | 周期范围和非整数节距 | D3 §8.1 的工程约定（RV §6.1 照搬）：合法周期限定为整数 [8, 128] px；D5/RV §6.1/KB SOL-06 引用 L14：实际节距约 4.31 px，非整数，截成 4 px 会造成累积漂移 | 按 [8, 128] 的整数约定，4.31 px 的阵列会被判为 nonPeriodic，或者漏掉。这个范围应按配方和实际节距重新定义，并允许非整数 |
| C15 | PSF 能不能用 | RV/KB："光学 PSF 方案当前不可行"（SOL-10："不具备光学 PSF 标定条件"）；KB SOL-09："缺少可靠经验模板时不能臆造圆形高斯 PSF"；E1 §5.3："可先使用高斯 PSF"；E1 §10.3："之前亮斑截图得到等效高斯标准差约 1.1 px，只能作初始模拟值"；D2/D3/RV §9.4 的缺陷注入都要求实测 PSF | 主检测器不用 PSF 这一点各稿基本一致；但**合成缺陷注入用什么扩散模型**没有定论，而这会直接影响 S4/S5 的验证。1.1 px 的来源截图不在资料里 |
| C16 | S_D 的定义和现有 Sigma 的关系 | RV §3 把 S_D 定义为"经与线上完全相同配准/重建链路的残差标准差"；RV §1.1.1 和 KB 说现有 Sigma 是 Golden 生成时多 Die 整体对位后的 MAD/截尾标准差；RV §7.1 和 D2 Stage B 要求重新标定 | 现有 Sigma 不等于 RV 意义上的 S_D。新方法换了配准或重建链路后，Sigma 只能当先验或权重用，Z 的分母要重新标定（SOL-01 的写法与此一致） |
| C17 | 局部统计阈值 | D2 §3.6 和 RV §7.2 第 2 条保留 Th = max(T_floor, k₁S_D, μ_local + k₂σ_local)；RV §8.4 第 3 条禁止用当前待检滑窗的方差定阈值（大划伤会抬高方差，淹没旁边的小点） | μ_local 和 σ_local 是从待测图还是从 Golden/离线残差算出来的，D2 没说。如果是从待测图算的，就与 RV 的禁令冲突 |
| C18 | Z 的写法和极性 | D2 §3.6：Z = \|I−G\| / sqrt(σ_D² + ε)，取了绝对值；E1 §4：Z = \|e\| / sqrt(V₀ + V_shift)；RV §7.2/§8.4：有符号的 (I − B̂ − m_D) / sqrt(max(s_D², v_min))，亮暗两尾分开判定 | 取绝对值会丢失极性，而饱和区只能判暗侧（RV §8.3）。本需求采用有符号、分两尾的写法 |
| C19 | 形态学容差和灰度包络 | RV §4：禁止形态学容差；E1 §6：用 I/G/S 构造 ±k·S 的灰度包络（本质上就是灰度膨胀/腐蚀的容差），限定只在平坦区辅助使用；E1 §7：Chamfer 2 px 容差会掩盖缺口 | E1 自己限定了使用范围，所以不算硬冲突。但包络法是唯一同时直接用到 I、G、S 三张图的现成方法，S2 可以作为对照基线 |
| C20 | 误报的单位 | E1 §12：每百万有效像素的误报对象数；D3 §13、RV §9.4、KB：每 Die 或每 10⁸ 有效像素 | 单位不统一，数值无法直接比较；需要定一个统一口径，见 U6 |
| C21 | 位移的符号约定 | D5 路线 B：I(x) = G(x−δ)；D2/D3/E1/RV：G(x+t) | RV §3.2 已用 t = −δ 统一，影响小；实现时要统一一种约定 |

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
- **I8 PSF 线索没有原始材料。** E1 §10.3 的"亮斑截图约 1.1 px"是全部资料中唯一的 PSF 量级线索，但截图本身、拍摄条件和拟合方法都没有提供，所以不能直接当作参数使用。
- **I9 图像尺寸只有示意值。** D2 §3.10、D3 §12、RV §9.2 都用"100 MP"作为复杂度举例（7×7 外环 40 像素 × 25 个位移 × 10⁸ ≈ 10¹¹ 项，我复算过）。但真实的图像或 Tile 尺寸、位深和格式都没有给出。
- **I10 Golden 的 Die 数 M 未知。** E1 §10 用 M = 5 或 6 举例，说明此时 3σ 推断不可靠，应改用自由度 M−1 的 t 分布；KB 只写"多 Die"。M 决定 Sigma 估计是否可信，也决定 (1 + 1/M) 的修正量。
- **I11 实现依赖没有约束。** D3 写"C++17/OpenCV"，E1 写 OpenCV + Eigen、散射变换用 Kymatio，KB 写 CUDA GPU；本需求没有规定允许哪些库。
- **I12 D2 §3.9 的矩阵 M 定义不明。** 原文只说是"像素对乘积的平均"，没说要不要先去均值，所以分不清是相关矩阵还是协方差矩阵；用于白化时两者结果不同。
- **I13 二值 mask 中的 0 有歧义。** RV §8.3 指出：mask 里的 0 无法区分"判定为正常"和"不可观察"（饱和、无覆盖、无法重建）。RV 建议同时输出质量状态图，见 U13。
- **I14 多数方法稿的最终输出不是 mask。** D2、D3 §11.3、E1 §11 最终输出的都是缺陷列表（位置、极性、幅值等）。要转成同尺寸 mask，需要规定支撑像素怎么界定：是峰值像素、超阈值的连通域，还是按 PSF 足迹？RV §8.4 第 5 条要求不能把滤波器的足迹填满 mask。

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

- **RV 和 KB 对同一批文献的核查级别不一致。** L06（Bourgeat）、L09（Fleet & Jepson）、L10（Maeda）、L11（Yeh）在 RV §10.1 标为"文献核查"，在 KB 标为"原文已核查"。
- **RV 和 KB 对同一批文献的题名不一致：**
  - L15 Hays 等 2006：RV 写 *Near-Regular Texture Lattice*，KB 写 *Discovering Texture Regularity as a Higher-Order Correspondence Problem*。
  - L19：RV 拆成两篇，*Multiscale Anomaly Detection Using Diffusion Maps*（JSTSP）和 *Multi-Channel Wafer Defect Detection Using Diffusion Maps*（IEEEI 2014）；KB 合成一条 "Multiscale / Multi-Channel Wafer Defect Detection Using Diffusion Maps"。
  - L17：RV 写 "via Nonlocal Sparse Representation"，KB 写 "Using …"。
  - L10：RV 给的英文题名 *Dark-Field LSI Self-Reference & Golden Adaptive Selection* 像是意译，KB 只有中文描述。

  以上都要在 S1 以原文为准核实，本报告没有判断哪一份对。
- **RV 的 L13 标成"DOI"的链接其实是 Springer 文章页**（`link.springer.com/article/10.1007/s00138-012-0425-5`），不是 doi.org 链接。路径里的 10.1007/s00138-012-0425-5 看起来是 DOI，但未核实。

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
4. 全文补读后新增了 C11–C21。其中需要 Fengnian 定口径的三项已写进 requirement.md：
   - C14 周期范围 → U16；
   - C15 注入用的 PSF → U10；
   - C20 误报单位 → U6。

   C16 已并入 U4；I14 对应新增的 U17。C17（μ_local 的来源）属于方法设计问题，留给 S2/S3。C12 和 C13 是旧稿内部不一致，以 RV §9.0 和 KB 的裁剪结论为准。
5. S2 拓宽基准时，E1 §6 的 I/G/S 灰度包络（D = max(0, I − U, L − I)）是现成可用、只用这三张图的最简单对照基线之一，可以和"|I−G|/S 阈值"一起作为 B0 级参照。S0 只做提示，不做评估。
