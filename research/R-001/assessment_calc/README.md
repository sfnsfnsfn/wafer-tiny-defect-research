# assessment_calc：R-001 S3 计算脚本

**【合成示意】这里的图像数据全部由 `synth.py` 合成，不是实测数据，不构成验证结论。** 解析计算（`calc_00_theory.py` 第 1–7 节）不依赖图像数据；第 8 节是 iid 高斯假设下的 Monte Carlo。

| 文件 | 内容 | 输出 |
|---|---|---|
| `calc_00_theory.py` | patch 稀释表、Bonferroni 门限、锚点原参数权重与判据门槛、Ehret NFA 门限、BH 等效门限、Grosjean 式 (14) 门限、ε 与噪声挂钩时的等价误报、MAD(M) 估计偏差 | `calc_00_theory.out.txt` |
| `synth.py` | 48×48 合成场景（竖线 + 横条 + 平坦区，5 die 中值 G，MAD×1.4826 S，I 平移 δ px，缺陷 +20 DN） | — |
| `routes_impl.py` | 六条路线的示意实现（只用于算例，不是交付代码）。v1.2 给路线 2 加了参数 `sd_mode`：`neighbor`（默认，复现 v1.1）、`tested`（v1.2 采用，被测像素处）、`composite`（对照）。v1.1 原文件备份为 `routes_impl.py.bak_v1.1` | — |
| `calc_01_synthetic.py` | σ∈{2,4,6}、δ∈{0,1,2,3}、3 个位置、1 px/2×2，每格 30 次试验（原参数锚点 5 次），三种 S 模式 | `calc_01_synthetic.out.txt`、`calc_01_synthetic.json` |
| `calc_02_trace.py` | 每条路线一个像素的逐步数值（seed 20261129，σ=2、δ=2） | `calc_02_trace.out.txt` |
| `calc_02b_final_thresholds.py`（v1.4 签后） | 在 calc_02 的同一场景、同一统计量上，路线 2 改用最终门限 t_A=5.573、路线 3 改用 q_B=chi2inv(1−(α/2)/N,k)（k=9 时 51.77），逐项列出 v1.1 门限与最终门限下的判定及变化；另给出最终分支 A（tested、QF、单侧）与分支 B 在同一批像素上的判定。calc_02 原脚本与原输出不变 | `calc_02b_final_thresholds.out.txt` |
| `calc_03_summary.py` | 从 json 抽取 assessment.md 用的紧凑表 | `calc_03_summary.out.txt` |
| `calc_04_v12.py`（v1.2） | MF-5 的 Σw²（双线性 / Keys 三次，解析加 Monte Carlo）；8-bit 量化下 P(S=0) 与不同下限、池化的纯噪声误报；D1 并行分支门限；MF-2 有效检验数示例；MF-1 三种分母取法的 trace；路线 2 三种分母与分支 A / B / A∪B 的合成统计（与 calc_01 同种子） | `calc_04_v12.out.txt` |
| `calc_05_s_floor.py`（v1.2） | S² 池化尺寸 n 与纯噪声尾部概率（M=5，连续值与 8-bit） | `calc_05_s_floor.out.txt` |
| `calc_06_v12_summary.py`（v1.2） | 从 calc_04 输出抽取 assessment v1.2 表 C5-3 | `calc_06_v12_summary.out.txt` |
| `calc_07_mf6.py`（v1.3） | MF-6：分支 A 单侧门限 t± = Φc⁻¹(α/(8N±))（N=1e7，α=1、0.1，含部分可观察与合并预算对照）；纯噪声 Monte Carlo 核对单侧上界；v1.3 单侧（v1.2 QF 幅度 + 符号门）与 v1.2 双侧 √A 的合成对照（pool3，80 幅，新种子 7000+）；C6.2 v1.3 饱和规则算例（G=150、+120 DN、I 截到 255 等，示意数字）；IR-8 的 M=5 中值精确方差与 c_M。复用 `synth.py`、`routes_impl.py`，不修改它们 | `calc_07_mf6.out.txt` |
| `calc_08_mf7_tolg.py`（v1.4） | MF-7：H⁺、H⁻ 同时 < k_sat 的 σ_d 条件（8/10/12-bit，α=1、0.1）与分支 A 两侧都不检验的 9 种组合穷举（14a/14b）；SN-4：零假设近饱和合成示意（μ=200→280 斜坡，M=5，σ=3，8-bit 截顶，pool3，t=3），tol_G=0/3/6 分带超限率，按 impl_review v1.2 §W4 的设定独立重写（种子 20261201）。v1.4 另把 `calc_07_mf6.py` 第 4 节最后一例标签改为“超限”（IR-10），复跑后只有该行不同；改前脚本备份为 `calc_07_mf6.py.bak_v1.3` | `calc_08_mf7_tolg.out.txt` |

复现（Python 3，numpy 2.5.5，scipy 1.18.1；8 核约 4 分钟）：

```
python3 calc_00_theory.py
python3 calc_01_synthetic.py 30
python3 calc_03_summary.py
python3 calc_02_trace.py
python3 calc_02b_final_thresholds.py   # v1.4 签后，约 2 秒
python3 calc_04_v12.py 30      # v1.2，8 核约 5 分钟
python3 calc_05_s_floor.py     # v1.2，约 1 分钟
python3 calc_06_v12_summary.py # v1.2
python3 calc_07_mf6.py         # v1.3，单核约 15 秒；不重跑 calc_00–calc_06
python3 calc_08_mf7_tolg.py     # v1.4，约 11 秒
```

**示意代码的局限（IR-1）：** `routes_impl.py` 把所有搜索偏移的中间图一次性堆成数组，只适合 48×48 的算例。交付实现须用在线 min / 在线 logsumexp 逐偏移累加；QF 只在最优偏移处计算（IR-4）。边界用反射填充，只是示意，规格见 assessment C6.1（判决中不用填充）。
