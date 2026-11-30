# R-001 v2 文献类审稿意见修改建议 v1（M2、S7、S8、S9、S11）

- 作者：论文研究员
- 日期：2026-11-30（北京时间 UTC+8）
- 审稿意见：`reviews/R-001/review-v4.md` 第七节（research-workspace 上 5453924 版，154 行，sha256 910200913b32ec6e3085feef8358cfd86d1c59d7b6f5eab2baef2524fe5ba15b；第七节与 150 行版相同，新增的只是末尾 M1 勘误）
- 正文行号：冻结审稿包 `/workspace/r001-review-pack/v2/r001-reference-comparison.qmd`（基于 1e8a987，sha256 9f150b2424aca208ab3e52af289cb21771f50eaccfe94e232d6978b430b1d357）
- 源记录同步：`research/R-001/routes.md` v1.4，`research/R-001/refs.bib` 与 `research/R-001/drafts/references.bib` 的两条 note（与本文件同批推送的上一个提交）
- 本文件只给建议句，不改 qmd。M1 对照表和第六节 72 行不在本文件范围内。

## 总表

| 审稿编号 | qmd 行 | 文献 | 合法全文 | 等级（改前 → 改后） | 阅读范围（改后） | 建议 |
|---|---|---|---|---|---|---|
| M2 | 598 | Buades 2005 MMS | 有（HAL 预印本 hal-00271141v1） | A → A | 全文（预印本） | 节号 §1.4 改为 §5.1，补页码 |
| S7 | 254 | Tsai 2012 | 未找到 | C → C | 仅摘要 | 按摘要改写，删 3 处摘要未写的内容 |
| S8 | 143、813 | Reed & Yu 1990 | 未找到 | C → C | 仅摘要 | 按摘要改写；按 Waffle 11:46 裁定删去「即 RX」 |
| S9 | 148、903 | Chen 2014 LCM | 未找到 | C → C | 仅摘要 | 删「中心块与 8 个周边块」，按摘要改写 |
| S11 | 759、767、771 | US10043265B2 | 有（Google Patents 实时页） | A（限 Table 1–3）→ A（限已读部分） | 扩大，见 S11 | 去掉两处「未核实」，补排除选项，写明合成示意用了这个选项 |

## 合法全文查找记录（S7–S9）

三篇都是 IEEE 期刊论文。2026-11-30 查过以下来源：
- OpenAlex：`open_access.is_oa = false`（closed）；
- Unpaywall：无 OA 版本；
- Semantic Scholar：标为 CLOSED；
- IEEE Xplore：正文需订阅，打不开。

作者主页和机构库没有逐一检索，未验证。结论：**未找到合法全文**，等级仍为 C，阅读范围仍为仅摘要。

Academia.edu 上有一份 Reed & Yu 1990 的 PDF，由第三方上传，不是作者本人或机构发布。按组规不算合法来源，没有使用。

摘要原文取自 OpenAlex 的 abstract_inverted_index（与 IEEE Xplore 摘要文本相同），2026-11-30 取得，存在 box `/workspace/m1check/abstracts/`。

## M2（qmd 第 598 行）Buades 2005

- **现句**：`§1.4：NL(v)(i) = Σ_j w(i,j) v(j)，其中 w(i,j) = exp(−‖v(N_i) − v(N_j)‖²_{2,a} / h²) / Z(i) [@buades2005review]。`
- **核对版本**：HAL 预印本 hal-00271141v1。PDF 共 42 页，首页是 HAL 封面，sha256 216ee16aedc19f70cd89776cdf35d3d479f215a02b1b6d7bc9a8e197515172f9。bib 键 buades2005review 的 note 原写「版本号未记录」，现补为 v1。
- **原文位置与原句**：
  - §5.1「Description」，预印本页眉 p.22（PDF 第 23 页）：“5.1. Description. Given a discrete noisy image v = {v(i) | i ∈ I}, the estimated value NL(v)(i) is computed as a weighted average of all the pixels in the image, NL(v)(i) = Σ_{j∈I} w(i, j)v(j)”。
  - 同一节，预印本 p.23（PDF 第 24 页）：“The weights associated with the quadratic distances are defined by w(i, j) = (1/Z(i)) e^{−‖v(N_i)−v(N_j)‖²_{2,a}/h²}, where Z(i) is the normalizing factor Z(i) = Σ_j e^{−‖v(N_i)−v(N_j)‖²_{2,a}/h²}”。
  - 两式都没有编号。§1.4 的标题是 “Which methods to compare ?”，在预印本 p.4（PDF 第 5 页），内容只是列出要比较的方法。
- **与审稿人的关系**：一致，节号应为 §5.1「Description」。审稿人给的「库内 txt 第 1204–1260 行」与同一预印本的 txt 吻合：第 1204 行是 §5.1 标题，第 1256–1260 行是 w(i,j) 和 Z(i)。
- **期刊版**：Multiscale Model. Simul. 4(2):490–530 没有读，期刊页码未验证，所以建议句只写预印本页码。
- **建议句**：`§5.1「Description」（HAL 预印本 hal-00271141v1，p.22–23，式无编号）：NL(v)(i) = Σ_j w(i,j) v(j)，其中 w(i,j) = exp(−‖v(N_i) − v(N_j)‖²_{2,a} / h²) / Z(i) [@buades2005review]。`
- **等级与范围**：A，全文（预印本）。公式本身与原文一致。

## S7（qmd 第 254 行）Tsai 2012

- **现句**：`用光流估计参考与待检图之间的位移，构造对错位不敏感的相异度；指出 Lucas–Kanade 光流会把缺陷“流走”，因此加入交换参考与待检的步骤（仅摘要）[@tsai2012shift]。`
- **摘要原句**（相关部分）：
  - “This paper proposes a dissimilarity measure based on the optical-flow technique for surface defect detection, and aims at light-emitting diode (LED) wafer die inspection.”
  - “The dissimilarity measure of each pixel derived from the optical flow field does not represent the true translation distance, but is reliable enough to indicate the degree of difference between an image pair. It is well tolerated to misalignment and random product variation.”
  - “We also point out the pitfall of the Lucas-Kanade optical flow when it is applied for defect detection, and propose a swapping process to tackle the problem.”
  - “The experiment on LED wafer dies has shown that the proposed method can achieve a 100% recognition rate based on a test set of 357 die images.”
- **摘要撑不住、要删的内容**：
  1. 「用光流估计参考与待检图之间的位移」：摘要说的是逐像素相异度 “does not represent the true translation distance”，没有说估计位移。
  2. 「会把缺陷“流走”」：摘要只说 pitfall，没说 pitfall 是什么。
  3. 「交换参考与待检」：摘要只说 “swapping process”，没说交换的是什么。
- **建议句**：`基于光流构造逐像素相异度，摘要称它不代表真实平移距离，但足以表示两幅图的差异程度，对错位和产品随机变化有容忍；指出 Lucas–Kanade 光流用于缺陷检测时存在问题（pitfall），并提出交换步骤（swapping process）应对；在 357 张 LED 晶粒图上报告 100% 识别率（仅摘要）[@tsai2012shift]。`
- **等级与范围**：C，仅摘要。pitfall 的具体内容和交换的对象未验证。

## S8（qmd 第 143、813 行）Reed & Yu 1990

- **现句**：
  - L143 表格第 31 行：名称栏 `多波段 CFAR，即 RX（Reed 与 Yu 1990）`，原理栏 `局部均值和协方差未知时构造广义似然比，虚警率恒定（仅摘要）`。
  - L813：`多波段 CFAR（即 RX 检测器）：在局部均值和协方差未知时构造广义似然比，虚警率恒定（仅摘要）[@reed1990adaptive]。`
- **摘要原句**（相关部分）：
  - “A constant false alarm rate (CFAR) detection algorithm (see J.Y. Chen and I.S. Reed, IEEE Trans. Aerosp. Electron. Syst., vol.AES-23, no.1, Jan. 1987) is generalized to a test which is able to detect the presence of known optical signal pattern which has nonnegligible unknown relative intensities in several signal-plus-noise bands or channels.”
  - “Both theoretical and computer simulation results show that the SNR improvement factor of this algorithm using multiple band scenes over the single scene of maximum SNR can be substantial.”
  - “The database used to simulate this adaptive CFAR test is obtained from actual image scenes.”
- **摘要撑不住、要删的内容**：
  1. 「局部均值和协方差未知时构造广义似然比」：摘要里没有「局部均值」「协方差」「广义似然比」。
  2. 「即 RX（检测器）」：摘要里没有这个名称，阅读范围内未见。按 Waffle 11:46 裁定删去『即 RX』，下面建议句一律不写这个名称。
- **建议句**：
  - L143 原理栏：`把 CFAR 检测推广为多波段检验，检测各波段相对强度未知的已知光学信号图样，虚警率恒定（仅摘要）`。名称栏建议改为 `多波段 CFAR（Reed 与 Yu 1990）`，锚点 sec-det-rx 可以不动。
  - L813：`多波段 CFAR：把 Chen 与 Reed（1987）的恒虚警（CFAR）检测推广为多波段检验，检测在多个“信号加噪声”波段中相对强度未知的已知光学信号图样；摘要称，多波段相对单幅最大 SNR 图像的 SNR 改善可以很大（仅摘要）[@reed1990adaptive]。`
- **L143 映射栏与 L817**：按 Waffle 11:52 裁定，「单通道退化为局部 z 检验」是恒等式，不是推断，不标未验证，句中不出现检测器名称。建议句：
  - L143 映射栏：`单通道（p = 1）时该统计量等于 z²（推导）：$(x-\mu)^\top\Sigma^{-1}(x-\mu) = z^2$，$z = (x-\mu)/\sigma$`。
  - L817：`单通道（p = 1）时该统计量等于 z²（推导）：$(x-\mu)^\top\Sigma^{-1}(x-\mu) = (x-\mu)^2/\sigma^2 = z^2$。若 I 有多通道（多焦面、多照明），可做多通道 CFAR 检验，参考 Zontak 2009 SigPro 的多通道联合（@sec-pos-zontak2009m）。`（原句里的检测器名称按 Waffle 11:46 裁定删去，改为「多通道 CFAR 检验」，与 routes.md A-B12 一致；括注锚点照 qmd 现有写法。）
- **等级与范围**：C，仅摘要。

## S9（qmd 第 148、903 行）Chen 2014 LCM

- **现句**：
  - L148 表格第 36 行原理栏：`中心块与 8 个周边块比较，增强小目标、抑制背景（仅摘要）`。
  - L903：`局部对比度度量（中心块与 8 个周边块比较），增强小目标、抑制背景（仅摘要）[@chen2014lcm]。`
- **摘要原句**：“At the first stage, the local contrast map of the input image is obtained using the proposed local contrast measure which measures the dissimilarity between the current location and its neighborhoods. In this way, target signal enhancement and background clutter suppression are achieved simultaneously. At the second stage, an adaptive threshold is adopted to segment the target.”
- **摘要撑不住、要删的内容**：「中心块与 8 个周边块」。摘要只写了 “current location and its neighborhoods”。
- **建议句**：
  - L148 原理栏：`衡量当前位置与其邻域的相异度，同时增强目标信号、抑制背景杂波（仅摘要）`。
  - L903：`局部对比度度量：衡量当前位置与其邻域的相异度，同时增强目标信号、抑制背景杂波；第二阶段用自适应阈值分割目标（仅摘要）[@chen2014lcm]。`
- **等级与范围**：C，仅摘要。

## S11（qmd 第 759、767、771 行）US10043265B2

- **来源**：Google Patents 实时页 https://patents.google.com/patent/US10043265B2/en ，2026-11-30 用浏览器 UA 取得，没有被限流。
  - HTTP 200，250,278 字节，sha256 dcdd60e04586bf694c6e85e6eb8764e504870ce7b324678c50ac73ed5e54b7a5，存在 box `/workspace/m1check/US10043265B2_live.html`。
  - 段号取自页面的 `num` 属性。
- **原句与位置**：
  - 说明书 [0036]：“In one embodiment, the local area may be determined using a predefined window size. … Thus, the local area may be of the predefined window size, and may further be centered on the defect candidate. In one exemplary embodiment, the predefined window size may be 33 by 33 pixels, or may be some function of a size of the defect candidate.”
  - 说明书 [0037]：“The local area surrounding the location of the defect candidate may mean that the local area excludes the defect candidate. As a further option, the local area may surround a signal box centered on the defect candidate. … In one exemplary embodiment, the signal box size may be 7 by 7 pixels, or may be some function of the predefined window size mentioned above.”
  - 说明书 [0042]（FIG. 3，operation 306；[0052] 对 FIG. 4 的 operation 408 有同样的句子）：“In one embodiment, the local area may be of the predefined window size and may be centered on the defect candidate. The local area may exclude the defect candidate, or may further exclude a box of another predefined size surrounding the defect candidate.”
  - 说明书 [0041]：“that signal may be identified as a defect candidate when it exceeds a predefined minimum signal level”。
  - 权利要求（都是引用权利要求 1 的从属权利要求）：
    - 8：“wherein the local area is determined using a predefined window size.”
    - 9：“wherein the local area is centered on the defect candidate.”
    - 11：“wherein the local area excludes the defect candidate.”
    - 12：“wherein the local area surrounds a signal box centered on the defect candidate.”
- **与审稿人的关系**：一致。「以候选为中心」和「例 33×33」都已核实，两处「未核实」可以去掉。审稿人引的 “may exclude the defect candidate” 出自 [0042]（[0052] 相同）。补充一点：权利要求 11、12 也写了排除选项。
- **合成示意是否用了排除选项**：**用了**。
  - `research/R-001/assessment_calc/routes_impl.py` 中的 `r5b_kla(I, G, L=5.0, win=33, box=7, minsig=10.0)` 用 33×33 窗口的和减去以像素为中心的 7×7 框的和，n = 33² − 7²。也就是说，它排除了 7×7 信号框，对应 [0037] 和权利要求 12。
  - 我在临时目录复跑了 `calc_02_trace.py`（没有写回仓库）。平坦 1 px 场景得到 Signal = 17.91、Th = 96.23，和 qmd 第 767 行一致。
  - 因此，第 767 行「含 T 本身」与示意代码不符。
- **建议句**：
  - L759：`专利的 Signal = $\sqrt{\lvert T-R_1\rvert\cdot\lvert T-R_2\rvert}$（Table 1），门限取以候选为中心的局部窗口（例 33×33，说明书 [0036]，权利要求 8、9）内 Range = max − min 的 $\mu_{\mathrm{Range}} + L\sigma_{\mathrm{Range}}$（Table 2–3）；局部窗口可以排除候选本身，或再排除以候选为中心的信号框（例 7×7，说明书 [0037]、[0042]，权利要求 11、12）[@kla2018us10043265b2]。`
  - L767：
    - 「门限取自待检窗口的 Range（含 T 本身）」：照评估记录 L891–892（`da1e10f`）套用，本文件不另写一套文字。所依事实不变：专利允许排除候选本身或中心信号框（说明书 [0037]、[0042]，权利要求 11、12）；合成示意用 33×33 去掉中心 7×7 的环形区域，T 本身不进门限。
    - 「（33×33 窗口内含错位边缘）」：照评估记录 L881（`da1e10f`）的括注套用，即「33×33 去掉中心 7×7 的环形区域内含错位边缘」。
    - 数字 17.91、96.23 不变。
  - L771：
    - 阅读范围句改为：`证据等级 A / B（合成示意不是实验）；阅读范围为摘要、说明书 Table 1–3 与段 [0036]、[0037]、[0041]、[0042]、[0051]–[0053]、权利要求 1、8、9、11、12（Google Patents 实时页），A 只覆盖这些部分的原文；专利没有实验数据。`
    - 同一行的「门限取自待检窗口」：照评估记录 L891–892（`da1e10f`）套用（门限来源与理由），总表理由同评估记录 L34；结论仍为违反该约束，不另写一套文字。
- **等级与范围**：A，限上述已读部分。多通道噪声组合用的 Table 4 没有读，routes.md 原来记的「按几何均值或立方根组合」仍未验证。

## 与审稿意见的分歧

- 没有实质分歧。M2 的节号、S7–S9 超出摘要的内容、S11 两处「未核实」可以去掉，这几点我对照原文核过，都与审稿人一致。
- 补充一点：审稿人说排除选项「预计不影响不适用结论」。示意代码本来就用了排除选项，数字不变。但第 767、771 行的论证需要从「含 T 本身」改成「来自待检图的邻域」，见下面第 3 项。

## 需要 Waffle 裁定

1. **S8 名称**（L143 名称栏和 L813）：已定，按 Waffle 11:46 裁定删去『即 RX』，见 S8 建议句。
2. **L143 映射栏「单通道退化为局部 z 检验」**：已定。Waffle 11:52 采纳数学专家意见，这是恒等式 $(x-\mu)^\top\Sigma^{-1}(x-\mu) = z^2$（p = 1），不是推断；正文写「单通道（p = 1）时该统计量等于 z²（推导）」并写出式子，句中不出现检测器名称，见 S8 建议句。
3. **S11 不适用结论的论证**：已定。数学专家在 `da1e10f` 判定仍违反，理由见评估记录 L34、L891–892；L767、L771 照该处套用。原问题：排除 7×7 信号框以后，门限里不含 T，但仍然取自待检图上候选周围的环形区域。这样是否仍算违反「不能用待检窗口自身的即时方差定阈值」，请数学专家或 Waffle 判断。我只改事实描述，不改结论。
4. **附带数字**（数学专家记录之前不进 qmd）：我在临时目录把 box 改成 1，即只排除候选像素，复跑结果是平坦 1 px 场景 Th = 94.27，仍不检出；边缘 1 px 场景 Th = 162.66（原来是 162.36）。这是我自己的复跑，不在任何记录里，供数学专家参考。
5. **Academia.edu 第三方上传件**：Reed & Yu 1990 的这份 PDF 没有使用。要不要在记录里写明「未使用」？目前只写在本文件里。
