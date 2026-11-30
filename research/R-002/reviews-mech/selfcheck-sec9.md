# R-002 调研总览按 GROUP_RULE 第 9 节重写：自查清单

- 检查时间：2026-11-30（Asia/Shanghai）
- 依据：research-workspace 分支 `GROUP_RULE.md` 第 8、9 节；第 8 节要求的第 1、4、5、6、7 节一并检查；第 10 节审稿必查项作者先自查
- 稿件：`research/R-002/drafts/r002-feasibility-overview.qmd`，sha256 `cee2524c2ca5396830258e3283aefb3e114e15fd8f36c3a2b835250782b3695b`
- HTML（构建产物，不入库，见审稿包）：sha256 `ce5484e16f0363cdc32660b95bbac72149fc0536d587cf68be363cdf1c656b9a`
- bib：`research/R-002/drafts/references.bib`，sha256 `52bb4051a9d6d178605edbe9869f04827933f29d220736390c327ac34b578913`
- 对照旧稿：`aa2cafb` 版 QMD
- 分类依据：`reviews-mech/sec9-classification-math.md` v4（`e9426a9`），加 Waffle 对 v4 第 8.4 节的五条裁定

## 第 9 节

| 条目 | 结果 | 说明 |
|---|---|---|
| 开篇统计写明 N、三类及数量 | 通过 | N = 77；有条件可用 54、未验证 9、不适用 14；54 + 9 + 14 = 77 |
| N、x、y、z 与总表行数、正文小节数一致 | 通过 | 总表 77 行，正文 77 个独立小节，三类计数 54 / 9 / 14（计数脚本严格模式 PASS） |
| 开篇后立即给出总表，全部 N 种在同一张表 | 通过 | 未验证、不适用各行都在表内 |
| 一行一种，编号从 1 连续 | 通过 | 1–77 连续 |
| 七列固定 | 通过 | 每行七列 |
| 表内不写「见某节」 | 通过 | 名称为指向正文小节的链接 |
| 变体分行；仅名称不同且结论相同的并写名称栏 | 通过 | BY Theorem 1.3、Desolneux 2000、Ehret 2019 已从 BH、NFA 两节拆出单列；完整形式 Chamfer / Hausdorff 作检测分数单列；Kybic 2008 并入 Kybic 自助法名称栏，不计数；BY Theorem 1.2 留在 BH 行 |
| 每种单独成节，四个固定小标题 | 通过 | 每节依次为原理、适用场景、检测逻辑、可行性与证据 |
| 不得把一种算法写在另一种算法节下 | 通过 | 原 BH 节中的 Theorem 1.3、原 NFA 节中的 Desolneux 与 Ehret 段落已原文移入各自小节 |
| 顺序：位置误差处理 → 不变特征 → 检测与阈值；类内按表号 | 通过 | 第 1–30、31–56、57–77 种；编号处理见下 |
| 无「方式 A」「方案 1」类称呼、无「另一种做法」 | 通过 | 脚本检索为 0 |
| 不保留旧结构、兼容字段 | 通过 | |
| 「待定」占位 | 通过 | 0 处 |

### 编号处理

v4 把新增 21 行追加编为第 57–77 种，并给出每行「正文建议放在现稿第 n 种之后」。第 9 节要求「一行一种……使用从 1 开始的连续编号，并与正文小节一一对应」「先写位置误差处理，再写不变特征，再写检测与阈值；同一类内按总表编号顺序排列」。新增行的建议位置分布在三类中间，若保留 v4 编号，正文顺序与表号顺序就不一致，或者三类顺序被打乱。因此按正文顺序重排了总表编号。新增各节一律放在 v4 建议的位置；同一位置有多行时按 v4 编号先后排列。分类文件中的「第 n 种」与本稿编号的对应如下：

| 本稿编号 | 分类文件编号 | 小节 id |
|---|---|---|
| 1 | 现稿第 1 种 | `sec-lcra` |
| 2 | 现稿第 2 种 | `sec-lppm` |
| 3 | 现稿第 3 种 | `sec-matsuyama` |
| 4 | v4 第 57 种（新增） | `sec-pos-bright-distort` |
| 5 | v4 第 58 种（新增） | `sec-pos-diag-lppm` |
| 6 | 现稿第 4 种 | `sec-kla-block` |
| 7 | v4 第 59 种（新增） | `sec-pos-levy` |
| 8 | v4 第 60 种（新增） | `sec-pos-specht` |
| 9 | v4 第 61 种（新增） | `sec-pos-3x3` |
| 10 | 现稿第 5 种 | `sec-shift-min` |
| 11 | 现稿第 6 种 | `sec-block-step` |
| 12 | 现稿第 7 种 | `sec-coshift` |
| 13 | 现稿第 8 种 | `sec-hiroi2004` |
| 14 | 现稿第 9 种 | `sec-reliable-channel` |
| 15 | 现稿第 10 种 | `sec-reliable-sensitivity` |
| 16 | v4 第 62 种（新增） | `sec-pos-coarse-interp` |
| 17 | 现稿第 11 种 | `sec-coshift-hole` |
| 18 | 现稿第 12 种 | `sec-coshift-exclude` |
| 19 | 现稿第 13 种 | `sec-patch-exclude-a1` |
| 20 | 现稿第 14 种 | `sec-patch-exclude-b2` |
| 21 | v4 第 63 种（新增） | `sec-pos-g-similar` |
| 22 | 现稿第 15 种 | `sec-coshift-linpred` |
| 23 | v4 第 64 种（新增） | `sec-pos-tangent-lk` |
| 24 | v4 第 65 种（新增） | `sec-pos-die-interp` |
| 25 | v4 第 66 种（新增） | `sec-pos-contour-ssd` |
| 26 | v4 第 67 种（新增） | `sec-pos-multistep` |
| 27 | v4 第 68 种（新增） | `sec-pos-self-ref` |
| 28 | v4 第 69 种（新增） | `sec-pos-multidie-recon` |
| 29 | v4 第 70 种（新增） | `sec-pos-multidie-lincomb` |
| 30 | v4 第 71 种（新增） | `sec-pos-mark-focus` |
| 31 | 现稿第 16 种 | `sec-inv-cwssim` |
| 32 | 现稿第 17 种 | `sec-inv-pyramid-coord` |
| 33 | 现稿第 18 种 | `sec-inv-pyramid-interp` |
| 34 | 现稿第 19 种 | `sec-inv-census` |
| 35 | 现稿第 20 种 | `sec-inv-mct` |
| 36 | 现稿第 21 种 | `sec-inv-mind` |
| 37 | 现稿第 22 种 | `sec-inv-ssd-coord` |
| 38 | 现稿第 23 种 | `sec-inv-ssd-match` |
| 39 | 现稿第 24 种 | `sec-inv-nlm-feature` |
| 40 | 现稿第 25 种 | `sec-inv-nlm-denoise` |
| 41 | 现稿第 26 种 | `sec-inv-scattering` |
| 42 | 现稿第 27 种 | `sec-inv-ngf` |
| 43 | 现稿第 28 种 | `sec-inv-pc` |
| 44 | 现稿第 29 种 | `sec-inv-fsim` |
| 45 | 现稿第 30 种 | `sec-inv-chamfer` |
| 46 | v4 第 72 种（新增） | `sec-inv-chamfer-score` |
| 47 | 现稿第 31 种 | `sec-inv-partial-pose` |
| 48 | 现稿第 32 种 | `sec-inv-partial-detect` |
| 49 | 现稿第 33 种 | `sec-inv-borgefors` |
| 50 | 现稿第 34 种 | `sec-inv-lbp` |
| 51 | 现稿第 35 种 | `sec-inv-dtcwt` |
| 52 | 现稿第 36 种 | `sec-inv-kingsbury` |
| 53 | 现稿第 37 种 | `sec-inv-ssc` |
| 54 | 现稿第 38 种 | `sec-inv-us7567702` |
| 55 | 现稿第 39 种 | `sec-inv-us9747518` |
| 56 | 现稿第 40 种 | `sec-inv-citing` |
| 57 | 现稿第 41 种 | `sec-vshift` |
| 58 | 现稿第 42 种 | `sec-kybic` |
| 59 | v4 第 73 种（新增） | `sec-acito` |
| 60 | v4 第 74 种（新增） | `sec-vongsy` |
| 61 | 现稿第 43 种 | `sec-detect-msd` |
| 62 | 现稿第 44 种 | `sec-detect-tangent` |
| 63 | 现稿第 45 种 | `sec-detect-envelope` |
| 64 | 现稿第 46 种 | `sec-detect-selfmorph` |
| 65 | 现稿第 47 种 | `sec-detect-sigma` |
| 66 | 现稿第 48 种 | `sec-detect-stratified` |
| 67 | 现稿第 49 种 | `sec-detect-bh` |
| 68 | v4 第 75 种（新增） | `sec-detect-by` |
| 69 | 现稿第 50 种 | `sec-detect-nfa` |
| 70 | v4 第 76 种（新增） | `sec-detect-desolneux` |
| 71 | v4 第 77 种（新增） | `sec-detect-ehret` |
| 72 | 现稿第 51 种 | `sec-detect-us11688055` |
| 73 | 现稿第 52 种 | `sec-detect-us10535131` |
| 74 | 现稿第 53 种 | `sec-detect-us20120155740` |
| 75 | 现稿第 54 种 | `sec-detect-kelly-ace` |
| 76 | 现稿第 55 种 | `sec-detect-dontcare` |
| 77 | 现稿第 56 种 | `sec-detect-range` |

## 第 1 节

| 条目 | 结果 | 说明 |
|---|---|---|
| 不编造文献、DOI、专利、数字 | 通过（按记录） | 新增行各栏只摘自 v4 第 8.2 节；记录为「无记录」的栏照写；新增引用键均为 bib 已有条目（论文研究员已核）；未引 Simard 等 1998、2000 两篇仅题录文献 |
| 未核实标「未验证」，只读摘要标「仅摘要」 | 通过 | 新增两行未验证（Acito 2012、Vongsy 2015）标「仅摘要」；旧稿标注原样保留 |
| 「约 20 DN」「1–4 px」不写成文献结论 | 通过 | |
| 先位置误差处理，再不变特征；亮度不变不读成平移不变 | 通过 | 新增行的适用场景栏把亮度与平移分开写 |

## 第 3 节

| 条目 | 结果 | 说明 |
|---|---|---|
| 证据等级与阅读范围如实 | 通过（按 v4 与裁定） | US 7,366,343 B2、US 12,525,425 B2 写「摘要加部分说明书」；Specht 写「说明书相关段落；再审 B1 的权利要求未读」；US 2005/0254698 A1 注明 2009 年放弃；WO 2021/074944 A1 注明 Google Patents 状态 Ceased |
| 第 57 种（配准不确定性传播）、第 62 种（平移的一阶干扰子空间） | 通过（按裁定） | 等级由 C 改 B，注明构造本身没有一手出处，仍归有条件；第 57 种等级栏不写记录行号与内部编号 |
| bib 只收至少读过摘要的条目 | 通过 | bib 只改了 `sakai2001image`（题名、阅读范围）并新增 `sakai2007image`（授权权利要求 1–13）；引用键 83 个，全部在 bib 中 |
| 引文与原文一致 | 未验证 | 只核对了与 v4、literature-log 的一致性，未打开原文 |

## 第 4 节

| 条目 | 结果 | 说明 |
|---|---|---|
| render 退出码 0、无警告 | 通过 | render.log 中 warn / error 0 处 |
| validate 静态检查与断网浏览器检查 | 通过 | static-check PASS；83 个引用键均有条目，无未解析引用；1366 px 与 390 px 无横向溢出；validate PASS |
| bib 可转换 | 通过 | `quarto pandoc references.bib -f bibtex -t csljson`，99 条 |
| 公式与代码块 | 通过 | display 公式 18 = 18 与旧稿完全一致（式 eq-nf 随 Desolneux 段原样移入新节）；代码块一致；「本文推断（未验证）」3 = 3 |
| 人工查看截图 | 部分 | 只看了总表截图 |

## 第 5 节

| 条目 | 结果 | 说明 |
|---|---|---|
| 中英文、中文与数字之间空格 | 通过（脚本） | 0 处 |
| 中文语境半角标点 | 通过（脚本） | 0 处 |
| 其余各条 | 未验证 | 未逐条人工检查 |

## 第 6 节

| 条目 | 结果 | 说明 |
|---|---|---|
| 不增加事实、不丢独立信息 | 通过（按对照） | 新增行只摘记录；第 46 种（完整形式 Chamfer / Hausdorff 作检测分数）的检测逻辑只保留记录原句「原文未讨论；本文判断：近边缘被容忍」，不从第 45 种补「未验证」；内部编号换成文献名：P7-a → US 4,579,455 A，P9-a → Matsuyama 等局部摄动匹配原文，P9-b → 本田等 2011 年 LPPM，P12-c → JP 2004-273850 A / JP 4056412 B2，P3-a/d/e/f → 所引四篇全文 |
| 确定程度不变 | 通过 | 第 57、62 种等级改动、Acito 与 Vongsy 归未验证，均为裁定，不是语言修改 |
| 其余语言审查 | 未验证 | 未通读全文 |

## 第 7 节

| 条目 | 结果 | 说明 |
|---|---|---|
| 不出现团队成员和用户姓名 | 通过（脚本） | 0 |
| 不用内部行话与内部编号 | 通过（rg） | 第 57 种证据等级栏已按 Waffle 裁定改为「B（一阶展开的机制推导）；构造本身没有一手出处」；全文检索 D1–D9、L+行号、R-001 / R-002、Pn-x、LB-x、对照表均为 0 |

## 第 10 节相关

- 第 9 节各项：见上，通过。
- 数学推导与数值示例：公式与示例表未改动；复算未做，未验证。
