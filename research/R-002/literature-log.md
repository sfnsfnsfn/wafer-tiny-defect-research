# R-002 文献检索日志

分工：「位置误差处理」由论文研究员负责，「不变特征」由算法工程师负责，「检测与阈值」由数学专家负责，「机制核对」由数学专家负责。
约束：只做文献调研；不编造 DOI、专利号或数字；没读到全文的标「仅摘要」，未核实的标「未验证」；不考虑深度学习；方法要能只用 I、G、S 各一张图成立。

- 日志版本：v0.4，2026-11-29（北京时间 UTC+8）。各节由对应负责人追加，不改他人已写内容。
- 修订记录：
  - v0.1（2026-11-29）：论文研究员 写入「位置误差处理」第 1 批（LCRA 系列、共位移、Tangent Distance/LK、配准不确定性；提交 `1141611`）。
  - v0.2（2026-11-29）：数学专家 补写「位置误差处理」批次 1 的机制核对（提交 `cf98523`）。
  - v0.3（2026-11-29）：数学专家 写入「检测与阈值」第 1 批（MSD/GLRT、形态学灰度包络；提交 `1fdb116`）。
  - v0.4（2026-11-29）：算法工程师 写入「不变特征」第 1 批（CW-SSIM 与复小波相位残差、Census、Rank、MIND）。


## 位置误差处理（论文研究员）

### 批次 1（2026-11-29）：LCRA 系列、Tangent Distance、局部共位移、配准不确定性来源

说明：全文 PDF 放在 `research/R-002/sources/`（被 .gitignore 忽略，不进仓库）。题录用 Crossref API 核对（2026-11-29）。「机制判断」一栏是论文研究员按原文机制做的推断，不是原文结论，等数学专家核对。

#### P1. LCRA / SLCRA / QFLCRA（局部最小差异）

| 编号 | 出处（Crossref 已核） | 阅读 |
|---|---|---|
| P1-a | Wohlberg, B., Theiler, J. (2009). Improved change detection with local co-registration adjustments. *2009 First Workshop on Hyperspectral Image and Signal Processing (WHISPERS)*, pp. 1–4. DOI 10.1109/WHISPERS.2009.5289041 | 全文（作者主页 PDF） |
| P1-b | Wohlberg, B., Theiler, J. (2010). Symmetrized local co-registration optimization for anomalous change detection. *Proc. SPIE* 7533, 753307. DOI 10.1117/12.845210 | 全文（作者主页 PDF） |
| P1-c | Theiler, J., Wohlberg, B. (2012). Local Coregistration Adjustment for Anomalous Change Detection. *IEEE TGRS* 50(8), 3107–3116. DOI 10.1109/TGRS.2011.2179942 | 全文（R-001 已入 bib，theiler2012local） |

原文要点（P1-c，均有原文位置）：
- 式 (2)：A_{k,l} = min_{(m,n)∈W} A(χ_{k,l}, γ_{k+m,l+n})，逐像素独立取最小，不估计位移场；方窗 |W_{S,r}| = (2r+1)²，圆窗 |W_{C,2}| = 13、|W_{C,3}| = 29（§IV-A）。
- 作者强调 LCRA“不是配准算法”，“min 比 argmin 稳定”（§IV 引言）。
- Fig. 5：r ∈ {1,2,3} 都有改善，r = 1 最好；Fig. 9 正文：“r 越大越贵，也越容易因偶然匹配漏掉真实目标”，建议 r 保守取（§IV-B 后段）。
- §IV-B：对称版 SLCRA 取两个方向 LCRA 的较大值，用来找回“缺陷出现在参考图一侧”的情形（P1-b 首次提出）。
- §IV-C：亚像素版 QFLCRA，式 (7)，在整数最优位置附近用二次函数拟合 ±0.5 px；Fig. 13 显示 1/8 px 错位下仍有改善。
- 实验数据：RIT 航空多光谱 HyMap 影像与桌面 RGB 图像，不是晶圆。

机制判断（待核对）：
- 不变性：对窗内**整数平移**不变（|δ| ≤ r）；QFLCRA 把它补到亚像素。对亮度变化**不**不变。原文的基础检测器（CC/HACD/ECACD）用全图协方差吸收全局增益/偏置，这是基础检测器的性质，不是 LCRA 的性质。换成灰度绝对差后，亮度不变性就没有了。
- 只用 I、G、S：可以。原文只用两幅图加全图统计量；晶圆上把 S 放进归一化即可（R-001 已这样用）。
- 1–4 px 缺陷 / 1–3 px 错位：机制上 r 必须 ≥ 残余错位才能消掉边缘误报。但 r 每加 1，G 邻域里能“替缺陷找到匹配”的候选就更多（原文 Fig. 9 的“偶然匹配”）。缺陷 1–2 px、r = 3 时，7×7 窗内只要有一个 G 像素灰度接近缺陷就会被吞；4 px 极端错位只能靠 r = 4（81 个候选），风险更高。这与 R-001 routes §0 的结论一致。

#### P2. 局部鲁棒共位移匹配（邻域共享位移、中心排除）

| 编号 | 出处 | 阅读 |
|---|---|---|
| P2-a | Inglada, J., Giros, A. (2004). On the possibility of automatic multisensor image registration. *IEEE TGRS* 42(10), 2104–2120. DOI 10.1109/TGRS.2004.835294（Crossref 已核） | 仅摘要（HAL 全文链接下载失败，返回的是 HTML 页面） |
| P2-b | Hiroi, T., Shishido, C., Watanabe, M. (2002). Pattern alignment method based on consistency among local registration candidates for LSI wafer pattern inspection. *Proc. Sixth IEEE WACV*, pp. 257–263. DOI 10.1109/ACV.2002.1182191（Crossref 已核） | 仅摘要 |
| P2-c | Hiroi, T., Maeda, S., Kubota, H., Watanabe, K., Nakagawa, Y. (1994). Precise visual inspection for LSI wafer patterns using subpixel image alignment. *Proc. IEEE WACV 1994*, pp. 26–34. DOI 10.1109/ACV.1994.341284（Crossref 已核） | 仅摘要 / 未读，待找全文 |

要点：
- P1-c §IV 原文说，LCRA 与 Inglada–Giros 的“局部刚性位移”相近，区别在于后者按局部块真正估计位移，前者只做单像素调整。这是“共位移匹配”在文献中的直接对应。
- P2-b（据摘要与检索摘要）：SEM 晶圆图像先在每块里生成多个局部配准候选，再在块间选一致的候选链，用来对付 SEM 畸变和重复图案带来的多解。这是晶圆领域里“邻域一致位移”的一手出处。**未读全文，具体算法未验证**。
- 用户资料（残余配准稿 §2.2）里的“中心排除 + Huber”变体是该稿自己的推导，原稿已注明“与原论文逐像素最小化不同”。目前没有找到把“中心排除”写成算法的论文，**出处空缺，待后续批次检索**。

机制判断（待核对）：
- 不变性：对**块内共同平移**不变（含亚像素，取决于搜索方式）。对亮度变化是否不变，取决于匹配代价：SSD 不是，NCC 或互信息对增益/偏置不变。
- 只用 I、G、S：可以，位移由 I 与 G 的周边结构估计。
- 缺陷尺度：位移由周边像素决定、缺陷不参与，所以 1–4 px 缺陷不会像 LCRA 那样被“匹配掉”。前提是窗口内有足够可辨识的结构；平坦区和单向边缘沿切向不可辨识，重复图案有多解（P2-b 正是针对这一点）。

#### P3. Tangent Distance（切空间距离）与 Lucas–Kanade

| 编号 | 出处 | 阅读 |
|---|---|---|
| P3-a | Simard, P., LeCun, Y., Denker, J. S. (1993). Efficient Pattern Recognition Using a New Transformation Distance. *Advances in Neural Information Processing Systems 5 (NIPS 1992)*, pp. 50–58. 无 DOI；NeurIPS 官方 PDF 首页题名与作者已核 | 全文 |
| P3-b | Simard, P. Y., LeCun, Y. A., Denker, J. S., Victorri, B. (1998). Transformation Invariance in Pattern Recognition — Tangent Distance and Tangent Propagation. *LNCS* 1524 (Neural Networks: Tricks of the Trade), pp. 239–274. DOI 10.1007/3-540-49430-8_13（Crossref 已核；2012 年第二版重印为 DOI 10.1007/978-3-642-35289-8_17，pp. 235–269） | 仅题录 |
| P3-c | Simard, P. Y., Le Cun, Y. A., Denker, J. S., Victorri, B. (2000). Transformation invariance in pattern recognition: Tangent distance and propagation. *Int. J. Imaging Syst. Technol.* 11(3), 181–197. DOI 10.1002/1098-1098(2000)11:3<181::AID-IMA1003>3.0.CO;2-E（Crossref 已核） | 仅题录（作者主页 PDF 连接失败） |
| P3-d | Vural, E., Frossard, P. (2014). Analysis of Image Registration with Tangent Distance. *SIAM J. Imaging Sci.* 7(4), 2860–2915. DOI 10.1137/140974559（Crossref 已核） | 全文（arXiv:1401.2529v3，预印本题名为 *A Study of Image Analysis with Tangent Distance*，与期刊版题名不同） |
| P3-e | Lucas, B. D., Kanade, T. (1981). An Iterative Image Registration Technique with an Application to Stereo Vision. *Proc. IJCAI-81*, pp. 674–679. 无 DOI；IJCAI 官方 PDF | 全文 |
| P3-f | Baker, S., Matthews, I. (2004). Lucas-Kanade 20 Years On: A Unifying Framework. *IJCV* 56(3), 221–255. DOI 10.1023/B:VISI.0000011205.11775.FD（Crossref 已核） | 全文（CMU RI 存档版） |

更正：用户资料残余配准稿 [7] 只写“SIAM Journal on Imaging Sciences”，缺卷期页。已补为 7(4), 2860–2915。

原文要点：
- P3-a §1–2：变换 s(α, P) 生成的图像集合是流形；小变换下用切平面（切向量为 ∂s/∂α，可用有限差分求）近似，距离取两切平面间的最小距离。原文脚注明确指出：图像平移在像素空间里是高度非线性的变换（例如数字“3”上移时中间像素会黑白翻转三次）。
- P3-d 摘要与 §1：对准误差随低通滤波尺寸非单调变化，因为滤波一方面降低流形曲率，一方面又影响噪声；误差上界随流形曲率、噪声水平和参考/最优参数之间的距离增大。要恢复大变换，需要多尺度金字塔。
- P3-e：用图像梯度做 Newton–Raphson 迭代，比穷举少看很多候选位置。

机制判断（待核对）：
- 不变性：只对**被选进切空间的变换**一阶局部不变，例如 x/y 平移。亮度变化只有在把 G 本身、常数 1 作为额外切向量时才被吸收；不加就不是亮度不变。
- 只用 I、G、S：可以，切向量从 G 的梯度得到。
- 1–3 px 错位：一阶近似只在小位移（相对 PSF 宽度）下成立（P3-d 的曲率论证）。晶圆 PSF 约 1 px 量级时，1–3 px 已超出单次线性化范围，需要先用整数搜索（P1/P2）把错位压到亚像素，再用 TD 或 LK 做精化。这与用户资料残余配准稿 §3.3 的说法一致。
- 1–4 px 缺陷：若位移由整窗估计且缺陷参与拟合，切空间会吸收一部分缺陷能量。缺陷越像“边缘平移”（例如沿边缘的 1–2 px 凸起），被吸收得越多。需要中心排除或鲁棒权重，**原文没有这一层，属于适配**。

#### P4. 配准不确定性模型（错位传播到灰度方差）

| 编号 | 出处 | 阅读 |
|---|---|---|
| P4-a | Townshend, J. R. G., Justice, C. O., Gurney, C., McManus, J. (1992). The impact of misregistration on change detection. *IEEE TGRS* 30(5), 1054–1060. DOI 10.1109/36.175340（Crossref 已核） | 仅摘要（NASA NTRS 无下载） |
| P4-b | Theiler, J. (2008). Sensitivity of anomalous change detection to small misregistration errors. *Proc. SPIE* 6966, 69660X. DOI 10.1117/12.777215（Crossref 已核） | 仅摘要（未找到公开全文） |

要点（据摘要）：
- P4-a：亚像素错位就会明显降低土地覆盖变化检测精度，在最小的偏移量上，相对影响最大。
- P4-b：异常变化检测的性能随错位迅速下降；对全图普遍差异更自适应的算法对错位不那么敏感。
- 用户资料残余配准稿 §4 已自行注明：V_shift = ∇Gᵀ C_δ ∇G 这一式是“一阶误差传播的工程应用，不是某篇论文命名的算法”。到目前为止，我也没有找到以此为题的晶圆或遥感论文。**一手出处空缺，下批继续检索**（关键词：registration noise model、misregistration noise、gradient-weighted variance）。

机制判断（待核对）：
- 不变性：对平移**不**不变，它只是在梯度大的位置放宽阈值；对亮度也不不变。
- 只用 I、G、S：∇G 来自 G；但 C_δ（残余位移协方差）需要外部估计，单图条件下只能“需现场标定”，没有出处的标定方法不写。
- 缺陷尺度：在高梯度边缘上，分母变大，1–4 px 边缘缺陷的灵敏度同步下降。这是方法本身的取舍，不是失效。

#### 机制核对（数学专家，对应批次 1）

核对说明（2026-11-29，Asia/Shanghai）：对照 `research/R-002/sources/` 中的全文（P1-a/b/c，P3-a/d/e/f）核对其机制判断。P2-a/b/c、P4-a/b 本批只有摘要或出处空缺，只核已写出的机制陈述，不补推导，不做仿真。亮度不变与平移不变分开写。「被吞」指：为容忍 1–3 px（极端 4 px）残余错位而采取的措施，是否会让 1–4 px、约 20 DN 的缺陷在机制上落入通过域。论文研究员原文未改。

数值出处说明（2026-11-29 补）：本文件机制核对中出现的「1–4 px」「约 20 DN」「1–3 px（极端 4 px）残余错位」不是所引文献给出的数字，而是本课题的业务约束（见 README 与 docs/user-provided/ 中用户原始资料：目标缺陷约 1–5 px、对比度约 20 DN、粗对位残差约 1–2 px），用作判断尺度的示例取值。「20 DN 被吞」均为定性机制判断（示例，未验证），文献本身没有给出 20 DN 的定量结果。

**P1 LCRA / SLCRA / QFLCRA：机制判断成立，补充两点限定。**

- 平移与亮度必须分开。LCRA 本身只对窗内位移做逐像素 `min`（P1-c 式 (2)），从而吸收 |\delta| ≤ r 的整数平移（QFLCRA 再在整数最优附近拟合 ±0.5 px，P1-c 式 (7)）。这不是亮度/增益/偏置不变：原文基础检测器（CC/HACD/ECACD）的全图协方差可以吸收全局增益，那是基础检测器的性质；换成灰度绝对差后即不再成立。作者也写明 LCRA「不是配准算法」，且「min 比 argmin 稳定」（P1-c §IV）。
- 缺陷是否被吞：会被吞，原文已指出这一机制。P1-c §IV-B：「更大的 r 更贵，也更容易因为异常与周围背景的偶然匹配（serendipitous matching）而漏掉真实目标」，并建议 r 取保守值。窗越大，G 邻域里越容易出现一个灰度接近缺陷像素的候选。1–2 px 缺陷在 r = 3 的 7×7 窗、或极端 4 px 错位所需的 r = 4（81 个候选）下，这一风险更高；在锐利边缘附近，邻域灰度差往往远大于 20 DN，20 DN 缺陷尤其容易被「匹配掉」。
- 关于「r 必须 ≥ 残余错位才能消掉边缘误报」：作为锐利边缘上的刚性局部平移，对应像素若落在窗外，该处边缘误报在机制上确实消不掉。但原文实验不能直接外推成「r 应取成最大错位」。P1-c Fig. 5 在 r ∈ {1,2,3} 中以 r = 1 最好；Fig. 9 写明模拟错位最大到 3 px 时，仅 r = 1 已有明显改善，更大的 r 只在低虚警段更好、在较高虚警段反而更差，因此作者建议保守取 r。实验影像是航空 HyMap 与桌面 RGB，不是晶圆锐利边缘。晶圆上若局部平移真达到 3–4 px，r = 1 盖不住边缘误报；若为此把 r 加到 3–4，又回到上一条的吞缺陷问题。不能单靠加大 r 同时覆盖 1–3 px（极端 4 px）错位并保住 1–4 px、20 DN 缺陷。
- 只用 I、G、S：同意，可以成立。
- 初步结论：**有条件**。平坦区、且 r 与实际残余错位匹配时可用；要以 r ≥ 3 去覆盖 1–3 px 错位时，边缘和纹理处的小缺陷有被吞风险。SLCRA 取两个方向 LCRA 的较大值，只解决「缺陷在哪一侧」的不对称，不改变上述窗半径权衡。

**P2 局部鲁棒共位移：方向正确，「不会被吞」的前提在本批文献里尚未落实。**

- 平移与亮度必须分开。块内估计一个共同位移，可以对块内共同平移不变（能到亚像素与否取决于搜索方式）。亮度是否不变取决于匹配代价：SSD 不是，NCC 或互信息对增益/偏置不变。本批 P2-a/b/c 都是「仅摘要」，具体代价函数未核实。
- 缺陷是否被吞：若位移只由周边结构决定、缺陷不进入估计，1–4 px 缺陷确实不像 LCRA 那样被逐像素 `min` 匹配掉。但「缺陷不参与」依赖中心排除或鲁棒权重；论文研究员已写明中心排除目前没有一手论文，用户资料中的「中心排除 + Huber」是该稿自己的推导。没有这一层时，缺陷若落在匹配窗内（尤其是 SSD），可以拉动位移估计，既可能把缺陷「解释」成错位，也可能把位移估偏。平坦区和单向边缘沿切向不可辨识、重复图案有多解，这两点同意；P2-b 摘要正是针对 SEM 畸变与重复图案的多解，但全文未读，算法细节标未验证。
- 只用 I、G、S：同意，位移由 I 与 G 估计即可，不需要多张 Die 图。
- 初步结论：**有条件，待全文**。思路比 LCRA 更适合「错位是局部共有、缺陷是局部个别」这一设定，但本批还不能把它写成已有出处的可直接用方案。

**P3 Tangent Distance / Lucas–Kanade：机制判断成立。**

- 平移与亮度必须分开。只对选进切空间的变换在一阶意义下局部不变（例如 x/y 平移）。亮度/增益/偏置只有把常数模或 G 本身当作额外切向量时才被吸收；原文默认切向量是几何变换的偏导（P3-a §1–2），不加就不是亮度不变。
- 一阶范围：平移在像素空间里是高度非线性的——P3-a 脚注 1 以数字「3」上移时中间像素黑白翻转三次为例。P3-a §3 在 16×16 的手写「3」上测过：切距离在平移大到 2 px 时仍很小，欧氏距离则随平移近似线性上升。这是平滑笔画上的观察，不能直接当作晶圆锐利边缘（PSF 约 1 px）的适用范围。P3-d 指出对准误差随低通尺度非单调变化，误差随流形曲率、噪声、以及参考参数与最优参数之间的距离增大；要恢复大变换需要多尺度金字塔。因此 1–3 px 残余错位在锐利边缘上已超出单次线性化范围，需要先用整数搜索（P1/P2）把错位压到亚像素，再用 TD 或 LK 精化。
- 缺陷是否被吞：若整窗估计位移且缺陷参与拟合，切空间会吸收一部分缺陷能量。越像「边缘平移」的 1–2 px 凸起，被吸收得越多。中心排除或鲁棒权重可以压低这一作用，但那是适配，P3 原文没有。
- 只用 I、G、S：同意，切向量由 G 的梯度（或有限差分）得到。
- 初步结论：**有条件**。适合作为亚像素精化，不适合单独用来吸收 1–3 px（极端 4 px）错位；若缺陷参与拟合，小的边缘型缺陷有被吞风险。

**P4 配准不确定性模型：机制判断成立。它不是平移不变方法。**

- 平移与亮度必须分开。V_shift = ∇Gᵀ C_δ ∇G 只是在梯度大的位置放宽阈值，并不消除错位，对平移和对亮度都不不变。该式被用户资料自行注明为一阶误差传播的工程应用，本批没有找到以此为题的一手论文，公式本身的出处仍空缺。
- 缺陷是否被吞：在高对比边缘上分母变大，1–4 px、约 20 DN 缺陷的灵敏度同步下降。若允许的残余错位达到 1–3 px，而边缘跳变远大于 20 DN，放宽后的阈值在跨边缘方向上可以盖过缺陷对比度，这是方法的取舍，不是笔误，但也因此不宜当作「既容忍 3 px 错位又保住边缘小缺陷」的方案。P4-a/b 仅摘要，只支持「亚像素错位就会明显损害变化检测」这一现象判断，不能用来核实上述公式。
- 只用 I、G、S：∇G 来自 G；C_δ（残余位移协方差）需要外部给定，单图条件下只能标「需现场标定」，本批资料没有给出标定方法，不编造。
- 初步结论：**有条件**（作边缘阈值的辅助修正，不是位置误差的主处理）。C_δ 未标定前，定量效果未验证。

**批次 1 小结（仅机制核对，不是方案总评）**

| 路线 | 平移 | 亮度 | 1–4 px / 20 DN 缺陷是否会被吞 | 只用 I、G、S | 核对后的初步结论 |
|---|---|---|---|---|---|
| P1 LCRA 族 | 窗内 \|\delta\| ≤ r 的整数平移（QFLCRA 补亚像素） | 否（属基础检测器，不属 LCRA） | 会，r 越大、边缘处越明显；原文已写偶然匹配 | 可以 | 有条件 |
| P2 共位移 | 块内共同平移 | 取决于代价，本批未核实 | 仅当缺陷不参与估计时不像 LCRA 那样被吞；中心排除无一手出处 | 可以 | 有条件，待全文 |
| P3 TD / LK | 一阶局部平移；锐利边缘上 1–3 px 不够 | 否（除非另加亮度切向量） | 缺陷参与拟合时会被切空间吸收 | 可以 | 有条件（宜作精化） |
| P4 不确定性 | 不不变，只放宽高梯度阈值 | 否 | 边缘处灵敏度下降，20 DN 可被淹没 | ∇G 可以；C_δ 需现场标定 | 有条件（宜作辅助） |

### 批次 1 未完成项（下一批接着做）

1. P2 中心排除：找一手文献（关键词：center-excluded / leave-out block matching、robust local registration defect inspection、ring window）。
2. P2-b、P2-c（Hiroi）：找全文。
3. P3-c：换渠道取全文核页码。
4. P4：找“错位噪声模型”的一手论文与晶圆专利（KLA/日立“位置偏移量允许阈值”一类）。
5. 沿 P1-c 的被引链查后续改进（含专利）。

## 检测与阈值（数学专家）

### 批次 1（2026-11-29）：MSD/GLRT、形态学灰度包络

说明：只做文献调研，不实现算法，不做仿真。题录用 Crossref 或 Google Patents 核对（2026-11-29）。全文读到的标「全文」，只读到摘要或仅核过题录的标「仅摘要」或「仅题录」，未核实的标「未验证」。亮度不变与平移不变分开写。本批不改动「位置误差处理」一节。

数值出处说明：本节中的「1–4 px」「约 20 DN」「1–3 px（极端 4 px）错位」是本课题业务约束下的示例取值（来源同上：用户原始资料中的目标缺陷约 1–5 px、对比度约 20 DN），不是所引文献的数字；「20 DN 缺陷被吞/被淹没」均为定性机制判断（示例，未验证）。

#### 资料清单

| 编号 | 出处 | 核对 | 阅读 |
|---|---|---|---|
| D1-a | Scharf, L. L., Friedlander, B. (1994). Matched subspace detectors. *IEEE Trans. Signal Processing* 42(8), 2146–2157. DOI 10.1109/78.301849（Crossref 已核） | 卷期页、DOI 已核 | 全文 |
| D1-b | Kelly, E. J. (1986). An Adaptive Detection Algorithm. *IEEE Trans. Aerospace and Electronic Systems* AES-22(2), 115–127. DOI 10.1109/TAES.1986.310745（Crossref 已核） | 卷期页、DOI 已核 | 仅摘要 |
| D1-c | Kraut, S., Scharf, L. L. (1999). The CFAR adaptive subspace detector is a scale-invariant GLRT. *IEEE Trans. Signal Processing* 47(9), 2538–2541. DOI 10.1109/78.782198（Crossref 已核） | 卷期页、DOI 已核 | 仅摘要 |
| D1-d | Kraut, S., Scharf, L. L., McWhorter, L. T. (2001). Adaptive subspace detectors. *IEEE Trans. Signal Processing* 49(1), 1–16. DOI 10.1109/78.890324（Crossref 已核） | 卷期页、DOI 已核 | 全文 |
| D1-e | Manolakis, D., Shaw, G. (2002). Detection algorithms for hyperspectral imaging applications. *IEEE Signal Processing Magazine* 19(1), 29–43. DOI 10.1109/79.974724（Crossref 已核） | 卷期页、DOI 已核 | 全文 |
| D2-a | Serra, J. (1982). *Image Analysis and Mathematical Morphology*. Academic Press. ISBN 0-12-637241-1。书，无 DOI | 题名、出版社、年份、ISBN 已核 | 仅题录（未通读原书） |
| D2-b | Sternberg, S. R. (1986). Grayscale morphology. *Computer Vision, Graphics, and Image Processing* 35(3), 333–355. DOI 10.1016/0734-189X(86)90004-6（Crossref 已核） | 卷期页、DOI 已核 | 仅题录（未取得全文） |
| D2-c | Haralick, R. M., Sternberg, S. R., Zhuang, X. (1987). Image Analysis Using Mathematical Morphology. *IEEE Trans. PAMI* PAMI-9(4), 532–550. DOI 10.1109/TPAMI.1987.4767941（Crossref 已核） | 卷期页、DOI 已核 | 仅题录（未取得全文） |
| D2-d | Ray, R., Riese, D. R. (1992). Method for monitoring the dimensions and other aspects linewidth thickness and discoloration of specular patterns. US 5,172,420. 受让人 AT&T Bell Laboratories。Google Patents 可查 | 专利号、受让人、权利要求已核 | 全文（Google Patents） |
| D2-e | Hamada, T., Nomoto, M., Nakahata, K. (1988). Pattern inspection method. US 4,776,023. 受让人 Hitachi, Ltd.。Google Patents 可查 | 专利号、受让人、摘要与说明书已核 | 全文（Google Patents） |
| D2-f | Karsenti, L. (2010). Method for defect detection and process monitoring based on SEM images. US 7,764,824 B2. 受让人 Applied Materials Israel Ltd.。Google Patents 可查 | 专利号、受让人、权利要求已核 | 全文（Google Patents） |

本批在 Google Patents 上检索了 Hitachi、KLA、Applied Materials、Kodak 等与膨胀/腐蚀参考图、min-max 包络、tolerance band 相关的专利。列入上表的三条均能打开并核到专利号。本批**没有找到**把「灰度膨胀/腐蚀参考包络」写成独立方案的 Kodak 或 KLA 专利，故不编造条目。

#### D1. 匹配子空间检测器 / GLRT（Scharf & Friedlander 1994）

- 核心机制：在已知信号子空间 ⟨H⟩、干扰子空间 ⟨S⟩ 和宽带噪声下，检验 H₀：观测中没有信号分量，对 H₁：观测为信号加干扰加噪声。GLRT 先把干扰子空间投影掉，再在剩余空间里看落在信号子空间上的能量；噪声方差未知时，改用该能量与剩余能量的比（CFAR MSD，属 cosine-squared / 不变检验）。原文说明这是「先对消干扰、再做匹配子空间检测」，并且在相应不变群下是 UMP-invariant（D1-a 摘要与 §I、关于未知噪声水平的各节）。本处不抄未逐符号核对的编号公式。
- 不变性：
  - 亮度/增益/偏置：CFAR MSD（方差未知）对整体尺度不变，因此对全局增益有不变性；对偏置只有在把常数向量放进干扰子空间时才被吸收，不加就不是偏置不变。
  - 平移：MSD 本身对平移不不变。只有把平移（或其线性近似）写进干扰子空间 ⟨S⟩ 时，才对「落在 ⟨S⟩ 里的那部分位移」不变。平移容忍靠的是子空间吸收，不是邻域搜索。
- 只用 I、G、S：非自适应 MSD 可以。把局部窗里的 I−G 当作观测，S 图当作已知的（通常是对角）噪声标准差，H 与 S 子空间由 G 构造，不需要多张 Die 图或训练样本。
- 1–4 px 缺陷 / 1–3 px 错位：见下一条 D3。单独使用、不构造平移子空间时，对残余错位没有吸收机制，锐利边缘会直接出现错位残差。
- 初步结论：**有条件**。作为在已知协方差结构下的检测与阈值框架可用；平移容忍不是它自带的性质。

#### D2. 自适应 GLRT（Kelly）与 ACE / CFAR ASD（Kraut 等）

- 核心机制：当噪声协方差未知、要由与检测单元独立的训练样本估计时，Kelly 的自适应 GLRT（D1-b，仅摘要：在未知高斯噪声中检测，另有一组与检测向量共享协方差、且不含信号的训练向量）和 ACE / CFAR ASD（D1-c、D1-d）把样本协方差代入检验。D1-d 全文把它们统一为自适应子空间检测器：Kelly GLRT 对应训练与检测噪声尺度相同；ACE 对应尺度可以不同，因而对检测数据的整体增益更不敏感（D1-d 摘要与 §I 的分类）。D1-e 把这类检测器写进高光谱成像（像素是光谱向量，背景协方差由背景像元估计），说明它们进入了成像异常检测，但场景是光谱维，不是晶圆空间错位。
- 不变性：
  - 亮度/增益：ACE / CFAR ASD 对检测与训练之间的整体尺度不变（D1-c 摘要，D1-d §I）；Kelly GLRT 的尺度不变范围更窄。这都不是平移不变。
  - 平移：自适应版本同样不自动吸收空间平移。
- 只用 I、G、S：**不能直接成立**。Kelly / ACE 需要一组训练向量来估计协方差。给定的一张 S 图是像素标准差，不是由二次数据得到的样本协方差。若拿其他位置的图块当训练，属于适配，原文没有这一步，且会遇到非平稳和缺陷污染，本批标未验证，不作为可直接用方案。
- 1–4 px 缺陷：在无法形成合法训练样本之前，谈不上机制上是否成立。
- 初步结论：**不适用**（作为只用 I、G、S 各一张图的直接方案）。有参考价值的是非自适应 CFAR MSD 的尺度不变思想，那一条归 D1，不需要 Kelly 的二次数据。

#### D3. 把平移的一阶 Taylor 项张成干扰子空间

- 出处：这是把 D1-a 的干扰子空间模型用到图像上的直接构造：I(x−δ) ≈ I(x) − δ·∇G，于是把 ⟨∂G/∂x, ∂G/∂y⟩ 当作 ⟨S⟩，先投影掉再检测。本批**没有找到**把这一构造作为晶圆或光学缺陷检测方案写出的一手论文，故标「机制外推，未验证」。一阶模型本身与 Lucas–Kanade / Tangent Distance 同源，适用边界见本文件「位置误差处理」批次 1 的 P3 及机制核对，不在这里重复推导。
- 不变性：
  - 亮度：不加常数或增益方向时，不是亮度不变。
  - 平移：只对一阶近似成立的小位移局部不变，靠子空间吸收。
- 只用 I、G、S：构造本身只用 I、G，S 可作白化或阈值，可以只靠三张图。
- 1–4 px 缺陷 / 1–3 px 错位：
  - 一阶范围：锐利边缘、PSF 约 1 px 时，1–3 px（极端 4 px）已超出单次线性化（与 P3 核对结论相同）。错位吸收不全，边缘仍可能误报。
  - 缺陷是否被吞：会被吞。落在高梯度边缘上的 1–4 px、约 20 DN 缺陷，其灰度差与「边缘沿法向平移」看起来很像，投影到 ⟨∇G⟩ 里以后残差可以变得很小。平坦区 ∇G ≈ 0，子空间几乎不起作用，那里的 20 DN 缺陷不会被这个机制吞掉，但也没有平移要吸收。
- 初步结论：**有条件，且本构造未验证**。更适合在整数搜索把错位压到亚像素之后作精化，不适合单独覆盖 1–3 px 错位；边缘型小缺陷有被吞风险。

#### D4. 形态学灰度包络（膨胀/腐蚀参考比较）

- 核心机制：对参考图 G 做灰度膨胀与腐蚀，得到上、下包络，I 超出包络（再加灰度容差或 kS）才判为缺陷。平坦结构元时，灰度膨胀、腐蚀就是邻域 max、min。算子的数学形态学出处是 D2-a/b/c，本批未通读原书或论文全文，不把未核页码的公式写成原文引语。工业上把「膨胀/腐蚀后的参考图」当作公差模型来比较，本批读到的代表性专利是 D2-d（US 5,172,420）：用两个模型，一个把图形横向尺寸腐蚀、同时把强度（或其他属性）膨胀到上限，另一个把尺寸膨胀、强度腐蚀到下限，再与实测图比较并逻辑组合，只留下超差部分。说明书举例把线宽和反射强度各变动 10%（专利中的示意取值，不是晶圆标定结果）。
- 不变性：
  - 亮度/增益/偏置：不是。整体变亮或加偏置后，I 会整体靠近或穿过包络；若把容差写成 G±kS 或固定 DN，也只在该容差以内，不是增益不变。
  - 平移：不是群不变。平移容忍靠结构元半径（邻域 max/min）：|\delta| ≤ r 时，移位后的边缘仍落在膨胀与腐蚀之间。这与 LCRA 加大 r 是同一类权衡，只是这里用的是确定的极值包络，不是逐像素选最小异常度。
- 只用 I、G、S：可以。包络由一张 G 生成，S 只用来加宽灰度容差，不需要多张 Die 图或良品库。
- 1–4 px 缺陷 / 1–3 px 错位：
  - 平坦区：膨胀与腐蚀几乎相等，包络紧，20 DN 缺陷在机制上可以被检出（还取决于灰度容差）。
  - 边缘：结构元半径若取到 3–4 px 以覆盖残余错位，包络宽度约等于该邻域内的灰度极值差，在锐利边缘上接近边缘对比度，通常远大于 20 DN，20 DN 缺陷会被淹没。尺寸不超过 2r 的沿边凸起，也容易整个落在包络内。
  - 因此：要靠加宽包络去覆盖 1–3 px（极端 4 px）错位，就会在边缘处把 1–4 px、20 DN 缺陷吞掉。这是机制判断，本批没有晶圆数据上的定量验证（未验证）。
- 初步结论：**有条件**。平坦区可用；不能单靠加大结构元去同时覆盖 1–3 px 错位并保住边缘小缺陷。

#### D5. 相关工业变体（不是同一方法，单独记录）

**D5-a. 二值边界 don't-care（US 4,776,023，Hitachi）。** 把参考图与待检图二值化后比较，并在二值边界旁设一行 don't-care 像素，避免把量化误差当缺陷（摘要与说明书）。这是边缘处放宽比较的二值做法，不是灰度包络。

- 平移：大约只覆盖 1 px 量级的边界误差，机制上盖不住 1–3 px 残余错位。
- 缺陷是否被吞：沿边 1 px 的缺陷会按设计被忽略。
- 只用 I、G：可以（二值后甚至不用 S）。
- 初步结论：**不适用**（作为 1–3 px 错位、20 DN 灰度缺陷的主方案）；只说明「在边缘放宽」这一工业思路出现得很早。

**D5-b. SEM 图像上的自形态学（US 7,764,824 B2，Applied Materials Israel）。** 对 SEM 图本身做膨胀、腐蚀、开、闭等，得到更易检出缺陷的「理想化」图，再与原图相减（摘要、权利要求 1）。结构元不大于图中物体的最小间距。这不是用 G 做参考包络，也不处理 I 与 G 的错位。

- 平移：不解决与 Golden 的残余错位。
- 缺陷是否被吞：开运算/闭运算会去掉小于结构元的亮暗结构；1–4 px 缺陷若小于所用结构元，可能在「理想化」时被抹掉。权利要求把结构元限制在物体间距以内，并不保证它小于缺陷。
- 只用 I：可以只用检测图，不需要 G、S；但因此也用不上已有的 G 与 S。
- 初步结论：**有条件**（可作无参考图时的辅助），不能替代 I 与 G 的比较，也不能解决 1–3 px 错位。

#### 批次 1 小结

| 方法 | 平移 | 亮度 | 1–4 px / 20 DN 是否会被吞 | 只用 I、G、S | 初步结论 |
|---|---|---|---|---|---|
| D1 非自适应 MSD/GLRT | 否（除非把平移写入干扰子空间） | CFAR 对增益不变；偏置需另放入干扰子空间 | 本身不吸收错位，边缘会有错位残差 | 可以 | 有条件（作检测框架） |
| D2 Kelly / ACE | 否 | ACE 对检测/训练尺度不变 | 尚不具备合法训练样本 | 不能直接成立 | 不适用 |
| D3 平移一阶干扰子空间 | 仅一阶小位移 | 否（除非另加亮度方向） | 边缘型缺陷可被 ⟨∇G⟩ 吸收；构造本身未验证 | 可以 | 有条件，未验证 |
| D4 灰度形态学包络 | 靠结构元半径，不是群不变 | 否 | 会，r 大到 3–4 px 时边缘处包络可淹没 20 DN | 可以 | 有条件 |
| D5-a 二值 don't-care | 约 1 px 边界 | 已二值化，不讨论灰度增益 | 沿边 1 px 缺陷按设计忽略 | 可用 I、G | 不适用（主方案） |
| D5-b SEM 自形态学 | 不处理与 G 的错位 | 否 | 小于结构元的缺陷可能被「理想化」掉 | 只用 I，不用 G、S | 有条件（辅助） |

#### 本批未完成、可沿引用链扩展的方向

1. 把 ∇G 作为干扰子空间的一手文献（关键词：nuisance subspace, first-order registration, residual misregistration GLRT, interference subspace optical flow）。本批未找到直接用于晶圆或光学缺陷检测的论文。
2. 灰度 min-max / tolerance band 在半导体设备商中的专利：继续查 KLA、Kodak；日立除 US 4,776,023 以外是否有灰度包络（而非二值 don't-care）的专利。
3. D2-a/b/c 取全文或权威节选，核对平坦结构元膨胀/腐蚀的原文公式与页码后再补进条目。
4. D1-b、D1-c 取全文，核对 Kelly 统计量与 ACE 原文公式编号。
5. 形态学包络与 LCRA（P1）在「加大邻域以吸收错位、因而吞掉边缘小缺陷」上是同一权衡，后续可与位置误差处理线对照，不在本批展开。

## 不变特征（算法工程师）

### 批次 1（2026-11-29）：CW-SSIM 与复小波相位残差、Census、Rank、MIND

说明：全文 PDF 放在 `research/R-002/sources/`（被 .gitignore 忽略，不进仓库）。题录用 Crossref REST API 按 DOI 核对（2026-11-29）；专利号以 USPTO 官方 PDF 首页与摘要为准。「机制判断」一栏是算法工程师按原文机制做的推断，不是原文结论，也不是仿真结果，等数学专家核对。亮度不变与平移不变分开写。

本批核实到的出处见下表；未在本轮核对成功的项单独标明「未验证」。

#### I1. CW-SSIM 与复小波相位残差

| 编号 | 出处 | 阅读 |
|---|---|---|
| I1-a | Wang, Z., Simoncelli, E. P. (2005). Translation Insensitive Image Similarity in Complex Wavelet Domain. *Proc. IEEE ICASSP 2005*, vol. II, pp. 573–576, Philadelphia, PA, March 19–23, 2005. DOI 10.1109/ICASSP.2005.1415469 | 全文（作者主页 PDF：`https://www.cns.nyu.edu/pub/lcv/wang05b.pdf`，首页印有会议、卷期与页码） |
| I1-b | Sampat, M. P., Wang, Z., Gupta, S., Bovik, A. C., Markey, M. K. (2009). Complex Wavelet Structural Similarity: A New Image Similarity Index. *IEEE Transactions on Image Processing*, 18(11), 2385–2401, November 2009. DOI 10.1109/TIP.2009.2025923 | 全文（作者主页 PDF：`https://ece.uwaterloo.ca/~z70wang/publications/CW_SSIM.pdf`，首页印有同一 DOI 与卷期页） |
| I1-c | Wang, Z., Bovik, A. C., Sheikh, H. R., Simoncelli, E. P. (2004). Image quality assessment: From error visibility to structural similarity. *IEEE Transactions on Image Processing*, 13(4), 600–612, April 2004. DOI 10.1109/TIP.2003.819861 | 全文（作者预印本 PDF；Crossref 卷期页已核） |
| I1-d | Kingsbury, N. (2001). Complex Wavelets for Shift Invariant Analysis and Filtering of Signals. *Applied and Computational Harmonic Analysis*, 10(3), 234–253, May 2001. DOI 10.1006/acha.2000.0343 | 仅题录（Crossref 已核；本批未取得全文） |
| I1-e | Zhang, L., Guo, Z., Wang, Z., Zhang, D. (2007). Palmprint Verification using Complex Wavelet Transform. *2007 IEEE ICIP*, pp. II-417–II-420. DOI 10.1109/ICIP.2007.4379181 | 仅题录（Crossref 已核） |
| I1-f | Rehman, A., Gao, Y., Wang, J., Wang, Z. (2013). Image classification based on complex wavelet structural similarity. *Signal Processing: Image Communication*, 28(8), 984–992, September 2013. DOI 10.1016/j.image.2012.07.004 | 仅题录（Crossref 已核；作者主页有 PDF，本批未审读方法细节） |

说明：Crossref 对 I1-a 的 `issued` 字段为空，作者名也写作 “Zhou Wang; Simoncelli, E.P.”。年份、卷期、页码以作者 PDF 首页为准，并与作者主页题录一致。I1-b 的 Crossref 作者字段多为缩写，全文首页为 Mehul P. Sampat、Zhou Wang、Shalini Gupta、Alan Conrad Bovik、Mia K. Markey。

原文要点（均有原文位置）：

- 定义（I1-a 式 (4)，I1-b 式 (9)）：对同一空间位置、同一复小波子带内的两组局部系数 \(c_x=\{c_{x,i}\}\)、\(c_y=\{c_{y,i}\}\)，
  \[
  \tilde S(c_x,c_y)=\frac{2\bigl|\sum_i c_{x,i}\,c_{y,i}^*\bigr|+K}{\sum_i|c_{x,i}|^2+\sum_i|c_{y,i}|^2+K}.
  \]
  I1-b 式 (10) 把它拆成两项：第一项只由系数幅值决定（相当于对幅值做空间域 SSIM）；第二项只由相位差是否接近常数决定，当所有系数的相位差为同一常数时取到最大值 1。
- 亮度 / 对比度（I1-a 该段；I1-b §IV 式 (11) 附近）：局部灰度的点态线性变换 \(y=ax+b\)，因小波是线性带通，在系数域近似为全体系数的常数倍乘。相位项仍为 1；幅值项对倍数不敏感。I1-a 写明：幅值缩放 10%（\(a=1.1\)）只使该文所称的 SSIM 值从 1 降到 0.9955，弱特征处更不敏感。I1-b 有同样的 10% 论述，但本批 PDF 双栏抽取未能可靠读出它给出的具体降幅，故不转写该数字。
- 平移（I1-a 摘要、式 (9) 附近与文末限制；I1-b §IV 式 (13) 附近）：刚性平移在复小波域近似为局部系数的**共同相位旋转**；取复内积模长后共同相位被消掉，因此小平移不降低相似度。该近似的前提是位移相对于小波包络 \(g(u)\) 的空间范围足够小，且包络变化缓慢。I1-a 文末写明：方法“只在平移、缩放和旋转相对于小波滤波器尺寸为小量时成立”，并建议用多尺度缓解。I1-b 的表述是“同时对亮度、对比度以及小的平移、缩放和旋转不敏感”，“只对小畸变有韧性”；对真正的结构改变则敏感。
- 实现（I1-b §IV 末）：实验用 6 尺度、16 方向的可转向金字塔（steerable pyramid，非下采样、避免子带混叠），在各子带上用滑动 \(7\times 7\) 窗计算局部 CW-SSIM，再加权求和得到标量。I1-a 的示意实验用过 2 尺度、16 方向或 2 尺度、4 方向。I1-b Case Study I 对模拟边缘做了 1 到 7（欧氏距离）个单位的平移；文中称在该组模拟图上，采用多层分解时 CW-SSIM 对所试平移表现稳定，而 `level = 2, ori = 16` 对平移和旋转最敏感。这是该模拟设定下的观察，不是对任意图像、任意 1–7 px 位移的一般证明。
- 与 DTCWT 的关系：I1-a、I1-b 的实现是可转向金字塔，不是 Kingsbury 双树复小波（I1-d）。I1-d 讨论的是复小波在何种条件下接近平移不变，本批未读全文，不把其结论安到 CW-SSIM 头上。
- **关于「复小波相位残差」**：本批按题名、关键词检索，**没有找到**把它作为独立算法发表的原始论文。I1-a/I1-b 给出的是标量相似度（共同相位被模长消掉），并不输出逐系数残差。用户资料《残余配准误差下的晶圆微小缺陷检测》§8.1 把 \(\hat\phi=\arg\sum_i i_i g_i^*\)、残差 \(|i_c-e^{j\hat\phi}g_c|\) 写成面向检测的工程变体，并注明窗口可排除中心、低能量子带不宜强行估计相位。该写法是 CW-SSIM 相位一致性思想的检测化改写，**不是已核实的独立文献方法**，不得当作已发表结论引用。

机制判断（待核对）：

- **亮度不变**：对局部近似线性的增益/偏置（以及由此引起的系数整体倍乘）近似不变；这是结构相似度的设计目标，不是缺陷检测的优点。对比度约 20 DN 的缺陷如果主要表现为局部亮度或对比变化、而相位模式大致保持，幅值项可能只被轻微拉低（I1-a 的 10% 倍乘例子说明了这种不敏感）。能被检出的，应是改变了局部相对相位模式的结构差异。
- **平移不变**：不是严格平移不变，而是对「小于小波包络尺度」的共同相位平移近似不变。1–3 px（极端 4 px）是否落在该近似里，取决于所用尺度：细尺度滤波器支撑小，对 3–4 px 更敏感（更接近空间域 SSIM 的平移脆弱性）；粗尺度支撑大，平移更稳，但空间定位更差。I1-b 用 6 尺度并在小波域做 \(7\times 7\) 窗平均，对模拟平移可以很稳，同时会稀释 1–4 px 的局部异常。
- 只用 I、G、S：比较本身只需 I 与 G。原文没有 Sigma 图。把 S 用于子带阈值或低能量处降权，属于本任务设计选择，不能归到 Wang 或 Sampat 名下。
- 1–4 px 缺陷：窗口统计与粗尺度是主要风险。1–4 px 缺陷的空间尺度往往小于粗层小波支撑和 \(7\times 7\) 系数窗，相似度量可能被周围正常系数淹没。多尺度里若只看粗层，更容易漏检；若只看细层，又失去原文所依赖的平移近似。相位残差若排除中心、只用周边估计共同相位，机制上更利于保留中心异常，但这是未发表的工程改写，本批没有出处可依的参数。
- 原文实验是自然图像质量评价、分割轮廓比较和数字识别，不是晶圆；没有 20 DN、1–4 px 缺陷的数字可引用。

#### I2. Census Transform 与 Rank Transform

两者同出一篇论文，不变性主张相同，描述子不同，故放在同一小节，机制判断分开写。

| 编号 | 出处 | 阅读 |
|---|---|---|
| I2-a | Zabih, R., Woodfill, J. (1994). Non-parametric local transforms for computing visual correspondence. *ECCV 1994*, *LNCS*（Crossref 容器名为 Lecture Notes in Computer Science）, pp. 151–158. DOI 10.1007/BFB0028345 | 全文（康奈尔作者页 PDF：`https://www.cs.cornell.edu/~rdz/Papers/ZW-ECCV94.pdf`） |
| I2-b | US 6,215,898 B1. Woodfill, J. I., Baker, H. H., Von Herzen, B., Alkire, R. D. Data processing system and method. 专利权人 Interval Research Corporation。2001-04-10 授权。申请 08/839,767，1997-04-15 提交。 | 官方 PDF 首页与摘要（`patentimages.storage.googleapis.com`） |
| I2-c | US 6,456,737 B1. 发明人与题名同 I2-b。专利权人 Interval Research Corporation。2002-09-24 授权。申请 09/641,610，2000-08-17 提交；为 I2-b 的续案。 | 官方 PDF 首页与摘要 |
| I2-d | US 7,925,077 B2. Woodfill, J. I., Baker, H. H., Von Herzen, B., Alkire, R. D. Generation of a disparity result with low latency. 专利权人 Tyzx, Inc.。2011-04-12 授权。申请 12/362,562，2009-01-30 提交。续案链：US 7,567,702 ←（中间有已放弃申请 10/020,862）← I2-c ← I2-b。 | 官方 PDF 首页与摘要 |
| I2-e | Ojala, T., Pietikäinen, M., Mäenpää, T. (2002). Multiresolution gray-scale and rotation invariant texture classification with local binary patterns. *IEEE TPAMI*, 24(7), 971–987, July 2002. DOI 10.1109/TPAMI.2002.1017623 | 仅题录（Crossref 已核；作为 Census 同类扩展列入，本批未读全文） |

原文要点（I2-a §3，定义按原文）：

- 设 \(P\) 为中心像素，\(N(P)\) 是直径为 \(d\) 的方形邻域。比较函数只取符号：邻点强度小于中心则为 1，否则为 0。
- **Rank**：\(R(P)\) 等于邻域中强度小于 \(I(P)\) 的像素个数，取值 \(\{0,\ldots,d^2-1\}\)。对应时对 rank 图做 \(L_1\) 相关。
- **Census**：把上述符号比较按固定位移集 \(D\) 拼成比特串。对应时最小化 Hamming 距离。
- 不变性原句（§3）：这些变换“只依赖比较集合，因此在增益或偏置变化下不变”（invariant under changes in gain or bias）。前文 §2 也把“对图像增益和偏置不变”列为立体对应的要求。文中没有把它们说成平移不变；用法是先变换、再在视差范围内做相关。
- 对少数派像素的容忍（§3）：邻域里若只有少数点强度分布不同，受影响的只是涉及这些点的比较，贡献与点数成正比、与强度差值不成正比。文中 3×3 数值例子：中心 128，一角为变量 \(A\)，Census 只改变与 \(A\) 对应的那一比特；Rank 在 \(A<128\) 时为 5，否则为 4。
- 实验参数（§4）：文中所有深度图都用「变换半径 7 像素、相关半径 4 像素」。
- 局限（§5）：每个像素携带的信息量不大；局部度量严重依赖中心像素强度。作者提议改用局部中值作比较基准，或引入更高阶差分，但这些是计划，不是该文已验证的方法。
- 专利 I2-b、I2-c、I2-d 的摘要均写明：系统用非参数局部变换后做相关来求对应，这些变换包括 census 和 rank。本批读了首页与摘要，未逐条核对权利要求书。续案链中的 US 7,567,702（I2-d 首页写为前案、已授权）本批未打开全文，题名未独立核。

机制判断（待核对）：

- **亮度不变**：对增益和偏置 \(I\mapsto aI+b\)（\(a>0\)）不变，这是原文明确主张。更一般地，因为只用比较符号，对**严格递增的单调灰度变换**也应保持不变；原文没有用“单调变换”这一表述，这一句是机制推理。灰度反转（\(a<0\)）会翻转符号，不在原文主张里。相等灰度的处理取决于 `<` 的定义，平坦区大量近乎相等的像素会因噪声翻转比特。
- **平移不变**：**不是**平移不变。描述子绑在像素坐标上，错位后必须在候选位移上搜索（这正是原文的立体对应流程）。1–3 px（极端 4 px）的残余错位，机制上可以用不超过该范围的局部搜索来吸收；这与「位置误差处理」里的局部匹配是同一类做法，不是特征本身消掉了平移。
- 只用 I、G、S：描述子由单图计算，比较 I 与 G 即可。原文无 Sigma 图。用 S 做平坦区降权或阈值，属于本任务设计选择。
- 1–4 px 缺陷 / 约 20 DN：
  - 若把 Census/Rank 差异直接当检测分数：原文变换半径 7 对应很大的邻域，1–4 px 缺陷只是少数派，按 §3 的论证，它只改动与缺陷相交的那些比特（或有限的 rank 变化），再经相关窗（半径 4）求和后更容易被稀释。约 20 DN 能否翻比特，取决于邻域里中心与邻点的原有差值：高对比图案上 20 DN 可能翻不了符号；平坦区则容易翻，但也容易被噪声翻。只改幅度、不改局部次序的缺陷，机制上会被漏掉。
  - 更稳妥的用法是：用 Census/Rank 的 Hamming / \(L_1\) 代价在小范围内估计残余位移，再用配准后的灰度残差做检测。这与用户资料残余配准稿 §8.4 的建议一致，但「先匹配、后灰度残差」是适配，不是 I2-a 的原任务。
  - 晶圆周期图案会使相关代价出现多个极小，这是匹配阶段的风险，原文实验不是周期图案。
- Rank 相对 Census 丢掉了邻域内的空间排列，只保留“有多少邻点更暗”，对结构变化更不敏感，更不适合单独做检测分数。

#### I3. MIND（模态无关邻域描述子）

| 编号 | 出处 | 阅读 |
|---|---|---|
| I3-a | Heinrich, M. P., Jenkinson, M., Bhushan, M., Matin, T., Gleeson, F. V., Brady, Sir M., Schnabel, J. A. (2012). MIND: Modality independent neighbourhood descriptor for multi-modal deformable registration. *Medical Image Analysis*, 16(7), 1423–1435, October 2012. DOI 10.1016/j.media.2012.05.008。2012-01-26 收稿，2012-05-16 修回并接收，2012-05-31 在线发表。 | 全文（阅读组公开 PDF，元数据印有同一 DOI 与卷期页） |
| I3-b | Heinrich, M. P., Jenkinson, M., Papież, B. W., Brady, Sir M., Schnabel, J. A. (2013). Towards Realtime Multimodal Fusion for Image-Guided Interventions Using Self-similarities. *MICCAI 2013*, *LNCS* 8149, pp. 187–194. DOI 10.1007/978-3-642-40811-3_24 | 全文已获取；本批读了摘要、引言与方法开头（作者副本 `https://iacl.ece.jhu.edu/proceedings/miccai2013/papers/8149/81490187.pdf`） |
| I3-c | Shechtman, E., Irani, M. (2007). Matching Local Self-Similarities across Images and Videos. *2007 IEEE CVPR*, pp. 1–8. DOI 10.1109/CVPR.2007.383198 | 仅题录（Crossref 已核；MIND §2.3 引用其自相似定位思想） |
| I3-d | Buades, A., Coll, B., Morel, J.-M. (2005). 非局部均值去噪原文，MIND §2.3 写作 Buades et al. (2005) 并作为自相似加权的来源。 | **DOI 本轮未验证**（Crossref 查询返回 429）。不在此填写 DOI。 |

原文要点（I3-a §3）：

- 描述子（式 (4)）：在搜索区 \(r\in R\) 上，
  \[
  \mathrm{MIND}(I,x,r)=\frac{1}{n}\exp\bigl(-D_p(I,x,x+r)/V(I,x)\bigr),
  \]
  \(n\) 使最大分量为 1。\(D_p\)（式 (5)）是以 \(x\) 与 \(x+r\) 为中心的两块 patch 的平方差之和；也可用高斯加权，核大小 \((2p+1)^d\)（§3.2）。
- 局部方差 \(V(I,x)\)：作者最终采用六邻域内 patch 距离的均值（式 (8)），从而“无需额外参数”。也讨论过用伪残差估计噪声方差的做法。
- 搜索区 \(R\)（§3.4、图 2）：比较了稠密采样、45° 射线稀疏采样和六邻域。作者认为配准任务用较小搜索区即可；六邻域计算最省。§5.2.1 与图 8：在所试的单模态 CT 与多模态 MRI/CT 配准上，高斯权重 \(r=0.5\)（对应 patch 大小 \(3\times 3\times 3\)）加上六邻域“给出很高精度”，并据此作为全文实验的参数。作者同时写：噪声或畸变更强的应用（文中举例超声）可能需要更大的 patch 和搜索区。
- 相似度（式 (9)）：把两幅图在同一位置的 MIND 向量之差的绝对值（或平方）作为点态代价，放入对称的 Gauss–Newton 配准框架。MIND 先各自在单图内算好，再跨图比较描述子，因此对跨模态、非函数的强度关系、噪声和非均匀偏置场更稳健（摘要与 §1）。
- 原文任务是三维医学可变形配准（吸气/呼气 CT，CT–MRI），不是缺陷检测。六邻域是三维 6 面邻接；二维晶圆上若改为 4 邻域或 8 邻域，属于适配，不是原文设定。
- I3-b（SSC）是后续改进：用 “self-similarity context” 做成可量化的稠密描述子，以便更快地算点态距离，仍用于多模态配准（文中是术中超声与术前 MRI），不是平移不变检测器。

机制判断（待核对）：

- **亮度不变**：不是灰度值不变，而是「单图内部的自相似模式」在跨图之间可比较。对非函数的强度映射、偏置场有稳健性（原文主张）。同模态下的线性增益/偏置通常也不会改变 patch 之间的相对远近排序，但 \(D_p\) 本身是灰度平方差，若两图的对比度标定差很多，在 \(V\) 的归一化后仍大体可比。这与 Census 的符号不变不是同一件事：MIND 保留的是邻域自相似的软权重，不是比特。
- **平移不变**：**不是**平移不变。MIND 是逐点描述子，原文把它当作配准代价，在变换模型下优化；同一坐标直接相减并不能消去 1–4 px 的错位。要消化残余错位，仍需局部搜索或外层配准。
- 只用 I、G、S：描述子由单图计算，比较 I 与 G 即可，不需要多张原始 Die 或良品库。原文无 Sigma 图。\(V(I,x)\) 是从图像自身估计的局部尺度，不是外给的 S。用现成 S 图去替换或限制 \(V\)，属于本任务设计选择，原文没有这一步。
- 1–4 px 缺陷 / 约 20 DN：原文选用的 \(3\times 3\times 3\) patch 与六邻域，和 1–4 px 缺陷是同一量级，孤立缺陷会进入中心或邻点 patch，从而改变该点的描述向量。但是：① 若把 MIND 差当作检测分数，描述子比较的是自相似模式而不是灰度幅度，约 20 DN 的幅度信息会被 \(V\) 归一化和 \(\exp(-D/V)\) 压缩，尤其在边缘附近 \(V\) 较大时，小的 \(D\) 变化更不明显；② 若只把 MIND 当匹配代价、在较大邻域上估计位移，1–4 px 缺陷对整窗代价的贡献有限，不一定能“被匹配掉”，也不一定能被当作缺陷留下；③ 平坦区 \(V\) 接近噪声水平，20 DN 可能显著改变描述子，但噪声同样会。更稳妥的适配仍是：用 MIND 做有界位移搜索，检测回到灰度残差。这是适配，不是原文实验。
- 没有找到以 MIND 为对象、已核实的专利（本批未做穷尽专利检索，此项标为未检尽，不是“确认无专利”）。

#### 本批扩展与下一批建议

本批已沿引用链列出、建议作为后续条目的方法：

- 与 CW-SSIM 同类：Kingsbury 双树复小波（I1-d，仅题录）、CW-SSIM 用于分类/掌纹（I1-e、I1-f，仅题录）。下一批若扩展，可补 Portilla–Simoncelli 可转向金字塔原文（I1-a/I1-b 的实现基础，本批未单独核 DOI）。
- 与 Census/Rank 同类：LBP（I2-e，仅题录）。下一批可补 Modified Census、以及立体匹配里把 Census 当作代价的后续文献（需单独核实，不把后来的实现习惯写成 Zabih 原文）。
- 与 MIND 同类：Shechtman–Irani 自相似（I3-c，仅题录）、SSC（I3-b，已读部分全文）。

**下一批（不变特征线）建议按原分工继续**：Wavelet Scattering（Mallat）、NGF（Normalized Gradient Fields）、FSIM 与相位一致性、双向 Chamfer；并视篇幅补上上述已点名的扩展（LBP、DTCWT、SSC）。约束不变：只做文献调研，不写代码、不做仿真。

#### 本批核实汇总

- 已用 Crossref 按 DOI 核对的论文：I1-a–I1-f、I2-a、I2-e、I3-a–I3-c，共 12 条（I1-a 的出版日期以 PDF 首页补全）。
- 已用官方专利 PDF 核到号、发明人、授权日与摘要的专利：I2-b、I2-c、I2-d，共 3 件。
- 全文已读到相关段落：I1-a、I1-b、I1-c、I2-a、I3-a；I3-b 读了摘要、引言与方法开头。
- **未验证 / 未检尽**：
  1. 「复小波相位残差」作为独立发表方法：未找到原始论文。
  2. Buades et al. (2005) 的 DOI：本轮 Crossref 失败，不填写。
  3. US 7,567,702：仅在 I2-d 续案链中出现，未打开该件全文。
  4. CW-SSIM、MIND 是否另有相关专利：本批未做穷尽检索。
  5. I1-d、I1-e、I1-f、I2-e、I3-c：书目已核，全文未审读或仅题录。
