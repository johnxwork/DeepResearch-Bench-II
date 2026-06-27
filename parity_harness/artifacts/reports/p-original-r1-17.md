# 深度学习在材料科学中的应用——基于原子结构的预测方法综述

> **时间范围**: 截止2022年初  
> **关注领域**: 基于原子结构（晶体结构/分子构型）的深度学习预测方法

---

## 第一部分：应用综述

近年来，深度学习——特别是图神经网络（Graph Neural Networks, GNNs）——在材料科学领域取得了显著进展。基于原子结构的深度学习模型将原子及其化学键自然地表示为图结构（节点为原子，边为原子间相互作用），使得模型能够学习材料的结构-性质关系。以下从三个主要应用方向进行综述。

---

### 1.1 开发力场（Neural Network Potentials / Force Fields）

传统分子动力学（MD）模拟依赖于经验力场（如Lennard-Jones势、EAM势等）或第一性原理计算（如密度泛函理论DFT）。经验力场精度有限，而DFT计算成本极高。深度学习力场（又称神经网络势函数，NNP）旨在以接近DFT的精度、远低于DFT的计算成本，预测原子体系的能量和原子受力。

#### 代表性工作

**DeepMD / DeePMD-kit**（Zhang, Wang, E, et al., 2018）

DeepMD（Deep Potential Molecular Dynamics）由普林斯顿大学鄂维南团队开发，是深度学习力场领域的里程碑式工作。其核心思想是：将体系的总能量分解为每个原子的局部能量贡献，每个原子的能量仅依赖于其局域化学环境（由周围原子的坐标描述）。DeepMD使用深度神经网络拟合势能面，并通过自动微分获得原子受力。DeePMD-kit是该方法的开源实现，支持TensorFlow/PyTorch/ JAX多种后端，与LAMMPS、i-PI、AMBER、GROMACS等主流MD软件无缝集成。其应用覆盖有机分子、金属、半导体、绝缘体等广泛体系。
- 论文: Zhang et al., *Phys. Rev. Lett.* 120, 143001 (2018)（Deep Potential）；Wang et al., *Comput. Phys. Commun.* 228, 178 (2018)（DeePMD-kit）
- GitHub: https://github.com/deepmodeling/deepmd-kit

**SchNet**（Schütt et al., 2017–2018）

SchNet是一种端到端的连续滤波卷积神经网络（Continuous-Filter CNN），用于分子和材料的势能面预测。SchNet的核心创新在于使用连续滤波卷积层，使得模型能够处理原子在连续空间中的任意位置，而非仅能处理离散的网格化输入。SchNet不仅能预测能量和力，还能预测偶极矩、极化率等响应性质。SchNetPack是其实用化工具包，提供训练、推理和MD模拟的完整流程。
- 论文: Schütt et al., *J. Chem. Phys.* 148, 241722 (2018)；Schütt et al., *Nat. Commun.* 10, 5024 (2019)（PaiNN）
- GitHub: https://github.com/atomistic-machine-learning/schnetpack

**NequIP**（Batzner et al., 2022）

NequIP是基于E(3)等变图神经网络（Equivariant Graph Neural Networks）的原子间势能模型。与传统的基于原子间距离（标量）的描述符不同，NequIP使用等变信息传递，在模型的每一层中保持对三维旋转、平移和反射的等变性。这使得模型能够以极高的数据效率学习势能面。NequIP在MD17基准数据集上取得了当时最佳的性能，并支持与LAMMPS的集成进行大规模MD模拟。
- 论文: Batzner et al., *Nat. Commun.* 13, 2453 (2022)
- GitHub: https://github.com/mir-group/nequip

**M3GNet**（Chen & Ong, 2022）

M3GNet（Materials 3-body Graph Network）是加州大学圣地亚哥分校Ong团队开发的通用原子间势能模型。M3GNet在MEGNet的基础上引入了三体相互作用和原子坐标/晶格矩阵作为输入，使得模型可以通过自动微分直接计算力和应力张量。M3GNet基于Materials Project的DFT弛豫轨迹数据训练了覆盖整个元素周期表的通用势能函数，在结构弛豫和分子动力学模拟中均表现出色（大多数立方晶格常数与DFT值的偏差在1%以内）。
- 论文: Chen & Ong, *Nat. Comput. Sci.* 2, 718–728 (2022)
- GitHub: https://github.com/materialsvirtuallab/m3gnet

**GemNet**（Gasteiger, Becker & Günnemann, 2021）

GemNet（Universal Directional Graph Neural Networks for Molecules）是一种几何消息传递神经网络，在NeurIPS 2021上发表。GemNet在DimeNet的基础上进一步扩展，引入了四体相互作用（二面角信息），能够同时预测分子体系的整体能量和每个原子的受力。GemNet在MD17和Colloidal-Systems等分子动力学基准上取得了当时最佳的性能。
- 论文: Gasteiger et al., *NeurIPS* 2021
- GitHub: https://github.com/TUM-DAML/gemnet_pytorch

**ALIGNN-FF**（Choudhary et al., 2021）

ALIGNN-FF是基于ALIGNN（Atomistic Line Graph Neural Network）架构开发的通用机器学习力场。该力场覆盖了89种元素，在JARVIS-DFT数据集（约75,000种材料，约400万能量-力数据点）上训练。ALIGNN-FF支持结构优化、状态方程曲线计算、声子计算和分子动力学模拟（如熔融-淬火模拟）。
- 论文: Choudhary et al., *npj Comput. Mater.* 7, 185 (2021)
- GitHub: https://github.com/usnistgov/alignn

---

### 1.2 直接预测材料属性（Direct Property Prediction）

直接预测材料属性是深度学习在材料科学中最广泛的应用之一。给定一个晶体结构（或分子构型），模型直接输出其各种物理化学性质，如形成能、带隙、弹性模量、介电常数等。这避免了耗时的DFT计算，使得大规模筛选成为可能。

#### 代表性工作

**CGCNN**（Xie & Grossman, 2018）

CGCNN（Crystal Graph Convolutional Neural Networks）是这一领域的开创性工作，由MIT的Tian Xie和Jeffrey Grossman于2018年发表在*Physical Review Letters*上。CGCNN将晶体结构表示为图，其中原子为节点，原子间化学键为边，然后通过图卷积操作提取特征并预测材料性质。CGCNN在Materials Project数据集上对形成能、带隙、体模量、剪切模量等多种性质进行了预测，相较于传统机器学习方法取得了显著提升。CGCNN奠定了基于图神经网络的晶体性质预测的基本范式。
- 论文: Xie & Grossman, *Phys. Rev. Lett.* 120, 145301 (2018)
- 形成能MAE: 约0.039 eV/atom（MP 2018数据集）
- GitHub: https://github.com/txie-93/cgcnn

**MEGNet**（Chen et al., 2019）

MEGNet（MatErials Graph Network）由加州大学圣地亚哥分校的Materials Virtual Lab开发，将DeepMind的图网络框架应用于材料科学。MEGNet引入了全局状态向量（Global State Vector），可以编码温度、压力等结构无关的外部条件，并通过多级信息传递（节点→边→全局状态）实现多保真度建模。MEGNet在QM9分子数据集和Materials Project晶体数据集上均取得了优异性能。
- 论文: Chen et al., *Chem. Mater.* 31, 3564–3572 (2019)
- 形成能MAE: 0.026–0.028 eV/atom（MP 2018数据集）；带隙MAE: 0.33 eV
- GitHub: https://github.com/materialsvirtuallab/megnet

**DimeNet / DimeNet++**（Gasteiger, Groß & Günnemann, 2020）

DimeNet（Directional Message Passing Neural Network）在ICLR 2020上发表，是分子性质预测领域的重要突破。与传统的仅使用原子间距离的消息传递不同，DimeNet引入了方向性信息（原子之间的角度），通过球面贝塞尔函数和球谐函数编码角度信息。DimeNet++在保持精度的同时将速度提升了8倍。DimeNet在QM9数据集上取得了当时最佳的性能。
- 论文: Gasteiger et al., *ICLR* 2020；Gasteiger et al., *NeurIPS ML for Molecules Workshop* 2020（DimeNet++）
- GitHub: https://github.com/klicperajo/dimenet

**ALIGNN**（Choudhary & DeCost, 2021）

ALIGNN（Atomistic Line Graph Neural Network）由NIST开发，在CGCNN的晶体图基础上引入了线图（Line Graph）概念，以显式地编码三体相互作用（原子间角度）。ALIGNN在JARVIS-DFT 2021数据集上取得形成能MAE 0.033 eV/atom（CGCNN为0.063 eV/atom），在Materials Project 2018数据集上取得形成能MAE 0.022 eV/atom（优于MEGNet的0.028 eV/atom和SchNet的0.035 eV/atom）。ALIGNN支持多种性质的预测，包括形成能、带隙、弹性常数、磁矩、介电常数、Seebeck系数等。
- 论文: Choudhary & DeCost, *npj Comput. Mater.* 7, 185 (2021)
- GitHub: https://github.com/usnistgov/alignn

**SchNet**（用于分子性质预测）

SchNet在QM9数据集上同时预测了13种量子化学性质，包括HOMO、LUMO、带隙、偶极矩、极化率、内能、焓、自由能、热容、零点振动能等。其连续滤波卷积的设计使其能够自然地处理连续空间中的原子位置。

---

### 1.3 快速筛选材料（High-Throughput Screening）

高通量材料的快速筛选是将深度学习模型与大型材料数据库相结合，以实现新功能材料的加速发现。传统的高通量DFT计算虽然已被广泛应用（如Materials Project、OQMD等数据库的建设），但由于DFT的计算成本，搜索空间仍然受限。深度学习模型可以作为"代理模型"（Surrogate Model），以远低于DFT的成本对海量候选材料进行预筛选，然后将最有前景的候选材料交由DFT精确验证。

#### 主要进展

**基于图神经网络的数据库筛选**：CGCNN、MEGNet、ALIGNN等训练好的模型可以直接应用于Materials Project、OQMD、AFLOW等大型数据库中的所有已知结构，快速预测其目标性质，进而筛选出具有特定性质（如宽带隙、高介电常数、低热导率等）的候选材料。

**主动学习与贝叶斯优化**：将深度学习模型与主动学习（Active Learning）策略相结合，模型在预测的同时估计其不确定性，优先选择不确定性最高的候选材料进行DFT验证，然后将新数据加入训练集迭代更新模型。这种方法可以高效地探索广阔的化学空间。例如，DeepMD团队开发的Deep Potential GENerator（DP-GEN）框架使用主动学习策略自动生成训练数据，已在多种材料体系上成功应用。

**逆向设计（Inverse Design）**：除了从结构预测性质（正向预测），深度学习还可以用于从目标性质反推最优结构（逆向设计）。变分自编码器（VAE）、生成对抗网络（GAN）、扩散模型等生成模型被用于生成具有目标性质的新晶体结构或分子。SchNet团队开发的cG-SchNet（conditional generative SchNet）能够根据目标性质生成分子结构。

**多保真度建模**：MEGNet等模型支持多保真度数据（如低精度的快速DFT计算和高精度的慢速DFT计算），在筛选过程中可以充分利用不同质量的数据源，降低整体计算成本。

---

## 第二部分：常用公开数据库

以下表格汇总了深度学习在材料科学中常用的公开数据库，数据量截至2022年初（或可获取的最近数据）。

| 数据库名称 | 主要内容 | 数据量（截至2022年初） | 官网/数据访问链接 |
|:---|:---|:---|:---|
| **Materials Project** | 无机化合物的DFT计算数据（形成能、带隙、弹性常数、压电常数等）及晶体结构 | >130,000 种无机化合物；约35,000 种分子 | [https://materialsproject.org](https://materialsproject.org) |
| **OQMD**（Open Quantum Materials Database） | DFT计算的热力学和结构性质（形成能、相稳定性等） | >1,000,000 种化合物 | [https://oqmd.org](https://oqmd.org) |
| **AFLOW**（Automatic FLOW for Materials Discovery） | 高通量DFT计算的无机化合物性质（电子结构、热力学、弹性、热电等） | >3,500,000 种化合物 | [https://aflowlib.org](https://aflowlib.org) |
| **ICSD**（Inorganic Crystal Structure Database） | 已发表的无机晶体结构数据（实验和理论） | >210,000 种晶体结构 | [https://icsd.products.fiz-karlsruhe.de/](https://icsd.products.fiz-karlsruhe.de/) |
| **COD**（Crystallography Open Database） | 开源晶体结构数据库（有机、无机、金属有机化合物及矿物） | >475,000 种晶体结构 | [https://www.crystallography.net/cod/](https://www.crystallography.net/cod/) |
| **QM9** | 小有机分子的量子化学性质（HOMO, LUMO, 带隙, 偶极矩, 极化率等13种性质） | ~134,000 种小有机分子（含最多9个重原子：C, N, O, F） | [https://doi.org/10.1038/sdata.2014.22](https://doi.org/10.1038/sdata.2014.22) |
| **MD17** | 小有机分子的从头算分子动力学轨迹（能量和受力） | 8 种小有机分子（苯、尿嘧啶、萘、阿司匹林、水杨酸、丙二醛、乙醇、甲苯） | [https://www.sgdml.org/](https://www.sgdml.org/)（sGDML项目页面） |
| **JARVIS-DFT** | 高通量DFT计算的晶体结构及多种性质（形成能、带隙、弹性常数、磁矩、介电常数等） | >75,000 种材料，约400万能量-力数据点 | [https://jarvis.nist.gov/](https://jarvis.nist.gov/) |
| **NOMAD**（Novel Materials Discovery） | 大规模计算材料科学档案（包含多种代码的DFT计算结果） | >1亿条总能计算记录 | [https://nomad-lab.eu/](https://nomad-lab.eu/) |
| **Materials Cloud** | 二维材料、拓扑材料等特定类别材料的结构与性质数据 | 数千种二维材料及拓扑材料 | [https://www.materialscloud.org/](https://www.materialscloud.org/) |

---

## 第三部分：常用软件包

以下表格汇总了基于深度学习的材料科学软件包，信息截至2022年初。

| 软件包名称 | 主要应用领域 | 支持的材料类型 | 开源代码库链接 |
|:---|:---|:---|:---|
| **CGCNN** | 晶体性质预测（形成能、带隙、体模量、剪切模量等） | 无机晶体 | [https://github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn) |
| **SchNetPack** | 力场开发、分子/材料性质预测、MD模拟 | 分子、晶体材料 | [https://github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack) |
| **MEGNet** | 通用性质预测（形成能、带隙、弹性常数等），多保真度建模 | 分子、无机晶体 | [https://github.com/materialsvirtuallab/megnet](https://github.com/materialsvirtuallab/megnet)（已归档，建议迁移至matgl） |
| **matgl** | 图深度学习通用库：性质预测、力场开发、结构弛豫 | 晶体、分子 | [https://github.com/materialsvirtuallab/matgl](https://github.com/materialsvirtuallab/matgl) |
| **DeePMD-kit** | 力场开发、大规模MD模拟 | 有机分子、金属、半导体、绝缘体等 | [https://github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| **NequIP** | 等变原子间势能开发、MD模拟 | 分子、固体 | [https://github.com/mir-group/nequip](https://github.com/mir-group/nequip) |
| **ALIGNN** | 晶体性质预测、通用力场（ALIGNN-FF） | 无机晶体 | [https://github.com/usnistgov/alignn](https://github.com/usnistgov/alignn) |
| **DimeNet** | 分子性质预测（QM9等基准） | 有机分子 | [https://github.com/klicperajo/dimenet](https://github.com/klicperajo/dimenet)（建议使用DimeNet++或GemNet） |
| **GemNet** | 分子能量和受力预测、MD模拟 | 有机分子 | [https://github.com/TUM-DAML/gemnet_pytorch](https://github.com/TUM-DAML/gemnet_pytorch) |
| **M3GNet** | 通用原子间势能、结构弛豫、MD模拟、性质预测 | 无机晶体（覆盖周期表） | [https://github.com/materialsvirtuallab/m3gnet](https://github.com/materialsvirtuallab/m3gnet)（已归档，建议迁移至matgl） |
| **matminer** | 材料数据挖掘与特征工程（数据获取、特征化、预处理） | 晶体、合金等凝聚态材料 | [https://github.com/hackingmaterials/matminer](https://github.com/hackingmaterials/matminer) |
| **DeepChem** | 药物发现、量子化学、材料科学（通用深度学习工具链） | 有机分子、蛋白质、材料 | [https://github.com/deepchem/deepchem](https://github.com/deepchem/deepchem) |

---

## 参考与说明

1. 本报告中所有数据量均为截至2022年初的近似值。各数据库处于持续增长中，当前数据量可能已有显著增加。
2. 软件包的状态（如"已归档"）以报告编写时的最新信息为准。标记为"已归档"的软件包（MEGNet、M3GNet）已被其后继项目（matgl）所取代，建议新用户使用matgl。
3. 本报告涉及的主要模型按时间线排列：
   - **2017**: SchNet
   - **2018**: CGCNN, DeepMD, SchNetPack
   - **2019**: MEGNet, PaiNN (SchNet改进版), matminer
   - **2020**: DimeNet, DimeNet++
   - **2021**: ALIGNN, GemNet, DeepChem 2.x
   - **2022初**: NequIP, M3GNet, matgl
4. 本报告未引用 Choudhary 等人于2022年发表的综述论文 *"Recent advances and applications of deep learning methods in materials science"*（发表于 *npj Computational Materials*），所有信息均来自各模型原始论文、官方文档及公开数据库网站。

---

*报告生成日期：2026年6月*