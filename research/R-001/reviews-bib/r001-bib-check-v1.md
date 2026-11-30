# R-001 文献核对报告 v1

- 日期：2026-11-30（Asia/Shanghai）
- 依据提交：origin/research-workspace `36401e959acf106b0b49665b963e1ac1e0d7020d`
- 角色：论文研究员。只做文献核对，不改 qmd、bib、记录或他人文件，不新增文献。
- 核对对象：
  - 正文：`docs/R-001/r001-reference-comparison-detection.qmd`（634 行，下称「正文」）
  - 正文用 bib：`docs/R-001/references.bib`（176 行，14 条，下称「docs bib」）
  - 调研 bib：`research/R-001/refs.bib`（40 条）
  - 阅读记录：R-001 **没有** `literature-log.md`。R-001 的题录与阅读范围记在 `research/R-001/routes.md`（S2 方法路线清单，每条有「全文」行和等级）、`research/R-001/anchor.md`（S1 基准文献）和 `research/R-001/sources/refs_check.log`（DOI/专利号机检）。下文「log」指这三份；涉及同一文献时，另对照 `research/R-002/literature-log.md`（下称「R-002 log」）。
- 核对方法：
  - 引用键用正则从正文抽取（排除 `@sec-`、`@eq-`、`@fig-`、`@tbl-`、`@lst-`），与 docs bib 键逐一比对。
  - docs bib 14 条与 `research/R-001/refs.bib` 同键条目逐字比对：14/14 完全一致（与 docs bib 文件头「逐字复制」的说法相符）。
  - 题录字段：12 个 DOI 对照仓库内 `research/R-001/sources/crossref/*.json`，其中 11 个另于 2026-11-30 在线查询 Crossref API 复核；2 件专利于 2026-11-30 打开 Google Patents 页面核题名、发明人、权利人、申请日、授权日、法律状态；`matsuyama1988precise` 的 MVA 官方 PDF URL 于 2026-11-30 复查返回 HTTP 200、content-type application/pdf。
  - 阅读范围：只对照 log 的文字记录；本地 `sources/` 下的 PDF/文本（gitignore，不在仓库）只用于确认版本类型和个别引文是否存在，不据此改写阅读范围。

## 1. 引用键清单

正文实际引用 14 个键，docs bib 14 条，**一一对应：bib 缺失 0，bib 有而正文未引 0**。

| 键 | 正文引用行 |
|---|---|
| amat2023us11688055b2 | 507 |
| benjamini1995fdr | 182、499 |
| ehret2019anomalies | 157、495、515 |
| foroosh2002phase | 247 |
| genovese2002fdr | 499 |
| grosjean2009acontrario | 182、499 |
| guizar2008subpixel | 247 |
| hiroi2002pattern | 247 |
| kla2018us10043265b2 | 517 |
| maeda2013highly | 481 |
| matsuyama1988precise | 137、519 |
| theiler2012local | 80、111、122、519 |
| zontak2009multichannel | 80 |
| zontak2010defect | 495、515 |

`research/R-001/refs.bib` 另有 26 条未被正文引用（见第 6 节），因 docs bib 只收正文所引条目，它们不在 docs bib 中。

## 2. 逐键阅读范围核对

等级体系说明（适用于下表全部条目）：docs bib 的 note 一律写「R-001 S2 证据等级 X」，X 按 `routes.md` 第 11–14 行的旧定义：A＝相关段落全文已读；**B＝仅摘要**；C＝书目未核实。GROUP_RULE 第 3 节现行定义是：A＝全文原句或实验；**B＝由全文作出的机制推理；C＝仅摘要或仅引文**。同一字母在两套定义下含义不同，见冲突 R1。`anchor.md` 第 7 行另有一套 S1 定义（B＝全文未获取或未审读相关段落）。

| 键 | docs bib note（行） | log 记录的阅读范围（行） | R-002 log | 正文用法（行） | 判断 |
|---|---|---|---|---|---|
| amat2023us11688055b2 | 「A（说明书相关段落已读，未通读权利要求）」（L10） | routes L347「说明书相关段落，未通读权利要求」，L358「A（部分阅读）」，L588 | L1652 D10-a：权利要求 1–20 加说明书；L992：含 registration 的说明书段落与权利要求 1–20 | L507「Summary 与 FIG. 2–4E 段落……权利要求未通读」；L568 同 | R-001 内部一致；与 R-002 log 不一致（R-001 记录偏旧），见 R3 |
| benjamini1995fdr | 「A」（L23） | routes L376「全文：有」 | L1321、L1386 全文；L1802 式 (1) 对照第 293 页图面 | L499 §3.1 式 (1)、p.293、定理 1 | 一致 |
| ehret2019anomalies | 「A」（L36），未写版本 | routes L219「arXiv 1808.02564v2」，L227「有（预印本）」 | L1324、L1400「JMIV，全文」，未写版本 | L157「预印本 p.20」，L515「Table 2，预印本 p.24」 | 正文与 routes 一致；bib note 与 R-002 log 未写版本，见 R5 |
| foroosh2002phase | 「A」（L49） | routes L428「全文：有」 | — | L247 只作做法出处 | 一致 |
| genovese2002fdr | 「A」（L62） | routes L382「全文：有」 | — | L499「按文本核对，页码未逐页核对」 | 一致，正文已如实限定 |
| grosjean2009acontrario | 「A」（L75），未写版本 | routes L386、L394「预印本」 | L1323「全文（作者预印本）」 | L499「预印本 p.13」 | 正文与两份 log 一致；bib note 未写版本，见 R5 |
| guizar2008subpixel | 「A」（L88） | routes L436「全文：有」 | — | L247 只作做法出处 | 阅读范围一致；页码字段见 F1 |
| hiroi2002pattern | 「B」（L99），未写「仅摘要」 | routes L79「[事实]（摘要）」，L86「无，仅摘要。等级 B」；§5 表 A-B2「仅摘要」 | L58「仅摘要」；L268、L613 仍无全文；L3052「仅摘要，C」 | L247「Hiroi 等 2002 的块间一致性思想」，未标「仅摘要」 | 冲突，见 R1 |
| kla2018us10043265b2 | 「A（说明书正文及 Table 1--3 已读）」（L110） | routes L343「全文：有。等级 A」；anchor L131（S1 阶段）「只核对了号码……和摘要，说明书技术流程没有逐段复核」 | — | L517 只用 Table 1–3 | 正文未超出 bib note；log 内部措辞不一，见 R4 |
| maeda2013highly | 「A」（L123），未写范围 | routes L283「扫描版，逐页看图，pp. 325–330」，L315「有（扫描，看图阅读，无 OCR）」；routes L630 与 anchor L130「按页面图像核对了 pp. 327–330 的勘误相关段落，其余页没有逐段审读」 | L1355、L1476「全文，目视阅读」 | L481「可行性分析逐页查看页面图像」，引 p.326 式 (1)、p.328 式 (3)、p.329 Fig. 8 | 记录之间冲突，见 R2 |
| matsuyama1988precise | 「无 DOI，书目据原文首页核对」（L136），未写阅读范围与等级 | routes L320「1988 全文」，L328「1988 等级 A」；但 routes L566–568 仍列为「无 DOI、未入 bib（全文已读）」 | L819 P11-a「全文（4 页正文与图 1–5）」 | L137 符号一致性条件；L519 ±1 px、8 个方向、0.24 µm 像素检出 0.3 µm | 正文与全文记录一致；log 内部有过时条目，bib note 缺阅读范围，见 R6 |
| theiler2012local | 「A」（L149），未写版本 | routes L279「全文：有」，未写版本 | L38「全文」，未写版本 | L126「作者稿 §IV」；L568「LCRA 作者稿页码没有逐页标注」 | 正文写了「作者稿」，log 与 bib 未记版本，见 R5 |
| zontak2009multichannel | 「A」（L162） | routes L201「Fig. 3（p.1513）」，L205「全文：有」 | — | L80「可行性分析沿用 routes.md 的转述，调研中未重新核对原文」 | 一致，正文已如实限定；补充核查见第 5 节 |
| zontak2010defect | 「A（锚点，S1 已读全文）」（L175） | anchor L13–14：作者主页公开版 MVA_Feb2010.pdf，13 页，首页印同一 DOI，等级 A | — | L515 式 (12)(13) p.134、Algorithm 1 p.136、式 (20) p.136 | 一致 |

### 阅读范围冲突（共 6 条）

**R1 hiroi2002pattern：等级字母含义冲突，正文缺「仅摘要」标注。**
- 正文位置：L247。
- bib note（docs bib L99）：「R-001 S2 证据等级 B」，没有写阅读范围。
- log：routes L86「全文：无，仅摘要。等级 B」；R-002 log L58「仅摘要」，L3052「仅摘要，C」。
- 冲突点：按 GROUP_RULE 第 3 节，「B」表示由全文作出的机制推理，而这篇只读了摘要，应为 C（仅摘要）。bib note 照现行定义读会把阅读范围读强。正文 L247 引用其「块间一致性思想」，内容未超出摘要（routes L79–81），但没有按 GROUP_RULE 第 1 节标「仅摘要」。

**R2 maeda2013highly：记录之间的阅读范围不一致。**
- 正文位置：L481，以及 L126 引的式 (3)、p.328。
- bib note（L123）：只写「A」。
- log：
  - routes L283：「扫描版，逐页看图，pp. 325–330」。
  - routes L630（v1.1 修订记录）与 anchor L130：「按页面图像核对了 pp. 327–330 的勘误相关段落，其余页没有逐段审读」。
  - R-002 log L1355：「全文，目视阅读」。
- 冲突点：
  - 记录中的阅读范围有 325–330 逐页、327–330 勘误段落、全文三种写法。
  - 正文 L481 写「逐页查看页面图像」，并用了 p.326 的式 (1)；这只与 routes L283 的写法相符。
  - 文章页码为 325–331，p.331 在任何记录里都没有写是否读过。
- 实际读到哪一页，本次无法从记录判定，**未核实**；需当时阅读的人按实际情况在 log 里写定一种说法。

**R3 amat2023us11688055b2：R-001 的阅读范围记录比 R-002 log 旧。**
- 正文位置：L507、L568。
- bib note（L10）：「说明书相关段落已读，未通读权利要求」。
- log：routes L347、L358、L588 与 bib note 一致；但 R-002 log L1652（D10-a）记为「权利要求全文（权利要求 1–20）加说明书」，L992 记为「说明书中含 registration…的段落，以及权利要求 1–20」。
- 冲突点：正文没有写强，反而比 R-002 log 记录的实际阅读范围弱。重写时阅读范围是照 R-001 当时的记录写，还是按 R-002 log 更新，需 Waffle 定。若更新，「权利要求未通读」一句和 bib note 要同步改，R-002 log 中具体读到的说明书段落也要照录，不能写成「全文」（L992 明写「不是通读全文」）。

**R4 kla2018us10043265b2：log 写「全文」，bib note 写部分范围。**
- 正文位置：L517。
- bib note（L110）：「说明书正文及 Table 1--3 已读」。
- log：routes L343「全文：有。等级 A」，未写是否读了权利要求；anchor L131 是 S1 阶段的旧记录（只读摘要），已被 S2 取代，但 anchor 未加更正说明。
- 冲突点：正文只用了 Table 1–3，没有超出 bib note。但 routes 的「全文」比 bib note 宽，是否读过权利要求没有任何记录，**未核实**。建议阅读范围统一写成「说明书正文及 Table 1–3，权利要求未记录」。

**R5 ehret2019anomalies、grosjean2009acontrario、theiler2012local：版本未写进 bib note，部分 log 也没写。**
- routes 第 12 行自己规定 A 级「含作者接受稿或预印本，均注明版本」。
- ehret2019anomalies：routes L219 写 arXiv 1808.02564v2，正文 L157、L515 用预印本页码；bib note（L36）与 R-002 log L1324、L1400（「JMIV，全文」）都没写版本。R-002 读的是哪个版本，**未核实**。本地文件 `sources/ehret2019_jmiv.pdf` 的文本第 10 行为「arXiv:1808.02564v2 [cs.CV] 3 Jun 2019」，与 routes 一致。
- grosjean2009acontrario：routes L394、R-002 log L1323 都写预印本，只有 bib note（L75）没写。
- theiler2012local：正文 L126、L568 写「作者稿」，但 routes L279、R-002 log L38 和 bib note（L149）都没有记版本。本地 `sources/theiler2012_lcra.pdf` 共 10 页，首页带「EDICS: GEO-MULT」投稿标记、页码从 1 起，与「作者稿」相符。这一点只是推断，未验证，因为 log 里没有来源 URL。
- 冲突点：正文写的页码属于预印本或作者稿，而 bib 著录的是期刊版卷期页，读者无法从 bib 知道页码对应哪个版本。

**R6 matsuyama1988precise：log 内部有过时条目，bib note 缺阅读范围。**
- 正文位置：L137、L519。
- bib note（L136）：「无 DOI，书目据原文首页核对」，没有写阅读范围和等级。
- log：routes L320、L328 与 R-002 log L819 都记为全文（4 页）。但 routes 第 6 节 L566–568 仍写「无 DOI、未入 bib（全文已读）：Matsuyama 1988」，与 v1.2 起已入 bib（routes L318、L642 E18）矛盾。E18 只改了 A-L3 的「全文」行，没有改这一节。
- 冲突点：正文与全文记录一致，没有写强。待修的是 routes L567 和 bib note 的阅读范围。

### 未见冲突

benjamini1995fdr、foroosh2002phase、genovese2002fdr、guizar2008subpixel（只看阅读范围）、zontak2009multichannel、zontak2010defect 这几项，bib note、log 与正文用法一致。正文没有写得比记录更强的地方。

## 3. 题录字段核对

| 键 | 核对来源 | 结果 |
|---|---|---|
| benjamini1995fdr | Crossref（本地 + 在线） | 题名、作者、57(1):289–300、DOI 一致 |
| ehret2019anomalies | 同上 | 一致；Crossref issued 2019-04-24（在线），印刷 2019-06 |
| foroosh2002phase | 同上 | 一致 |
| genovese2002fdr | 同上 | 一致 |
| grosjean2009acontrario | 同上 | 一致；Crossref issued 2008-09-23（在线），印刷 2009-03，bib 取 2009，与 R-002 log L1323 一致 |
| guizar2008subpixel | Crossref（本地 + 在线）、Optica 出版方页面 | **不一致，见 F1** |
| hiroi2002pattern | Crossref（本地 + 在线） | 题名、作者、257–263、DOI 一致。Crossref 没有日期字段；bib 年份 2002 依据会议名「WACV 2002」。OpenAlex 记 2003-06-26，应为 IEEE Xplore 上线日，是推断，未验证。不算冲突 |
| maeda2013highly | Crossref（本地 + 在线） | 一致；题名中的「Stratified_Thresholding」下划线是 Crossref 原样，bib 转义为 `\_` |
| theiler2012local | 同上 | 一致 |
| zontak2009multichannel | 同上 | 一致 |
| zontak2010defect | 同上 | 一致；在线 2008-06-04，印刷 2010-02，与 anchor L13 一致 |
| matsuyama1988precise | MVA 官方 PDF（2026-11-30 HTTP 200）、refs_check.log 附注、R-002 log L819 | 题名、作者、会议、地点、401–404 一致；无 DOI |
| kla2018us10043265b2 | Google Patents（2026-11-30） | 题名、发明人 Tong Huang / Xuguang Jiang / Yong Zhang、申请 2016-07-27、授权 2018-08-07、原始权利人 KLA Tencor Corp 一致；现权利人 KLA Corp，状态 Active。与 routes L331 一致 |
| amat2023us11688055b2 | Google Patents（2026-11-30） | 题名、发明人 Guy Shwartz / Ido Almog、申请 2021-01-27、授权 2023-06-27、权利人 Applied Materials Israel Ltd 一致，状态 Active。与 routes L346、R-002 log L1652 一致 |

**F1 guizar2008subpixel 页码。**
- docs bib 与 refs.bib：`pages = {156}`。
- routes L431：「33(2):156–158」。
- Crossref（本地 json 与 2026-11-30 在线查询）只给首页 156；Optica 出版方页面 `citation_firstpage` = 156、`citation_lastpage` = 158；本地 `sources/guizar2008_ol.pdf` 共 3 页。
- 结论：bib 页码不完整，应为 156–158。原因是 `make_refs_bib.py` 直接取了 Crossref 的 page 字段。

其余字段大小写差异（如 DOI 的 `OL`/`ol`、`TGRS`/`tgrs`）不影响解析，不列为冲突。

## 4. 裸引文献（正文提到但没有 bib 键）

| 正文行 | 写法 | bib | log 题录 | 说明 |
|---|---|---|---|---|
| L98、L560 | 「Keys 三次核（a = −0.5）」 | 无 | R-001 routes、anchor 和 R-002 log 均无题录；只在 `assessment.md` L365、L380、L995 作为方法名出现 | 正文给出的 −0.070、7 DN 过冲是 assessment L365 标注的 [推断] 计算，不是文献数字。按方法名提及、没有引文献结论；但正文这一句没有写明这是推断，也没有出处。原始文献未检索，**未找到**题录 |
| L568 | 「Ehret 引用的 Ponomarenko 噪声估计不在参考文献库中，本文没有引用其细节」 | 无 | 无题录；只在 `assessment.md` L695、L1010 出现 | 正文已声明不引用其细节，没有当作依据 |

以下写法没有带键，但同节或同段已用键引用了同一文献，不算裸引：L15「Zontak & Cohen 2010」「US10043265B2」；L126「Theiler & Wohlberg 2012」「Maeda 2013」；L172、L280「Ehret」；L471、L473、L475 表中的「Maeda 2013」「Zontak」「US11688055B2」；L479、L493 小节标题；L568「未核实」段中的各文献名。

## 5. 只有题录（未读）的文献是否被当作依据

- 正文 14 个被引键都至少读过摘要，**没有**只有题录的文献被当作依据。
- 唯一只读了摘要的被引文献是 hiroi2002pattern（见 R1）。正文只引了它的「块间一致性思想」，没有超出摘要；整个配准步骤在 L247 也标了「未验证（待实测数据）」。但这篇文献本身没有标「仅摘要」。
- R-001 记录中只有题录、确未入 bib 的条目（routes L570–578：Olivo-Marin 2002、Moganti 1996、Bai & Zhou 2010、Kelly 1986、Horn & Schunck 1981；routes L563–564：Onishi 等 2003 IEICE，题录未核实），正文都没有提及。
- 补充核查 zontak2009multichannel（正文 L80 写「调研中未重新核对原文」）：本地 `sources/zontak2009_sigpro.pdf` 的文本层中，第 1513 页有 Fig. 3 图注「Difference images … vs. different sizes of local registration neighborhood」，正文有「Differences caused by pattern variations may be reduced by increasing the size of the local registration neighborhood, but then the differences associated with defects are also suppressed.」，与 routes L201 的转述一致。这是论文研究员本次补做的核对，正文那句限定是否删除由 Waffle 定。另外，该本地文件页面带「ARTICLE IN PRESS」字样，是在线预发版，不是最终印刷版，log 未记版本。

## 6. 供重写参考：research/R-001/refs.bib 中正文未引用的 26 条

GROUP_RULE 第 3 节规定 bib 按「至少读过摘要」收录，不按是否被引用决定；第 9 节规定调研过、有单独结论的算法都要进表。重写后正文可能引用下列条目，届时请注意等级字母要按现行定义改写。下表「旧等级」取自 refs.bib note 与 routes。

- 旧等级 B，即仅摘要，按现行定义应为 C（15 条）：hiroi1994precise、xie2000golden、guan2003golden、onishi2002pattern、buades2005denoising、rosin2002thresholding（期刊版仅摘要；routes L161–165 记读过 ICCV 1998 会议版，会议版未入 bib）、reed1990adaptive、dom1995recent、tsai2012shift、kim2014feature、mishne2013multiscale、cai2025dynamic、deshpande1999maxmedian、chen2014lcm、dai1998misregistration。
- matsuyama1990precise：note 只写作者字段更正，没有等级；routes L328 记「1990 仅摘要，等级 B」。
- 旧等级 A（10 条）：buades2005review（预印本）、goldman2004anomaly、radke2005image（接受稿）、rosin2003evaluation、zontak2009kernel、farneback2003polynomial、bovolo2009registration、bruzzone2000difference、rousseeuw1993mad、huttenlocher1993hausdorff。
  - 后两条按 routes L402、L417 和 L587 只看了扫描版首页，阅读范围必须写「仅首页」，不能写「全文」。
- 记录中全文已读、但未入 bib 的：Hamamatsu 等 2006 APCNDT（routes L360–361、L568，无 DOI）。Matsuyama 1988 同样无 DOI，却在 v1.2 入了 bib。按 GROUP_RULE 第 3 节，Hamamatsu 2006 若进正文，应补 bib；是否补由 Waffle 定。

## 7. 未核实项

1. maeda2013highly 实际读到的页码范围：三份记录说法不一，无法从记录判定（R2）。p.331 是否读过，没有记录。
2. kla2018us10043265b2 是否读过权利要求：没有任何记录（R4）。
3. ehret2019anomalies 在 R-002 log 中读的是哪个版本：R-002 log 没写（R5）。
4. theiler2012local 作者稿的来源 URL 与版本：log 没写。本地文件特征与「作者稿」相符，这只是推断，未验证（R5）。
5. hiroi2002pattern 的会议出版日期：Crossref 没有日期字段，年份 2002 依据会议名；OpenAlex 的 2003-06-26 未核对 IEEE Xplore 页面。
6. 「Keys 三次核」的原始文献：本次只核对，不新增文献，没有检索，未找到题录。
7. 本次没有逐字核对正文引用的每一条原文页码。只对 matsuyama1988precise 和 theiler2012local 的若干关键英文引句，以及 zontak2009multichannel 的 Fig. 3，在本地文本层中确认了原句存在；其余页码、式号照 log，未重新核对。

## 8. 结论

- 被引键 14 个；bib 缺失 0；bib 有而正文未引 0；docs bib 与 refs.bib 同键条目逐字一致。
- 阅读范围冲突 6 条（R1–R6），其中 R1（Hiroi 2002 等级与「仅摘要」标注）、R2（Maeda 2013 阅读范围）、R3（US11688055B2 阅读范围是否按 R-002 log 更新）需要在重写前定下来。
- 题录字段冲突 1 条（F1，Guizar 2008 页码）。
- 裸引 2 处（Keys 三次核、Ponomarenko），都没有当作文献依据。
- 只有题录的文献没有被当作依据。
- 等级字母体系：docs bib 14 条 note 全部沿用 routes 的旧定义（B＝仅摘要），与 GROUP_RULE 第 3 节不一致。重写时 bib note 宜直接写阅读范围（全文、预印本、作者稿、仅摘要、仅首页、说明书某段），不再沿用旧字母。
