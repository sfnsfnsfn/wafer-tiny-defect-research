# R-002 审查意见 v1

- 送审版本：research-workspace `34a9a839d8312159bea845534805d34a58f0b61c`
- 文件：`research/R-002/drafts/r002-feasibility-overview.qmd`（618 行，sha256 ac240775…2344013，已核）；`references.bib`（98 条，sha256 1b8528f8…ab3d，已核）；送审 HTML sha256 bde29e63…5cef（已核）
- 审稿日期：2026-11-30（UTC+8）

## 结论：修改后复审

有 1 条必须修复（数学表达式错误），修完后只复审本文列出的条目，其余部分本轮已通过。

## 一、复核记录（审稿人亲自完成）

1. 渲染与验证：独立 worktree 重新渲染 rc=0，日志无 WARNING；validate.sh PASS（rc=0）。
2. 参考文献：51 个 DOI 全部在 Crossref 解析，题名、年份、页码一致；日文题名条目 hiroi2004robust、honda2011model 按 Crossref 英文题名匹配。17 件被引专利在 Google Patents 均可打开，题名一致。
3. 原文抽查（已对照原文）：
   - Benjamini–Hochberg 1995：p.293 式 (1) 与 Theorem 1、p.294 "step-down" 原句，脚注表述准确。
   - Benjamini–Yekutieli 2001：p.1171 "is a step-up procedure"，Theorem 1.2（PRDS，FDR ≤ (m0/m)q）、Theorem 1.3、Case 3（双侧 t）均与正文一致。
   - Matsuyama 1988（IAPR MVA）：±1 px 八方向平移、符号翻转则输出零、另做 ±α 灰度平移、共 10 幅差图、取绝对值最小者为缺陷信号、阈值 Th，均与原文一致；α 与窗口边长原文确未给出。
   - Grosjean & Moisan（作者修订预印本 2006-12r）：Definition 4 式 (5) 在第 8 页、式 (12) 在第 12 页、Proposition 4 式 (14) 在第 13 页，公式逐符号一致；有色噪声核 k、φi = si*k 的说明一致。
4. 数值示例全部复算正确：LCRA 表（r=1、r=2）与 SLCRA 示例；最小二乘位移表（0.5、0.1、0.5，+12 DN 时 0.26，残差 −4 与 16 DN）；(512−4)² = 258,064；V_shift 三例（20、80、8 DN）及偏差残余 40 DN；2 px 台阶前向差分示例；包络表 r=1、r=2；BH 示例 k=4（误读时仅 1 个拒绝）。
5. §5 排版：中英文/数字间空格、数字与单位间空格自动检查未发现问题；§7 内部用语与内部编号未发现残留（行 434 见下）。

## 二、未核实（审稿人未能取得或未逐项比对原文）

- Scharf–Friedlander 匹配子空间检测器的式号与公式转写（正文第 612 行称"已按原文逐符号转写"，审稿人只核了其中 BH 与 Grosjean 部分）。
- Simoncelli 1992 第 588 页引文（正文已自注"扫描件 OCR，逐字未核"）。
- Selesnick 图 2 的数值、Huttenlocher 式 (5) 下标顺序、Kybic 2010 引述。

以上不影响结论，但不能视为审稿人已确认。

## 三、逐条意见

### 必须修复

**M1（第 310 行，V_shift 推导）** 文中写「$I(\mathbf{x}-\delta)-G(\mathbf{x})$ 中与错位有关的部分近似为 $\nabla G(\mathbf{x})^{\mathsf T}\delta$」。按全文统一约定 $I(\mathbf{x})=G(\mathbf{x}-\delta)$（第 146、372–375 行）与 $e=I-G$，$I(\mathbf{x}-\delta)=G(\mathbf{x}-2\delta)$，该式一阶近似为 $-2\nabla G^{\mathsf T}\delta$，与所写不符；与约定一致的写法应是 $I(\mathbf{x})-G(\mathbf{x})\approx-\nabla G(\mathbf{x})^{\mathsf T}\delta$。式 @eq-vshift 的方差 $\nabla G^{\mathsf T}C_\delta\nabla G$ 本身不受符号影响，结论不变，但写出的关系式字面错误（按字面会得到 4 倍方差），属推导正确性问题。具体改法由作者定。

### 建议修改

**S1（第 434 行）** 「新一轮检索仍未找到」是过程性表述，读者不知道"新一轮"相对什么；按 §7 精神建议改为不带过程信息的陈述（同段已有"本文检索没有找到"的说法可参照）。不得改变确定程度。

**S2（第 193 行）** 英文引文用了 “……”，全文其余引文统一用 「」（40 处），按 §5 应统一。第 255 行 「」 内嵌的 “best matching” 是原文自带引号，可保留。

### 仅供参考

**F1（第 63、529 行）** 这两处用「本稿」，全文其他地方用「本文」，可统一。

**F2（grosjean2009contrario）** Crossref issued 为 2008-09-23（在线首发），bib 按印刷卷期记 2009, 33(3):313–337，与期刊页面一致，bib 备注已说明，无需改动，仅记录。

**F3（第 15 行脚注）** 脚注引用了仓库路径 `docs/user-provided/…`。§6 要求路径原样保留，§7 未禁止路径，保持现状可以；如希望正式稿更干净，可只写「任务说明文件」。

## 四、复审范围

作者修复 M1（并视情况处理 S1、S2）后重新渲染、validate，送审时给出新 commit 与 diff。复审只看 M1、S1、S2 的修改及 diff 是否引入新问题。
