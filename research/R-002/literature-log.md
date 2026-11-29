# R-002 文献检索日志

分工：「位置误差处理」由论文研究员负责，「不变特征」由算法工程师负责，「检测与阈值」由数学专家负责，「机制核对」由数学专家负责。
约束：只做文献调研；不编造 DOI、专利号或数字；没读到全文的标「仅摘要」，未核实的标「未验证」；不考虑深度学习；方法要能只用 I、G、S 各一张图成立。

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

### 批次 1 未完成项（下一批接着做）

1. P2 中心排除：找一手文献（关键词：center-excluded / leave-out block matching、robust local registration defect inspection、ring window）。
2. P2-b、P2-c（Hiroi）：找全文。
3. P3-c：换渠道取全文核页码。
4. P4：找“错位噪声模型”的一手论文与晶圆专利（KLA/日立“位置偏移量允许阈值”一类）。
5. 沿 P1-c 的被引链查后续改进（含专利）。
