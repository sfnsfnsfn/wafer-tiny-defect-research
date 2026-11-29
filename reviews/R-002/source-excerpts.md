# R-002 原文摘录（复审对照）

- 版本：v0.1（2026-11-30，北京时间 UTC+8）
- 文件：`reviews/R-002/source-excerpts.md`

## 变更记录

- v0.1（2026-11-30）：新增「Scharf–Friedlander 1994（算法工程师整理）」一节。

## Scharf–Friedlander 1994（算法工程师整理）

对照原文：L. L. Scharf and B. Friedlander, "Matched Subspace Detectors," *IEEE Transactions on Signal Processing*, vol. 42, no. 8, pp. 2146–2157, Aug. 1994. DOI `10.1109/78.301849`。正文参考文献键为 `scharf1994matched`。

所用文本为 IEEE Xplore PDF，期刊页 2146–2157，共 12 页。摘录按页面图面逐字照录，不只依赖文本抽取。向量、矩阵在原文中为粗斜体，这里用加粗表示；子空间用 ⟨ ⟩，与原文一致。

正文行号依据 `research/R-002/drafts/r002-feasibility-overview.qmd` 在提交 `6a44709`（完整 `6a447090faeabc30b7450d499d8a2951d651d4c1`）中的文本。该提交已含审查意见 v1 的符号与措辞修改；与 Scharf 与 Friedlander 1994 年文有关的段落，行号与送审稿 `34a9a83` 相同。

本节只核这一篇。Kraut 与 Scharf 1999 年文、Kraut 等 2001 年文是另外的文献，正文已分别标「仅摘要」或按那两篇的全文引用，不在本节对照。

判断用语：转写与原文一致 / 有差异 / 未核实。正文对晶圆场景的应用与外推，若不构成对原文的转写，另行说明，不记成「未核实」。本节所引公式和原句均已对照页面图面，没有需要标「未核实」的条目。

### 1. 方案总表中的方法一行（第 35 行）

正文原句：

> 检测与阈值｜非自适应匹配子空间检测器｜有条件｜可作已知协方差结构下的检测框架，平移容忍不是它自带的性质｜@sec-detect-msd

判断：这是 @sec-detect-msd 的结论摘录，不是对某一条原文公式或原句的转写。机制判断见第 2–8 条。

### 2. 方法概述、GLRT、CFAR 与 UMP-invariant（第 347 行）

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

### 3. 检测假设，式 (2.4)（第 349–354 行，{#eq-msd-hyp}）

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

### 4. 符号、投影与式 (4.3)、(4.4)、噪声估计的出处（第 356 行）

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

### 5. CFAR 形式，式 (8.2)–(8.3)（第 358–364 行，{#eq-msd-cfar}）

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

### 6. 增益、偏置、平移和只用 \(I\)、\(G\)、\(S\)（第 366–368 行）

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

### 7. 平移的一阶干扰子空间（第 370–383 行，@sec-detect-tangent）

正文写：这一构造「是从 MSD 原文和 Tangent Distance / Lucas–Kanade 一类一阶模型外推出来的，构造本身未验证」；「本文没有找到把这一构造作为晶圆或光学缺陷检测方案写出的一手论文」。

原文：Scharf 与 Friedlander 1994 年文给出一般的干扰子空间 ⟨S⟩，并在 Example 1、Example 2 中举例未知偏置和正弦干扰，没有把图像平移或其导数张成的子空间写成检测方案。

判断：正文没有把该构造写成原文转写，并已标明未验证。与原文相符的是：若将某一分量写入 ⟨S⟩，GLRT 会先把它投影掉（见第 2 条所引「null steering or interference rejecting processor」）。构造本身不在本文对照范围内。

### 8. 「只有一张 \(S\) 时的 CFAR」（第 450–452 行，@sec-detect-cfar）

正文原句（与本篇有关的部分）：

> 本文没有另找到 CFAR 的一手出处，判断沿用 @sec-detect-msd 和 @sec-detect-exc。文献中的 CFAR 指对噪声尺度不变的检测器，不是空间平移不变。噪声尺度已知或可从 \(S\) 读出时，非自适应 MSD / GLRT 可以只用 \(I\)、\(G\)、\(S\) 成立；[…]

原文位置：

- 第 2146 页 §I：「The GLRT produces an UMP-invariant detector, which is CFAR if the noise variance is unknown.」
- 第 2149 页 §IV，式 (4.5) 之后：

  > When the distribution of \(L(\mathbf{y})\) is known under \(H_0\), then the threshold \(\eta\) may be set to give a desired constant false alarm rate (CFAR) \(P_{\mathrm{FA}}\).

- 第 2156 页结论段：

  > The GLRT is easy to derive, and sometimes its distribution can be determined. In these cases, a detection threshold may be set to achieve a constant false alarm rate (CFAR).

判断：转写与原文一致。原文的 CFAR 是恒虚警率，依托未知噪声水平下统计量对尺度的不变性（见 \(L_2\) 的 \(\mathcal{T}_4\)），不是空间平移不变。正文这一区分与原文相符。把给定的 Sigma 图当作已知尺度、从而只用各一张 \(I\)、\(G\)、\(S\)，是任务条件下的用法，不是原文命题。

### 9. 「已按原文逐符号转写」（第 612 行）

正文原句：

> 匹配子空间检测器的公式、BH 程序的完整规则和 Grosjean 与 Moisan 式 (14) 已按原文逐符号转写。

判断：这是对转写工作的说明，不是对 Scharf 与 Friedlander 1994 年文某一句的引用。公式对照见第 3–5 条；其中式 (3.1) 的页码和式 (7.1)–(7.3) 的指称范围有差异，公式本身一致。BH 与 Grosjean 与 Moisan 式 (14) 不在本节。

### 小结

| 正文位置（`6a44709`） | 原文位置 | 判断 |
| :--- | :--- | :--- |
| 第 35 行，方案总表 | 无对应原句，是小节结论 | 非转写 |
| 第 347 行，GLRT / CFAR / UMP-invariant | 第 2146 页摘要与 §I；第 2154–2155 页 \(\mathcal{T}_4\) | 转写与原文一致 |
| 第 349–354 行，式 (2.4) | 第 2147 页式 (2.4) | 有差异（仅记法：\(\sim\) 对原文的冒号） |
| 第 356 行，投影与 \(L_1\)、\(L_2\) 出处 | 式 (3.1) 在第 2147 页；式 (3.4)–(3.6) 在第 2148 页；式 (4.3)–(4.4) 在第 2149 页；MLE 为第 2153 页式 (7.2) | 有差异：式 (3.1) 被写成第 2148 页；MLE 被写成式 (7.1)–(7.3)；\(L_1\) 略去 \(2\ln\hat{l}(\mathbf{y})\) 和范数下标。公式本身一致 |
| 第 358–364 行，式 (8.2)–(8.3) | 第 2154 页式 (8.2)–(8.3)，不变性见第 2154–2155 页 | 转写与原文一致（略写范数下标；「信号方向」对应 ⟨G⟩；「正尺度」对应 non-negatively scale） |
| 第 366–368 行，增益 / 偏置 / 平移 | 尺度见上；偏置见第 2147 页 Example 1 | 尺度与干扰子空间与原文一致；平移写入 ⟨S⟩、只用三张图、边缘残差是应用推理，正文已标 B 或转到下节 |
| 第 370–383 行，一阶干扰子空间 | 原文无此图像构造 | 正文已标明外推、未验证，不是转写 |
| 第 450–452 行，CFAR 含义 | 第 2146、2149、2156 页 | 转写与原文一致 |
| 第 612 行 | 工作说明 | 非转写 |

没有「未核实」的条目：上表各条所引原句和原式均已对照该 PDF 的页面图面。
