# R-002 对审查意见 v1 的修改说明

- 对应审查意见：`reviews/R-002/review-v1.md`（送审版本 `34a9a83`，结论「修改后复审」）。
- 修改文件：`research/R-002/drafts/r002-feasibility-overview.qmd`。`references.bib` 本轮未改。
- 行号按 `34a9a83`。修改后 render 0 WARNING，validate PASS，第 7 节内部用语与内部编号统计仍为 0。

## 必须修复

### M1（第 310 行，V_shift 推导中的符号与自变量）

- 原句：「若把参考图在位移下的变化做成一阶展开，$I(\mathbf{x}-\delta)-G(\mathbf{x})$ 中与错位有关的部分近似为 $\nabla G(\mathbf{x})^{\mathsf T}\delta$。」
- 新句：「按全文约定 $I(\mathbf{x})=G(\mathbf{x}-\delta)$、$e=I-G$，把参考图在位移下的变化做成一阶展开，灰度差中与错位有关的部分近似为 $I(\mathbf{x})-G(\mathbf{x})\approx-\nabla G(\mathbf{x})^{\mathsf T}\delta$。」
- 处理：照审稿意见改为与约定一致的写法。式 @eq-vshift $V_{\mathrm{shift}}=\nabla G^{\mathsf T}C_\delta\nabla G$ 是二次型，$\delta$ 取负号后方差不变，未改。

### M1 关联修改（第 326 行，「第三」一段）

- 原句：「一阶线性化 $\Delta I\approx\nabla G^{\mathsf T}\delta$ 只在位移足够小、梯度变化可忽略时成立」
- 新句：「一阶线性化 $I-G\approx-\nabla G^{\mathsf T}\delta$ 只在位移足够小、梯度变化可忽略时成立」
- 处理：与 M1 同一符号问题（数学专家指出），一并改。

### 上下文核对（未改）

- 第 375 行一阶干扰子空间的展开 $G(\mathbf{x}-\delta)\approx G(\mathbf{x})-\delta^{\mathsf T}\nabla G(\mathbf{x})$ 与约定一致，未改。
- V_shift 的两个 $\sigma$ 示例（400、6400 DN²，对应 20、80 DN）算的是方差及其平方根，不受符号影响。
- 2 px 台阶例与 0.5 px 偏差例写的是绝对值 $\lvert\nabla G\,\delta\rvert$，160、80、40 DN 不变。
- 斜坡例（第 146、164 行）本来就按 $e=I-G\approx-G'd$ 写，$-5$、$-4$ DN 不变。
- 全文搜索 `\nabla G` 与 `\Delta I`：除上述两处外，没有其他把 $\nabla G^{\mathsf T}\delta$ 当作 $I-G$ 的写法。

## 建议修改

### S1（第 434 行，过程性表述）

- 原句：「@eq-vshift 本身仍无一手论文，新一轮检索仍未找到。」
- 新句：「@eq-vshift 本身在本文检索范围内未找到一手论文。」
- 处理：照改，确定程度不变（仍是未找到，证据等级 C 不变）。

### S1 关联修改（第 504 行）

- 原句：「另行检索后仍未找到把这一点写成实验或定理的文献。」
- 新句：「本文检索范围内未找到把这一点写成实验或定理的文献。」
- 处理：全文顺查「新一轮」「后续检索」「此前」「另行检索」等过程性说法，只此一处，同样改写，确定程度不变。
- 未改：第 140 行「挖掉窗口中心仍未找到出处，局部鲁棒共位移这一做法的证据等级仍为 C」。这里的「仍」承接同节前文已说的「未找到出处」，不指某一轮检索，不是过程性表述。

### S2（第 193 行，引号）

- 原句：Simoncelli 等 1992 年文第 588 页英文引文用 “……”。
- 新句：同一引文改用「……」，引文文字不变，「扫描件 OCR，逐字未核」的说明保留。
- 处理：照改。全文再查 “ ”：只剩第 255 行「automatically selects the $K$ “best matching” points of $B$」中原文自带的引号，按审稿意见保留。

## 仅供参考

### F1（第 63、529 行「本稿」）

- 第 63 行：「这是本稿示例的选择」→「这是本文示例的选择」。
- 第 529 行：「全文未读，本稿不下结论」→「全文未读，本文不下结论」。
- 处理：照改，全文已无「本稿」。

### F2（grosjean2009contrario 年份）

- 未改。bib 按印刷卷期记 2009, 33(3): 313–337，bib 备注已说明 Crossref issued 为在线首发日期，审稿意见也认为无需改动。

### F3（第 15 行脚注中的仓库路径）

- 未改。注明出处是协调者的要求，§6 要求路径原样保留，§7 未禁止路径；审稿意见认为保持现状可以。

## 未核实项

审稿意见第二节所列未对照原文的几处（Scharf–Friedlander 转写、Simoncelli 第 588 页引文、Selesnick 图 2、Huttenlocher 式 (5)、Kybic 引述），正文本轮未改。原文位置与原句摘录由其他组员另交 `reviews/R-002/source-excerpts.md`，是否纳入复审由审稿人决定。

## M2（必须修复）：第 356 行出处

依据：`b2d04ea` 的 `reviews/R-002/source-excerpts.md`「Scharf–Friedlander 1994」一节第 4 小节（第 356 行）第 2–5 条（原文 IEEE Xplore PDF，pp. 2146–2157）。行号按 `6a44709`，与 `34a9a83` 相同。公式本身未改。

### 投影式的页码

- 原句：「…$P_{HS}^{\perp}=I-P_{HS}$（原文式 (3.1)、(3.4)–(3.6)，第 2148 页）。」
- 新句：「…$P_{HS}^{\perp}=I-P_{HS}$（原文式 (3.1)，第 2147 页；式 (3.4)–(3.6)，第 2148 页）。」
- 依据：摘录第 2 条，式 (3.1) $P_{HS}=[\mathbf H,\mathbf S]\bigl[[\mathbf H,\mathbf S]^{\mathsf T}[\mathbf H,\mathbf S]\bigr]^{-1}[\mathbf H,\mathbf S]^{\mathsf T}$ 在第 2147 页右栏文末。摘录第 3 条，式 (3.4)–(3.6) 在第 2148 页右栏。

### 噪声极大似然估计的式号

- 原句：「两种假设下噪声的极大似然估计为 $\hat{\mathbf{n}}_1=P_{HS}^{\perp}\mathbf{y}$、$\hat{\mathbf{n}}_0=P_S^{\perp}\mathbf{y}$（§VII，第 2153 页式 (7.1)–(7.3)）。」
- 新句：「两种假设下噪声的极大似然估计为 $\hat{\mathbf{n}}_1=P_{HS}^{\perp}\mathbf{y}$、$\hat{\mathbf{n}}_0=P_S^{\perp}\mathbf{y}$（§VII，第 2153 页式 (7.2)）。」
- 依据：摘录第 4 条，第 2153 页式 (7.1) 是假设，式 (7.2) 给出 $\hat{\mathbf n}_1=(I-P_{HS})\mathbf y$、$\hat{\mathbf n}_0=(I-P_S)\mathbf y$，式 (7.3) 是 $L_1$。第 2154 页式 (8.1) 后也写「the MLE’s are those of (7.2)」。

### 同句中未改的出处

- $L_1=\bigl(\lVert\hat{\mathbf n}_0\rVert^2-\lVert\hat{\mathbf n}_1\rVert^2\bigr)/\sigma^2$ 正文本来就标「式 (4.3)，第 2149 页」，没有引 (7.3)，未改。摘录第 5 条：原文式 (4.3) 为 $L_1(\mathbf y)=2\ln\hat l(\mathbf y)=\frac{1}{\sigma^2}\bigl[\lVert\hat{\mathbf n}_0\rVert_2^2-\lVert\hat{\mathbf n}_1\rVert_2^2\bigr]$。正文略去 $2\ln\hat l(\mathbf y)=$ 和范数下标 2，所写的式子与式 (4.3) 相等。
- 式 (4.4) 第 2149 页（摘录第 4 小节第 5 条）与 §VIII 第 2154 页式 (8.2)（摘录第 5 小节）出处一致，未改。
