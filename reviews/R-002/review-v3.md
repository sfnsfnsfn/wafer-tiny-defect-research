# R-002 复审意见 v3

- 复审版本：research-workspace `aa2cafb`（相对 `b34270b`）
- 哈希已核：qmd 43d3c1f9…d20e、bib 1b8528f8…ab3d（未改）、HTML 1b69cdfd…1538，均与送审说明一致
- 独立 worktree 重新渲染 rc=0，日志无 WARNING；validate.sh PASS
- 复审日期：2026-11-30（UTC+8）

## 结论：通过

## 核对

- M6（第 324 行）：已改为「原文第 64 页指出，配准算法的偏差往往相当小，并以 §III-A 的实验为证」，与原句 “often quite small, as can be seen experimentally (Section III-A)” 的确定程度一致。通过。
- F4（第 193 行）：已删去「扫描件 OCR，逐字未核」，引句与「第 587 页右栏」不变。依据是 `48d6111` 的逐字摘录。
- 逐词 diff：qmd 只改了上述两处。同一区间内 literature-log 的改动是 `c8ea4dd` 的页码更正，不属于正式文档。

## 保留说明

Scharf–Friedlander、Simoncelli、Selesnick、Huttenlocher、Kybic 五处原文，审稿人依据 `b2d04ea`、`48d6111` 的逐字摘录核对，没有亲自打开这些 PDF。其余参考文献、原文抽查和数值复算见 review-v1、review-v2。

可提交 git 的版本：`aa2cafb` 中的 qmd（sha256 43d3c1f9…d20e）、bib（1b8528f8…ab3d），以及对应 HTML（1b69cdfd…1538）。
