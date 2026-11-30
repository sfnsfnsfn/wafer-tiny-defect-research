# R-002 v6 复审意见

- 审稿日期：2026-11-30（UTC+8）
- 审稿包：`/workspace/r002-review-pack/v6/`，基于 research-workspace `8a39efe`
- 结论：**通过**

## 一、核对依据

- 审稿包完整性：`sha256sum -c SHA256SUMS` 全部 OK。
- 包内 qmd、bib 与 `8a39efe` 逐字节一致。
- 构建文件均已入库：`_quarto.yml`、csl、styles.css、qmd、bib。
- 在 `8a39efe` 的新 worktree 中渲染：RC=0，0 警告。产物 sha256 前缀 `e8194a7c630a25c0`，与包内 HTML 逐字节一致。
- `validate.sh`：PASS，VRC=0。

## 二、第 10 节检查表

| 项 | 结果 | 依据 |
|---|---|---|
| 第 9 节结构 | 通过 | 总表 77 行，每行 7 列。按类别列计数：有条件可用 54（含「构造未验证」1 行），未验证 9（含仅题录 2 行、仅摘要 1 行），不适用 14。第 47、58 种调整后，四个固定小标题仍齐全，顺序正确。 |
| 第 7 节用语（v5 M1） | 通过 | qmd 和 HTML 中「记录」0 处。「对照表 / literature / Waffle / Pn-x / LB- / 复核人 / 用户确认 / 审稿」0 处。「评估」只剩第 386、390 行两处，都是原文实验用语。 |
| 未验证定义（L20） | 通过 | 已按裁定改写，写明了缺的是什么。 |
| 改写有无越界 | 通过 | v5→v6 diff 逐处读完（见第三部分）。新增的事实都已打开原文核到。「未验证」没有被改写成「原文未写」。 |
| 引文真实性 | 通过 | 见第三部分 |
| 计数 | 通过 | 77 = 54 + 9 + 14，开篇、总表、正文三处一致。 |
| S1–S4 | 通过 | 18 种适用场景已改成完整句；类别名统一为「有条件可用」；第 58 种 V_shift 式为 B；Range 阈值的符号说明已移回原理。 |

## 三、引文与新增事实核对（本人打开原文）

**第 4 种（US 6,587,581 B1）**
- 2026-11-30 在 Google Patents 实时页面核对：权利要求 21（从属于 4）、44（从属于 27）的引语与原文逐字一致，两条分开引用。
- 权利要求 1、4、22、27、45 都没有给出比较步骤的判定阈值，「在阅读范围内未见」成立。
- “regarded as a defect” 在 Description of Related Art 中，属于已有技术，正文没有写进本发明，处理正确。
- “with the limited amount L of correction” 在说明书中可查到。

**第 23 种（四篇原文未写缺陷判定），pdftotext 全文检索：**
- Simard：9 页，各检索词均 0 次。
- Vural：56 页，threshold 2 次，其余 0 次。PDF 中可见 arXiv:1401.2529v3，题名为 A Study of Image Analysis with Tangent Distance。
- Lucas–Kanade：6 页，只有 detect 1 次，即 SSDA。
- Baker–Matthews：54 页，threshold 2 次，其余 0 次。首页印有 “To Appear in the International Journal of Computer Vision”。

以上与论文研究员报告的检索结果一致。

**第 43 种（Kovesi 1999，27 页）：** translat、registration、misalign 均为 0 次。defect 1 次，在参考文献题名中。

**10 处依原文改写，实时页面核对：**
- 第 9 种 US 7,499,583 B2：Comparator 段写明 3×3 邻域九次能量差比较，阈值按像素类型确定。
- 第 16 种 US 2005/0254698 A1：权利要求 1 的步骤 d、e 是比较和找出差异。
- 第 21 种 US 9,235,885 B2：权利要求 1，以及说明书 stage 571、572。
- 第 27 种 US 7,170,593 B2：“determined based on the largest image pixel of the differential image, or … an area that has failed in matching is a defect”。
- 第 29 种 US 11,270,430 B2：权利要求 1 写的是 “detecting defects on the difference image”。
- 第 30 种 US 9,786,057 B2：“compares a detection value detected by the TDI camera 19 with a threshold”。
- 第 71 种 Ehret 2019：§1.1 有 Bonferroni，§3 是 NFA 的估计。
- 第 46、47 种：页码与 literature-log 中 Huttenlocher 的阅读范围（850–851 加补读 852–854）一致。第 47 种去掉 B 后与正文一致，缺陷方向的 B 判断在第 48 种中。

**bib：** 三条 note 的改动只涉及阅读范围和版本说明，note 字段不进入 HTML。

**未核实：**
- 第 23 种：本人只做了文字层检索，没有对 Lucas–Kanade 逐页目视核对。
- 第 68 种：BY Theorem 1.3 本轮没有重新打开原文，内容与该定理的公认表述一致。
- 第 5 种：「日文称『斜方』」和「SEM」两处，本人没有对照日文同族。英文版说明书背景段提到电子显微镜，但摘要没有写 SEM。

## 四、意见

没有必须修复的项。

### 建议修改（下一版处理；本版按现状通过）

- **S1**：第 5 种总表原理栏和正文原理都写成「先做差和与和」，应为「先做差与和」。英文原文为 “subject to subtraction and addition”，“a sum image and a difference image”。
- **S2**：第 5 种检测逻辑写「局部摄动差分之后的判定未验证」，但摘要（在阅读范围内）有一句 “Regions differing in comparison results are detected as defects”。建议改为「摘要只写比较结果不同的区域判为缺陷，具体阈值在阅读范围内未见」。

### 仅供参考

- 第 4 种检测逻辑栏把阅读范围全句又写了一遍，使总表这一格过长。可以改成「在等级栏所列阅读范围内未见」，信息不会丢。
- 第 29 种「合成参照图」，原文是 computed reference image，即各 die 图像经可调滤波器卷积后的线性组合，可考虑改为「计算参照图」。

## 五、提交说明

本结论只针对 qmd sha256 `4c94609b…e6b4`、HTML `e8194a7c…efcc`（即 `8a39efe` 的内容）。按原样提交即可。如果提交前处理 S1、S2，改动后的文本需要再送我看一遍。
