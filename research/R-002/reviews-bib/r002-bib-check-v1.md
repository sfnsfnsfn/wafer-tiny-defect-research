# R-002 参考文献核对清单 v1

核对人：论文研究员。核对日期：2026-11-30（Asia/Shanghai，UTC+8）。只出清单，不改正文、不改 bib。已按 GROUP_RULE 第 1、3、5、6 节自查。

## 1. 核对对象与范围

- 实际使用的 bib 文件：`research/R-002/drafts/references.bib`（由 `research/R-002/drafts/_quarto.yml` 的 `bibliography: references.bib` 指定）。仓库里没有 `docs/R-002/` 目录；技术文档工程师所说「docs/R-002 已同步」对应的 git 对象就是上述 drafts 目录。
- 本清单依据的 bib 提交：`49611be`（`49611becd146e805ba78e63b63fd4df1b4a50d55`），共 **97** 条。该提交按 literature-log v0.16（`6119256`）补全了 `sugihara2006us20060222233`、`samsung2012us20120155740` 的题名、发明人、受让人与链接；并更新了 note（含已放弃、无授权）。相对 `9ac7907`（同样是 97 条），**其余 95 条字段没有改动**。更早的 `d38456f` 为 93 条，`9ac7907` 新增 4 条专利。
- 对照的 literature-log：本清单写定时的工作区已纳入 I1-g 页码核定（单独提交，见第 7 节），全文 3066 行。引用的早期表行（如 P5-d、I5-c）行号在 `6119256` 之后只因该核定向下平移了 2 行。
- 核对三项：（1）阅读范围至少到摘要，并与 log 一致；仅题录不得入 bib。（2）DOI 或专利号实际可打开。（3）年、卷、期、页、会议/版本与 log 已核版本及 Crossref 或 Google Patents 页一致。申请号、公开号、授权号不混用。
- 方法：DOI 先查 doi.org 与 Crossref API；落地页若为 HTTP 500，再试对应 HTTPS。专利号在 Google Patents 打开（日本号去掉连字符，例如 `JP2001357382A`）。403、超时、反爬不把标识判错，只记「未能打开，原因…」。未核到的写「未找到」或「未核实」，不编造。

## 2. 必须修复

无。97 条均达到摘要或更深的阅读范围，且与 log 一致。未见把仅题录条目写入 bib，也未见年、卷、期或版本张冠李戴，未见专利号与 DOI 打不开（标识本身 404）的情况。

## 3. 建议修改

**1. `portilla2000parametric`（I1-g，Portilla & Simoncelli 2000）。** pages 字段目前为空。note 写「页码 Crossref 为 49--70，重印本首页印作 49--71，log 分列未取舍，故 pages 留空」。I1-g 页码已于 2026-11-30 核定：**期刊著录用 49–70**（依据与提交号见第 7 节）。建议 `pages = {49--70}`，并改 note：删去「未取舍」，改为注明重印本页眉作 49–71、不采用为期刊著录。已读段落中的「第 54–56 页」是重印本页眉，不要改成期刊页码。

**2. `kerr2013corresponding`（P9-f，Kerr & Fischer 2013，WHISPERS）。** pages 字段为空。Crossref `page` 为 `1-4`（DOI `10.1109/WHISPERS.2013.8080722`，doi.org 302，HTTPS 落地 202）。log 第 495 行仅摘要，未写页码。建议补 `pages = {1--4}`。

**3. `acito2012residual`（P5-d，Acito 等 2012）。** `pages = {111705}` 写的是文章号。Crossref `page` 为 `1-11`（DOI `10.1117/1.OE.51.11.111705`）。log 第 211 行已并列「111705」与「Crossref 的 page 字段为 1–11」。note 已说明文章号。建议 pages 改为 `1--11`，文章号放到 `eid` 或保留在 note，以免 CSL 把 111705 排成起止页。

**4. `modersitzki2007intensity`（I5-b，Modersitzki & Haber 2007）。** 年、卷、期、页与 Crossref 一致：*Methods of Information in Medicine* 46(3) 292–299，DOI `10.1160/ME9046`（Crossref 写作 `10.1160/me9046`，同一标识；作者序已按 Crossref）。doi.org 返回 302，但随后落地 `https://www.thieme-connect.de/DOI/DOI?10.1160/ME9046` 为 HTTP 404；另试常见摘要 URL，仍为 404。Crossref 记录存在，**不把 DOI 判为错误**。建议在 note 补一句：doi.org 可解析，Thieme 落地页本次 404，全文页未能打开。字段本身不必改。

## 4. 仅供参考

**1. `wang2005translation`（I1-a）。** `volume = {II}`，Crossref `volume` 为 `2`（DOI `10.1109/ICASSP.2005.1415469`，页 573–576 一致）。ICASSP 分册常用罗马数字，与卷 2 是同一分册，不是字段冲突。若希望与 Crossref 完全一致，可改为 `2`。

**2. `sugihara2026pattern`（LB-c，US 12,525,425 B2）。** `year = {2026}`，`date = {2026-01-13}`。今日为 2026-11-30，该授权日已过；Google Patents 页面已打开（HTTP 200）。不是把公开年误写成未来年。

**3. DOI 大小写。** 若干 IEEE / Wiley 条目的 DOI 与 Crossref 返回的小写形式不完全一致（例如 `10.1109/ICASSP.2005.1415469` 与 `10.1109/icassp.2005.1415469`）。doi.org 对这 50 个 DOI 一律返回 302，不判标识错误，不逐条展开。

**4. 两条新专利 bib note 中的 log 行号。** `sugihara2006us20060222233`、`samsung2012us20120155740` 的 note 写「log v0.16 第 2883--2889 行 / 第 2893--2899 行」，这是相对 `6119256`（当时 3064 行）的行号，当时正确。I1-g 页码核定在其前插入 2 行后，对应段落现为第 2885–2891 行与第 2895–2901 行。不是字段错误。

## 5. 补核的 4 条专利（`9ac7907` 新增，其中 2 条字段在 `49611be` 补齐）

四条专利号均在 Google Patents 打开，本次均为 HTTP 200。题名、公开/授权日、链接与页面一致。不改 log。

**`woodfill2009data`（I2-g，US 7,567,702 B2）。** 题名 Data processing system and method；授权日 2009-07-28；申请 US11/187,613（2005-07-21）。发明人页作全名（John Iselin Woodfill 等），bib 用首字母缩写，与稿中其他条目体例一致。holder 为 Vulcan Patents LLC；页面另列 Current Assignee 为 Intel Corp，note 已写明。阅读范围（摘要与权利要求 1–10）与 log 一致。未见须改字段。

**`zhao2017automatic`（IP-e，US 9,747,518 B2）。** 题名 Automatic calibration sample selection for die-to-database photomask inspection；授权日 2017-08-29；申请 US14/703,546。发明人页作 Feng Zhao、Gang Pan，bib 用首字母。holder 为 KLA Corp，与页面一致。阅读范围与 log 一致。未见须改字段。

**`sugihara2006us20060222233`（US 2006/0222233 A1）。** 打开 `https://patents.google.com/patent/US20060222233A1/en`（200）。题名 Pattern defect inspection method and apparatus using image correction technique；发明人 Shinji Sugihara、Junji Oaki；公开日 2006-10-05；申请号 US11/386,744（2006-03-23）；受让人 Advanced Mask Inspection Technology Inc。与 `49611be` 的 bib 及 log v0.16（现第 2883 行起的著录补记；发明人与受让人亦见第 2863–2864 行）一致。页面含 Abandoned / STCB，与 note 及 `7e97ad2`（无授权、申请已放弃）一致。阅读范围为公开文本说明书与权利要求 1–12（全文），符合入 bib 条件。未见须改字段。

**`samsung2012us20120155740`（US 2012/0155740 A1）。** 打开 `https://patents.google.com/patent/US20120155740A1/en`（200）。题名 Method of detecting defect in pattern and apparatus for performing the same；发明人 Yong-min Cho、Jin-Seo CHOI、Dong-ryul Lee（「CHOI」大写与该页 Inventor 栏及 log 第 2896 行原样一致）；公开日 2012-06-21；申请号 US13/290,240（2011-11-07）；受让人 Samsung Electronics Co Ltd。与 `49611be` 的 bib 及 log v0.16 一致。页面含 Abandoned / STCB，与 note「已放弃的公开申请，未列美国授权件」一致。阅读范围为摘要与权利要求 1（全文未读），符合入 bib 条件。未见须改字段。

## 6. 阅读范围与多版本

以下仅题录条目正确地**没有**进入 bib：I9-a（Kingsbury 2001，log 第 2374、2508 行）、I7-b（Borgefors 1988，第 2341、2557 行）、I5-a（Haber & Modersitzki 2006 MICCAI，第 2294 行，卷号 LNCS 4191 在 Crossref 中仍为未验证）、I5-d（Tzimiropoulos 等 2010，第 2297 行）。I5-c 亦尚未入 bib，见第 8 节建议。

`froba2004face`（I2-f）log 写明已读到 DOI/IEEE 条目上的摘要、未取得全文，bib note 作「仅摘要」，符合第 3 节「至少摘要」的入册标准，不是仅题录误入。

多版本未混用：`matsuyama1988precise` 为 P11-a 的 1988 年 IAPR 会议全文；`matsuyama1990precise` 为 P9-a 的 1990 年英文期刊仅摘要，1989 年日文原版只写在 note 里。`honda2011model` 为 P9-b 的 2011 年日文全文（卷期页 131(9) 1633–1641，与 Crossref 一致）；英文版 P10-c（DOI `10.1002/ecj.11390`）在 note 中标明仅题录，没有另立条目或把英文版页码写进日文条。

## 7. I1-g 页码结论（已单独提交，不写入本文件的提交）

**期刊著录页码定为 49–70，不采用 49–71。** 已写入 literature-log 第 2537 行，并在第 2650 行补核第 3 条说明。提交号见推送后的 I1-g 单独 commit（本清单写定时工作区为 `915350a`，以实际推送号为准）。

依据（2026-11-30）：

- Crossref `page` 为 49-70（DOI `10.1023/a:1026553619983`）。
- OpenAlex biblio `last_page` 为 70。
- 同卷同期下一篇 Schrater & Kersten, “How Optimal Depth Cue Integration Depends on the Task”（DOI `10.1023/a:1026557704054`）的 Crossref / OpenAlex 起始页为 71，与 49–70 衔接；若取 49–71，会与下一篇重叠。
- 作者重印本（A4，23 页，`https://www.cns.nyu.edu/pub/eero/portilla99-reprint.pdf`，仓库中有副本 `research/R-002/sources/portilla2000-texture.pdf`）首页页眉印作 49–71，末页印作 71。这是重印本的印法，不采用为期刊著录。
- Springer 出版社页面本次未能打开（返回 Client Challenge，不是 404），故不以出版社 HTML 页码为据。
- 已读段落「第 54–56 页」及 Fig. 1、Fig. 2 仍按重印本页眉引用，不改。

## 8. 建议入 bib（NGF 的 A 级全文出处 = I5-c）

NGF 机制依据的 A 级全文是 **I5-c**，不是 I5-a（仅题录）或 I5-b（仅摘要，已在 bib 为 `modersitzki2007intensity`）。log 第 2296 行原先写明：公式与实验只依据作者公开 PDF，出版项（会议名、卷期页、DOI）当时 Crossref 未核到，标未验证。本次已核到出版项，与已读 PDF 的内容版本没有冲突（PDF 无印会议页码，页数为 5 页，与 350–354 相符）。**建议写入 bib，请技术文档工程师登录；本人不改 bib。**

核到的著录（不编造未出现的字段）：

- 作者：Haber, E. and Modersitzki, J.（PDF 与 Crossref 均为 Haber 在前；与 I5-b 的 Crossref 作者序相反）。
- 题名：Crossref / OpenAlex 作 “Beyond Mutual Information: A Simple and Robust Alternative”。作者 PDF 题名中 “a simple and robust alternative” 为小写，建议题名按 Crossref，可在 note 注明 PDF 写法。
- 文献类型：论文集章节（Crossref `type` = book-chapter）。
- `booktitle`：Bildverarbeitung für die Medizin 2005。
- `series`：Informatik aktuell（Crossref `container-title` 同时列出丛书名与书名）。
- `pages`：350--354（Crossref `page`、OpenAlex biblio）。
- `year`：2005。依据：书名含 2005；OpenAlex `publication_year` 2005、`publication_date` 2005-10-21。**Crossref `issued` 日期字段为空**，年份不是从该字段读到的。
- `doi`：`10.1007/3-540-26431-0_72`（Crossref 记录存在）。
- `isbn`：3540250522（Crossref 印刷 ISBN）。
- `publisher`：Springer-Verlag（地点 Berlin/Heidelberg）。
- 已读文本：作者公开 PDF，5 页，`https://www.mic.uni-luebeck.de/fileadmin/mic/publications/2005/2005-BVM-HM.pdf`（本次 HTTP 200）。该 PDF 没有 350–354 的印刷页眉。
- DOI 打开情况：doi.org 对 `10.1007/3-540-26431-0_72` 返回 302，先转到 `http://link.springer.com/10.1007/3-540-26431-0_72`，HTTP 为 500；`https://link.springer.com/chapter/10.1007/3-540-26431-0_72` 返回 200，但内容为反爬（Client Challenge），不是 404。出版项以 Crossref / OpenAlex 为准，出版社全文页标「未能打开」。

建议条目（仅供登录，不是已写入的 bib）：

```bibtex
@inproceedings{haber2005beyond,
  author = {Haber, E. and Modersitzki, J.},
  title = {{Beyond Mutual Information: A Simple and Robust Alternative}},
  booktitle = {Bildverarbeitung f{\"u}r die Medizin 2005},
  series = {Informatik aktuell},
  pages = {350--354},
  year = {2005},
  publisher = {Springer-Verlag},
  address = {Berlin/Heidelberg},
  doi = {10.1007/3-540-26431-0_72},
  isbn = {3540250522},
  note = {log I5-c；机制依据为作者公开 PDF（5 页，L{\"u}beck MIC：https://www.mic.uni-luebeck.de/fileadmin/mic/publications/2005/2005-BVM-HM.pdf）；出版项按 Crossref / OpenAlex 核到（页码 350--354 与 PDF 页数相符）；Crossref issued 日期字段为空，年份取书名与 OpenAlex publication\_year 2005（publication\_date 2005-10-21）；doi.org 302 后 Springer HTTP 落地为 500，HTTPS 章节页曾被反爬拦截，不是 404}
}
```

键名仅建议，技术文档工程师可按稿中体例调整。

## 9. 未能核 / 未能打开（标识本身不判错）

- 50 个带 DOI 的条目：doi.org 全部 302，Crossref API 全部返回记录。
- 落地页未能打开或未到可阅读正文：Wiley 2 条（`mallat2012group` DOI `10.1002/cpa.21413`，`matsuyama1990precise` DOI `10.1002/scj.4690210910`）HTTPS 403；OUP 1 条（`benjamini1995controlling` DOI `10.1111/j.2517-6161.1995.tb02031.x`）403；SIAM 1 条（`vural2014analysis` DOI `10.1137/140974559`）403；Thieme 1 条见第 3 节第 4 条（404）。
- IEEE 类条目：doi.org 302 后 `http://ieeexplore.ieee.org/...` 常为 500，改用 `https://ieeexplore.ieee.org/document/...` 后为 202，视为可打开，不是 404。
- Springer 若干章节：类似，HTTP 500 后 HTTPS 返回 200 或反爬页。I1-g、I5-c 的 Springer 出版社页为 Client Challenge，见第 7、8 节。
- SPIE 2 条：doi.org 302 后 HTTPS 301，未再跟到最终 200，不把 DOI 判错。
- 41 条专利：Google Patents 在去掉日本号连字符后全部 HTTP 200。第 5 节 4 条已对照页面题名与日期。
- 未再核、也不作为本清单缺口：US 2006/0222233 A1 的授权关系已由算法工程师在 `7e97ad2` 写成「无授权、申请已放弃」，本次只确认公开文本页与 bib note 一致，不重复查授权。

## 10. 统计

| 项目 | 数量 |
| --- | --- |
| bib 条目（`49611be`） | 97 |
| 必须修复 | 0 |
| 建议修改 | 4（`portilla2000parametric`，`kerr2013corresponding`，`acito2012residual`，`modersitzki2007intensity`） |
| 仅供参考（单独条目） | 2（`wang2005translation`，`sugihara2026pattern`） |
| 其余无单独条目问题 | 91（DOI 大小写与 bib note 行号平移只作总述，不按条扣减） |
| 建议新入 bib | 1（I5-c / NGF，尚未写入） |

未能打开的出版社落地页、I1-g / I5-c 的 Springer 反爬页，以及 Crossref `issued` 为空而改用书名与 OpenAlex 的年份，均见上文，不另计为条目错误。
