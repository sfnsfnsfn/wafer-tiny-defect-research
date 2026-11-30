# R-002 原文摘录（复审对照）

- 版本：v0.2（2026-11-30，北京时间 UTC+8）
- 文件：`reviews/R-002/source-excerpts.md`

## 变更记录

- v0.2（2026-11-30）：按裁定，将按旧方案总表或旧正文行号做的定位一律改为 bib 键加原文页码（或式号、图号）；正文位置改用现行 QMD 小节标签。摘录原文和判断不改。
- v0.1（2026-11-30）：新增「Scharf–Friedlander 1994（算法工程师整理）」一节。

## Scharf–Friedlander 1994（算法工程师整理）

对照原文：L. L. Scharf and B. Friedlander, "Matched Subspace Detectors," *IEEE Transactions on Signal Processing*, vol. 42, no. 8, pp. 2146–2157, Aug. 1994. DOI `10.1109/78.301849`。正文参考文献键为 `scharf1994matched`。

所用文本为 IEEE Xplore PDF，期刊页 2146–2157，共 12 页。摘录按页面图面逐字照录，不只依赖文本抽取。向量、矩阵在原文中为粗斜体，这里用加粗表示；子空间用 ⟨ ⟩，与原文一致。

正文位置用现行稿 `research/R-002/drafts/r002-feasibility-overview.qmd` 的小节标签。原文位置用 bib 键 `scharf1994matched` 加原文页码、式号或图号。摘录所对照的正文版本为提交 `6a44709`（完整 `6a447090faeabc30b7450d499d8a2951d651d4c1`）；该提交已含审查意见 v1 的符号与措辞修改，与 Scharf 与 Friedlander 1994 年文有关的段落与送审稿 `34a9a83` 相同。

本节只核这一篇。Kraut 与 Scharf 1999 年文、Kraut 等 2001 年文是另外的文献，正文已分别标「仅摘要」或按那两篇的全文引用，不在本节对照。

判断用语：转写与原文一致 / 有差异 / 未核实。正文对晶圆场景的应用与外推，若不构成对原文的转写，另行说明，不记成「未核实」。本节所引公式和原句均已对照页面图面，没有需要标「未核实」的条目。

### 1. 总表中的方法一行（@sec-summary 第 61 种，@sec-detect-msd；`scharf1994matched`，无对应原文页码）

正文原句：

> 检测与阈值｜非自适应匹配子空间检测器｜有条件｜可作已知协方差结构下的检测框架，平移容忍不是它自带的性质｜@sec-detect-msd

判断：这是 @sec-detect-msd 的结论摘录，不是对某一条原文公式或原句的转写。机制判断见第 2–8 条。

### 2. 方法概述、GLRT、CFAR 与 UMP-invariant（@sec-detect-msd；`scharf1994matched` 第 2146 页摘要与 §I，第 2154–2155 页）

正文原句（@sec-detect-msd）：

> Scharf 与 Friedlander 的匹配子空间检测器（matched subspace detector，MSD）在已知信号子空间 ⟨H⟩、干扰子空间 ⟨S⟩ 和宽带噪声下做广义似然比检验（GLRT）：先把干扰子空间投影掉，再看剩余空间里落在信号子空间上的能量；噪声方差未知时，改用这部分能量与剩余能量之比，即 CFAR MSD。原文称它在相应变换群下是一致最大功效不变检验（UMP-invariant），这里的「不变」指该变换群，不是空间平移不变。

原文位置与摘录：

1. 第 2146 页，摘要：

   > In this paper we formulate a general class of problems for detecting subspace signals in subspace interference and broadband noise. We derive the generalized likelihood ratio (GLR) for each problem in the class. We then establish the invariances for the GLR and argue that these are the natural invariances for the problem. In each case, the GLR is a maximal invariant statistic, and the distribution of the maximal invariant statistic is monotone. This means that the GLR test (GLRT) is the uniformly most powerful invariant detector.

2. 第 2146 页，§I 右栏，在进入 §II 之前：

   > We then specialize our results for structured means in order to derive UMP-invariant GLRT detectors for matched subspace filtering in subspace interference. The GLRT produces an UMP-invariant detector, which is CFAR if the noise variance is unknown. As we shall find, the optimum detector may be interpreted as a null steering or interference rejecting processor followed by a matched subspace detector.

3. 第 2154 页 §VIII，式 (8.2)–(8.3) 之后的不变性说明，以及第 2155 页 Fig. 12 后的接句（变换群 \(T_4\)）：

   > The GLR \(L_2(\mathbf{y})\) is invariant to transformations \(T\in\mathcal{T}_4\) that rotate in ⟨G⟩ (or around ⟨G⟩⊥) and non-negatively scale \(\mathbf{y}\), as illustrated in Fig. 12.

   > The detector should be invariant to rotations in this space for the reasons given in Section VII, and it should be invariant to scalings that introduce unknown variances. These are the natural invariances for the problem.

判断：转写与原文一致。「先投影掉干扰、再看剩余空间里落在信号方向上的能量」对应「null steering or interference rejecting processor followed by a matched subspace detector」；噪声方差未知时的比统计量即 §VIII 的 \(L_2\)（及 \(L_2-1\)）。「不变」所指的是原文的变换群（对 \(L_2\) 为 \(\mathcal{T}_4\)：在 ⟨G⟩ 中旋转，并对 \(\mathbf{y}\) 作非负尺度变换），原文没有把这种不变性说成图像的空间平移不变。正文在此处的限定与原文相符。

### 3. 检测假设，式 (2.4)（@eq-msd-hyp，@sec-detect-msd；`scharf1994matched` 第 2147 页式 (2.4)）

正文写「原文式 (2.4)（第 2147 页）把检测问题写成」：

\[
H_0:\ \mathbf{y}\sim\mathcal{N}[\mathbf{S}\phi,\ \sigma^2 I]\qquad\text{vs}\qquad
H_1:\ \mathbf{y}\sim\mathcal{N}[\mu\mathbf{H}\theta+\mathbf{S}\phi,\ \sigma^2 I].
\]

原文位置：第 2147 页 §II，式 (2.4)。原句与原式：

> We shall assume that \(\mathbf{H}\), \(\mathbf{S}\), and \(\mathbf{R}_0\) are known, although we will offer some ways to relax this assumption in our conclusions. Without loss of generality, we assume that \(\mathbf{R}_0=\mathbf{I}\). Then the detection problem is a test of distributions:
>
> \(H_0:\mathbf{y}:\mathcal{N}[\mathbf{S}\boldsymbol{\phi},\sigma^2\mathbf{I}]\) vs \(H_1:\mathbf{y}:\mathcal{N}[\mu\mathbf{H}\boldsymbol{\theta}+\mathbf{S}\boldsymbol{\phi},\sigma^2\mathbf{I}]\).  (2.4)

判断：有差异（仅记法）。页码、式号和假设内容与原文一致。原文用冒号记法 \(\mathbf{y}:\mathcal{N}[\cdot]\)，正文用 \(\mathbf{y}\sim\mathcal{N}[\cdot]\)；数学含义相同。

### 4. 符号、投影与式 (4.3)、(4.4)、噪声估计的出处（@sec-detect-msd；`scharf1994matched` 式 (3.1) 第 2147 页，式 (3.4)–(3.6) 第 2148 页，式 (4.3)–(4.4) 第 2149 页，式 (7.2) 第 2153 页）

正文原句（分段核对）：

> 其中 \(\mathbf{y}\in\mathbb{R}^N\) 是观测向量；\(\mathbf{H}\)、\(\mathbf{S}\) 是已知的满秩矩阵，列分别张成信号子空间 ⟨H⟩ 和干扰子空间 ⟨S⟩，两者线性无关但不必正交；\(\theta\)、\(\phi\) 是信号与干扰在相应基下的坐标；噪声协方差为 \(\sigma^2 I\)。这里的 \(\mathbf{S}\) 是干扰子空间的基矩阵，不是 Sigma 图。记 \(P_S\) 为到 ⟨S⟩ 的正交投影、\(P_S^{\perp}=I-P_S\)，\(P_{HS}\) 为到 ⟨H⟩+⟨S⟩ 的正交投影、\(P_{HS}^{\perp}=I-P_{HS}\)（原文式 (3.1)、(3.4)–(3.6)，第 2148 页）。两种假设下噪声的极大似然估计为 \(\hat{\mathbf{n}}_1=P_{HS}^{\perp}\mathbf{y}\)、\(\hat{\mathbf{n}}_0=P_S^{\perp}\mathbf{y}\)（§VII，第 2153 页式 (7.1)–(7.3)）。\(\sigma^2\) 已知时，对数广义似然比为 \(L_1=\bigl(\lVert\hat{\mathbf{n}}_0\rVert^2-\lVert\hat{\mathbf{n}}_1\rVert^2\bigr)/\sigma^2\)（式 (4.3)，第 2149 页）；\(\sigma^2\) 未知时，改用式 (4.4)，其子空间形式即 CFAR 形式（§VIII，第 2154 页式 (8.2)）

原文位置与摘录：

1. 观测维数、子空间与线性无关，第 2146–2147 页 §II。第 2146 页把 \(N\) 个样本排成「the \(N\)-dimensional measurement vector \(\mathbf{y}\)」。第 2147 页式 (2.4) 之后：

   > The component \(\mu\mathbf{H}\boldsymbol{\theta}\) is an information-bearing signal that lies in the subspace ⟨H⟩, and the component \(\mathbf{S}\boldsymbol{\phi}\) is an interference that lies in the subspace ⟨S⟩. The noise \(\mathbf{n}=\mathbf{y}-\mu\mathbf{H}\boldsymbol{\theta}-\mathbf{S}\boldsymbol{\phi}=\mathbf{v}-\mathbf{S}\boldsymbol{\phi}:\mathcal{N}[\mathbf{0},\sigma^2\mathbf{I}]\) is additive white Gaussian noise. The subspaces ⟨H⟩ and ⟨S⟩ are *not* orthogonal (i.e. \(\mathbf{H}^{\mathrm{T}}\mathbf{S}\neq\mathbf{0}\)), but they are linearly independent, meaning that there is no element of ⟨H⟩ which can be written as a linear combination of vectors in ⟨S⟩. Linear independence is much weaker than orthogonality. We assume that \(\mathbf{H}\) and \(\mathbf{S}\) are each full-rank matrices, meaning that ⟨H⟩ and ⟨S⟩ are each full-rank subspaces.

   第 2147 页右栏 §III 开头还写：\(\boldsymbol{\theta}=(\theta_1\theta_2\cdots\theta_p)^{\mathrm{T}}\) 是 \(\mathbf{x}\) 在该基下的坐标；干扰 \(\mathbf{S}\boldsymbol{\phi}\) 落在 \(t\) 维子空间 ⟨S⟩。

2. 式 (3.1)，第 **2147** 页右栏文末（不是第 2148 页）：

   > Together, the columns of the concatenated matrix \((\mathbf{HS})\) span the \((p+t)\)-dimensional subspace ⟨HS⟩. […] The typical *orthogonal projection* of \(\mathbf{y}\in\mathbb{R}^N\) onto ⟨HS⟩ is denoted \(P_{HS}\mathbf{y}\), where \(P_{HS}\) is the projection
   >
   > \(P_{HS}=[\mathbf{H},\mathbf{S}]\bigl[[\mathbf{H},\mathbf{S}]^{\mathrm{T}}[\mathbf{H},\mathbf{S}]\bigr]^{-1}[\mathbf{H},\mathbf{S}]^{\mathrm{T}}\).  (3.1)

3. 式 (3.4)–(3.6)，第 2148 页右栏：

   > \(P_{\mathbf{S}}=\mathbf{S}(\mathbf{S}^{\mathrm{T}}\mathbf{S})^{-1}\mathbf{S}^{\mathrm{T}}\).  (3.4)
   >
   > The corresponding identity for \(P_{HS}^{\perp}\) is
   >
   > \(P_{HS}^{\perp}=I-P_{HS}=I-P_{S}-P_{S}^{\perp}P_{G}P_{S}^{\perp}=P_{S}^{\perp}P_{G}^{\perp}P_{S}^{\perp}=P_{S}^{\perp}(I-E_{HS})P_{S}^{\perp}\).  (3.6)

   \(P_{S}^{\perp}=I-P_{S}\) 是原文通篇使用的正交补记号，并出现在式 (3.6) 把 \(I-P_{HS}\) 展开为 \(I-P_{S}-\cdots\) 的写法中；正文把它单独写出，与原文用法一致。正文写的 ⟨H⟩+⟨S⟩ 即原文的 ⟨HS⟩。

4. 噪声的极大似然估计，第 2153 页 §VII。式 (7.1) 是把 \(\mu\) 并进 \(\boldsymbol{\theta}\) 后的假设，式 (7.2) 才是估计，式 (7.3) 是 \(L_1\)：

   > \(H_0:\mathbf{y}:\mathcal{N}[\mathbf{S}\boldsymbol{\phi},\sigma^2\mathbf{I}]\)
   > versus \(\mathbf{y}:\mathcal{N}[\mathbf{H}\boldsymbol{\theta}+\mathbf{S}\boldsymbol{\phi},\sigma^2\mathbf{I}]\),  \(\lVert\boldsymbol{\theta}\rVert_2^2>0\).  (7.1)
   >
   > For this problem, the MLE’s \(\hat{\mathbf{n}}_0\) and \(\hat{\mathbf{n}}_1\) are
   >
   > \(\hat{\mathbf{n}}_1=(I-P_{HS})\mathbf{y}=P_{HS}^{\perp}\mathbf{y}\)
   >
   > \(\hat{\mathbf{n}}_0=(I-P_{S})\mathbf{y}=P_{S}^{\perp}\mathbf{y}\).  (7.2)

   第 2154 页式 (8.1) 之后也写：「For this problem, the MLE’s are those of (7.2).」

5. 式 (4.3)、(4.4)，第 2149 页 §IV：

   > When \(\sigma^2\) is known, then there is no need to estimate \(\sigma^2\), and it will be convenient to replace the GLR by the *logarithmic GLR*
   >
   > \(L_1(\mathbf{y})=2\ln\hat{l}(\mathbf{y})=\dfrac{1}{\sigma^2}\bigl[\lVert\hat{\mathbf{n}}_0\rVert_2^2-\lVert\hat{\mathbf{n}}_1\rVert_2^2\bigr]\).  (4.3)
   >
   > When \(\sigma^2\) is unknown, then \(\hat{\sigma}_i^2=\dfrac{1}{N}\lVert\hat{\mathbf{n}}_i\rVert_2^2\). Then it will be convenient to replace the GLR by the \((N/2)\)-root GLR
   >
   > \(L_2(\mathbf{y})=\bigl(\hat{l}(\mathbf{y})\bigr)^{2/N}=\dfrac{\lVert\hat{\mathbf{n}}_0\rVert_2^2}{\lVert\hat{\mathbf{n}}_1\rVert_2^2}\).  (4.4)

判断：有差异，分三处，都不改变公式本身。

- 正文把式 (3.1)、(3.4)–(3.6) 一并写在「第 2148 页」。式 (3.4)–(3.6) 确在第 2148 页；式 (3.1) 在第 2147 页右栏文末。
- 正文把 \(\hat{\mathbf{n}}_1=P_{HS}^{\perp}\mathbf{y}\)、\(\hat{\mathbf{n}}_0=P_{S}^{\perp}\mathbf{y}\) 的出处写成「式 (7.1)–(7.3)」。这两式是式 (7.2)；式 (7.1) 是假设，式 (7.3) 是已知方差时的 \(L_1\)。
- 正文的 \(L_1\) 略去了原文的 \(2\ln\hat{l}(\mathbf{y})=\)，并把 \(\lVert\cdot\rVert_2^2\) 写成 \(\lVert\cdot\rVert^2\)。所写的差比 \(\sigma^2\) 与式 (4.3) 相等。

其余关于满秩、线性无关但不正交、投影定义、式 (4.4) 再转入 §VIII 的子空间形式，均与原文一致。正文注明此处的 \(\mathbf{S}\) 不是 Sigma 图，是为避免与任务符号混淆，不是原文语句。

### 5. CFAR 形式，式 (8.2)–(8.3)（@eq-msd-cfar，@sec-detect-msd；`scharf1994matched` 第 2154 页式 (8.2)–(8.3)）

正文公式：

\[
L_2(\mathbf{y})=\frac{\lVert\hat{\mathbf{n}}_0\rVert^2}{\lVert\hat{\mathbf{n}}_1\rVert^2}
=\frac{\mathbf{y}^{\mathsf T}P_S^{\perp}\mathbf{y}}{\mathbf{y}^{\mathsf T}P_{HS}^{\perp}\mathbf{y}},\qquad
L_2(\mathbf{y})-1=\frac{\mathbf{y}^{\mathsf T}\bigl(P_S^{\perp}-P_{HS}^{\perp}\bigr)\mathbf{y}}{\mathbf{y}^{\mathsf T}P_{HS}^{\perp}\mathbf{y}}.
\]

并写：「右式是原文式 (8.3) 的第一种写法，原文还给出两种等价形式。分子是消掉 ⟨S⟩ 之后落在信号方向上的能量，分母是剩余能量。\(L_2\) 对 \(\mathbf{y}\) 的正尺度变换不变。」

原文位置：第 2154 页 §VIII，式 (8.2)–(8.3)。原式：

> \(L_2(\mathbf{y})=\dfrac{\lVert\hat{\mathbf{n}}_0\rVert_2^2}{\lVert\hat{\mathbf{n}}_1\rVert_2^2}=\dfrac{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}\mathbf{y}}{\mathbf{y}^{\mathrm{T}}P_{HS}^{\perp}\mathbf{y}}=\dfrac{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}\mathbf{y}}{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}P_{G}^{\perp}P_{S}^{\perp}\mathbf{y}}\).  (8.2)
>
> It is natural to reference \(L_2(\mathbf{y})\) to unity, in which case the monotone function \(L_2(\mathbf{y})-1\) is
>
> \(L_2(\mathbf{y})-1=\dfrac{\mathbf{y}^{\mathrm{T}}(P_{S}^{\perp}-P_{HS}^{\perp})\mathbf{y}}{\mathbf{y}^{\mathrm{T}}P_{HS}^{\perp}\mathbf{y}}=\dfrac{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}P_{G}P_{S}^{\perp}\mathbf{y}}{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}P_{G}^{\perp}P_{S}^{\perp}\mathbf{y}}=\dfrac{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}E_{HS}P_{S}^{\perp}\mathbf{y}}{\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}(I-E_{HS})P_{S}^{\perp}\mathbf{y}}\).  (8.3)
>
> (We have used the identities of (3.6) and (3.7).) In what follows we shall call \(L_2(\mathbf{y})-1\) simply \(L_2(\mathbf{y})\).

尺度不变的原句见第 2 条所引第 2154–2155 页：「non-negatively scale \(\mathbf{y}\)」，以及「invariant to scalings that introduce unknown variances」。能量解释可对照第 2153 页式 (7.3) 后：

> The identical quadratic forms \(\mathbf{y}^{\mathrm{T}}P_{S}^{\perp}P_{G}P_{S}^{\perp}\mathbf{y}\) and \(\mathbf{y}^{\mathrm{T}}P_{G}\mathbf{y}\) are generalized energy detectors. Recall that \(\mathbf{G}=P_{S}^{\perp}\mathbf{H}\).

以及第 2148 页对 ⟨G⟩ 的定义：⟨G⟩=⟨\(P_{S}^{\perp}H\)⟩，「the part of ⟨H⟩ which is unaccounted for by the subspace ⟨S⟩」。

判断：转写与原文一致，有两处措辞或略写，不影响等式。

- 正文的 \(L_2\) 是式 (8.2) 的前两段，未写出第三段（含 \(P_{G}^{\perp}\) 的形式）；\(L_2-1\) 确是式 (8.3) 的第一种写法，后面还有两种等价形式，与正文所说相符。范数仍略去下标 2。
- 「落在信号方向上的能量」是转述：原文更精确的对象是消掉 ⟨S⟩ 之后落在 ⟨G⟩=⟨\(P_{S}^{\perp}H\)⟩ 上的能量，不是未经投影的 ⟨H⟩。
- 「正尺度变换」对应原文 「non-negatively scale \(\mathbf{y}\)」。尺度为零时 \(L_2\) 无定义，两种说法在可定义的范围内一致。

### 6. 增益、偏置、平移和只用 \(I\)、\(G\)、\(S\)（@sec-detect-msd；`scharf1994matched` 尺度见第 2154–2155 页，偏置见第 2147 页 Example 1）

正文原句：

> 亮度方面，CFAR MSD 对整体尺度不变，因此对全局增益不变；偏置只有把常数向量放进干扰子空间时才被吸收。平移方面，MSD 本身不是平移不变的，只有把平移或其线性近似写进 ⟨S⟩ 时，才对落在 ⟨S⟩ 里的那部分位移不变（见 @sec-detect-tangent）。只用 \(I\)、\(G\)、\(S\) 可以成立：把局部窗里的 \(I-G\) 当作观测，\(S\) 当作已知的（通常是对角的）噪声标准差，子空间由 \(G\) 构造，不需要多张 Die 图或训练样本。单独使用时它对 1–3 px（极端 4 px）残余错位没有吸收机制，锐利边缘上会直接留下错位残差。
>
> 结论为有条件：可作已知协方差结构下的检测与阈值框架，平移容忍不是它自带的性质。证据等级：尺度不变与干扰子空间为 A（Scharf 与 Friedlander 1994 年文全文）；晶圆边缘上的错位残差为 B。

原文位置与摘录：

- 尺度 / 增益：见第 2 条、第 5 条所引第 2154–2155 页 \(\mathcal{T}_4\) 下的非负尺度不变，以及第 2146 页「which is CFAR if the noise variance is unknown」。
- 偏置，第 2147 页 §II，Example 1：

  > Example 1—Detection in Unknown Bias: When there is an unknown bias added to a measurement, then we may say \(\mathbf{y}=\mu\mathbf{x}+\mathbf{v}\) where \(\mathbf{v}:\mathcal{N}[b\mathbf{1},\sigma^2\mathbf{I}]\). The bias is \(b\mathbf{1}=(b\,b\cdots b)^{\mathrm{T}}\) with \(b\) unknown. In this case, the interference subspace ⟨S⟩ is the rank-1 subspace ⟨1⟩.

- 原文讨论的不变性是对指定变换群（旋转、非负尺度，以及在正交补中加入分量等），不是图像平面上的平移。全文没有把空间平移列为 MSD 的固有不变性。

判断：尺度不变与干扰子空间的写法与原文一致（正文自标为 A，可从上述原句直接读出）。「偏置只有把常数向量放进干扰子空间时才被吸收」与 Example 1 的机制相符。把图像平移（或其线性近似）写入 ⟨S⟩、以及只用 \(I\)、\(G\)、\(S\) 的构造、晶圆边缘错位残差，都不是原文中的现成命题；正文已把后一项标为 B，并把平移构造转到下一小节。这些应用句不是对原文的转写，不记「未核实」。

### 7. 平移的一阶干扰子空间（@sec-detect-tangent；`scharf1994matched`，原文无此图像构造）

正文写：这一构造「是从 MSD 原文和 Tangent Distance / Lucas–Kanade 一类一阶模型外推出来的，构造本身未验证」；「本文没有找到把这一构造作为晶圆或光学缺陷检测方案写出的一手论文」。

原文：Scharf 与 Friedlander 1994 年文给出一般的干扰子空间 ⟨S⟩，并在 Example 1、Example 2 中举例未知偏置和正弦干扰，没有把图像平移或其导数张成的子空间写成检测方案。

判断：正文没有把该构造写成原文转写，并已标明未验证。与原文相符的是：若将某一分量写入 ⟨S⟩，GLRT 会先把它投影掉（见第 2 条所引「null steering or interference rejecting processor」）。构造本身不在本文对照范围内。

### 8. 「只有一张 \(S\) 时的 CFAR」（@sec-detect-msd；`scharf1994matched` 第 2146、2149、2156 页）

正文原句（与本篇有关的部分）：

> 本文没有另找到 CFAR 的一手出处，判断沿用 @sec-detect-msd 和 @sec-detect-exc。文献中的 CFAR 指对噪声尺度不变的检测器，不是空间平移不变。噪声尺度已知或可从 \(S\) 读出时，非自适应 MSD / GLRT 可以只用 \(I\)、\(G\)、\(S\) 成立；[…]

原文位置：

- 第 2146 页 §I：「The GLRT produces an UMP-invariant detector, which is CFAR if the noise variance is unknown.」
- 第 2149 页 §IV，式 (4.5) 之后：

  > When the distribution of \(L(\mathbf{y})\) is known under \(H_0\), then the threshold \(\eta\) may be set to give a desired constant false alarm rate (CFAR) \(P_{\mathrm{FA}}\).

- 第 2156 页结论段：

  > The GLRT is easy to derive, and sometimes its distribution can be determined. In these cases, a detection threshold may be set to achieve a constant false alarm rate (CFAR).

判断：转写与原文一致。原文的 CFAR 是恒虚警率，依托未知噪声水平下统计量对尺度的不变性（见 \(L_2\) 的 \(\mathcal{T}_4\)），不是空间平移不变。正文这一区分与原文相符。把给定的 Sigma 图当作已知尺度、从而只用各一张 \(I\)、\(G\)、\(S\)，是任务条件下的用法，不是原文命题。

### 9. 「已按原文逐符号转写」（@sec-limits；无对应原文页码）

正文原句：

> 匹配子空间检测器的公式、BH 程序的完整规则和 Grosjean 与 Moisan 式 (14) 已按原文逐符号转写。

判断：这是对转写工作的说明，不是对 Scharf 与 Friedlander 1994 年文某一句的引用。公式对照见第 3–5 条；其中式 (3.1) 的页码和式 (7.1)–(7.3) 的指称范围有差异，公式本身一致。BH 与 Grosjean 与 Moisan 式 (14) 不在本节。

### 小结

| 正文位置 | 原文位置 | 判断 |
| :--- | :--- | :--- |
| @sec-summary 第 61 种 / @sec-detect-msd；`scharf1994matched`（无对应原文页码） | 无对应原句，是小节结论 | 非转写 |
| @sec-detect-msd；`scharf1994matched` 第 2146 页摘要与 §I，第 2154–2155 页 \(\mathcal{T}_4\) | 第 2146 页摘要与 §I；第 2154–2155 页 \(\mathcal{T}_4\) | 转写与原文一致 |
| @eq-msd-hyp，@sec-detect-msd；`scharf1994matched` 第 2147 页式 (2.4) | 第 2147 页式 (2.4) | 有差异（仅记法：\(\sim\) 对原文的冒号） |
| @sec-detect-msd；`scharf1994matched` 式 (3.1) 第 2147 页，式 (3.4)–(3.6) 第 2148 页，式 (4.3)–(4.4) 第 2149 页，式 (7.2) 第 2153 页 | 式 (3.1) 在第 2147 页；式 (3.4)–(3.6) 在第 2148 页；式 (4.3)–(4.4) 在第 2149 页；MLE 为第 2153 页式 (7.2) | 有差异：式 (3.1) 被写成第 2148 页；MLE 被写成式 (7.1)–(7.3)；\(L_1\) 略去 \(2\ln\hat{l}(\mathbf{y})\) 和范数下标。公式本身一致 |
| @eq-msd-cfar，@sec-detect-msd；`scharf1994matched` 第 2154 页式 (8.2)–(8.3) | 第 2154 页式 (8.2)–(8.3)，不变性见第 2154–2155 页 | 转写与原文一致（略写范数下标；「信号方向」对应 ⟨G⟩；「正尺度」对应 non-negatively scale） |
| @sec-detect-msd；`scharf1994matched` 尺度见第 2154–2155 页，偏置见第 2147 页 Example 1 | 尺度见上；偏置见第 2147 页 Example 1 | 尺度与干扰子空间与原文一致；平移写入 ⟨S⟩、只用三张图、边缘残差是应用推理，正文已标 B 或转到下节 |
| @sec-detect-tangent；`scharf1994matched`（原文无此图像构造） | 原文无此图像构造 | 正文已标明外推、未验证，不是转写 |
| @sec-detect-msd；`scharf1994matched` 第 2146、2149、2156 页 | 第 2146、2149、2156 页 | 转写与原文一致 |
| @sec-limits（无对应原文页码） | 工作说明 | 非转写 |

没有「未核实」的条目：上表各条所引原句和原式均已对照该 PDF 的页面图面。

## Simoncelli / Selesnick / Huttenlocher / Kybic（论文研究员整理）

本小节版本：v0.1（2026-11-30，北京时间 UTC+8）。只整理独立审稿专家未对照原文的四处。摘录所对照的正文版本为 `8b33877`（与 `6a44709` 相同：四处正文原句与 `6a44709` 逐行一致，`8b33877` 只改了 @sec-detect-msd 中投影与出处句，不在本节范围内）。完整提交号分别为 `8b33877fc7730aafe77a3aeb9bbf06f2deafde9f`、`6a447090faeabc30b7450d499d8a2951d651d4c1`。正文位置用现行稿小节标签，原文位置用 bib 键加原文页码、式号或图号。

摘录均来自本次打开的原文，英文原句逐字照录；省略处用 […] 。判断用语：转写与原文一致 / 有差异 / 未核实。正文对晶圆场景的应用与外推，若不构成对原文的转写，另行说明，不记成「未核实」。本节所引原句、原式和图注均已对照页面图面，没有需要标「未核实」的条目。不改草稿、bib、literature-log，也不改本文件中「Scharf–Friedlander 1994（算法工程师整理）」一节及文件头。

### 1. Simoncelli 1992 年文的引文（@sec-inv-pyramid-coord；`simoncelli1992shiftable` 第 587 页右栏）

bib key：`simoncelli1992shiftable`。

正文原句（@sec-inv-pyramid-coord 摘录）：

> 1992 年文第 588 页写道（扫描件 OCR，逐字未核）：「We cannot literally expect translation invariance in a system based on convolution and subsampling: translation of the input signal cannot produce simple translations of the transform coefficients, unless the translation is a multiple of each of the subsampling factors in the system.」 原文随后说能得到的只是较弱的性质：输入平移时，子带内的信息留在该子带内，充要条件是 Nyquist 准则。

@sec-inv-pyramid-coord 证据等级处再次写「Simoncelli 等第 588 页」。

原文出处：E. P. Simoncelli, W. T. Freeman, E. H. Adelson, and D. J. Heeger, “Shiftable Multiscale Transforms,” *IEEE Transactions on Information Theory*, vol. 38, no. 2, pp. 587–607, Mar. 1992, DOI `10.1109/18.119725`。本次打开的是仓库中的 IEEE 扫描件 `research/R-002/sources/simoncelli1992-shiftable.pdf`（21 页，无文字层）。第 1 页页眉为 587，第 2 页页眉为 588。引文在**第 587 页右栏**，第 I 节 Introduction，紧接对 Fig. 1 平移例子的讨论之后。

原文英文原句（第 587 页右栏，逐字照录）：

> We cannot literally expect translation invariance in a system based on convolution and subsampling: translation of the input signal cannot produce simple translations of the transform coefficients, unless the translation is a multiple of each of the subsampling factors in the system. It is, however, possible to achieve a weaker form of translation invariance in the sense that all the information represented within a subband remains in that subband as the input signal is translated. A necessary and sufficient condition for this is just the Nyquist criterion. Since critically sampled subband transforms (such as wavelet transforms) typically violate the Nyquist criterion, the information moves from one band to another under translation.

出处对照：

- 正文写法：@sec-inv-pyramid-coord 均作「第 588 页」。
- 原文实际位置：上述引句及随后关于 weaker form / Nyquist criterion 的三句，均在第 587 页右栏。第 588 页左栏是 Fig. 1（Effect of translation on the wavelet representation）及续写讨论，右栏转入第 II 节 Background；该页没有上述引句。

判断：**有差异。** 所引英文第一句与原文逐字一致；「随后较弱性质 / 信息留在该子带 / 充要条件是 Nyquist 准则」与紧随其后的三句一致。差异只在页码：正文写第 588 页，原文在第 587 页右栏。正文已自注「扫描件 OCR，逐字未核」；本次按页眉核对后，句文无误，页码应改为 587。

### 2. Selesnick 等 2005 年文的 Fig. 2（@sec-inv-dtcwt；`selesnick2005dual` 第 125 页 Fig. 2，第 144 页）

bib key：`selesnick2005dual`。

正文原句（@sec-inv-dtcwt 摘录）：

> 原文 Fig. 2 用两个相距 4 个样本的一维冲激，在固定尺度上，双树变换系数幅度的能量为 0.12365 与 0.12377，实小波变换为 0.046226 与 0.084775。这说明的是能量对平移不敏感，不是同一坐标上的系数不变：[…] 原文第 144 页说近似平移不变可以量化，但所用度量出自 Kingsbury 2001 年文，该文仅题录，这一定量结论为 C。

@sec-inv-dtcwt 把 Fig. 2 列为 A 级证据。

原文出处：I. W. Selesnick, R. G. Baraniuk, and N. C. Kingsbury, “The Dual-Tree Complex Wavelet Transform,” *IEEE Signal Processing Magazine*, vol. 22, no. 6, pp. 123–151, Nov. 2005, DOI `10.1109/MSP.2005.1550194`。本次打开的是仓库中的 PDF `research/R-002/sources/selesnick2005-dtcwt.pdf`（29 页，页脚印作 123–151）。Fig. 2 在第 125 页（标作 [FIG2]）；近似平移不变可量化的论述在第 144 页。

原文摘录：

第 125 页 [FIG2] 图注（逐字照录）：

> [FIG2] The wavelet coefficients of a signal x(n) are very sensitive to translations of the signal. For two impulse signals x(n) = δ(n − 60) and x(n) = δ(n − 64) (a), we plot the wavelet coefficients d(j, n) at a fixed scale j (b) and (c). (b) shows the real coefficients computed using the conventional real discrete wavelet transform (DWT, with Daubechies length-14 filters). (c) shows the magnitude of the complex coefficients computed using the dual-tree complex discrete wavelet transform (CWT with length-14 filters from [58]). For the dual-tree CWT the total energy at scale j is nearly constant, in contrast to the real DWT.

同一图中坐标轴上方印出的能量标注（逐字照录）：左列 `d(0,n), Real DWT, Energy = 0.046226` 与 `|d(0,n)|, Complex WT, Energy = 0.12365`；右列 `d(0,n), Real DWT, Energy = 0.084775` 与 `|d(0,n)|, Complex WT, Energy = 0.12377`。两个冲激位于 n = 60 与 n = 64，相距 4 个样本。

第 144 页关于量化的原句（逐字照录）：

> The near shift-invariance of the dual-tree CWT can be quantified. The measure of shift dependence defined in (5) of [57] is based on the ratio of the energy of the aliased components of the transfer function through a given subband to the energy of the unaliased components.

文末参考文献 [57]（逐字照录）：

> [57] N.G. Kingsbury, “Complex wavelets for shift invariant analysis and filtering of signals,” Appl. Comput. Harmon. Anal., vol. 10, no. 3, pp. 234–253, May 2001.

判断：**转写与原文一致。** 四个能量数字、两个冲激相距 4 个样本、固定尺度，以及「双树在该尺度上总能量近乎不变、实小波则否」，均与 Fig. 2 及图注相符。正文据此说明「这是能量对平移不敏感，不是同一坐标上的系数不变」，与图注强调 translations 会改变系数、但 dual-tree CWT 的 total energy at scale j is nearly constant 相符，没有把 Fig. 2 说成同坐标系数不变。第 144 页「可以量化」及度量出自 Kingsbury 2001（即 [57]）也与原文一致。图号（Fig. 2）和页码（第 144 页）与原文一致。

### 3. Huttenlocher 等 1993 年文的式 (5)（@sec-inv-partial-pose；`huttenlocher1993comparing` 第 853 页式 (4)、(5)）

bib key：`huttenlocher1993comparing`。

正文原句（@sec-inv-partial-pose 摘录）：

> 部分 / 秩 Hausdorff（Huttenlocher 等 §III，第 852–854 页，扫描件）：原文动机是遮挡或部分可见。记 \(A\) 为图像点集，\(B\) 为模型点集，\(q=|B|\)。有向部分距离（第 853 页式 (4)）为 \(h_K(B,A)=K^{\mathrm{th}}_{b\in B}\min_{a\in A}\lVert a-b\rVert\)，[…] 实际按分数 \(0\le f_1\le 1\) 取 \(K=\lfloor f_1 q\rfloor\)，[…] 双向部分距离为第 853 页式 (5)：\(H_{LK}(A,B)=\max\bigl(h_L(A,B),\ h_K(B,A)\bigr)\) […] 原文写明它一般不满足度量的全部性质，只在 \(A\)、\(B\) 中大小分别为 \(L\)、\(K\) 的子集之间成立。[…] 原文第 853 页写明该距离「automatically selects the \(K\) “best matching” points of \(B\)」[…]

@sec-inv-partial-pose 证据等级写「部分 / 秩定义、式 (5) 与自动选出 \(K\) 个最佳匹配点 A（第 852–854 页）」。

原文出处：D. P. Huttenlocher, G. A. Klanderman, and W. J. Rucklidge, “Comparing Images Using the Hausdorff Distance,” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, vol. 15, no. 9, pp. 850–863, Sept. 1993, DOI `10.1109/34.232073`。本次打开的是仓库中的 IEEE 扫描件 `research/R-002/sources/huttenlocher1993-hausdorff.pdf`（14 页，无文字层）。式 (4)、式 (5) 及 “best matching” 定义句均在第 853 页左栏，§III.A。

原文摘录（第 853 页左栏，逐字照录；公式按原图转写）：

第 852 页右栏末，第 III 节标题与动机：

> III. COMPARING PORTIONS OF SHAPES
>
> In many machine vision and pattern recognition applications, it is important to be able to identify instances of a model that are only partly visible (either due to occlusion or to failure of the sensing device to detect the entire object). Thus, we wish to extend the definition of the Hausdorff distance to allow for the comparison of portions of two shapes.

第 853 页左栏，有向部分距离，式 (4)：

> Thus, a natural definition of “distance” for \(K\) of the \(q\) model points (\(1 \le K \le q\)) is given by taking the \(K\)th ranked point of \(B\) (rather than the largest ranked one)
>
> \(h_K(B, A)=K^{th}_{b\in B}\min_{a\in A}\|a-b\|\),  (4)
>
> where \(K^{th}_{b\in B}\) denotes the \(K\)th ranked value in the set of distances (one corresponding to each element of \(B\)), that is, […] The \(K\)th ranked such value \(d\) tells us that \(K\) of the model points \(B\) are each within a distance \(d\) of some image point (and when \(K=q\), all the points are considered, and the value is simply the directed Hausdorff distance \(h(B, A)\)). This definition of the distance has the nice property that it automatically selects the \(K\) “best matching” points of \(B\) because it identifies the subset of the model of size \(K\) that minimizes the directed Hausdorff distance.

分数与下取整（紧随其后）：

> In general, in order to compute the partial directed “distance” \(h_K(B, A)\), we specify some fraction \(0\le f_1\le 1\) of the points of \(B\) that are to be considered. […] The \(K\)th ranked such value, which is given by (4), then gives the partial “distance,” where \(K=\lfloor f_1 q\rfloor\).

双向部分距离，式 (5)，及度量性质：

> The partial bidirectional Hausdorff “distance” is now naturally defined as
>
> \(H_{LK}(A, B)=\max(h_L(A, B), h_K(B, A))\).  (5)
>
> This function clearly does not obey metric properties; however, it does obey weaker conditions that provide for intuitively reasonable behavior. These conditions are, in effect, that metric properties are obeyed between given subsets of \(A\) and \(B\) (of size \(L\) and \(K\), respectively).

原文在本节开头把 \(B\) 称作 model set、\(A\) 称作 image set，与正文「\(A\) 为图像点集，\(B\) 为模型点集」一致。原文 “automatically selects” 为斜体。

出处对照：

- 正文写法：式 (4)、式 (5) 和 “best matching” 原句标「第 853 页」；把 §III 写成「第 852–854 页」。
- 原文实际位置：式 (4)、式 (5)、“best matching” 原句和度量性质句均在第 853 页左栏，与正文一致。§III 标题 “III. COMPARING PORTIONS OF SHAPES” 及遮挡 / 部分可见的动机在第 852 页右栏末。§III 终于第 853 页右栏；该栏末已开始第 IV 节 “THE MINIMUM HAUSDORFF DISTANCE FOR GRID POINTS”，第 854 页属于第 IV 节（栅格距离变换，式 (6)、(7)），不是部分距离的定义页。

判断：**式 (4)、式 (5) 及所引原句与原文一致；节的页码范围有差异。** 公式符号、下标顺序 \(H_{LK}\)（中间无逗号）、\(K=\lfloor f_1 q\rfloor\)，以及 “best matching” 原句、度量性质只在大小为 \(L\)、\(K\) 的子集之间成立，均与第 853 页原图一致。差异只在：正文把 §III 写成「第 852–854 页」，原文 §III 为第 852 页右栏末至第 853 页，第 854 页已是第 IV 节。正文把「推到 1–4 px 缺陷上的被吞」标为 B、未验证，并写明原文例子是遮挡、没有缺陷实验，那是应用外推，不是转写。

### 4. Kybic 2010 年文的引述（@sec-kybic、@sec-detect-sigma；`kybic2010bootstrap` 第 64 页引言，第 65 页式 (5)–(7)，第 71 页 §III-D）

bib key：`kybic2010bootstrap`。

正文原句（摘录）：

@sec-kybic（引言与无偏前提）：

> 原文引言写明：「只能估计所返回变换的变差，不能估计偏差。」位移均方 \(\varepsilon^2=\operatorname{tr} C_{\hat\theta}\) 等于几何均方误差，前提是估计量无偏。

@sec-kybic（窗口大小与推论）：

> 原文还指出，\(9\times 9\) 窗口的结果很噪，\(41\times 41\) 窗口空间分辨率下降，因此把局部 \(C_\delta\) 精细到 1–4 px 缺陷尺度，与可用窗口大小是矛盾的，宜按块估计 [@kybic2010bootstrap]。

@sec-kybic（偏差的实验观察）：

> 原文实验写过偏差在其实验中均可忽略，那是原文实验观察，不能当作本任务锐利边缘、1–3 px 错位上偏差可忽略的保证。

@sec-detect-sigma：

> 按已核对的 Kybic 2010 年文结论，不能把块级、只含方差的 \(C^{\mathrm{boot}}\) 直接当作逐点 \(C_\delta\) 代入 [@kybic2010bootstrap]。

原文出处：J. Kybic, “Bootstrap Resampling for Image Registration Uncertainty Estimation Without Ground Truth,” *IEEE Transactions on Image Processing*, vol. 19, no. 1, pp. 64–73, Jan. 2010, DOI `10.1109/TIP.2009.2030955`。本次打开的是 CTU 授权的 IEEE Xplore PDF（10 页，页眉为该刊卷期，页脚作 “Authorized licensed use limited to: CZECH TECHNICAL UNIVERSITY. Downloaded on December 22, 2009 at 07:47 from IEEE Xplore.”）。引言局限在第 64 页；式 (5)–(7) 及无偏前提在第 65 页 §I-B；窗口大小在第 71 页 §III-D。

原文摘录：

第 64 页，引言（只靠两张图、无真值，以及两条局限）：

> This paper presents a general method to estimate the uncertainty of area based (or pixel based, as opposed to landmark or feature based) image registration algorithms on a particular pair of images. […] The key feature of our approach is that the uncertainty is estimated from the input images only, under very weak assumptions about the registration problem—no ground truth and no explicit model for the transformation, the noise, or the images is needed.
>
> There are two main limitations. (i) Only the variability of the returned transformation can be estimated, not the bias. Fortunately, the bias of image registration algorithms is often quite small, as can be seen experimentally (Section III-A).

第 65 页 §I-B，式 (5)–(7) 与无偏前提（公式按原图转写）：

> In particular, we shall evaluate the covariance matrix
>
> \(\mathbf{C}_{\hat{\theta}}=\mathrm{E}\bigl[(\hat{\theta}-\bar{\theta})(\hat{\theta}-\bar{\theta})^{T}\bigr]\) with \(\bar{\theta}=\mathrm{E}[\hat{\theta}]\)  (5)
>
> and a mean displacement variance
>
> \(\varepsilon^{2}=\mathrm{E}\bigl[\operatorname{mean}_{\mathbf{x}\in\Omega}\|T_{\hat{\theta}}(\mathbf{x})-T_{\bar{\theta}}(\mathbf{x})\|^{2}\bigr].\)  (6)
>
> For \(T(\mathbf{x})=\mathbf{x}+\boldsymbol{\theta}\), the expression simplifies to
>
> \(\varepsilon^{2}=\operatorname{tr}\mathbf{C}_{\hat{\theta}}.\)  (7)
>
> The mean displacement variance \(\varepsilon^{2}\) is equal to the mean squared geometric error (MSE) provided that the estimator (4) is unbiased, \(\bar{\theta}=\theta^{*}\).

第 71 页 §III-D（窗口大小；逐字照录）：

> Window size is an important parameter: for too small windows the results are noisy [results with \(9\times 9\) window are shown in Fig. 5(c)], for large windows the spatial resolution is decreased [\(41\times 41\) window in Fig. 5(d)].

判断：**所引原句与原文一致；有一处推论外延需标明，不是出处错误。** 「只能估计所返回变换的变差，不能估计偏差」对应第 64 页原句 (i)，用「变差」对译 variability，意思一致。\(\varepsilon^{2}=\operatorname{tr} C_{\hat\theta}\) 等于几何均方误差须以估计量无偏为前提，与第 65 页式 (7) 后的原句一致（原文无偏条件写为 \(\bar{\theta}=\theta^{*}\)）。\(9\times 9\) 窗口结果很噪、\(41\times 41\) 窗口空间分辨率下降，与第 71 页原句一致。「偏差在其实验中均可忽略」对应第 64 页 “often quite small, as can be seen experimentally (Section III-A)”，正文已标明这是原文实验观察。@sec-kybic 中「因此把局部 \(C_\delta\) 精细到 1–4 px 缺陷尺度，与可用窗口大小是矛盾的，宜按块估计」，以及 @sec-detect-sigma 中「不能把块级、只含方差的 \(C^{\mathrm{boot}}\) 直接当作逐点 \(C_\delta\) 代入」，是正文据此作出的推论；原文只讨论窗口过小则 “the results are noisy”、过大则 “the spatial resolution is decreased”，并写 bootstrap 能标出 a range of usable window sizes，**没有出现「1–4 px」或「宜按块估计」这两句。** @sec-kybic 对方法的概述（对窗口像素有放回地重采样并重复配准、用样本协方差作为 \(C^{\mathrm{boot}}\)）与原文 §II-A 的做法相符，不是对某一句的逐字转写。

### 小结（本小节）

| 正文位置 | 原文位置 | 判断 |
| :--- | :--- | :--- |
| @sec-inv-pyramid-coord；`simoncelli1992shiftable` 第 587 页右栏（正文写第 588 页） | 第 587 页右栏（正文写第 588 页） | 有差异：句文一致，页码应为 587 |
| @sec-inv-dtcwt；`selesnick2005dual` 第 125 页 Fig. 2，第 144 页 | 第 125 页 Fig. 2；第 144 页；[57] 为 Kingsbury 2001 | 转写与原文一致 |
| @sec-inv-partial-pose；`huttenlocher1993comparing` 第 853 页式 (4)、(5) | 式 (4)、(5) 在第 853 页左栏；§III 始于第 852 页右栏末、终于第 853 页；第 854 页已是第 IV 节 | 式 (4)、(5) 与所引原句一致；§III 写成「第 852–854 页」范围略宽 |
| @sec-kybic、@sec-detect-sigma；`kybic2010bootstrap` 第 64 页引言，第 65 页式 (5)–(7)，第 71 页 §III-D | 第 64 页引言；第 65 页式 (5)–(7)；第 71 页 §III-D | 所引原句一致；「1–4 px / 宜按块估计」和「不能当作逐点 \(C_\delta\)」是正文推论，不是原句 |

没有「未核实」的条目：上表各条所引原句、原式和图注均已对照本次打开的 PDF 页面图面。
