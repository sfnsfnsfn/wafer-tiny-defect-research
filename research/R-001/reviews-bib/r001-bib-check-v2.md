# R-001 文献核对报告 v2：按裁定修改记录与 bib

- 日期：2026-11-30（Asia/Shanghai）
- 依据：v1 报告 `research/R-001/reviews-bib/r001-bib-check-v1.md`（提交 `40fbd75`，v1 保留不改）；Waffle 2026-11-30 对 v1 的 10 条裁定；同日追加的三条裁定 A（bib 去内部字样、旧定义）、B（Hamamatsu 2006 必须入 bib，覆盖原裁定 10）、C（对照数学专家归类文件 40 行补 bib）。裁定原则：阅读范围以有原文依据的最新一次实际阅读为准，定不下来就按最窄的范围写。
- 起点：origin/research-workspace `2599924`（含数学专家归类文件 `research/R-001/reviews-mech/sec9-classification-math.md` v1）。
- 本次改动的文件：`research/R-001/routes.md`（v1.2 → v1.3）、`research/R-001/anchor.md`（v1.1 → v1.2）、`research/R-001/refs.bib`、`docs/R-001/references.bib`。
  - 没有改 qmd、`sources/refs_check.log`、`sources/make_refs_bib.py`、`sources/source-excerpts.md`、`assessment.md`、`impl_review.md`、归类文件或 R-002 的任何文件。
  - `research/R-001/refs.bib` 由 40 条变为 41 条（新增 `hamamatsu2006statistical`）；`docs/R-001/references.bib` 由 14 条变为 37 条（正文引用的 14 条＋归类总表 40 行涉及的其余 23 条）。
  - 37 条与 `research/R-001/refs.bib` 同键条目逐字一致（脚本比对 37/37）。
  - 两份 bib 都能用 `quarto pandoc -f bibtex -t csljson` 解析，分别为 41 条和 37 条。
- 行号：「改前」指 `40fbd75` 中的行号，「改后」指本次提交中的行号（已按提交前文件逐一核对）。
- 2026-11-30 按 Waffle 要求补充核对 Maeda 2013 p.330 的 S/N 数字，并再次访问 Hamamatsu 2006 的 ndt.net 链接，只改本报告，见文末「补充核对（2026-11-30）」。

## 1. 逐条裁定的执行结果

### 裁定 1：`hiroi2002pattern` 改为 C — 已完成

- bib：两份 bib 的 note 从「R-001 S2 证据等级 B」改为「阅读范围：仅摘要；证据等级 C（GROUP_RULE 第 3 节）」。
- routes.md：A-B2「全文」行（改后第 91 行）由「仅摘要。**等级 B**」改为「仅摘要。**等级 C**」；§5 汇总表 A-B2 行（改后第 522 行）等级列 B → C。
- 依据：routes 改前第 79、86 行，R-002 literature-log 第 58、3052 行，都记为仅摘要。
- 正文影响：第 247 行没有标「仅摘要」，见第 2 节清单第 1 项。

### 裁定 2：`maeda2013highly` 阅读范围 — 已重新打开原文，本次读了 pp. 325–331

- 原文：本地 `research/R-001/sources/maeda2013_jjspe.pdf`。该文件被 gitignore，存在于 `/workspace/wafer-tiny-defect-research` 工作树。
  - J-STAGE 扫描版，7 页，sha256 `9f4942427dd03c8ad132fb6711dcd6a55d44a297324b8c77d850dfc9bbd76d04`。
  - 页脚印「精密工学会誌 Vol.79, No.4, 2013」，页码 325–331。
- 读法：PDF 没有文字层（无 OCR），所以把 7 页全部转成页面图像（110 dpi），逐页查看。下列几处另以 250 dpi 放大核对：
  - p.326 右栏「a）Golden 画像の生成」：式 (1) 原文为 `GoldenI(x,y) = median{D₁(x,y), D₂(x,y), …, D_{2K+1}(x,y)}`，「median：メジアンフィルタ」「Dᵢ(x,y)：整列位置合せ後のダイ i の画像の明るさ」。同栏上方有「整列した前後 K 個のダイ，計 2K+1 個のダイの画像から，参照画像…を生成する」和「ここでは K は 2 とし，処理領域を限定する」。正文第 481 行「Golden 取 2K + 1（K = 2）个 die 的中值（式 (1)，p.326）」与原文一致。
  - p.328 左栏上部：式 (3) `V(cat) = Σ_{(x,y)∈cat} Σ_i {g_i(x,y) − ḡ(x,y)}² / (2K × N_cat)`，前文为「…標準偏差 √V(cat) を加えた線形和を最終的なしきい値とする。…線形和の係数は文献 18 に記載の重回帰分析により求める」。与正文第 126、481 行一致。
  - p.329 左栏：Fig. 8「Proposed combined comparison method」（DIFF1、DIFF2 比较后各自定阈值判定）；§4.1 实验条件「単一波長の短波長レーザ光を照明に用いて得られた散乱光画像」「8bit」「画素寸法は 700nm」「512×1024 画素」「探索ウィンドウの寸法を実験的に 2n+1=7」，以及「大きさ 270nm の凹状の形態」的划痕缺陷。与正文第 481 行一致。
  - p.331：结言末段与参考文献 1)–19)。
- 记录为「2026-11-30 本次阅读 pp. 325–331」。p.326 式 (1) 已核对，不再是未核实，正文第 481 行不用改。
- 说明：除上面放大核对的几处外，其余页面是按页面图像整页浏览，没有逐句转写。p.330 的 S/N 数字照 routes v1.2 已有的核对（E11），本次没有重新放大。
- 修改位置：
  - routes.md A-L2：「[事实]」行下加更正说明（改后第 289 行）；「全文」行（改后第 321 行）；§5 表 A-L2 行（改后第 542 行）；§6「全文只部分阅读」中 Maeda 一条。
  - anchor.md：§4 表「备选 L10」行等级列加更正；§7 Maeda 一条（改后第 130 行）末尾加「更正（2026-11-30）」。
  - 两份 bib 的 note 改为「阅读范围：全文 pp. 325--331（J-STAGE 扫描版，无 OCR，2026-11-30 按页面图像逐页阅读）；证据等级 A（GROUP_RULE 第 3 节）」。

### 裁定 3：`amat2023us11688055b2` 按 R-002 log 更新 — 已完成

- 新阅读范围：说明书 Summary 与 FIG. 2–4E 段落（routes A-L5 原读），说明书中含 registration、die-to-die registration、cell-to-cell registration 的段落，以及权利要求 1–20。不是通读说明书全文。
- 依据：R-002 literature-log 第 992 行（明写「不是通读全文」）、第 1652 行（D10-a，权利要求 1–20）。
- 修改位置：
  - routes.md A-L5：「[事实]」行加更正说明；「全文」行由「有。**等级 A**（部分阅读）」改为「说明书相关段落加权利要求 1–20…**等级 A**（限已读段落与权利要求）」；§5 表 A-L5 行的全文列由「有（部分）」改为「说明书相关段落＋权利要求 1–20」；§6「US11688055B2：未通读权利要求」改为新范围并注明更正。
  - anchor.md §4 表 PAT-17 行等级列、§7 两件专利一条加更正。
  - 两份 bib 的 note 同步改写。
- 正文影响：第 507、568 行仍写「权利要求未通读」，见第 2 节清单第 5 项。

### 裁定 4：`kla2018us10043265b2` 写为摘要加 Table 1–3、权利要求未读 — 已完成

- routes.md A-L4：
  - 「[事实]（说明书）」下加更正说明：Table 1、Table 2、Table 3 三条在已读范围内。「候选像素需超过最小信号水平」「局部区域 33×33，排除候选像素或其周围的方框」「多通道时噪声按几何均值或立方根组合」三条出自 Table 以外的说明书正文，不在现行阅读范围内，按未核实对待。
  - 「全文」行由「有。**等级 A**」改为「摘要加说明书 Table 1–3（Google Patents 页面）；权利要求未读。（更正 2026-11-30：原写「有」。）**等级 A**（限 Table 1–3 原文）」。
  - §5 表与 §6 同步。
- anchor.md：第 131 行（改后仍为第 131 行）旧记录「两件专利只核对了号码…和摘要」保留原句，句末加「更正（2026-11-30）：此条只反映 S1 阶段…」，写明两件专利的现行阅读范围；§4 表 PAT-14 行等级列改写并注明更正。
- bib note：「阅读范围：摘要加说明书 Table 1--3（Google Patents 页面），权利要求未读；A 只覆盖 Table 1--3 原文；证据等级 A（GROUP_RULE 第 3 节）」。
- 正文影响：第 517 行「例 33×33」「以候选为中心的局部窗口」超出现行阅读范围，见第 2 节清单第 6 项。

### 裁定 5：版本 — 已完成

- 记录里查得到版本的，已补进 routes 和 bib note：
  - `theiler2012local`：作者版 PDF，brendt.wohlberg.net（依据 anchor.md §4 表「4 LCRA」行）。
  - `zontak2009multichannel`：作者 PDF，technion（anchor.md §4 表「备选 R3」行）。
  - `ehret2019anomalies`：预印本 arXiv 1808.02564v2（routes 改前第 219 行）。
  - `zontak2010defect`：作者主页公开版 MVA_Feb2010.pdf（anchor.md §1）。
  - `buades2005review` 记为预印本，`radke2005image` 记为接受稿，均按 routes 原有记录。
- 写「预印本，版本号未记录」的：`grosjean2009acontrario`；`buades2005review` 写「HAL 预印本 hal-00271141，版本号未记录」（HAL 编号依据 routes 第 124 行，2026-11-30 补）。
- 写「版本未记录」的：goldman2004anomaly、rosin2003evaluation、zontak2009kernel、benjamini1995fdr、genovese2002fdr、foroosh2002phase、guizar2008subpixel、farneback2003polynomial、bovolo2009registration、bruzzone2000difference。
  - R-002 log 第 1802 行记的 BH 1995 JSTOR PDF 是 R-002 的另一次阅读，没有搬到 R-001 记录。
- 没有根据本地文件外观推测版本。

### 裁定 6：`matsuyama1988precise` — 已完成

- 补上阅读范围：
  - bib note 改为「阅读范围：全文 4 页正文与图（MVA 官方存档 PDF）；无 DOI，书目据原文首页核对；证据等级 A（GROUP_RULE 第 3 节）」。
  - routes.md A-L3「全文」行补「阅读范围：全文 4 页正文与图，MVA 官方存档 PDF」。
- 删除 routes.md §6「无 DOI、未入 bib（全文已读）」下的「Matsuyama 1988 MVA'88 pp. 401–404。」一行（改前第 567 行），修订记录 v1.3 中写明。

### 裁定 7：bib note 一律改用现行第 3 节定义 — 已完成

- 定义依据：仓库 `GROUP_RULE.md` 第 23 行（`/workspace/sci-html/GROUP_RULE.md` 只指向仓库版）原句：「证据等级：A 为全文中的原句或实验；B 为由全文作出的机制推理；C 为仅摘要或仅引文，未验证。」
- `research/R-001/refs.bib` 全部 note 改写为「阅读范围：…；证据等级 X（GROUP_RULE 第 3 节）」，旧写法「R-001 S2 证据等级 X」已全部删除，文件头的等级说明改为指向第 3 节。改后统计（41 条，含新增 Hamamatsu 2006）：
  - A 22 条。其中 kla2018us10043265b2 限 Table 1–3；amat2023us11688055b2 限已读段落与权利要求。
  - B 0 条。bib 条目只记阅读范围，机制推理（B）是正文结论的等级，不是文献的等级。
  - C 19 条：原记 B 的仅摘要文献 17 条（含 matsuyama1990precise 和 rosin2002thresholding 期刊版），以及只读首页的 huttenlocher1993hausdorff、rousseeuw1993mad（见补充裁定 C 一节）。
- `docs/R-001/references.bib`：按补充裁定 C 重建为 37 条，均逐字复制 refs.bib 同键条目。
- routes.md：
  - §0 第 11–14 行的旧定义改为现行定义；按补充裁定 A，旧定义原文删去，第 19 行注明「已被 GROUP_RULE 第 3 节取代，原文已删去（见 git 历史）」并交代改记规则。
  - 正文 17 处「仅摘要…**等级 B**」改为 C（14 处统一句式，另有 Onishi 2002、Rosin 2002、Matsuyama 1990 三处单独改）。
  - §5 汇总表改后为 A 19 行、C 19 行（B1-4、B3-1 改 C）；另 3 条 A（Zontak 2010、Matsuyama 1988、Hamamatsu 2006）不在表中，合计 A 22。
  - §5 计数句改为「41 条，A 22，B 0，C 19」并注明更正；§6 小标题「未核实（等级 C，不入 bib）」改为「题录未核实（不评等级，不入 bib）」，「仅摘要（等级 B…）」改为「等级 C」。
- anchor.md：第 7 行旧定义改为现行定义，旧定义原文删去，注明已被第 3 节取代；§4 表等级列按现行定义改记，各处注明「旧记 B」或更正。
- 没有改到的旧定义残留（不在本次授权范围，列出供 Waffle 定）：
  - `research/R-001/sources/make_refs_bib.py` 仍按旧格式生成「R-001 S2 证据等级」note，重新运行会覆盖本次改动。
  - `research/R-001/assessment.md`：已排查，文中没有等级定义句，只有「等级 A」等字母（第 26 行表头「来源等级」，第 390、456、553、693、784、842 行），这些条目在现行定义下仍是全文 A，所以没有改。但第 456 行「本人逐页看页面图像（pp.325–330）」、第 842 行「US11688055B2 只部分阅读，权利要求未通读」与本次更新后的阅读范围不一致，属于数学专家的文件，列出供 Waffle 定。
  - `impl_review.md`：本次没有排查。

### 裁定 8：`guizar2008subpixel` 页码 — 已完成

两份 bib 的 `pages = {156}` 改为 `pages = {156--158}`。依据：
- routes.md A 线 B4-2 题录「33(2):156–158」；
- Optica 出版方页面 `citation_firstpage` 156、`citation_lastpage` 158（v1 已查）；
- 本地 PDF 3 页。

csljson 解析结果为 `156-158`。

### 裁定 9：Keys 三次核 — 一手出处读不到，不进 bib，正文应删去这处引用

- 检索结果：
  - Crossref（2026-11-30 在线）：DOI 10.1109/TASSP.1981.1163711，R. Keys，「Cubic convolution interpolation for digital image processing」，*IEEE Transactions on Acoustics, Speech, and Signal Processing* 29(6):1153–1160，1981-12。
  - OpenAlex 显示 `is_oa: false`、`oa_status: closed`，没有开放全文位置；Unpaywall 未返回开放位置。
  - 本机 `/workspace` 下没有该文的 PDF。
  - 网上流传的第三方转载件不是出版方或作者授权渠道，没有使用。
- 结论：只到题录，没有读到原文中的核函数定义和 a = −0.5，按裁定不进 bib、不入 refs.bib，也不在记录中评等级。
- 数字复算：按通行的参数化三次卷积核形式，用 a = −0.5 本次复算，相位 0.25 时 4 个权重为 −0.0703、0.8672、0.2266、−0.0234，理想 100 DN 台阶的过冲约 7.03 DN；(0.5, 0.5) 时 Σw² = 0.4104，(0.25, 0.25) 时 Σw² = 0.6542，与正文一致。
  - 这只说明算术无误。核函数形式本身没有读过的一手出处，所以这些数字只能标「推断」，等级 B，并且要写明核的定义未经一手出处核对。
- 正文改法见第 2 节清单第 2、3、4 项。

### 裁定 10：Hamamatsu 2006 — 已被补充裁定 B 覆盖，改为入 bib

- 原执行（本报告初稿）：正文 qmd 检索「Hamamatsu」「浜松」「APCNDT」「A-PCNDT」「R8」「2006」均无命中，按原裁定不补 bib。
- 2026-11-30 Waffle 追加裁定 B：总表每一行都要有 bib 条目，Hamamatsu 2006 一定进 bib。执行结果见下面「补充裁定 B」。

### 补充裁定 A：bib 去掉内部字样，过程记录的旧等级定义 — 已完成

- 两份 bib 的文件头重写，去掉「R-001 S2」「R-001 S4」；note 不再出现「S2 证据等级」。检索两份 bib，「方案」「路线」「分支」「锚点」、S1–S9 均无命中（专利号 US…B2 中的字母不算）。
- routes.md 第 19 行、anchor.md 第 7 行：旧定义原文删去，注明「已被 GROUP_RULE 第 3 节取代，原文已删去（见 git 历史）」。记录编号（A-L2、B3-1、R8、PAT-14 等）和文件名没有改。
- assessment.md：没有等级定义句，没改，见裁定 7 一节末尾。
- `sources/source-excerpts.md`：按裁定不动。

### 补充裁定 B：Hamamatsu 2006 入两个 bib — 已完成，发现页数记录有误

- 原文：本地 `research/R-001/sources/hamamatsu2006_apcndt.pdf`（gitignore），sha256 `444693b41fee63b3494cadefb3ead21f0d02fa80cb9c55ae1185b48396731350`。
- **页数不符**：anchor §4 与 v1 都记「已获取（4 页）」，但本地文件 `pdfinfo` 为 **8 页**，第 1–8 页都有正文（第 8 页为第 7 节结论与参考文献）。记录里只有这一个文件，看不出「4 页」从哪里来，所以以本地文件为准，并在 anchor §4 和 routes A-L6 加「更正（2026-11-30）」。
- 阅读：2026-11-30 用 pdftotext 抽出全部 8 页文字层通读（第 1–7 节和参考文献）。图只看到抽出的文字残留，没有看图像。等级 A。
- 著录（按原文首页）：
  - 题名 *Statistical Threshold Method for Semiconductor Inspection*；
  - 作者 Akira Hamamatsu、Hisae Shibuya、Yoshimasa Oshima、Shunji Maeda（Hitachi 生产技术研究所），Hidetoshi Nishiyama、Minori Noguchi（Hitachi High-Technologies）；
  - 首页页眉「12th A-PCNDT 2006 – Asia-Pacific Conference on NDT, 5th – 10th Nov 2006, Auckland, New Zealand」。
  - Maeda 2013 的参考文献中引用的题名、6 位作者与首页一致。
- 没有编造的部分：
  - 无 DOI（CiteSeerX 10.1.1.216.4606 不是 DOI），bib 不写 doi。
  - 原文没有印页码，bib 不写 pages。
  - URL 用 anchor §4 记录的 `https://www.ndt.net/article/apcndt2006/papers/28.pdf`。2026-11-30 用 curl 访问返回 403（Cloudflare），本次没能复查在线可访问性。
  - PDF 元数据题名多一个「Wafer」，作者只列 5 人（缺 Noguchi），与首页不一致；bib 按首页著录，并在 annote 中写明。全文版本未记录。
- bib 键 `hamamatsu2006statistical`，两份 bib 同一条目。
- routes：A-L6 补全文行和更正；§6「无 DOI、未入 bib」小节整节删除，因为该节两条（Matsuyama 1988、Hamamatsu 2006）现在都在 bib 中。计数改为 41 条。
- 正文影响：qmd 目前没有提到 Hamamatsu。归类总表第 32 种如果写进第 9 节，按 bib 键引用，阅读范围写「全文 8 页」。

### 补充裁定 C 中的 Huttenlocher 1993 — 改为 C；Rousseeuw 1993 同样改 C，待确认

- `huttenlocher1993hausdorff`：只看了首页，按裁定改为 C。修改了两份 bib 的 note、routes B3-1「全文」行（第 427 行）和 §5 表 B3-1 行（第 550 行）。
- `rousseeuw1993mad`：阅读范围与 Huttenlocher 完全相同（扫描版，只看首页），按同一理由改为 C。修改了 refs.bib 的 note、routes B1-4「全文」行（第 412 行）和 §5 表（第 549 行）。这一条是我按同理类推的，**请 Waffle 确认**。它不在 40 种内，也不在 docs bib 中。

## 2. 给技术文档工程师的正文改动清单

文件：`docs/R-001/r001-reference-comparison-detection.qmd`（以 `40fbd75` 中的行号为准，本次提交未改 qmd）。下列各项依据本次裁定和新记录。重写时如果这些句子被整段改写，按「处理」一栏的意思落实即可。

| # | 行 | 现句（摘录） | 处理 | 依据 |
|---|---|---|---|---|
| 1 | 247 | 「以及 Hiroi 等 2002 的块间一致性思想 [@hiroi2002pattern]」 | 在引用处标「仅摘要」，例如「Hiroi 等 2002 的块间一致性思想（仅摘要）」。不要写出摘要以外的细节 | 裁定 1；GROUP_RULE 第 1、3 节；bib note「仅摘要，C」 |
| 2 | 98 | 「Keys 三次核（a = −0.5）的负权重在相位 0.25 时最小为 −0.070，对理想 100 DN 台阶约产生 7 DN 过冲，已与 20 DN 缺陷同量级；…」 | 删去「Keys」这一出处称呼，不加引用键。保留数字时，写明「推断（等级 B）」，并注明三次卷积核的定义未经一手出处核对；也可以整句删去，只保留双线性核的理由。可写为「带负权重的三次插值核（参数 a = −0.5）……（推断，等级 B；核的定义未经一手出处核对）」 | 裁定 9；本报告裁定 9 节：原文闭源未读，数字本次复算一致 |
| 3 | 400 | 「Keys 三次核在 (0.5, 0.5) 时 $\sum w^2 = 0.4104$，(0.25, 0.25) 时为 0.6542。」 | 同第 2 项：去掉「Keys」，数字标「推断（等级 B）」，或整句删除 | 同上 |
| 4 | 560 | 「Keys 核过冲在 PSF 模糊边缘上的大小。」 | 去掉「Keys」，改为与第 2 项一致的称呼，或随第 2 项一并删除 | 同上 |
| 5 | 507；568 | 507：「专利没有实验数据，权利要求未通读。」568：「US11688055B2 权利要求未通读，两件专利都没有实验数据」 | 「权利要求未通读」改为与 bib note 一致的阅读范围：说明书相关段落（Summary、FIG. 2–4E 及含 registration 的段落）加权利要求 1–20，不是通读说明书全文。是否新增权利要求中的内容，按数学专家归类文件，本清单不新增结论 | 裁定 3；bib note；routes A-L5 |
| 6 | 517 | 「门限取以候选为中心的局部窗口（例 33×33）内 Range = max − min 的 …（Table 1–3）」 | 「以候选为中心」「例 33×33」出自 Table 以外的说明书正文，不在现行阅读范围（摘要加 Table 1–3）内：删去，或在该处标「未核实」。Signal、Range、Th 三个式子在 Table 1–3 内，可以保留。同段「合成示意中…（33×33 窗口内含错位边缘）」是合成脚本参数，不是文献结论，可以保留，但不要写成出自专利 | 裁定 4；routes A-L4 更正说明 |
| 7 | 568 | 「Ehret 引用的 Ponomarenko 噪声估计不在参考文献库中，本文没有引用其细节。」 | 删去这一分句 | 裁定 9（Ponomarenko 没有题录） |
| 8 | 481 | 「Golden 取 2K + 1（K = 2）个 die 的中值（式 (1)，p.326）」等 | **不用改**：2026-11-30 已重读 pp. 325–331，p.326 式 (1) 和 K = 2 与原文一致。若正文其他地方写到 Maeda 的阅读范围，按 bib note 写「pp. 325–331，扫描版，无 OCR，按页面图像阅读」 | 裁定 2；本报告裁定 2 节 |
| 9 | 126、568 | 「作者稿 §IV」「LCRA 作者稿页码没有逐页标注」 | **不用改**：记录现为「作者版 PDF（brendt.wohlberg.net）」，与「作者稿」一致 | 裁定 5；anchor.md §4 |

Hamamatsu 2006 在正文中没有出现，正文不需要因它改动；第 9 节重写时如果引用，见补充裁定 B 一节。归类总表第 14 种 Huttenlocher 现为 C，第 9 节如果写到，应标「仅首页」。

## 3. 未核实项与未完成项

1. Maeda 2013：除已放大核对的 p.326 式 (1) 与 K、p.328 式 (3)、p.329 Fig. 8 与 §4.1，以及 2026-11-30 再次放大核对的 p.330 全部 S/N 数字（已核实，见文末「补充核对（2026-11-30）」A 节）外，其余页面仍是整页浏览，没有逐句转写。
2. US10043265B2：Table 以外的说明书正文与权利要求按裁定不在阅读范围内，其中的 33×33、排除候选、最小信号水平、多通道组合四点为未核实。
3. Keys 1981：原文闭源，未读，未入 bib；正文数字只做了算术复算，核的定义没有一手出处。
4. 版本未记录的 10 条全文文献（见裁定 5），以及 Grosjean 2009、Buades 2005 预印本的具体版本号，记录中查不到，没有推测。Hamamatsu 2006 仍无独立版本号；2026-11-30 已确认 ndt.net 在线 PDF 与本地文件逐字节相同（见文末「补充核对（2026-11-30）」B 节）。
5. 两份 bib 只做了 csljson 解析检查；R-001 正文没有重新 render 和 validate，因为 qmd 由技术文档工程师改，render 应在他改完正文后一起做。
6. `make_refs_bib.py` 仍按旧格式生成 note，重新运行会覆盖两份 bib 的本次改动；不在本次授权范围，未改。`impl_review.md` 未排查。
7. Hamamatsu 2006：记录「4 页」与本地 8 页不符的原因仍查不到（Waffle 已裁定以本地 8 页为准，原「4 页」作废）。ndt.net 链接已于 2026-11-30 再次访问：带浏览器 User-Agent 为 HTTP 200，下载文件与本地 PDF 逐字节相同（已核实，见文末「补充核对（2026-11-30）」B 节）；不带 User-Agent 仍为 HTTP 403，与此前记录一致。
8. Onishi 等 2003 IEICE 扩展版（归类总表第 13 种名称栏）：出版方页面有验证码，题录仍未核实，未入 bib。
9. `sources/refs_check.log` 只覆盖原 40 条（PASS 40），Hamamatsu 无 DOI，没有进该脚本，也没有重跑。按 Waffle 2026-11-30 裁定不重跑：**这份日志反映的是 v1 报告（`40fbd75`）时的状态**，不反映 `70ca011` 及以后 bib 的改动。

## 4. 自查（GROUP_RULE 第 3、6、7 节）

- 第 3 节：
  - 等级定义照第 23 行原句。
  - bib 只收至少读过摘要的条目：Keys 1981 只有题录，未收；Hamamatsu 2006 读了全文，按补充裁定 B 收入；仅首页的 2 条首页含摘要，收入但记 C。
  - 每条 bib note 都写了阅读范围。
- 第 6 节：
  - 没有新增原文或记录之外的事实与数字。复算数字只用于说明算术一致，已标明性质。
  - 否定、范围、确定程度照实写，例如「不是通读说明书全文」「整页浏览、未逐句转写」。
  - 更正旧记录时保留原句，另加「更正（2026-11-30）」说明；例外是按裁定删除的：routes §6 Matsuyama 1988 一行（裁定 6）、Hamamatsu 一行（补充裁定 B），以及 routes、anchor 中的旧等级定义原文（补充裁定 A）。
  - Hamamatsu「4 页」与本地 8 页的冲突照实写出，没有替记录圆说。
- 第 7 节：本文件和所改记录、bib 都是内部过程材料，不受第 7 节约束；给正文的改动建议中没有加入成员姓名或内部编号。

## 5. 40 种与 bib 对照

对照数学专家归类文件 `research/R-001/reviews-mech/sec9-classification-math.md`（提交 `2599924`，第四节总表，N = 40）。「已有」指本次提交前 `docs/R-001/references.bib` 已有该条（原 14 条）；「新增」指本次新加入 `docs/R-001/references.bib`。除 `hamamatsu2006statistical` 两份 bib 都是新增外，其余新增条目原已在 `research/R-001/refs.bib`，逐字复制。阅读范围和等级照抄 bib note（GROUP_RULE 第 3 节）。

| 序 | 名称 | bib 键（新增/已有） | 阅读范围（bib note） | 等级 | 是否需 Waffle 定 |
|---|---|---|---|---|---|
| 1 | 相位相关的亚像素扩展（Foroosh 等 2002） | `foroosh2002phase`（已有） | 全文（版本未记录） | A | 否 |
| 2 | 矩阵乘 DFT 亚像素配准（Guizar-Sicairos 等 2008） | `guizar2008subpixel`（已有） | 全文（版本未记录） | A | 否 |
| 3 | 采样位置估计与重采样的亚像素对准（Hiroi 等 1994） | `hiroi1994precise`（新增） | 仅摘要 | C | 否 |
| 4 | 局部配准候选的块间一致性（Hiroi 等 2002） | `hiroi2002pattern`（已有） | 仅摘要 | C | 否 |
| 5 | 多项式展开的稠密位移估计（Farnebäck 2003） | `farneback2003polynomial`（新增） | 全文（版本未记录） | A | 否 |
| 6 | 光流补偿的错位容忍相异度（Tsai 等 2012） | `tsai2012shift`（新增） | 仅摘要 | C | 否 |
| 7 | 特征点匹配代替像素比较（Kim 与 Yoo 2014） | `kim2014feature`（新增） | 仅摘要 | C | 否 |
| 8 | 频谱估计周期的自生成模板（Xie 与 Guan 2000） | `xie2000golden`（新增） | 仅摘要 | C | 否 |
| 9 | golden block 自精炼（Guan 等 2003） | `guan2003golden`（新增） | 仅摘要 | C | 否 |
| 10 | 对称局部配准调整 LCRA，r = 1 加二次拟合亚像素（名称栏并写：单向 1×1 ±1 搜索，即前向分量） | `theiler2012local`（已有） | 全文（作者版 PDF，brendt.wohlberg.net） | A | 否 |
| 11 | 大邻域 LCRA（r = 3）作单像素比较（名称栏并写：Zontak 搜索窗 1×1 patch ±4，即 r = 4 的单向 LCRA） | `theiler2012local`（已有）；`matsuyama1988precise`（已有）；`zontak2010defect`（已有） | theiler：全文（作者版 PDF，brendt.wohlberg.net）；matsuyama：全文 4 页正文与图（MVA 官方存档 PDF）；无 DOI，书目据原文首页核对；zontak：全文（作者主页公开版 MVA_Feb2010.pdf，13 页，首页印同一 DOI） | theiler A；matsuyama A；zontak A | 否 |
| 12 | 局部扰动图案匹配 LPPM（Matsuyama 等 1988、1990） | `matsuyama1988precise`（已有）；`matsuyama1990precise`（新增） | matsuyama：全文 4 页正文与图（MVA 官方存档 PDF）；无 DOI，书目据原文首页核对；matsuyama：仅摘要 | matsuyama A；matsuyama C | 否 |
| 13 | 灰度形态学动态容差（Onishi 等 2002；名称栏并写 IEICE 2003 扩展版） | `onishi2002pattern`（新增）；2003 扩展版：无 | 仅摘要（IECON 版）；2003 版：题录未核实 | C；2003 版：不评 | 是：IEICE 2003 扩展版题录未核实，未入 bib |
| 14 | Hausdorff 距离（Huttenlocher 等 1993） | `huttenlocher1993hausdorff`（新增） | 仅首页（扫描版），首页以外未读 | C | 否（按新裁定 C） |
| 15 | Zontak 与 Cohen 2010 核权重重建，按原参数、原判据 | `zontak2010defect`（已有）；`ehret2019anomalies`（已有） | zontak：全文（作者主页公开版 MVA_Feb2010.pdf，13 页，首页印同一 DOI）；ehret：全文（预印本 arXiv 1808.02564v2；页码按预印本） | zontak A；ehret A | 否 |
| 16 | Zontak 搜索窗加 NFA 门限，3×3 patch，以 S 为尺度 | `zontak2010defect`（已有）；`ehret2019anomalies`（已有） | zontak：全文（作者主页公开版 MVA_Feb2010.pdf，13 页，首页印同一 DOI）；ehret：全文（预印本 arXiv 1808.02564v2；页码按预印本） | zontak A；ehret A | 否 |
| 17 | 同上，13×13 等大 patch | 同第 16 种：`zontak2010defect`（已有）；`ehret2019anomalies`（已有） | 同第 16 种 | A | 否 |
| 18 | 核权重检测（Zontak 与 Cohen 2009，MLSP） | `zontak2009kernel`（新增） | 全文（版本未记录） | A | 否 |
| 19 | 多通道核联合相似度（Zontak 与 Cohen 2009，SigPro） | `zontak2009multichannel`（已有） | 全文（作者 PDF，technion） | A | 否 |
| 20 | 非局部均值搜索窗重建（Buades 等 2005，MMS） | `buades2005review`（新增） | 全文（HAL 预印本 hal-00271141，版本号未记录） | A | 否 |
| 21 | 时空非局部均值，不估计运动（Buades 等 2005，AVSS） | `buades2005denoising`（新增） | 仅摘要 | C | 否 |
| 22 | 图像内自参考比较，与 die-to-golden 差逐像素取小（Maeda 等 2013） | `maeda2013highly`（已有） | 全文 pp. 325--331（J-STAGE 扫描版，无 OCR，2026-11-30 按页面图像逐页阅读） | A | 否 |
| 23 | z 图上的 Bonferroni / NFA 误报预算门限层 | `ehret2019anomalies`（已有） | 全文（预印本 arXiv 1808.02564v2；页码按预印本） | A | 否 |
| 24 | BH 错误发现率程序（名称栏并写：相关时按 Genovese 等 2002 取 c(V) = Σ1/i） | `benjamini1995fdr`（已有）；`genovese2002fdr`（已有） | benjamini：全文（版本未记录）；genovese：全文（版本未记录） | benjamini A；genovese A | 否 |
| 25 | 圆盘减圆环的 a contrario 斑点检测（Grosjean 与 Moisan 2009） | `grosjean2009acontrario`（已有） | 全文（预印本，版本号未记录；页码按预印本） | A | 否 |
| 26 | z 图逐像素检验 / a contrario / FDR 单独作检测器 | `benjamini1995fdr`（已有）；`grosjean2009acontrario`（已有） | benjamini：全文（版本未记录）；grosjean：全文（预印本，版本号未记录；页码按预印本） | benjamini A；grosjean A | 否 |
| 27 | 白化似然比检验加垂直罚分（US 11,688,055 B2） | `amat2023us11688055b2`（已有） | 说明书相关段落（Summary、FIG. 2--4E，以及含 registration 的段落）加权利要求 1--20（Google Patents 页面）；不是通读说明书全文 | A | 否 |
| 28 | 双参考几何均值信号加局部 Range 门限（US 10,043,265 B2） | `kla2018us10043265b2`（已有） | 摘要加说明书 Table 1--3（Google Patents 页面），权利要求未读；A 只覆盖 Table 1--3 原文 | A | 否 |
| 29 | 块级偏移后的残差小核检验 | 无（评估中提出，无文献出处） | — | — | 是：无文献出处，不编造 |
| 30 | 迭代局部统计的 Mahalanobis 单假设检验（Goldman 与 Cohen 2004） | `goldman2004anomaly`（新增） | 全文（版本未记录） | A | 否 |
| 31 | 多波段 CFAR，即 RX（Reed 与 Yu 1990） | `reed1990adaptive`（新增） | 仅摘要 | C | 否 |
| 32 | 逐像素 μ ± kσ 门限（Hamamatsu 等 2006） | `hamamatsu2006statistical`（新增） | 全文 8 页文字层（2026-11-30 阅读，图只看到文字残留） | A | 否（已按新裁定 B 入 bib）；本地 8 页与记录「4 页」不符，已更正 |
| 33 | 变化检测的四类门限（Rosin 2002） | `rosin2002thresholding`（新增） | 期刊版仅摘要（另读过 ICCV 1998 会议版，会议版不在本条） | C | 否 |
| 34 | 全局门限评测（Rosin 与 Ioannidis 2003） | `rosin2003evaluation`（新增） | 全文（版本未记录） | A | 否 |
| 35 | max-mean / max-median 背景估计（Deshpande 等 1999） | `deshpande1999maxmedian`（新增） | 仅摘要 | C | 否 |
| 36 | 局部对比度度量 LCM（Chen 等 2014） | `chen2014lcm`（新增） | 仅摘要 | C | 否 |
| 37 | 按尺度区分配准噪声与真实变化（Bovolo 等 2009） | `bovolo2009registration`（新增） | 全文（版本未记录） | A | 否 |
| 38 | 差分图 EM 两类估计加 MRF（Bruzzone 与 Prieto 2000） | `bruzzone2000difference`（新增） | 全文（版本未记录） | A | 否 |
| 39 | 扩散映射多尺度异常检测（Mishne 与 Cohen 2013） | `mishne2013multiscale`（新增） | 仅摘要 | C | 否 |
| 40 | 动态窗口加噪声感知门限（Cai 等 2025） | `cai2025dynamic`（新增） | 仅摘要 | C | 否 |

小结：

- 40 行中 38 行有 bib 条目。没有条目的是第 29 种（评估中提出，无文献出处），以及第 13 种名称栏里的 Onishi 2003 IEICE 扩展版（题录未核实）。
- 归类文件中需要按本次结果更新的地方（数学专家的文件，我没有改）：
  - 第 14 种等级栏写「原文事实 A（只看了首页）」，现为 C。
  - 第 20 种写「预印本 hal-00271141」，与 bib note 一致。
  - 第 22 种写「核不了按 pp. 327–330」，现在的阅读范围为 pp. 325–331。
  - 第 32 种 bib 键栏写「无（无 DOI，未入 bib）」，现为 `hamamatsu2006statistical`；锚 L102「4 页」已更正为 8 页。
  - 第 10 种写「版本未记录」，记录里是作者版 PDF（brendt.wohlberg.net）。

### 交 Waffle 定

1. 第 29 种「块级偏移后的残差小核检验」：评估中自己提出，没有文献出处，不编造 bib 条目。正文写到它时怎么标出处，请定。
2. 第 13 种 Onishi 2003 IEICE 扩展版：题录未核实，不入 bib；是否从名称栏删去，或只保留 2002 版，请定。
3. 不在 40 种内、也没有出处的 Keys 1981（正文第 98、400、560 行）和 Ponomarenko（正文第 568 行），按裁定 9 处理，见第 2 节清单第 2–4、7 项，不入 bib。
4. Rousseeuw 1993 按同理改 C，请确认（见补充裁定 C 一节）。
5. Hamamatsu 2006 页数记录「4 页」与本地 8 页不符，已按本地文件更正，请确认。

### Waffle 裁定结果（2026-11-30）

1. 第 29 种不进 bib，出处栏和正文写「评估中提出，无文献出处」，归入未验证甲。其余 39 行仍须有 bib 条目。
2. 第 13 种删去 Onishi 2003，只保留 2002 版（`onishi2002pattern`）。
3. Keys 1981 和 Ponomarenko 不进 bib，确认。
4. Rousseeuw 1993 改为 C，同意。
5. Hamamatsu 2006 按本地 PDF 更正为 8 页，同意；原「4 页」作废。
6. `make_refs_bib.py` 不保留（由算法工程师查引用后处理），bib 今后手工维护。


## 补充核对（2026-11-30）

- 依据：Waffle 要求「请把 Maeda p.330 的 S/N 数字放大核对一遍，然后再试一次 Hamamatsu 的 ndt.net 链接。核对结果写进 v2 报告，单独提交。」
- 范围：只改本报告；不改 bib、qmd、routes、anchor 及其他人的文件。若记录或 bib 需要改动，只在本节列出，交 Waffle 定。
- 时间均记 Asia/Shanghai（UTC+8）。

### A. Maeda 2013（`maeda2013highly`）p.330 的 S/N 数字

- 原文：本地 `research/R-001/sources/maeda2013_jjspe.pdf`（gitignore；副本在 `/workspace/wafer-tiny-defect-research` 工作树）。J-STAGE 扫描版，无 OCR，7 页，sha256 `9f4942427dd03c8ad132fb6711dcd6a55d44a297324b8c77d850dfc9bbd76d04`，与 routes.md 第 289 行及本报告裁定 2 节已记哈希一致。
- 印刷页码与 PDF 页序：页脚已核对。PDF 第 1 页印「325」，第 5 页印「329」，第 6 页印「330」，第 7 页印「331」。**印刷页码 330 对应 PDF 第 6 页。**
- 方法：用 `pdftoppm` 以 300 dpi 渲染 PDF 第 6 页（图像 3038×4300），再分区、局部放大阅读。看不清的写「看不清」，不估读。散点图上没有印刷坐标的点一律不估读。

#### A.1 该页上读到的全部 S/N 数字

**左栏 Fig. 11**（分层门限的 Die-to-Golden 比较；图题：S/N evaluation results of stratified_thresholding of die-to-golden die comparison；括注：Sixteen defects that are difficult to detect with conventional die-to-die comparison are evaluated.）

- Difference image 下方印刷：`S/N = 29/17`。数字清晰，不是估读。原文未在该处给出 29÷17 的小数。
- 右侧散点图：横轴印刷为 `S/N (die-to-die)`，纵轴印刷为 `S/N (segmented area)`，图下有 `S/N of detected defects`；两轴刻度为 0、4、8、12、16。各点没有印刷坐标，**不估读**（看不清具体数值）。
- 同图还有 SEM image（标尺 4.5 µm）及 Golden / Detected / Difference 三幅例图，不含其他印刷 S/N 数字。

**左栏 Fig. 12**（自参考比较示例；图题：Evaluation results of self-reference comparison）。分图字母顺序为 (a)(b)(c) 一行，(d)(f)(h) 一行，(e)(g) 一行。

- (d) 图注印刷：`Difference image of golden image and detected image (S/N = 59/94)`。数字清晰。
- (f) 图注印刷：`Difference image of self comparison image and detected image (S/N = 35/28)`。数字清晰。35/28 = 1.25（算术等式，原文图注未印 1.25）。
- (h) 图注为 Threshold image for die-to-golden die comparison，无 S/N 数字。
- (e) 为 Difference waveform (a –b)，纵轴为 Brightness difference，无印刷 S/N 数字。
- (g) 为 Difference waveform (c–d)。图中黄色横幅印刷文字为：`Defect is visible:S/N=1.16 [only golden image comparison : S/N<0.63]`（`visible:` 后无空格，`comparison` 与冒号之间有空格）。数字 1.16 与 < 0.63 清晰，属图中印刷文字，不是从波形估读。

**左栏正文**（图 12 图题之下，至页脚「330 精密工学会誌 Vol.79, No.4, 2013」）

- 差图像中缺陷部的 S/N（原文括注：N 为非缺陷部的最大差）印刷为 `59/94= 0.63`（等号后有空格）。59/94 = 0.62766…，按两位小数为 0.63，与原文印刷一致。
- 随后写：实効的な S/N は，上述した S/N=0.63 から S/N=36/31=1.16 となり (S/N>1)。36/31 = 1.16129…，按两位小数为 1.16，与原文印刷一致。`(S/N>1)` 是紧随其后的条件表述，不是另一组测量值。
- 正文指明：59/94 = 0.63 属于 Golden（Die-to-Golden）差图；36/31 = 1.16 属于自参考比较。图 12 (e) 为 a–b 波形，图 12 (f) 为自参考差图，图 12 (g) 为 (f) 的 c–d 波形。这些分图指认与上面的图注一致。

**右栏**

- 开头有定性句「S/N が低く」，没有数字。
- §4.3、§5 结言（本页范围内）没有其他 S/N 数字。§4.3 中的 20%、75–85% 等不是 S/N，不在本次核对范围内。

#### A.2 与 routes.md v1.3 的 E11 记录比对

E11 正文在 routes.md 第 312 行；修订记录在第 647 行。第 312 行写：正文印刷为 S/N = 59/94 = 0.63（Golden 比较）→ 36/31 = 1.16（自参考）；图中横幅标注为 S/N = 1.16、only golden S/N < 0.63；但 Fig. 12(f) 图注写 S/N = 35/28。原文内部不一致（E11），引用时以正文 36/31 = 1.16 为准并注明图注差异。

- 上述各组数字与本次放大阅读**一致**。正文与 Fig. 12(f) 图注 35/28 的不一致，原文确实存在。
- 第 312 行对横幅是摘述，未写出前缀「Defect is visible:」，也未标明横幅在 (g)；数字本身无误。
- E11 未写 Fig. 12(d) 图注中的 59/94（与正文一致），也未写 Fig. 11 差图下的印刷 `S/N = 29/17`。这不是数字冲突。

第 308–311 行的 2.2、3.0、21/180、26/69、26/13、0.12、2.0、14/16、3/16 出自 p.327 / p.329，不在本页，本次未再核对。

#### A.3 与正文 `docs/R-001/r001-reference-comparison-detection.qmd` 比对

正文引用 Maeda p.330 S/N 的地方如下。

- 第 483 行：正文印刷 59/94 = 0.63、36/31 = 1.16；Fig. 12 (g) 图中标注 “S/N=1.16 [only golden image comparison: S/N<0.63]”；Fig. 12 (f) 图注 S/N = 35/28（= 1.25），与正文 36/31 不一致；以正文 36/31 = 1.16 和“< 0.63”为准。**数字与本次阅读一致。** 35/28 = 1.25 是正确的算术，原文图注未印 1.25。引文略去了前缀「Defect is visible:」，并把原文 `comparison :`（冒号前有空格）写成了 `comparison:`；数字无误。该行把 (g) 横幅称为「图中读数（看图读数）」——横幅是图中印刷文字，不是从波形估读。
- 第 568 行：Fig. 12 的 1.16 和“< 0.63”为图中读数，p.330 正文的 59/94 = 0.63、36/31 = 1.16 与图注 35/28 不一致。**数字与本次阅读一致。**
- 第 481 行只写方法与实验条件，没有 p.330 的 S/N 数字。
- 第 487 行的 14/16 出自 p.329，不在本页，本次未再核对。

核对完成后，远端新增提交 `2dab603`：技术文档工程师把重写草稿放在 `research/R-001/drafts/r001-reference-comparison.qmd`；`docs/R-001/r001-reference-comparison-detection.qmd` 的行号未变。草稿里同一段数字在第 636 行，未核实段在第 1285 行，数字和引文措辞与上面的 docs 稿一致，结论相同。草稿也没有引用 Fig. 11 的 `S/N = 29/17`。

#### A.4 交 Waffle 定（本项）

1. Fig. 11 差图下有印刷 `S/N = 29/17`，routes.md 的 E11、正文 qmd 都未引用。`assessment.md` 第 464 行已写「Fig. 11 的散点图本身是图中读数，本文不引用其中的点」，但没有提到这组印刷数字。是否在记录或正文中补记，请定。本次不改这些文件。
2. `assessment.md` 第 456 行仍写「p.330 的 S/N 数字未重新放大核对」。本次已经放大核对。是否请数学专家改这一句，请定。本次不改该文件。
3. 正文第 483 行（重写草稿第 636 行）对 Fig. 12 (g) 横幅的引文略有删节和空格出入（见 A.3）；若要求引文与原文逐字一致，请技术文档工程师在定稿时改。数字不必改。

### B. Hamamatsu 2006（`hamamatsu2006statistical`）ndt.net 链接

- 地址（与 `anchor.md`、两份 bib 的 url 字段一致）：https://www.ndt.net/article/apcndt2006/papers/28.pdf
- 本地文件：`research/R-001/sources/hamamatsu2006_apcndt.pdf`，8 页，sha256 `444693b41fee63b3494cadefb3ead21f0d02fa80cb9c55ae1185b48396731350`。
- 访问时间：2026-11-30 10:21:34 CST（Asia/Shanghai，UTC+8）。响应头 Date 为 2026-11-30 02:21:34 GMT，与此时钟一致。

**不带 User-Agent**（curl 8.14.1 默认 `curl/8.14.1`）：HTTP 403，Content-Type `text/html; charset=iso-8859-1`，正文为 403 Forbidden 短页，耗时 0.152 s，无重定向。与本报告第 3 节原先「返回 403」的记录一致。

**带常规浏览器 User-Agent**（`Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36`）：HTTP 200，无重定向，Content-Type `application/pdf`，Content-Length 252061，耗时 0.546 s。Last-Modified 为 2023-04-03 21:34:33 GMT（即 2023-04-04 05:34:33 CST），与本地 PDF 的 CreationDate 一致。

下载文件与本地 PDF **逐字节相同**（`cmp` 一致，sha256 均为 `444693b41fee63b3494cadefb3ead21f0d02fa80cb9c55ae1185b48396731350`）。页数为 8 页。

题名、作者与 bib 的对照（以这次下载并已与本地确认相同的 PDF 为准，首页用 pdftotext 阅读）：

- 首页题名：STATISTICAL THRESHOLD METHOD FOR SEMICONDUCTOR INSPECTION。与 bib 的 title 字段一致。
- 首页作者 6 人，顺序为 Akira Hamamatsu、Hisae Shibuya、Yoshimasa Oshima、Shunji Maeda、Hidetoshi Nishiyama、Minori Noguchi。与 bib 的 author 字段一致。
- PDF 元数据题名为 Statistical Threshold Method for Semiconductor Wafer Inspection（多一词 Wafer），作者只列 5 人（无 Noguchi，顺序也与首页不同）。这一点与两份 bib 的 annote 已记内容一致，无需改 bib。
- 仍无 DOI，也没有独立的出版社版本号。现在可以确定：2026-11-30 该地址提供的就是本地这份由 NDT.net 生成的 8 页 PDF。

另用 WebFetch 访问同一地址，也取得了该 PDF 的文本抽取结果；题名与 6 位作者与上面一致。书目对照以 curl 下载的 PDF（及与之相同的本地文件）为准，不用 WebFetch 的 OCR 文字。

没有寻找或使用其他来源。

### 本节自查（GROUP_RULE 第 3、6 节）

- 第 3 节：未新增 bib 条目，未改证据等级；未编造 DOI 或数字；看不清的散点坐标写明不估读；算术（59/94、36/31、35/28）只用于核对照原文已印出的小数或正文已写的 1.25，已标明性质。
- 第 6 节：只记录本次实际读到和访问到的结果；否定与范围照实写（例如不带 UA 仍为 403、Fig. 11 散点不估读）；发现与记录、正文的出入只写在本报告里，未改他人文件。
