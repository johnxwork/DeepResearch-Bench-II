# 深度学习在材料科学中的原子结构预测应用：综述报告

> **报告时间范围：** 截止至 2022 年初
> **关注领域：** 基于原子结构的深度学习方法在材料科学中的应用

---

## 第一部分：应用综述

深度学习方法在基于原子结构的材料科学研究中已有广泛而深入的应用。根据预测目标和建模方式的不同，这些工作大致可分为三个主要方向：**开发机器学习力场/原子间势函数**、**直接预测材料属性**、以及**高通量筛选与逆向设计**。以下分别介绍各方向的核心进展和代表性工作。

### 1.1 深度学习力场与原子间势函数的开发

传统的分子动力学（Molecular Dynamics, MD）模拟依赖于经验势函数或从头算（*ab initio*）方法。经验势速度快但精度有限，密度泛函理论（DFT）精度高但计算代价随体系规模呈三次方或更高阶增长。机器学习力场（Machine Learning Interatomic Potentials, MLIPs）的出现，以数据驱动的方式学习 DFT 级别的势能面，实现了接近 DFT 精度、线性或近线性计算代价的模拟能力。

#### 1.1.1 Gaussian Approximation Potential (GAP)

**GAP** 由 Bartók、Csányi 等人于 2010 年提出（*Physical Review Letters*, 104, 136403, 2010）。GAP 是一种基于高斯过程回归（Gaussian Process Regression）的非参数化机器学习势。其核心思想是使用 SOAP（Smooth Overlap of Atomic Positions）描述符将每个原子的局部化学环境编码为固定长度的向量表征，然后用高斯过程回归来拟合原子能量与描述符之间的映射关系。

**代表性进展：**
- GAP 能够对元素周期表中的多种元素（如碳、硅、钨等）构建高精度势函数
- 在碳材料体系中，GAP 势成功描述了金刚石、石墨、石墨烯和非晶碳等多种相的相图
- 在钨等金属体系中也展示了接近 DFT 精度的预测能力

**特点：** 非参数化、贝叶斯不确定性量化、训练数据需求相对较大。

#### 1.1.2 ANI (ANAKIN-ME)

**ANI**（Accurate NeurAl networK engINe for Molecular Energies）由 Smith、Isayev 和 Roitberg 于 2017 年提出（*Chemical Science*, 8, 3192–3203, 2017）。ANI 使用改进的 Behler-Parrinello 对称函数作为原子环境描述符，结合深度神经网络来预测分子总能量。它的独特之处在于使用了一种"修正的原子能量分解"方案。

**代表性进展：**
- **ANI-1:** 在约 22 万个小有机分子的 DFT 数据上训练，覆盖了 H、C、N、O 元素
- **ANI-1x:** 扩展训练集，通过主动学习提升了精度
- **ANI-2x:** 进一步扩展了元素覆盖范围和分子多样性

**特点：** 面向有机分子体系的专用方法，训练数据集来自自动化高通量 DFT 计算。

#### 1.1.3 Deep Potential / DeePMD-kit

**Deep Potential（深度势）** 由 Zhang、Han、Wang、Car 和 E（Weinan）于 2018 年提出（*Physical Review Letters*, 120, 143001, 2018）。该方法使用深度神经网络直接将原子坐标映射为势能面，并通过精心设计的网络架构天然保持了物理系统的平移、旋转和置换对称性。

**代表性进展：**
- **DeePMD-kit** 是一个配套的高性能开源软件包（GitHub: `deepmodeling/deepmd-kit`），实现了从训练到生产级分子动力学模拟的完整流程
- 与 LAMMPS、i-PI、GROMACS 等主流 MD 引擎无缝集成
- 支持 TensorFlow、PyTorch、JAX 等多个后端
- 成功应用于水、二氧化硅、多种金属合金、高熵合金等体系
- 实现了模型压缩技术，可将推理速度提升 4–15 倍
- 获得 2020 年 ACM Gordon Bell 奖（与高性能计算团队合作）

**特点：** 高度的工程化实现，支持大规模并行计算，适用于从分子到凝聚态体系的广泛体系。

#### 1.1.4 SchNet（用于力场的变体）

**SchNet** 由 Schütt 等人于 2017 年在 NeurIPS 会议上提出（*Advances in Neural Information Processing Systems*, 30, 992–1002, 2017）。SchNet 使用连续滤波卷积层（continuous-filter convolutional layers），可以自然地处理在连续空间中分布的原子位置，而不需要对空间进行离散化。该架构同时预测分子构型的总能量和原子间力，生成平滑且可微的势能面。

**特点：** 同时适用于分子和周期性晶体体系，不仅用于能量和力的预测，也在分子动力学模拟中有应用。

#### 1.1.5 NequIP

**NequIP**（Neural Equivariant Interatomic Potentials）由 Batzner 等人于 2021 年提出（发表于 *Nature Communications*, 13, 2453, 2022）。NequIP 的核心创新在于使用 E(3)-等变（equivariant）卷积操作，在几何张量的层面上进行消息传递。与传统的基于标量不变特征的卷积相比，等变网络能够更充分地编码原子环境的方向信息。

**代表性进展：**
- 在多种分子和材料体系上实现了最先进的精度
- **极高的数据效率：** 可以在比传统模型少达三个数量级的训练数据上达到同等精度
- 这种数据效率使 NequIP 能够直接使用高阶量子化学方法（如 CCSD(T)）作为参考数据构建势函数

**特点：** E(3) 等变消息传递架构，极高的数据利用效率，代表了 2021–2022 年间该领域的最新进展方向。

---

### 1.2 直接预测材料属性

除了构建力场进行分子动力学模拟，深度学习也被广泛用于直接从原子结构预测材料的宏观/微观性质。这类方法的核心挑战在于如何将晶体或分子结构转化为适合神经网络处理的表示，而图神经网络（Graph Neural Networks, GNNs）是其中最主流和成功的方法范式。

#### 1.2.1 CGCNN（Crystal Graph Convolutional Neural Network）

**CGCNN** 由 Xie 和 Grossman 于 2018 年提出（*Physical Review Letters*, 120, 145301, 2018），是晶体图神经网络的开创性工作。

**基本架构：**
- 将每个晶体表示为一张图，其中节点为原子，边为原子间的化学键
- 通过在图上进行卷积操作，学习每个原子的局部化学环境表示
- 最终将所有原子表征池化为晶体级别的特征向量，用于预测目标性质

**优点：**
- 只需要晶格参数和原子坐标，不需要手工设计的特征向量
- 具有可解释性——可以从模型中提取每个原子对预测性质的贡献
- 适用于各种晶体类型和组成

**缺点：**
- 仅考虑原子间距离信息，忽略了键角等更高阶几何信息
- 对复杂多组分体系的表现有限

**代表性成果：** 经过约 10⁴ 个数据点的训练，在八种不同晶体性质（包括形成能、带隙、体积模量等）上达到了高精度预测。

#### 1.2.2 MEGNet（MatErials Graph Network）

**MEGNet** 由 Chen 和 Ong 等人于 2019 年提出（*Chemistry of Materials*, 31, 3564–3572, 2019）。

**基本架构：**
- 基于 DeepMind 的图网络框架，同时在分子和晶体上统一应用
- 引入了可学习的元素嵌入（element embeddings），能够编码周期表中的化学趋势
- 支持全局状态输入（如温度、压力、熵），使得单一的图网络可以统一预测不同热力学条件下的性质

**优点：**
- 在 QM9 分子数据集的 13 个性质中，有 11 个超越了 SchNet
- 在 Materials Project 约 60,000 个晶体的数据集上，在形成能、带隙和弹性模量预测上超越了此前的 ML 模型
- 元素嵌入支持迁移学习——在大数据集上学到的嵌入可以迁移到小数据集的预测任务中

**缺点：**
- 基于 TensorFlow/Keras 实现，后因维护原因于 2023 年归档弃用，推荐迁移至基于 PyTorch + DGL 的 matgl 库

#### 1.2.3 SchNet（用于属性预测）

**SchNet** 由 Schütt 等人于 2017 年提出（*NeurIPS 2017*）。

**基本架构：**
- 使用连续滤波卷积层来建模原子间相互作用
- 预测总能量和原子力，且天然保持旋转不变性和势能面的可微性

**优点：**
- 在 QM9 分子数据集上取得了当时最优的性能
- 可以无缝应用于分子和周期体系
- 被 SchNetPack 软件包良好地工程化实现

**缺点：**
- 对于长程相互作用建模有限制
- 在晶体性质预测上的表现后续被 MEGNet、CGCNN 等超越

#### 1.2.4 DimeNet（Directional Message Passing Neural Network）

**DimeNet** 由 Gasteiger、Groß 和 Günnemann 于 2020 年提出（*ICLR 2020*）。

**基本架构：**
- 在消息传递中引入了方向信息，显式地编码了原子之间的键角信息
- 使用球贝塞尔函数和球谐函数来构造消息，实现对等变几何信息的编码

**优点：**
- 比仅使用原子间距离的模型具有更强的几何表征能力
- 在 QM9 分子数据集上取得了当时的最优结果
- 为后续的等变消息传递方法奠定了基础

**缺点：**
- 计算复杂度高于 CGCNN 和 SchNet
- 基函数的选择和截断参数对性能有较大影响

#### 1.2.5 ALIGNN（Atomistic Line Graph Neural Network）

**ALIGNN** 由 Choudhary 和 DeCost 于 2021 年提出（*npj Computational Materials*, 7, 185, 2021）。

**基本架构：**
- 显式建模了原子间键图（bond graph）和其线图（line graph），后者编码了键角的三体相互作用
- 使用边门控图卷积（edge-gated graph convolution）进行消息传递
- 同时预测 52 种固态和分子性质

**优点：**
- 在多个基准测试上显著超越了此前的 GNN 模型（在某些性质上精度提升高达 85%）
- 同时保持了较好或可比的训练速度
- 还提供了 ALIGNN-FF 力场变体，覆盖 89 种元素

**缺点：**
- 代码库的模型选择和数据预处理相对复杂

---

### 1.3 高通量筛选与逆向设计

深度学习在高通量筛选（High-Throughput Screening）和逆向设计（Inverse Design）中也发挥着日益重要的作用。

#### 高通量筛选

传统的高通量筛选通常需要为候选材料逐个运行 DFT 计算，计算成本极高。基于深度学习的替代/代理模型可以：

- **快速预筛选：** 使用 CGCNN、MEGNet、ALIGNN 等模型在数秒内评估数百万候选材料的性质，将 DFT 计算资源集中在最有希望的候选材料上
- **多目标优化：** 同时预测多个性质（如带隙、形成能、稳定性），从而筛选满足多种条件的材料
- **不确定性引导筛选：** 使用贝叶斯神经网络或集成方法量化预测不确定性，优先对高不确定性但高潜力的候选进行 DFT 验证

**代表性工作：**
- MEGNet 在 Materials Project 数据集上证明其预测精度可以达到"优于 DFT"（在更大数据集上的统计意义上）
- ALIGNN 提供了可在几秒内完成结构预测的 Web 应用和命令行工具

#### 逆向设计

逆向设计的目标是从期望的性质出发，反向设计出满足这些性质的材料结构。深度学习方法主要包括：

- **变分自编码器（VAE）：** 在隐空间中进行优化，将最优隐变量解码为具体结构
- **生成对抗网络（GAN）：** 生成具有目标性质的新材料结构
- **强化学习：** 将材料设计建模为序贯决策过程，逐步调整组成和结构
- **贝叶斯优化：** 在化学空间中有效地搜索最优组成

**代表性工作：**
- 使用 VAE 和 GAN 生成新型晶体结构
- 利用贝叶斯优化在庞大的组成空间中发现新型高熵合金、钙钛矿等功能材料
- 结合图神经网络作为评分函数或数据生成器，加速材料的虚拟筛选和设计循环

---

## 第二部分：常用公开数据库

下表汇总了基于原子结构的深度学习方法中常用的公开材料数据库（数据量以 2022 年初为参考时间点）。

| 数据库名称 | 数据量（约） | 数据类型 | 官网/访问链接 |
|:---|:---|:---|:---|
| **Materials Project** | ~144,000 种无机化合物 | DFT 计算的形成能、带隙、晶体结构、弹性常数、压电/铁电性质等 | [https://materialsproject.org](https://materialsproject.org) |
| **OQMD**（Open Quantum Materials Database） | ~1,000,000 种材料 | DFT 计算的热力学和结构性质，相图，基态凸包分析 | [https://oqmd.org](https://oqmd.org) |
| **AFLOW**（Automatic FLOW） | ~3,500,000 种材料化合物 | 高通量 DFT 计算的晶体结构、电子结构、热力学及弹性性质 | [http://aflowlib.org](http://aflowlib.org) |
| **NOMAD**（Novel Materials Discovery） | ~50,000,000+ 次总计算量 | 多代码 DFT 计算数据归档，结构化元数据和原始文件 | [https://nomad-lab.eu](https://nomad-lab.eu) |
| **ICSD**（Inorganic Crystal Structure Database） | ~280,000 种晶体结构 | 实验确定的完备无机晶体结构（晶胞参数、空间群、原子坐标等） | [https://icsd.fiz-karlsruhe.de](https://icsd.fiz-karlsruhe.de) |
| **COD**（Crystallography Open Database） | ~485,000 种晶体结构 | 公开的有机、无机、金属有机和矿物晶体结构 | [https://www.crystallography.net/cod/](https://www.crystallography.net/cod/) |
| **QM9** | ~134,000 个小有机分子 | 基于 DFT 的 13 种量子化学性质（HOMO、LUMO、偶极矩、极化率等） | [https://doi.org/10.1038/sdata.2014.22](https://doi.org/10.1038/sdata.2014.22) |
| **Materials Cloud** | ~1,000,000+ 可重复计算 | 基于 AiiDA 工作流的 DFT 计算数据，包括 2D/3D 材料数据库 | [https://www.materialscloud.org](https://www.materialscloud.org) |
| **JARVIS-DFT** | ~55,000+ 种材料 | DFT 计算的电子、光学、弹性、压电和热力学性质 | [https://jarvis.nist.gov](https://jarvis.nist.gov) |

> **注：** 以上数据量均为 2022 年初的估算值。各大数据库均在持续增长中——例如 OQMD 到 2026 年已超过 140 万条，COD 已超过 53 万条。ICSD 约以每年 12,000 个新结构的速度增长。Materials Project 在 2019 年约 13 万条，至 2022 年已超过 14 万条。

---

## 第三部分：常用软件包

下表汇总了该领域常用的开源软件包及其关键信息。

| 软件包名称 | 主要应用领域 | 支持的材料类型 | 开源代码库 |
|:---|:---|:---|:---|
| **pymatgen**（Python Materials Genomics） | 材料分析、结构操作、性质计算、与 Materials Project 接口 | 固体（晶体）、分子 | [github.com/materialsproject/pymatgen](https://github.com/materialsproject/pymatgen) |
| **matminer** | 材料数据挖掘、特征工程与机器学习流水线 | 固体（晶体）、无机化合物 | [github.com/hackingmaterials/matminer](https://github.com/hackingmaterials/matminer) |
| **ASE**（Atomic Simulation Environment） | 原子模拟环境的设置、操控、可视化和分析 | 分子、固体、表面、纳米粒子、纳米管、2D 材料 | [gitlab.com/ase/ase](https://gitlab.com/ase/ase) |
| **DScribe** | 原子结构描述符计算（SOAP、MBTR、ACSF、Coulomb Matrix 等） | 分子、晶体、通用原子体系 | [github.com/SINGROUP/dscribe](https://github.com/SINGROUP/dscribe) |
| **DeepChem** | 药物发现、量子化学、材料科学和生物学的深度学习 | 分子、蛋白质、晶体 | [github.com/deepchem/deepchem](https://github.com/deepchem/deepchem) |
| **DeePMD-kit** | 深度学习力场开发与分子动力学模拟 | 分子、固体、金属、半导体、绝缘体 | [github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| **SchNetPack** | 深度学习势能面与量子化学性质预测 | 分子、材料 | [github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack) |
| **CGCNN**（官方实现） | 晶体材料性质预测（基于图神经网络） | 晶体（固体） | [github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn) |
| **MEGNet**（官方实现） | 分子和晶体性质预测（基于图网络） | 分子、晶体 | [github.com/materialyzeai/megnet](https://github.com/materialyzeai/megnet)（已归档；建议使用 [github.com/materialyzeai/matgl](https://github.com/materialyzeai/matgl)） |
| **ALIGNN** | 原子级材料性质预测与力场开发 | 固体（晶体）、分子 | [github.com/usnistgov/alignn](https://github.com/usnistgov/alignn) |

### 软件包功能补充说明

- **pymatgen:** 该领域的核心基础设施库，为 Materials Project 提供动力。支持多种 DFT 输入/输出格式（VASP、ABINIT、CIF、Gaussian 等），提供相图分析、电子结构分析、结构优化等工具。由 Shyue Ping Ong 实验室维护，自 2011 年起持续开发。

- **matminer:** 提供数据检索、特征化和数据集功能。每个特征化器和检索器都内置了引用信息。配套项目包括 automatminer（自动化机器学习流水线）和 matbench（基准测试框架）。

- **ASE:** 作为通用原子模拟框架，提供结构操作、结构优化（BFGS、FIRE 等算法）、分子动力学（NVE、NVT、NPT 系综）、NEB 过渡态搜索、声子计算以及到 VASP、Quantum ESPRESSO、LAMMPS、CP2K 等数十种电子结构代码的计算器接口。

- **DScribe:** 提供 SOAP、Coulomb Matrix、MBTR、ACSF、Ewald Matrix 等多种描述符，支持并行批处理和导数计算。

- **DeepChem:** 由斯坦福大学 Pande 组发起，覆盖药物发现、量子化学、材料科学和生物学四大领域。支持 TensorFlow、PyTorch 和 JAX 后端，提供丰富的教程和预训练模型。

- **DeePMD-kit:** 支持与 LAMMPS、i-PI、AMBER、CP2K、GROMACS、OpenMM 等多种 MD 引擎的接口，提供 MPI 和 GPU 加速，以及模型压缩功能（4–15× 推理加速）。v3 版本新增了 PyTorch 和 JAX 后端支持。

- **SchNetPack:** 提供 SchNet 和 PaiNN（等变消息传递）两种模型架构的完整实现，支持通过 LAMMPS 接口进行 GPU 加速的分子动力学模拟。内置输出模块支持偶极矩、极化率和应力等多种性质的预测。

- **CGCNN:** MIT License 下的 PyTorch 实现，使用简单：用户提供 CIF 文件及 `id_prop.csv` 即可训练。支持分类和回归任务。

- **MEGNet:** 提供预训练的 QM9 分子模型和 Materials Project 晶体模型，支持多保真度建模和可迁移的元素嵌入。注意仓库已于 2023 年归档，推荐迁移至 matgl（PyTorch + DGL 实现）。

- **ALIGNN:** 提供基于 NIST 开发的 ALIGNN 和 ALIGNN-FF（覆盖 89 种元素）的预训练模型，支持通过 ASE Calculator 进行结构优化和状态方程计算，并提供 Web 应用界面。

---

## 总结与展望

截止 2022 年初，基于原子结构的深度学习方法在材料科学领域已取得令人瞩目的进展：

1. **从标量不变到等变信息编码：** 模型架构经历了从 CGCNN（仅用距离）→ SchNet（连续滤波）→ DimeNet（方向消息传递）→ ALIGNN（显式角信息）→ NequIP（E(3) 等变卷积）的演进，几何信息的编码越来越充分，预测精度和大数据效率持续提升。

2. **从性质预测到力场开发：** GNN 不仅用于直接预测材料性质（形成能、带隙等），还成功发展为力场（DeePMD、NequIP、ALIGNN-FF），实现了 DFT 精度的分子动力学模拟。

3. **数据与软件的生态成熟：** Materials Project、OQMD、AFLOW、NOMAD 等数据库为训练提供了海量数据；pymatgen、matminer、ASE、DeePMD-kit 等软件包极大降低了该领域的入门门槛。

4. **关键挑战：** 训练数据的覆盖度和质量、模型的可迁移性（从一种化学空间到另一种）、长程相互作用的建模、数据稀缺体系（如缺陷、界面、极端条件）的预测等，仍是活跃的研究方向。

---

## 主要参考文献

1. Xie, T. & Grossman, J. C. Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties. *Physical Review Letters*, **120**, 145301 (2018).
2. Chen, C., Ye, W., Zuo, Y., Zheng, C. & Ong, S. P. Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals. *Chemistry of Materials*, **31**, 3564–3572 (2019).
3. Schütt, K. T., Kindermans, P.-J., Sauceda, H. E., Chmiela, S., Tkatchenko, A. & Müller, K.-R. SchNet: A Continuous-Filter Convolutional Neural Network for Modeling Quantum Interactions. *Advances in Neural Information Processing Systems*, **30**, 992–1002 (2017).
4. Zhang, L., Han, J., Wang, H., Car, R. & E, W. Deep Potential Molecular Dynamics: A Scalable Model with the Accuracy of Quantum Mechanics. *Physical Review Letters*, **120**, 143001 (2018).
5. Batzner, S. et al. E(3)-Equivariant Graph Neural Networks for Data-Efficient and Accurate Interatomic Potentials. *Nature Communications*, **13**, 2453 (2022).
6. Gasteiger, J., Groß, J. & Günnemann, S. Directional Message Passing for Molecular Graphs. *International Conference on Learning Representations (ICLR)*, 2020.
7. Choudhary, K. & DeCost, B. Atomistic Line Graph Neural Network for Improved Materials Property Predictions. *npj Computational Materials*, **7**, 185 (2021).
8. Bartók, A. P., Payne, M. C., Kondor, R. & Csányi, G. Gaussian Approximation Potentials: The Accuracy of Quantum Mechanics, without the Electrons. *Physical Review Letters*, **104**, 136403 (2010).
9. Smith, J. S., Isayev, O. & Roitberg, A. E. ANI-1: An Extensible Neural Network Potential with DFT Accuracy at Force Field Computational Cost. *Chemical Science*, **8**, 3192–3203 (2017).
10. Ramakrishnan, R., Dral, P. O., Rupp, M. & von Lilienfeld, O. A. Quantum Chemistry Structures and Properties of 134 Kilo Molecules. *Scientific Data*, **1**, 140022 (2014).
11. Ong, S. P. et al. Python Materials Genomics (pymatgen): A Robust, Open-Source Python Library for Materials Analysis. *Computational Materials Science*, **68**, 314–319 (2013).
12. Ward, L. et al. Matminer: An Open Source Toolkit for Materials Data Mining. *Computational Materials Science*, **152**, 60–69 (2018).
13. Larsen, A. H. et al. The Atomic Simulation Environment — A Python Library for Working with Atoms. *Journal of Physics: Condensed Matter*, **29**, 273002 (2017).

---

> **报告编制日期：** 2026 年 6 月 15 日
> **信息截止日期：** 2022 年初（数据量为该时间点的近似值）