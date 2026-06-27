# 基于原子结构的深度学习在材料科学中的应用综述

> **时间范围：** 截止至2022年初  
> **研究范围：** 基于原子结构的深度学习方法在材料科学中的发展与应用

---

## 第一部分：应用综述

### 1.1 引言

材料科学中的一个核心问题是建立材料结构与性质之间的关系（结构-性质关系）。传统上，这一关系的探索主要依赖于密度泛函理论（Density Functional Theory, DFT）等第一性原理计算方法以及实验表征手段。然而，DFT计算在高通量筛选和大规模分子动力学模拟中面临计算成本过高的瓶颈，而实验方法则受到通量和成本的制约。

自2017年以降，深度学习方法，特别是基于图神经网络（Graph Neural Networks, GNNs）的方法，在直接从原子结构中学习材料性质方面取得了突破性进展。这类方法将晶体或分子表示为图（graph），其中原子作为节点（nodes），原子间的化学键或空间邻近关系作为边（edges），从而实现了对任意原子构型的端到端学习。以下从三个主要应用方向进行详细综述。

---

### 1.2 方向一：开发机器学习力场（Machine-Learned Force Fields）

力场（或原子间势函数）是分子动力学（Molecular Dynamics, MD）模拟的核心，它决定了在给定原子坐标下体系的总能量及每个原子所受的力。传统经验力场（如Lennard-Jones、EAM、ReaxFF等）虽然计算高效，但精度有限且难以系统地包含量子力学效应。基于深度学习的力场则通过在高质量量子力学数据上进行训练，以极低的计算成本逼近DFT级别的精度，被视为"量子精度的经典模拟"。

#### 代表性模型与方法：

**（1）SchNet（2017）**

SchNet是由Schütt等人提出的早期里程碑式工作，发表于NeurIPS 2017。其核心创新是引入**连续滤波器卷积层（continuous-filter convolutional layers）**，使模型能够在原子的连续坐标空间中操作，而非局限于固定网格。SchNet能够联合预测总能量和原子间力，并具有旋转不变性，确保势能面是平滑且可微的，因此可以直接驱动分子动力学模拟。在QM9和MD17等基准数据集上，SchNet取得了当时的最优性能。

- **论文：** Schütt, K.T., et al. "SchNet: A continuous-filter convolutional neural network for modeling quantum interactions." *NeurIPS*, 2017.
- **代码：** [github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack)

**（2）DeePMD / Deep Potential（2018至今）**

DeePMD（Deep Potential Molecular Dynamics）由张林峰、王涵和鄂维南等人开发，是一种基于深度神经网络的分子动力学势能面模型。该方法通过将总能量分解为每个原子的局部环境贡献来确保体系大小的外推性。DeePMD-kit是一个完整的软件生态，支持TensorFlow、PyTorch、JAX等多种后端，并与主流MD模拟软件（LAMMPS、GROMACS、AMBER、CP2K等）深度集成。DeePMD在从有限分子到扩展体系、从金属体系到化学键合体系中均有广泛应用，是领域内最具影响力的力场工具之一。

- **论文：** Zhang, L., et al. "Deep potential molecular dynamics: a scalable model with the accuracy of quantum mechanics." *Physical Review Letters*, 2018.
- **代码：** [github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit)

**（3）GAP / Gaussian Approximation Potential（2010–2020）**

GAP由Bartók、Csányi等人开发，采用高斯过程回归（Gaussian Process Regression）方法拟合原子间势函数。与深度神经网络不同，GAP属于核方法的范畴，使用SOAP（Smooth Overlap of Atomic Positions）等描述符来编码原子局部环境。GAP的优点在于其贝叶斯性质能够提供预测不确定性的固有估计，这对于判断模型的适用域（domain of applicability）非常重要。其软件实现在QUIP/QUIPpy中提供。

- **代码：** [github.com/libAtoms/QUIP](https://github.com/libAtoms/QUIP)

**（4）sGDML（2018至今）**

sGDML（Symmetric Gradient Domain Machine Learning）由Chmiela和Tkatchenko等人提出，利用梯度域中分子力的对称性和能量守恒约束来构建精确的力场。sGDML使用核方法从少量参考构型中重建分子力场，在MD17数据集上表现出极高的能量和力精度。其核心优势在于通过物理对称性的精确编码实现数据高效性。

- **项目网站：** [sgdml.org](http://sgdml.org/)
- **代码：** [github.com/stefanch/sGDML](https://github.com/stefanch/sGDML)

**（5）ANI / TorchANI（2017至今）**

ANI（Accurate Neural Network engine for molecular energies）由Roitberg研究组开发，使用修正的Behler-Parrinello对称函数作为原子环境描述符，通过深度神经网络预测分子能量。ANI系列从ANI-1（基于DFT的小有机分子数据集）发展到ANI-1x和ANI-2x，逐步扩展了化学空间覆盖。TorchANI是其PyTorch实现，提供了训练、开发和部署ANI风格势函数的完整框架。

- **代码：** [github.com/aiqm/torchani](https://github.com/aiqm/torchani)

**（6）NequIP（2021–2022）**

NequIP（Neural Equivariant Interatomic Potentials）由Batzner、Musaelian和Kozinsky等人提出，是2021年出现的重要方法之一。其核心创新是使用**E(3)-等变卷积**（即对三维空间的旋转、平移和反演对称性进行等变而非仅不变的处理），在原子间消息传递中保留几何张量的全部方向信息。NequIP在多种分子和材料体系上达到了当时最优的精度，并且最引人注目的是——该模型所需的训练数据量比现有模型少高达**三个数量级**，这一数据效率挑战了"深度学习需要海量数据"的普遍看法。

- **论文：** Batzner, S., et al. "E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials." *Nature Communications*, 2022. (arXiv: 2101.03164)
- **代码：** [github.com/mir-group/nequip](https://github.com/mir-group/nequip)

#### 力场方向的共性挑战：

- **长程相互作用：** 大多数基于局部邻域的模型（截止半径内的原子）难以有效处理静电长程相互作用。
- **反应性（键断裂与形成）：** 在化学反应过程中，原子间的化学键会断裂和形成，需要模型能够适应动态变化的邻域结构。
- **多元素/多组分体系外推：** 模型在训练中未见过的元素组合上的泛化能力仍然有限。

---

### 1.3 方向二：直接预测材料性质

除了力场开发，深度学习的另一个核心应用是从晶体结构直接预测材料的宏观物理化学性质。这些模型通常以训练好的晶体的图表示为输入，输出一个或一组标量性质。预测目标包括形成能、带隙、弹性模量、体弹模量、剪切模量、泊松比、超导临界温度、催化活性等。

#### 代表性模型与方法：

**（1）CGCNN / Crystal Graph Convolutional Neural Network（2018）**

CGCNN由Xie和Grossman提出，发表于*Physical Review Letters*（2018），是将图卷积引入周期性晶体材料的开创性工作。CGCNN将晶体结构构建为一个多图（multigraph），其中原子通过边连接，边由原子间距离的径向基函数展开编码。模型在约10^4个数据点上训练，能够同时预测8种不同的晶体性质（包括形成能、带隙、体弹模量、剪切模量、泊松比等），并且具有可解释性——可以提取每个局部化学环境对全局性质的贡献。CGCNN的出现标志着晶体材料性质预测从手工设计描述符向端到端深度学习的关键转变。

- **论文：** Xie, T. & Grossman, J.C. "Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties." *Physical Review Letters*, 2018.
- **代码：** [github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn)

**（2）MEGNet / MatErials Graph Network（2019）**

MEGNet由Chen、Ong等人提出，将Google DeepMind的关系图网络（graph networks）框架应用于材料科学。MEGNet的创新包括：（i）将原子序嵌入（element embeddings）作为可学习参数；（ii）添加了全局状态输入（如温度、压力、熵），使得单一模型可以预测不同热力学条件下（0 K和室温）的能量、焓和Gibbs自由能；（iii）首次在材料科学中验证了**迁移学习（transfer learning）**——在形成能大数据集上训练的原子嵌入可以转移到带隙和弹性模量预测任务中，在数据稀缺情况下显著提高精度。在QM9的13个分子性质上，MEGNet在11个性质上超越了SchNet。

- **论文：** Chen, C., et al. "Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals." *Chemistry of Materials*, 2019.
- **代码：** [github.com/materialsvirtuallab/megnet](https://github.com/materialsvirtuallab/megnet)（已集成至MatGL）

**（3）DimeNet / Directional Message Passing Neural Network（2020）**

DimeNet由Gasteiger、Günnemann等人提出，发表于ICLR 2020。其在消息传递中显式编码了**原子间键角的方向信息**，使得消息嵌入具有旋转等变性（消息随参考系旋转而变换，但最终标量输出不变）。该模型使用球谐函数和球Bessel函数替代传统的高斯径向基函数，将参数数量减少了约四分之三。DimeNet在MD17上平均提升了76%，在QM9上平均提升了31%。

- **论文：** Gasteiger, J., et al. "Directional Message Passing for Molecular Graphs." *ICLR*, 2020.

**（4）ALIGNN / Atomistic Line Graph Neural Network（2021）**

ALIGNN由Choudhary和DeCost（NIST）提出，发表于*npj Computational Materials*（2021）。该方法在原子间键图之上叠加了一个**线图（line graph）**，该线图的节点对应原始图中的边（即化学键），边则编码了键角信息。这种双图消息传递架构使模型能够以自然的方式捕获三体相互作用（键角）。ALIGNN可以预测来自JARVIS-DFT、Materials Project和QM9三个数据库的52种固相和分子性质，在某些任务上准确度比之前的GNN模型提升高达85%。

- **论文：** Choudhary, K. & DeCost, B. "Atomistic Line Graph Neural Network for improved materials property predictions." *npj Computational Materials*, 2021.
- **代码：** [github.com/usnistgov/alignn](https://github.com/usnistgov/alignn)

#### 性质预测方向的共性挑战：

- **多保真度数据的融合：** 实验数据和不同水平的理论计算数据（DFT、耦合簇方法等）精度不同，如何有效融合这些多保真度数据是一个挑战。
- **不确定性量化：** 大多数GNN方法给出点估计，缺乏对预测可靠性的量化。
- **亚稳相与无序体系：** 现有方法主要针对有序晶体，在非晶、无序合金、高温熔盐等复杂体系中的适用性有限。

---

### 1.4 方向三：高通量筛选与逆向设计

除了力场和性质预测，深度学习还在**高通量虚拟筛选（high-throughput virtual screening）**和**材料的逆向设计（inverse design）**方面发挥着越来越重要的作用。

#### 高通量筛选

深度学习模型的推理速度通常是DFT计算的10^4–10^6倍，这意味着可以在极短的时间内对大型虚拟材料库进行性质预测。典型的应用范式是：在已知数据库（如Materials Project、OQMD）上训练GNN模型，然后将模型应用于尚未被实验或理论计算的候选材料空间，从而高效筛选出具有目标性质的候选化合物。

一个典型的成功案例是CGCNN和MEGNet模型被用于在Materials Project数据库中筛选新的热电材料和离子导体材料，显著加速了候选材料的优先排序。

#### 逆向设计

传统的材料发现流程是"正向"的：给定结构→预测性质→筛选。而逆向设计则反其道而行之：给定目标性质→寻找（或生成）满足该性质的最优结构。这是一个更具挑战性的任务，因为它需要在高维离散的化学和结构空间中进行搜索。

该方向的研究包括：

- **变分自编码器（VAE）：** 通过将晶体结构编码为连续的隐空间表示，然后在此空间中进行优化或搜索，生成具有目标性质的新结构。
- **生成对抗网络（GAN）：** 用于生成新的材料结构或组成。
- **自回归模型和扩散模型：** 逐步生成原子坐标和元素类型，实现三维结构的生成。
- **强化学习：** 在化学空间中通过试错探索进行优化。

这部分工作在2022年初仍处于较早期阶段，面临的主要挑战包括所生成结构的化学合理性验证、合成可行性评估以及生成结构的多样性和新颖性保证。

---

## 第二部分：公开数据库列表

以下是深度学习在材料科学领域常用的公开数据库汇总：

| 数据库名称 | 数据规模 | 数据描述 | 官网/访问链接 |
|---|---|---|---|
| **Materials Project** | ~140,000+ 无机化合物；~35,000 分子 | 基于DFT计算的晶体结构和物理化学性质（形成能、带隙、弹性常数等）；使用VASP软件计算 | [materialsproject.org](https://materialsproject.org) |
| **OQMD**（Open Quantum Materials Database） | ~1,407,395 种材料 | 基于DFT计算的热力学和结构性质（形成能、凸包相图等）；包含大量未在实验中观察到的假设材料 | [oqmd.org](https://oqmd.org) |
| **AFLOWLIB**（Automatic-FLOW for Materials Discovery） | ~350万种材料 | 高通量DFT计算的结构和性质数据（晶体结构、能带结构、热力学性质等）；包含二元和三元合金相图 | [aflow.org](http://aflow.org) |
| **NOMAD**（Novel Materials Discovery） | ~19,300,000+ 计算条目；~4,300,000+ 材料 | 汇聚来自60+种计算代码的原始和标准化DFT数据；数据总量117+ TB；支持FAIR数据原则 | [nomad-lab.eu](https://nomad-lab.eu) |
| **JARVIS-DFT** | ~77,096 种材料 | NIST维护的DFT计算数据库，使用OptB88vdW和TBmBJ方法；含二维材料、拓扑材料等专门数据集 | [jarvis.nist.gov/jarvisdft](https://jarvis.nist.gov/jarvisdft) |
| **ICSD**（Inorganic Crystal Structure Database） | ~335,032 个晶体结构（截至2022年） | 全球最大的无机晶体结构数据库，以实验衍射数据为主；由FIZ Karlsruhe维护 | [icsd.fiz-karlsruhe.de](https://icsd.fiz-karlsruhe.de) |
| **COD**（Crystallography Open Database） | ~500,000+ 个结构条目 | 开源晶体学结构数据库，涵盖有机、无机、金属有机化合物和矿物 | [crystallography.net/cod](https://crystallography.net/cod) |
| **QM9** | ~134,000 个有机小分子 | 包含最多9个重原子（C, O, N, F）的有机分子的DFT计算性质（能量、偶极矩、HOMO-LUMO能隙等）；广泛用于分子性质预测基准 | [quantum-machine.org/datasets](https://quantum-machine.org/datasets) |
| **MD17** | 8–9个有机小分子的分子动力学轨迹 | 包含苯、甲苯、丙二醛、阿司匹林等分子的AIMD轨迹，提供DFT级的能量和原子力；是力场开发的标准基准 | [sGDML网站下载](http://sgdml.org/#datasets) |

> **注释：** 以上数据统计基于2022年初的可用数据。Materials Project、OQMD、AFLOWLIB和NOMAD等数据库处于持续更新中。ICSD为商用数据库，需要订阅访问。

---

## 第三部分：常用软件包列表

以下是基于原子结构的深度学习在材料科学中常用的开源软件包汇总：

| 软件包名称 | 主要应用领域 | 支持的材料类型 | 开源代码库链接 |
|---|---|---|---|
| **CGCNN** | 晶体性质预测（形成能、带隙、弹性模量等） | 周期性晶体 | [github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn) |
| **SchNetPack** | 分子和材料的势能面预测、量子化学性质预测、分子动力学模拟 | 分子、周期性材料 | [github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack) |
| **DeePMD-kit** | 力场开发、分子动力学模拟 | 分子、固体、金属、半导体、绝缘体 | [github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| **NequIP** | E(3)-等变原子间势函数构建、分子动力学模拟 | 分子、固体 | [github.com/mir-group/nequip](https://github.com/mir-group/nequip) |
| **MEGNet / MatGL** | 通用材料性质预测、迁移学习 | 分子、周期性晶体 | [github.com/materialsvirtuallab/matgl](https://github.com/materialsvirtuallab/matgl) |
| **ALIGNN** | 通用材料性质预测（52种性质） | 固体（晶体）、分子 | [github.com/usnistgov/alignn](https://github.com/usnistgov/alignn) |
| **TorchANI** | 分子能量与力预测、分子动力学模拟 | 有机分子 | [github.com/aiqm/torchani](https://github.com/aiqm/torchani) |
| **QUIP/GAP** | 机器学习原子间势函数（基于高斯过程回归） | 分子、固体（含非晶） | [github.com/libAtoms/QUIP](https://github.com/libAtoms/QUIP) |
| **sGDML** | 分子力场重建（从AIMD轨迹中学习） | 有机小分子 | [github.com/stefanch/sGDML](https://github.com/stefanch/sGDML) |
| **DimeNet** | 分子量子化学性质预测（旋转等变） | 分子 | [github.com/klicperajo/dimenet](https://github.com/klicperajo/dimenet) |
| **PaiNN** | 等变势能面预测 | 分子、周期性材料（通过SchNetPack集成） | [SchNetPack中集成](https://github.com/atomistic-machine-learning/schnetpack) |
| **pymatgen (Python Materials Genomics)** | 材料学数据分析、结构操作、与Materials Project API对接 | 晶体、分子 | [github.com/materialsproject/pymatgen](https://github.com/materialsproject/pymatgen) |
| **ASE (Atomic Simulation Environment)** | 原子尺度模拟通用工具箱 | 原子/分子/固体（通用） | [gitlab.com/ase/ase](https://gitlab.com/ase/ase) |

---

## 总结

截至2022年初，基于原子结构的深度学习在材料科学中已形成一个快速发展的交叉领域，主要取得了以下成就和展现了以下趋势：

1. **力场开发从零到一：** DeePMD、SchNet、NequIP等模型已经展示了在分子动力学模拟中替代DFT计算的实际可行性，实现了"量子精度的经典模拟"。

2. **性质预测走向通用化：** 从CGCNN到MEGNet再到ALIGNN，模型的预测范围不断扩大，从几个性质扩展到数十个性质，从单一数据库扩展到跨数据库泛化。

3. **对称性的角色日益重要：** 从最初的数据增强，到SchNet的不变性设计，再到DimeNet的等变消息传递和NequIP的E(3)-等变卷积，物理对称性的显式编码已被证明是提高数据效率和泛化能力的关键。

4. **高通量筛选逐步落地：** GNN模型的高速推理已经使得百万量级材料库的虚拟筛选成为现实，正在加速功能性材料的实验验证周期。

5. **数据库生态趋于成熟：** Materials Project、OQMD、AFLOWLIB、NOMAD等大型数据库为深度学习模型的训练提供了坚实的数据基础。

展望未来，该领域的关键发展方向包括：（1）长程相互作用的精确建模；（2）反应性力场（可模拟键断裂/形成）；（3）跨体系、跨元素的外推能力；（4）不确定性量化与模型的可靠性评估；（5）从隐空间到真实合成的逆向设计闭环。

---

*本综述基于截至2022年初的公开文献和在线资源整理。数据来源包括各项目的官方网站、GitHub代码仓库、已发表的期刊论文和预印本等。*