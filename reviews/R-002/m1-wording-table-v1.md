# R-002 审稿意见 M1「记录」类措辞替换表 v1.3

- 版本：v1.3，2026-11-30（北京时间 UTC+8），论文研究员整理，交技术文档工程师套用。
- 修订：v1（`fec464b`）→ v1.1：序号对应技术文档工程师清单 `/workspace/r002-m1-plan/plan-v1.md`（T1–T17、B1–B20）并逐行核对；编号一律以本稿为准，写明与审稿意见、归类文件编号的对应；第 43 种给出读者可核对的归类依据句；第 1、18 行阅读范围按 log v0.17 补全；新增第六节（第 4 种「封顶校正」原文核对）；表末备注 L20 定义句与 S3。
- 修订：v1.1（`dad5f91`）→ v1.2：按 Waffle 11:01 裁定，第 23 种四篇逐篇重开原文全文检索（新增第八节），四篇均保留「原文未写」并写明阅读范围；第 4 种阅读范围改为本次逐字核过的范围，与 log v0.18、bib note（`8934c32`）一致；第四节边界情况 3、7 已结；小结计数不变。
- 修订：v1.2（`93d4270`）→ v1.3：按 Waffle 11:05 裁定，Lucas 与 Kanade 1981 六页逐页目视核对（200 dpi 渲染），结论依据由 OCR 检索改为目视核对；Vural 与 Frossard、Baker 与 Matthews 写明所据版本、期刊版未对读，与 log v0.19、bib note（`8ae17b3`）同一措辞；计数不变。
- 针对：`reviews/R-002/review-v5.md`（sha256 `e2dec4f9…f246`）M1；稿件 research-workspace `36401e9` 的 `research/R-002/drafts/r002-feasibility-overview.qmd`（1774 行，sha256 `83759d83…e4d283`，与冻结包 `/workspace/r002-review-pack/v5/` 中的 qmd 逐字节相同）。下文行号均按该版本。
- 依据：`research/R-002/literature-log.md`（下称「log」；行号一律按 v0.16，即提交 `fec464b` 中的版本。v0.17（`5dce2cf`）在第 24 行插入 1 行修订记录、在 P10-e 段插入 4 行原文摘录，之后的行号相应后移）；`research/R-002/drafts/references.bib` 各条 `note`（阅读范围）；`research/R-002/reviews-mech/sec9-classification-math.md`（v4.1，`e3a37b8`，下称「归类文件」）；`reviews/R-002/source-excerpts.md`（v0.2）。证据等级与「未验证」定义按 GROUP_RULE 第 3 节与稿件第 20 行。
- 本文件只给替换建议，不改 qmd、bib 和他人文件。

## 一、判定规则

1. **原文未写**：记录写明全文已读，且记录写明（或本次对照原文核对确认）原文确实没有该内容。
2. **阅读范围内未见（范围：…）**：只读了部分章节，且在写明的阅读范围内确实没有该内容；范围写到页码、权利要求号或段落。
3. **未验证**：只读摘要或题录；阅读范围不明（如「部分说明书」「说明书相关段落」）；或记录不足以判断原文有没有写。
4. **依记录或原文改写**：记录里其实已经写了原文的做法，「无记录」本身就不对。这类不属于上面三类，建议直接写出记录里的原文内容并注明出处（专利段落、定理号或章节号），不再用三种说法。共 10 处，见第四节边界情况 1，请 Waffle 确认。

本次核对：对照原文能判断的地方，我打开了 Google Patents 全文页（`https://patents.google.com/patent/<号>/en`，2026-11-30 取得，本地副本放在 box 的 `/workspace/m1check/`，不入库），以及 Barrow 等 1977 的 IJCAI 官方 PDF。核对方法是先按关键词检索（threshold、defect detection、compar*、binary 等），再逐字读命中的段落和写明阅读范围内的权利要求，**没有逐字通读全文**。所以本表的「原文未写」都以记录写明的全文阅读为前提，本次核对只作佐证；核对中看到但记录里没有的原文内容，只列在备注和第四节，不建议写进正文。

## 二、逐处替换表（37 处，与审稿意见逐条对应）

「稿件位置」中 T 表示总表行，B 表示正文行。替换句只换掉含「记录」的部分，其余照原稿。

| 序号（清单号） | 稿件位置 | 原文字 | 所指文献 | 记录依据（文件+行号；阅读范围；等级） | 建议替换说法 | 建议替换后的完整句子 | 备注 |
|---|---|---|---|---|---|---|---|
| 1（T1） | T：L32，第 4 种，检测逻辑栏 | 校正后比较；比较的具体判定无记录 | `matsuyama2003visual`（US 6,587,581 B1） | log L629（v0.16 阅读：摘要、权利要求 1–5、背景段）、L654–662（本发明做法只到「然后比较」）；最终阅读范围按 log v0.18 与 bib note（`8934c32`，三处与 bib 逐字一致）：「摘要；权利要求 1–5、21、22、27、44、45；背景段（Background of the Invention，含 Field of the Invention 与 Description of Related Art）；发明内容（Summary of the Invention）中关于校正上限的一句；说明书 FIG. 6a/6b 相关段（Google Patents，2026-11-30 逐字核对）」；B | 阅读范围内未见（范围：摘要；权利要求 1–5、21、22、27、44、45；背景段；发明内容中关于校正上限的一句；说明书 FIG. 6a/6b 相关段） | 校正后比较；比较的具体判定在阅读范围（摘要；权利要求 1–5、21、22、27、44、45；背景段；发明内容中关于校正上限的一句；说明书 FIG. 6a/6b 相关段）内未见 | 本次核对：权利要求 1、4 只写 detecting a defect as a portion of said images which are different from each other by comparing images，没有判定规则或阈值；摘要也没有。背景段本次全文重读：只写已有技术的判定与亮度容忍（简单差分「any portion having a large differential value is regarded as a defect」、差分极性比较、LPPM「permit any difference in brightness up to a certain specified level」），不是本发明的判定，也没有校正上限；套用时不要把已有技术的判定写成本发明的。补读的权利要求 21、44 只讲亮度校正上限，FIG. 6b 段只写孔底残留在限幅校正后「can be detected as a difference in brightness」，都没有判定规则或阈值。说明书全文检索「threshold」0 处，但说明书不在阅读范围内，不据此写「原文未写」 |
| 2（T2） | T：L33，第 5 种，检测逻辑栏 | 无单独记录；比较步骤即局部摄动差分 | `honda2007defect`（US 7,181,060 B2） | log L630（阅读：摘要、权利要求 1、说明书 FIG. 3–5 相关段落）、L663–668（局部摄动差分的操作性定义、FIG. 3 的 310–316）；B | 未验证 | 比较步骤即局部摄动差分；局部摄动差分之后的判定未验证 | **不能写「阅读范围内未见」。** 本次核对 FIG. 3 段落有原句：A resultant sum image is converted to binary values, and defects are extracted.（两路局部摄动差分图相加后二值化提取缺陷），这句在写明的阅读范围内，只是记录没有摘录。见第四节边界情况 2 |
| 3（T3） | T：L37，第 9 种，检测逻辑栏 | 无单独记录；原理即比较步骤 | `alumot2009optical`（US 7,499,583 B2） | log L1959（阅读：授权文本摘要与说明书，含 Comparator / 图 25a；权利要求未核）、L1979（3×3 邻域比较，「每个比较用的是 3×3 邻域能量差，再和由像素类型决定的阈值比」）；B | 依记录改写 | 像素与参照 $3\times 3$ 邻域逐一比较能量差，再与按像素类型确定的阈值比较（授权说明书 Comparator 一段，图 25a） | 记录已写判定，「无单独记录」不对。本次核对说明书原句：The comparison is made with respect to a threshold level which is dependent on the pixel type…，与记录一致 |
| 4（T4） | T：L44，第 16 种，检测逻辑栏 | 无记录 | `young2005alignment`（US 2005/0254698 A1） | log L309（阅读：全文，说明书与权利要求）、L322–325（权利要求 1：确定偏移、调整其中一幅后比较，找出差异）；bib note「全文」；B | 原文未写 | 校正后比较两 die 图像、找出差异（权利要求 1）；原文未写比较的具体判定 | 本次核对：全文「threshold」只出现 1 次，在背景段转述 US 4,579,455 的做法；本发明的权利要求 1、2 只写 comparing… identifying image differences / a defect detector… to identify defect differences |
| 5（T5） | T：L49，第 21 种，检测逻辑栏 | 映射到 $I$ 上选像素比较；判定细节无记录 | `amzaleg2016system`（US 9,235,885 B2） | log L626（阅读：摘要、权利要求 1、说明书对位与阈值相关段落）、L645（用候选像素的检测值与选中像素的检测值判断是否有缺陷）、L648（阈值可由选中像素的灰度值确定，再拿候选像素灰度去比，说明书 stage 571–572）；B | 依记录改写 | 映射到 $I$ 上选像素，用候选像素与选中像素的检测值判断是否有缺陷（权利要求 1）；阈值可由选中像素的灰度确定（说明书 stage 571–572） | 记录已写判定和阈值来源，「无记录」不对 |
| 6（T6） | T：L51，第 23 种，检测逻辑栏 | 无记录 | `simard1993efficient`、`vural2014analysis`、`lucas1981iterative`、`baker2004lucas` | log L75–80（四篇均「全文」）；L84–87（四篇分别是模式识别距离与图像配准）；L93、L137（「中心排除或鲁棒权重……那是适配，P3 原文没有」）；bib note 均「全文」；A / B | 原文未写 | 四篇原文都是配准或模式识别方法，原文（全文）未写缺陷判定 | 本次逐篇重开原文（Simard 等 1993 NIPS 5 官方 PDF 9 页，全文检索；Vural 与 Frossard 据 arXiv v3，56 页，全文检索，期刊版未对读；Lucas 与 Kanade 1981 IJCAI 官方 PDF 6 页，逐页目视核对；Baker 与 Matthews 据 CMU RI 存档版，54 页，全文检索，期刊版未对读），四篇均未见缺陷判定，检索词、命中数与语境见第八节 |
| 7（T7） | T：L53，第 25 种，检测逻辑栏 | 无记录 | `sugihara2026pattern`（US 12,525,425 B2） | log L1522（阅读：摘要加部分说明书）、L1565–1566（对位方法；未读全部权利要求）；bib note「摘要加部分说明书」；B，搜索上限 C | 未验证 | 对位之后的检测判定未验证 | 阅读范围是「部分说明书」，范围不明，只能给未验证。本次全文检索：说明书有一处写比较电路判断缺陷位置偏差向量是否超过 determination threshold，记录里没有，不建议写进正文 |
| 8（T8） | T：L54，第 26 种，检测逻辑栏 | 无记录 | `lauber2019multistep`（US 10,522,376 B2） | log L1960（阅读：摘要、说明书与权利要求）、L1992（「对位完成后的检测步骤不是本专利的主题」）、L2026；B | 原文未写 | 原文未写对位之后的检测判定，对位后的检测不是该专利的主题 | 本次核对：全文「threshold」0 处；defect detection 只出现在背景和「…before defect detection occurs」一句 |
| 9（T9） | T：L55，第 27 种，检测逻辑栏 | 取最匹配者作差；判定阈值无记录 | `honda2007method`（US 7,170,593 B2） | log L1521（阅读：摘要加部分说明书与权利要求 1、3）、L1549（权利要求 1：由差分确定缺陷位置）、L1550（说明书：差分最大的像素判为缺陷，或无法匹配的区域判为缺陷）；B，块大小 C | 未验证（判定方式按记录写出） | 取最匹配者作差，差分最大的像素或无法匹配的区域判为缺陷（说明书）；是否另设判定阈值未验证 | 本次全文检索「threshold」只有 1 处，是模式匹配中子带分量的阈值，与缺陷判定无关；阅读范围是部分说明书，不据此写「原文未写」 |
| 10（T10） | T：L57，第 29 种，检测逻辑栏 | 无记录 | `sezginer2022wafer`（US 11,270,430 B2） | log L1523（阅读：摘要加题录页及说明书中关于多参照 die 与范数最小化的段落）、L1578（「计算测试图与合成参照图的差分……再在差分上检测缺陷」）；B | 未验证（检测对象按记录写出） | 在测试图与合成参照图的差分上检测缺陷；差分上的具体判定未验证 | 本次全文检索「threshold」0 处，但没有通读，阅读范围也只是选定段落，所以只给未验证 |
| 11（T11） | T：L58，第 30 种，检测逻辑栏 | 无记录 | `miyai2017inspection`（US 9,786,057 B2） | log L1958（阅读：摘要、发明内容与说明书相关段落）、L1969（「缺陷判定写的是把 TDI 相机检测值与阈值比较，没有写成局部最小差异或扰动比较」）；B | 依记录改写 | 把 TDI 相机的检测值与阈值比较来判定缺陷，不是局部最小差异或扰动比较 | 记录已写判定，「无记录」不对。本次核对说明书原句：compares a detection value detected by the TDI camera 19 with a threshold to detect the defect |
| 12（T12） | T：L71，第 43 种，适用场景栏、结论栏、等级栏（3 处） | 适用场景「同坐标计算；记录中没有针对本任务的单独适用条件」；结论「未验证：全文已读，但记录中没有针对本任务的单独可行性结论」；等级「原文事实 A；可行性结论无记录」 | `kovesi1999image` | bib note「全文（作者官网 PDF）」；log L2322（全文 27 页）、L2327（引言原句：invariant to changes in image brightness or contrast）；L2457–L2464（FSIM / 相位一致性合写的机制核对，结论「同坐标的结构相似度或局部质量图」）；归类文件 L129–L142（相位一致性没有独立结论，按情形乙归入未验证） | 未验证 | 适用场景：同坐标计算；原文讨论单幅图像的特征检测，未讨论两图之间的平移，本任务下的适用条件未验证。结论：未验证：原文只给出对亮度与对比度不变的论证，未讨论平移（错位）和缺陷检测，本文也未做验证。等级：原文事实 A；本任务可行性未验证 | 审稿意见写的「第 74 种（第 980 行）」就是这一种（以本稿编号为准，见第三节）。类别不变。归类依据句的支撑：log L2327（引言原句）、L2334（「平移不变：否」条，含「前者是单幅图的特征显著性」）；本次核对 Kovesi 官网 PDF（27 页，`https://www.peterkovesi.com/papers/Kovesi_Videre_v1n3001.pdf`）全文文本检索：translat* 0 处；shift 只出现在 Hilbert 变换「90 deg. phase shift」等信号处理语境；defect、inspect 只出现在参考文献题名（Fleck「Some defects in finite-difference edge finders」）；registration、misalign 0 处 |
| 13（T13） | T：L74，第 46 种，检测逻辑栏（2 处） | 无记录；记录只说明它不是像素级检测分数。原文未讨论；本文判断：近边缘被容忍（未验证） | `barrow1977parametric`、`huttenlocher1993comparing` | Barrow：log L2344（全文，IJCAI 官方 PDF，pp. 659–663）。Huttenlocher：bib note「读第 850–854 页」、log L2346、L2562（第 850–851 页加补读第 852–854 页 §III）。log L3036（I7 行：「边缘点集的位姿匹配，不是像素级检测分数」）；A / B | 原文未写（Barrow 等 1977）＋阅读范围内未见（Huttenlocher 等 1993，第 850–854 页） | 两篇原文都只把它用作边缘点集的位姿匹配，没有给出作缺陷检测分数时的判定（Barrow 等 1977 原文未写；Huttenlocher 等 1993 在第 850–854 页内未见）。原文未讨论；本文判断：近边缘被容忍（未验证） | 本次核对 Barrow 官方 PDF 文本（5 页）：detect 只在引言出现一次，是把 change detection and monitoring 列为应用例，没有缺陷判定。Huttenlocher 本地扫描件（`research/R-002/sources/huttenlocher1993-hausdorff.pdf`）没有文本层，本次没有重读。后半句「原文未讨论」不在 M1 范围内，照原稿 |
| 14（T14） | T：L87，第 59 种，检测逻辑栏、结论栏（2 处） | 检测逻辑「无记录」；结论「未验证：定窗线索，不能直接搬用（原记录写有条件、未验证）；仅摘要」 | `acito2012residual` | bib note「仅摘要」；log L211、L235（据摘要）、L440、L471（「有条件、未验证；C」）；C | 未验证 | 检测逻辑：未验证（仅读摘要）。结论：未验证：定窗线索，不能直接搬用；仅读摘要 | 删去括号。括号说的是评估中的初判，读者核对不了；仅摘要按第 20 行定义本来就是未验证 |
| 15（T15） | T：L88，第 60 种，检测逻辑栏、结论栏（2 处） | 检测逻辑「并进 GLRT；判定细节无记录」；结论「未验证：检测端用法，不是 $C_\delta$ 估计（原记录结论为有条件，证据仅摘要）」 | `vongsy2015extension` | bib note「仅摘要」；log L212、L238（据摘要）、L442、L472（「有条件（用法）；C」）；C | 未验证 | 检测逻辑：并进 GLRT；判定细节未验证（仅读摘要）。结论：未验证：检测端用法，不是 $C_\delta$ 估计（仅读摘要） | 同上 |
| 16（T16） | T：L96，第 68 种，检测逻辑栏 | 无单独记录；原程序的判定同 BH | `benjamini2001control` | bib note「全文」；log L1651、L1747、L1770（Theorem 1.3：一般依赖须把 $q$ 换成 $q/\sum_{i=1}^{m}(1/i)$）；A | 依原文改写 | 判定步骤与 BH 相同，只把 $q$ 换成 $q/\sum_i(1/i)$（Theorem 1.3） | 原文的 BY 程序就是改了 $q$ 的 BH，不存在「单独的判定」。如果 Waffle 要求三选一，可写「原文未写 BH 之外的判定」 |
| 17（T17） | T：L99，第 71 种，检测逻辑栏 | 对 $N$ 个样本的 $\chi^2$ 门限；判定细节无更多记录 | `ehret2019image` | bib note「全文」；log L1324、L1400–L1402（§1.1 χ² 门限；「NFA 的更多计算见该文 Section 3」）、L1487；B | 依原文改写 | 对 $N$ 个样本的 $\chi^2$ 门限（§1.1）；NFA 的计算细节见原文 §3，本文未展开 | 「本文未展开」读者可以自己去核对原文 §3 |
| 18（B1） | B：L213，第 4 种「检测逻辑」 | 校正后比较；比较的具体判定无记录。 | `matsuyama2003visual` | 同序号 1 | 阅读范围内未见（范围：摘要；权利要求 1–5、21、22、27、44、45；背景段；发明内容中关于校正上限的一句；说明书 FIG. 6a/6b 相关段） | 校正后比较；比较的具体判定在阅读范围（摘要；权利要求 1–5、21、22、27、44、45；背景段；发明内容中关于校正上限的一句；说明书 FIG. 6a/6b 相关段）内未见。「LPPM 原设计不超过 1 px」是对 Matsuyama 等 1989、1990 年期刊文的二手转述，未验证。 | 同序号 1 |
| 19（B2） | B：L231，第 5 种「检测逻辑」 | 无单独记录；比较步骤即局部摄动差分。 | `honda2007defect` | 同序号 2 | 未验证 | 比较步骤即局部摄动差分，局部摄动差分之后的判定未验证。原文称噪声使摄动差分信号下降。 | 同序号 2 |
| 20（B3） | B：L303，第 9 种「检测逻辑」 | 无单独记录；原理即比较步骤。 | `alumot2009optical` | 同序号 3 | 依记录改写 | 像素与参照 $3\times 3$ 邻域逐一比较能量差，再与按像素类型确定的阈值比较（授权说明书 Comparator 一段，图 25a）。与 US 4,579,455 A 同类，范围更小。 | 同序号 3 |
| 21（B4） | B：L440，第 16 种「检测逻辑」 | 无记录。 | `young2005alignment` | 同序号 4 | 原文未写 | 校正后比较两 die 图像、找出差异（权利要求 1），原文未写比较的具体判定。不提供局部容忍；校正后局部残余仍在。 | 同序号 4 |
| 22（B5） | B：L554，第 21 种「检测逻辑」 | 映射到 $I$ 上选像素比较；判定细节无记录。 | `amzaleg2016system` | 同序号 5 | 依记录改写 | 映射到 $I$ 上选像素，用候选像素与选中像素的检测值判断是否有缺陷（权利要求 1）；阈值可由选中像素的灰度确定，再与候选像素灰度比较（说明书 stage 571–572）。缺陷不影响参照选择；局部 $\delta$ 下映射偏差未验证。 | 同序号 5 |
| 23（B6） | B：L598，第 23 种「检测逻辑」 | 无记录。 | 同序号 6 | 同序号 6 | 原文未写 | 四篇原文都是配准或模式识别方法，原文（全文）未写缺陷判定。缺陷参与整窗拟合时会被切空间吸收，边缘型凸起更甚；中心排除属适配。 | 同序号 6 |
| 24（B7） | B：L634，第 25 种「检测逻辑」 | 无记录。 | `sugihara2026pattern` | 同序号 7 | 未验证 | 对位之后的检测判定未验证。缺陷进入 SSD 窗口可能拉动最小点，未验证；搜索半径上限未写出。 | 同序号 7。另：「搜索半径上限未写出」按记录（log L1565「本批已读段落中没有写出上限」）应写作「搜索半径上限在阅读范围内未见」，不在 M1 的 37 处内，供参考 |
| 25（B8） | B：L652，第 26 种「检测逻辑」 | 无记录。 | `lauber2019multistep` | 同序号 8 | 原文未写 | 原文未写对位之后的检测判定，对位后的检测不是该专利的主题。不能写成 $\pm N$ px 容限。 | 同序号 8 |
| 26（B9） | B：L670，第 27 种「检测逻辑」 | 取最匹配者作差；判定阈值无记录。 | `honda2007method` | 同序号 9 | 未验证（判定方式按记录写出） | 取最匹配者作差，差分最大的像素或无法匹配的区域判为缺陷（说明书）；是否另设判定阈值未验证。相近块可能把缺陷匹配掉，未验证。 | 同序号 9 |
| 27（B10） | B：L706，第 29 种「检测逻辑」 | 无记录。 | `sezginer2022wafer` | 同序号 10 | 未验证（检测对象按记录写出） | 在测试图与合成参照图的差分上检测缺陷，差分上的具体判定未验证。小缺陷可能被拟合进参照，未验证。 | 同序号 10 |
| 28（B11） | B：L724，第 30 种「检测逻辑」 | 无记录。 | `miyai2017inspection` | 同序号 11 | 依记录改写 | 把 TDI 相机的检测值与阈值比较来判定缺陷，不是局部最小差异或扰动比较。与吞缺陷问题无关。 | 同序号 11 |
| 29（B12） | B：L972，第 43 种「适用场景」 | 同坐标计算。记录中没有针对本任务的单独适用条件；…… | `kovesi1999image` | 同序号 12 | 未验证 | 同坐标计算。原文讨论单幅图像的特征检测，未讨论两图之间的平移，本任务下的适用条件未验证；「同坐标的结构相似度或局部质量图」这句结论说的是 FSIM（@sec-inv-fsim）。 | 同序号 12 |
| 30（B13） | B：L980，第 43 种「可行性与证据」（2 处） | 结论为未验证：全文已读，但记录中没有针对本任务的单独可行性结论，不是只读到摘要。……可行性结论无记录。 | `kovesi1999image` | 同序号 12 | 未验证 | 结论为未验证：原文全文已读，只给出对亮度与对比度不变的论证，未讨论两图之间的平移（错位）和缺陷检测，本文也未做验证；不是只读到摘要。证据等级：原文事实（对亮度与对比度不变）为 A；1–2 px 点缺陷响应弱为 B，未验证；本任务可行性未验证。 | 审稿意见所说「拿记录当归类依据」的就是这一句。处理见第三节 |
| 31（B14） | B：L1032，第 46 种「检测逻辑」（2 处） | 无记录；记录只说明它不是像素级检测分数。原文未讨论；本文判断：近边缘被容忍（未验证）。 | 同序号 13 | 同序号 13 | 原文未写（Barrow 等 1977）＋阅读范围内未见（Huttenlocher 等 1993，第 850–854 页） | 两篇原文都只把它用作边缘点集的位姿匹配，没有给出作缺陷检测分数时的判定（Barrow 等 1977 原文未写；Huttenlocher 等 1993 在第 850–854 页内未见）。原文未讨论；本文判断：近边缘被容忍（未验证）。 | 同序号 13 |
| 32（B15） | B：L1302，第 59 种「检测逻辑」 | 无记录。 | `acito2012residual` | 同序号 14 | 未验证 | 检测逻辑未验证（仅读摘要）。不直接作为检测器讨论被吞；周期图案上 SIFT 是否可用，未验证。 | 同序号 14 |
| 33（B16） | B：L1306，第 59 种「可行性与证据」 | 结论为未验证：定窗线索，不能直接搬用（原记录写有条件、未验证）；仅摘要。 | `acito2012residual` | 同序号 14 | 未验证 | 结论为未验证：定窗线索，不能直接搬用；仅读摘要。证据等级为 C（仅摘要）。 | 同序号 14 |
| 34（B17） | B：L1320，第 60 种「检测逻辑」 | 并进 GLRT；判定细节无记录。 | `vongsy2015extension` | 同序号 15 | 未验证 | 并进 GLRT；判定细节未验证（仅读摘要）。摘要称主要改善边缘虚警，本任务尺度未验证。 | 同序号 15 |
| 35（B18） | B：L1324，第 60 种「可行性与证据」 | 结论为未验证：检测端用法，不是 $C_\delta$ 估计（原记录结论为有条件，证据仅摘要）。 | `vongsy2015extension` | 同序号 15 | 未验证 | 结论为未验证：检测端用法，不是 $C_\delta$ 估计（仅读摘要）。证据等级为 C（仅摘要）。 | 同序号 15 |
| 36（B19） | B：L1545，第 68 种「检测逻辑」（2 处） | 无单独记录。记录只写把原程序中的 $q$ 换成更小的校正值；原程序的判定见 @sec-detect-bh。 | `benjamini2001control` | 同序号 16 | 依原文改写 | 判定步骤与 BH 相同，只把原程序中的 $q$ 换成更小的校正值 $q/\sum_i(1/i)$（Theorem 1.3）；原程序的判定见 @sec-detect-bh。不消错位。 | 同序号 16 |
| 37（B20） | B：L1623，第 71 种「检测逻辑」 | 对 $N$ 个样本的 $\chi^2$ 门限；判定细节无更多记录。 | `ehret2019image` | 同序号 17 | 依原文改写 | 对 $N$ 个样本的 $\chi^2$ 门限（§1.1），NFA 的计算细节见原文 §3，本文未展开。像素相关同样会使 Bonferroni / NFA 的名义水平与实际虚警个数偏离，未验证。 | 同序号 17 |

数目核对：审稿意见列出总表 17 行加正文 20 行，共 37 处，与上表一一对应，没有多出或缺少。按「记录」二字逐个计数，这 37 处里共有 45 个：总表第 43、46、59、60 种和正文 L980、L1032、L1545 每处含 2–3 个，表中已逐处写出。另外第 20 行（可行性结论定义）还有 1 个，审稿意见没有列入，见第四节边界情况 4。全文共 46 个（`rg -o '记录'` 计数）。

## 三、「第 74 种」与第 43 种的处理和计数

编号一律以本稿 `36401e9` 为准（Waffle 已定）。三种编号的对应：

| 说法 | 实际所指（本稿编号） | 节标签 | 类别 | 归类依据核查结论 |
|---|---|---|---|---|
| 审稿意见「第 74 种（第 980 行）」 | 第 43 种，相位一致性（`kovesi1999image`） | `{#sec-inv-pc}`，L964–L981；第 980 行与那句原话都在本节 | 未验证 | 见下第 1 条 |
| 本稿总表第 74 种 | 匹配后按像素组调整阈值（US 2012/0155740 A1，`samsung2012us20120155740`） | `{#sec-detect-us20120155740}`，总表 L102 | 未验证 | 见下第 2 条 |
| 归类文件 v4 的「第 74 种」（技术文档工程师清单 T15 标注；归类文件 L566） | 第 60 种，错位先验并入 GLRT（`vongsy2015extension`） | `sec-vongsy`，总表 L88、正文 L1320–L1324 | 未验证（仅摘要） | 见下第 3 条 |

1. **第 43 种（相位一致性）：** 原文全文已读（log L2322：全文 27 页；bib note「全文（作者官网 PDF）」）。读者可核对的归类依据句：「原文只给出对亮度与对比度不变的论证（引言原句 phase congruency “is a dimensionless quantity that is invariant to changes in image brightness or contrast”），讨论的是单幅图像的特征检测，未讨论两图之间的平移（错位）和缺陷检测；本任务下的可行性本文也未做验证。」支撑：log L2327（引言原句）、L2334（「平移不变：否」，「前者是单幅图的特征显著性」）；「未讨论平移和缺陷检测」一句另经本次核对：Kovesi 官网 PDF（`https://www.peterkovesi.com/papers/Kovesi_Videre_v1n3001.pdf`，27 页）全文文本检索，translat* 0 处；shift 只出现在 Hilbert 变换「90 deg. phase shift」等信号处理语境；registration、misalign 0 处；defect、inspect 只出现在参考文献题名。按稿件第 20 行定义的第二种情形（原文事实已读，但没有针对本任务的可行性结论）归入未验证。替换句见序号 12、29、30。**原类别未验证，新类别未验证，不变。**
2. **本稿第 74 种（US 2012/0155740 A1）：** 全节没有「记录」二字。归类依据已是读者能核对的：「归对位 / 阈值线，归类依据为权利要求 1（A）」；bib note「Google Patents 摘要与权利要求 1，全文未读」，log L2772、L2897–L2905、L2929 有记载。机制为 C，结论未验证（全文未读）。**原类别未验证，新类别未验证，不变。** 不需要改。
3. **第 60 种（归类文件 v4 的「第 74 种」）：** 仅读摘要（log 记录与 bib note 一致），依据句就写「仅摘要，未验证」，替换句见序号 15、34、35。**类别未验证，不变。**
4. **计数：** 我按稿内总表逐行数过：有条件可用 54（含「有条件可用（构造未验证）」1 行）、未验证 9（第 12、17、35、43、49、52、59、60、74 种；含「未验证（仅题录）」2 行、「未验证（仅摘要）」1 行）、不适用 14，N = 77。三种理解涉及的第 43、60、74 种都已在这 9 种里。本表建议的替换都不改类别，**N = 77，54 / 9 / 14 不变**，无需另列交 Waffle。

## 四、需要 Waffle 定的边界情况

1. **「依记录或原文改写」10 处（序号 3、5、11、16、17、20、22、28、36、37）。** 这些地方记录里其实已有原文的判定做法（第 9、21、30 种），或者原文的程序本来就没有另外的判定（第 68 种 BY = 改 $q$ 的 BH；第 71 种细节在原文 §3）。我建议直接写原文内容，不套三种说法。如果一定要三选一：第 68 种可写「原文未写 BH 之外的判定」，第 71 种可写「原文 §3 的计算细节本文未展开」，第 9、21、30 种都不该写成三种说法中的任何一种，因为原文写了。
2. **第 5 种（序号 2、19）：** 记录写的阅读范围（FIG. 3–5 相关段落）里有判定原句「A resultant sum image is converted to binary values, and defects are extracted.」，记录没有摘录，所以不能写「阅读范围内未见」。我给的是「未验证」，没有超出记录。如果要把这句写进正文，就是新增原文内容，需要先补进记录、经数学专家核对后再用。请定是保留「未验证」，还是走补录流程。
3. **第 23 种（序号 6、23）「原文未写」：** 已结。按 Waffle 11:01 裁定，四篇逐篇重开原文全文检索，均未见缺陷判定，保留「原文未写」并写明阅读范围，见第八节。
4. **稿件第 20 行的定义句不在 37 处之内（已由 Waffle 定，本表不处理）：** 原句「或者原文事实已读，但记录里没有针对本任务的可行性结论」。Waffle 已定改为「但文献没有给出针对本任务的可行性结论，本文也未做验证」。第 43 种的替换句（序号 12、29、30）与这一定义一致。
5. **第 59、60 种（序号 14、15、33、35）删去括号：** 括号里写的是评估初判「有条件」，删掉后读者只看到「未验证（仅读摘要）」。按稿件定义，仅摘要就是 C 级、未验证，结论不变。请确认可以删去，不必另外保留初判。
6. **第 25 种（序号 7、24）：** 本次全文检索看到说明书有缺陷判定的阈值（determination threshold），不在记录写明的阅读范围（部分说明书，范围不明）内。按规则给「未验证」，不把检索所见写进正文。
7. **第 4 种（序号 1、18）的「阅读范围内未见」：** 已结。背景段已对照原文全文重读，权利要求 1–5 也逐字重读；阅读范围按本次逐字核过的部分写全，log、bib、本表一致（`8934c32`）。

## 五、小结

| 类别 | 处数 | 序号 |
|---|---|---|
| 原文未写 | 6 | 4、6、8、21、23、25 |
| 阅读范围内未见 | 2 | 1、18 |
| 原文未写＋阅读范围内未见（同一处涉及两篇文献，阅读范围不同） | 2 | 13、31 |
| 未验证 | 17 | 2、7、9、10、12、14、15、19、24、26、27、29、30、32、33、34、35 |
| 依记录或原文改写（不属三类，待 Waffle 定） | 10 | 3、5、11、16、17、20、22、28、36、37 |
| 合计 | 37 | |

v1.2 复核后：第 23 种（序号 6、23）四篇原文全文重新检索，确认保留「原文未写」；第 4 种（序号 1、18）阅读范围写全，仍为「阅读范围内未见」。上表各项计数与 v1.1 相同，没有变动。

没有一处为了措辞把「未验证」写成「原文未写」。凡是阅读范围写成「部分说明书」「相关段落」这类说不清的，都给了「未验证」。第 43 种和第 74 种类别都不变，N = 77，54 / 9 / 14 不变。

## 六、第 4 种「校正量不超过预设上限（封顶校正）」原文核对

- 对象：US 6,587,581 B1（`matsuyama2003visual`），Google Patents 全文页（`https://patents.google.com/patent/US6587581B1/en`），2026-11-30 本人打开核对。只核原文，不做数学判断。
- 拟改说法：第 4 种的亮度校正写作「校正量不超过预设上限（封顶校正）」。

| 出处 | 原文原句（逐字） | 中文（译文，非原文） |
|---|---|---|
| 权利要求 21（依权利要求 4，方法） | “21. A pattern inspection method as claimed in claim 4 , wherein a limit value for an amount of correcting brightness levels is furnished in advance, and said correcting brightness levels step is performed not to exceed said limit value.” | 如权利要求 4 所述的图案检查方法，其中预先设定亮度校正量的极限值，所述亮度校正步骤在不超过该极限值的范围内进行。 |
| 权利要求 44（依权利要求 27，装置） | “44. A pattern inspection apparatus as claimed in claim 27 , wherein a limit value for an amount of brightness correction is furnished in advance, and said brightness correction is performed not to exceed said limit value.” | 如权利要求 27 所述的图案检查装置，其中预先设定亮度校正量的极限值，所述亮度校正在不超过该极限值的范围内进行。 |
| 发明内容（Summary）段 | “the brightness correction is characterized in that a limit for the amount of correction is furnished in advance and correction is performed not to exceed the limit value.” | 亮度校正的特征在于预先设定校正量的上限，校正在不超过该上限的范围内进行。 |
| 说明书 FIG. 6b 相关段 | “Thus, a predetermined limited amount L (FIG. 6 b ) for brightness correction is furnished in advance, and brightness correction is limited to such amount L such that correction of level differences which exceed beyond the limited amount are not performed.” | 因此，预先设定亮度校正的限定量 L（图 6b），亮度校正被限制在 L 以内，超出该限定量的那部分亮度差不予校正。 |
| 说明书 FIG. 6b 相关段（续） | “…the solid-lined curve in the right-hand histogram of FIG. 6 b shows a case where the difference in brightness exceeds the limited amount, whereas the alternate long-and-short-dashed-line curve is obtained by correcting g(x, y) with the limited amount L of correction. For this reason, the etching residues existing at the bottoms of the fine holes can be detected as a difference in brightness even after the limited brightness correction.” | 图 6b 右侧直方图中实线表示亮度差超过限定量的情形，点划线是以限定量 L 校正 g(x, y) 后得到的曲线。因此，细孔底部的刻蚀残留在限幅校正之后仍可作为亮度差被检出。 |
| 摘要 | “Also, a limit for the amount of correction is furnished in advance, and correction exceeding such limit value is not performed.” | 另外，预先设定校正量的上限，不进行超过该上限值的校正。 |

- **结论：支持。** 权利要求 21、44 与发明内容段都写「performed not to exceed said limit value / the limit value」，FIG. 6b 段写校正「limited to such amount L」，并以「correcting g(x, y) with the limited amount L of correction」画出限幅后的曲线，即按上限 L 封顶校正，而不是超限就整体放弃校正。
- **摘要句有歧义：** 「correction exceeding such limit value is not performed」单看可读成「超过上限就不校正」，log v0.16 之前即据此写成「超过上限就不校正」。按权利要求与 FIG. 6b 段，应读作「超过上限的那部分不校正」。log 已在 v0.17（`5dce2cf`）改为「校正量不超过预设上限（封顶校正）」，并补上阅读范围、逐字摘录原文；证据等级仍为 B，计数不变。
- **与数学专家引语的出入：** 数学专家把权利要求 44 也写成「said correcting brightness levels step is performed not to exceed said limit value」，这是权利要求 21 的措辞。权利要求 44 原文是「a limit value for an amount of brightness correction is furnished in advance, and said brightness correction is performed not to exceed said limit value」。意思相同，但引用时应按原文分别写。他引的 FIG. 6b 句「correcting g(x, y) with the limited amount L of correction」与原文一致。
- **补充：** 权利要求 22、45 另写上限值可从存储介质读取，或由用户实时输入。权利要求 1–5 都没有提到校正上限（权利要求 5 的「not exceeding a pixel distance」讲的是对位，不是亮度校正）。
- **bib 同步（已改，`8934c32`）：** 按 Waffle 11:01 裁定由论文研究员改。`references.bib` 中 `matsuyama2003visual` 的 note 现为「log P10-e；优先权 1997-01-10，申请 1998-01-12；摘要；权利要求 1–5、21、22、27、44、45；背景段（Background of the Invention，含 Field of the Invention 与 Description of Related Art）；发明内容（Summary of the Invention）中关于校正上限的一句；说明书 FIG. 6a/6b 相关段（Google Patents，2026-11-30 逐字核对）」，与 log 三处逐字一致，quarto pandoc 解析通过。docs 下没有 R-002 的正式 bib；含此键的只有冻结包 `/workspace/r002-review-pack/v4/`、`v5/` 中的 references.bib（只读，未改）。

## 七、表末备注

1. **L20 定义句：** 由 Waffle 定（改为「但文献没有给出针对本任务的可行性结论，本文也未做验证」），不在本表处理。
2. **S3：** 已定第 57、58 种的 V_shift 式统一为 B（数学专家 `2eb0a15`），log 中 P4 那行的 C 不改。本表 37 处不涉及第 57、58 种，与此无冲突。
3. **与技术文档工程师清单的交叉核对：** 37 行按「序号（清单号）」与 `/workspace/r002-m1-plan/plan-v1.md`（sha256 `aa5dc4c0…ad63`，未提交，未改动）的 T1–T17、B1–B20 一一对应。稿件位置（行号、种号、栏目）和原文字逐行比对，全部一致，没有差异。唯一要说明的是：清单把 T15（第 60 种）标为「归类文件 v4 的第 74 种」，这是归类文件的编号，本稿编号以第三节为准。

## 八、第 23 种四篇原文核对（Waffle 11:01 裁定第 2 项）

- 来源：组内共享原文目录 `/workspace/wafer-ws/research/R-002/sources/`（未入库，log「机制核对」批次 1 所据的全文）。本次用 `pdftotext` 重新抽取全文，在合并换行后的文本上不分大小写计数；命中都逐条看了上下文。
- 判定标准：原文有没有把某处判为缺陷（或异常、变化）的规则或阈值。

| 文献（bib 键） | 文件、页数、sha256 前 16 位 | 阅读范围 | 检索词与命中数 | 命中语境 | 结论 |
|---|---|---|---|---|---|
| Simard、LeCun、Denker 1993，NIPS 5（`simard1993efficient`） | `simard1992tangent.pdf`，9 页，`6b864973e242c52f`（首页题名、作者与 bib 一致） | 全文（含参考文献） | defect 0；inspect 0；detect 0；threshold 0；anomal 0；outlier 0；fault 0；flaw 0；novelty 0；change detection 0；reject 0；decision 0；robust 1；classif 22 | robust 只出现在参考文献题名（Sibson 1978「Studies in the Robustness of Multidimensional Scaling」）；classif 都是手写数字分类（K 近邻、切距离），不是缺陷判定 | 原文未写 |
| Vural、Frossard（`vural2014analysis`，期刊版 SIAM J. Imaging Sci. 7(4)） | `vural2014arxiv.pdf`，arXiv:1401.2529v3，56 页，`181105878996a137` | 全文，据 arXiv v3（arXiv:1401.2529v3，预印本题名为 A Study of Image Analysis with Tangent Distance，与期刊版题名不同）；期刊版未对读（与 log、bib note 同一措辞） | defect 0；inspect 0；detect 0；anomal 0；outlier 0；fault 0；flaw 0；novelty 0；change detection 0；reject 0；decision 0；robust 0；threshold 2；classif 96 | threshold 2 处都是理论条件（噪声与流形曲率之积低于某门限时收敛到最优解；估计误差降到某门限以下时停止滤波），不是缺陷判定；classif 是图像分类实验 | 原文未写 |
| Lucas、Kanade 1981，IJCAI-81（`lucas1981iterative`） | `lucaskanade1981.pdf`，6 页（原刊 pp. 674–679），`39e8cf7475e35a3b`；扫描件 | 全文，6 页逐页目视核对（pdftoppm 200 dpi 渲染，看页面图像本身） | 辅助：OCR 文字层检索 defect 0；inspect 0；threshold 0；anomal 0；outlier 0；fault 0；flaw 0；novelty 0；change detection 0；reject 0；decision 0；robust 0；classif 0；detect 1 | 目视逐页：p.674 摘要、§1 引言（应用列举含 pattern recognition）、§2 配准问题与差异度量（L1、L2、负归一化相关）、§3 开头；p.675 §3 已有技术（穷举、爬山、SSDA、粗细搜索）、§4.1 一维推导与加权迭代；p.676 §4.2–4.5 推导、收敛性能（|h| < π）、实现与多维推广；p.677 §4.6 线性变换与亮度对比度参数 α、β，§5.1–5.2 立体视觉；p.678 §5.3–5.4 求深度与相机参数、实验深度数值；p.679 图 4–8、§5.5 后续研究、参考文献。各页都没有缺陷、检测或判定阈值的内容；OCR 命中的 detect 1 处目视确认为方法名 sequential similarity detection algorithm (SSDA) | 原文未写（依据：6 页逐页目视核对） |
| Baker、Matthews 2004，IJCV 56(3)（`baker2004lucas`） | `bakermatthews2004.pdf`，CMU RI 存档版「Part 1」，54 页，`0cea661c0a5a81db` | 全文，据 CMU RI 存档版（首页标“To Appear in the International Journal of Computer Vision”的预印本，54 页；PDF 上未见技术报告编号）；期刊版未对读（与 log、bib note 同一措辞） | defect 0；inspect 0；detect 0；anomal 0；outlier 0；fault 0；flaw 0；novelty 0；change detection 0；reject 0；decision 0；occlu 0；threshold 2；robust 7；classif 2 | threshold 2 处都是迭代收敛判据（参数增量的范数低于用户给定门限）；robust 是算法对噪声和收敛的稳健性比较，另 1 处为参考文献题名（Black 与 Jepson「Robust matching and tracking」）；classif 是对算法分类 | 原文未写 |

- **结论：** 四篇全文都已拿到，逐篇检索确认没有缺陷判定。四篇都保留「原文未写」，阅读范围为上表所列全文版本。替换句见序号 6、23。
- **计数：** 类别不变，小结各项计数不变。
- **log 阅读范围：** 四篇在 log 中都是「全文」，类别不变。按 Waffle 11:05 裁定，Vural 与 Frossard、Baker 与 Matthews 的所据版本已写进 log 题录表阅读栏与 bib note（`8ae17b3`），措辞与上表一致。Baker 与 Matthews 那份 PDF 首页只标「To Appear in the International Journal of Computer Vision」，没有技术报告编号，所以写「CMU RI 存档版」，不写编号。
