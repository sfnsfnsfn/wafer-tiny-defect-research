# R-002 v7 审稿意见（审稿包 /workspace/r002-review-pack/v7，commit b0647fd，只核 v6 → v7 的差异）

结论：**通过**。v7 的 HTML 可以提交 main。

## 核对内容

1. **差异范围**：`git diff 8a39efe b0647fd` 中，qmd 只有 5 行替换，都在第 5 种，与包内 `diff-v6-v7.patch` 逐字一致。区间内的另外三个提交是 log 和归类文件（c3b65a1、d584c17、f604d93），不在 v7 审稿包里。`references.bib` 没有改动，包内副本与 b0647fd 中的 sha 一致（8fc0263c…d164）。包内 qmd 与 b0647fd 中的 qmd sha 一致（d35336c0…4304）。
2. **改动内容**：
   - 「差和」4 处（总表名称、小节标题、原理、适用场景）已按裁定改为「做差与和后作局部摄动差分」「先做差与和」，锚点 `sec-pos-diag-lppm` 不变，HTML 内锚点和链接各 2 处，都正常。
   - 总表和正文的检测逻辑改为「比较结果不同的区域判为缺陷 [@honda2007defect]；具体阈值在阅读范围（摘要、权利要求 1、说明书 FIG. 3–5 相关段落（Google Patents））内未见」。阅读范围与 bib note、第 5 种证据等级栏一致。「判定未验证」已删去。
3. **出处**：literature-log c3b65a1 的 P10-f 已收录摘要第 3 句、第 5 句、第 6 句原文。本人于 2026-11-30 打开 Google Patents US7181060B2 实时页面，摘要原文为 “The images are subject to subtraction and addition.” 和 “Regions differing in comparison results are detected as defects.”，逐字一致。全文检索 threshold 为 0 处，FIG. 3 段只写 “converted to binary values, and defects are extracted”，「具体阈值在阅读范围内未见」成立。
4. **重新渲染**：在 b0647fd 的干净 worktree 中重新 render，0 警告；生成的 HTML sha 为 14cf0dec…8effa，与包内一致。validate.sh PASS，blockedRequests 和 consoleErrors 均为空。
5. **用词检查**（qmd 与 HTML）：「记录」0 处；「差和与和」0 处；「平方差和」4 处，指 SSD，与 v6 相同；除去「平方差和」后「差和」为 0。

## 意见

无必须修复，无建议修改。

## 未核实

v6 → v7 之外的正文沿用 review-v6 的结论，这次没有重新通读。
