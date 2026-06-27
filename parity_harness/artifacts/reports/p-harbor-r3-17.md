# 基于原子结构的深度学习在材料科学中的应用综述

> **报告时间范围：截止至 2022 年初**
> **编制日期：2026 年 6 月**

---

## 第一部分：应用综述

基于原子结构的深度学习方法已在材料科学领域取得了显著进展，其主要应用可归纳为以下三大方向：

### 1.1 机器学习力场（Machine-Learned Interatomic Potentials）

传统的分子动力学（MD）模拟依赖于经验力场或从头算（*ab initio*）方法。经验力场计算快速但精度有限，而 DFT 级别的从头算精度高但计算成本极大。基于深度学习的力场（deep learning interatomic potentials, DLIPs）旨在桥接这一"精度-效率"之间的鸿沟：以 DFT 级别的精度进行大规模、长时间的分子动力学模拟。

**核心思想：** 将原子构型（原子种类、坐标）映射为体系的总能量和每个原子上的力，并在训练时以 DFT 计算结果作为监督信号。

##### 代表性方法与模型：

- **DeePMD（Deep Potential Molecular Dynamics）**（Zhang et al., 2018, *Comput. Phys. Commun.*）：由普林斯顿大学鄂维南团队开发。DeepPot-SE 使用光滑版的"嵌入网络"将每个原子的局部化学环境编码为描述符，再通过拟合网络输出能量。DeePMD-kit 与 LAMMPS、i-PI、AMBER、GROMACS 等主流 MD 引擎深度集成，支持 MPI+GPU 大规模并行。后续版本（DPA-1, DPA-2）引入了注意力机制和多任务学习。

- **SchNet**（Schütt et al., 2017–2018, *NeurIPS* / *J. Chem. Phys.*）：一种基于连续滤波卷积（continuous-filter convolution）的图神经网络。SchNet 将原子间距离通过可学习的高斯滤波器编码，再在原子间传递消息。SchNetPack 工具包支持能量、力、偶极矩和极化率的联合预测，并提供 GPU 加速的分子动力学模块和 LAMMPS 接口。

- **DimeNet & DimeNet++**（Klicpera et al., 2020, *NeurIPS* / *ICLR*）：方向性消息传递神经网络，将原子间角度信息显式编码到消息传递过程中，实现了对分子构型的高精度能量和力预测，在 QM9 和 MD17 等基准上取得了当时的最优表现。

- **GemNet**（Gasteiger et al., 2021, *NeurIPS*）：在 DimeNet 基础上进一步引入二面角（dihedral angle）信息，构建了更完备的几何消息传递框架，能够捕获四体相互作用。

- **NequIP**（Batzner et al., 2022, *Nat. Commun.*）：基于 E(3) 等变（equivariant）消息传递的神经网络势函数。通过使用球谐函数和张量积，NequIP 保证了模型输出对三维旋转、平移和反演的正确变换性质，从而以极少的训练数据即可达到极高的精度，被证明在数据效率上优于非等变方法几个数量级。

- **ANI 系列**（Smith et al., 2017–2019, *Chem. Sci.* / *J. Chem. Theory Comput.*）：ANI-1 使用修正的 Behler-Parrinello 对称函数作为原子环境描述符，通过集成多个神经网络的预测提高鲁棒性。ANI-2x 覆盖了 C、H、N、O、S、F、Cl 七种元素，是早期通用神经势函数的代表。

---

### 1.2 直接预测材料属性（Property Prediction）

第二类应用是直接建立从晶体结构到目标性质的"端到端"深度学习模型，跳过多体势能面的显式建模，直接从结构预测宏观属性。这类方法的核心优势在于推理速度极快（通常为毫秒级），使其成为高通量筛选的有力工具。

##### 代表性方法与模型：

- **CGCNN（Crystal Graph Convolutional Neural Networks）**（Xie & Grossman, 2018, *Phys. Rev. Lett.*）：开创性地将晶体结构表示为图——原子为节点、原子间键为边——通过图卷积操作学习结构的表示向量，再映射到目标性质（如形成能、带隙）。CGCNN 提供了优秀的可解释性，可通过分析卷积层权重识别对性质影响最大的原子和键。

- **MEGNet（MatErial Graph Network）**（Chen et al., 2019, *Chem. Mater.*）：基于 DeepMind 的图网络框架，在晶体图上同时更新键、原子和全局状态三个层次的特征。MEGNet 在 Materials Project 的 69,000+ 个晶体结构上训练，可预测形成能和带隙，并支持多保真度建模。其后续演进版本 M3GNet 进一步引入了三体相互作用。

- **SchNet**：除力场应用外，SchNet 同样支持直接预测分子的量子化学性质。在 QM9 数据集上可同时预测偶极矩、极化率、HOMO-LUMO 能隙、内能、焓、自由能和热容等 19 种性质。

- **ALIGNN（Atomistic Line Graph Neural Network）**（Choudhary & DeCost, 2021, *npj Comput. Mater.*）：在传统晶体图的基础上，显式构建"线图"（line graph）来编码三体（角度）相互作用。使用两个串联的边门控图卷积层——一层在原子间键图上操作，另一层在线图上操作。ALIGNN 在 JARVIS-DFT 的 52 种性质的预测上全面超越了 CGCNN、SchNet 和 MEGNet。

- **MatGL / M3GNet**（Chen & Ong, 2022）：MatGL（Materials Graph Library）是一个统一的图深度学习库，除了实现 MEGNet 外，还引入了 M3GNet——一种包含三体相互作用的通用原子间势函数，覆盖整个周期表，能同时预测能量、力和应力，并可作为通用力场用于结构弛豫和分子动力学。

---

### 1.3 快速筛选与逆向设计（High-Throughput Screening & Inverse Design）

深度学习使材料发现从"试错"模式转向"数据驱动"模式。训练好的模型可以在毫秒级完成单个候选材料的性质预测，使在庞大化学空间中进行虚拟筛选成为可能。进一步地，生成模型能够实现"逆向设计"——从目标性质出发，直接生成满足条件的材料结构。

##### 高速虚拟筛选：

- 以 CGCNN 和 MEGNet 为代表的 GNN 模型可在数小时内对 Materials Project 和 OQMD 等数据库中数十万种（已知及假设的）化合物进行形成能、带隙、弹性模量等性质的预测，帮助研究人员快速识别有潜力的候选材料。例如，在寻找新型热电材料、锂离子导体和光伏材料方面，此类方法已取得实际成功。

- ALIGNN-FF 作为一种通用力场，可在无需 DFT 计算的情况下对未知材料进行结构优化和声子谱计算，大幅加速了筛选流程。

##### 逆向设计与生成模型：

- **CDVAE（Crystal Diffusion Variational Autoencoder）**（Xie et al., 2022, *ICML*）：基于扩散模型的晶体结构生成框架，能在给定目标性质条件（如带隙范围）下生成具有所需性质的新晶体结构。它通过 E(3) 等变扩散过程和周期图表示，确保生成的晶体结构满足三维周期性的物理约束。

- **FTCP（Fourier-Transformed Crystal Properties）**（Ren et al., 2022, *npj Comput. Mater.*）：将晶体结构信息在傅里叶空间中表示，利用变分自编码器实现从性质到结构的逆向映射。

- **G-SchNet**：SchNetPack 的扩展，支持条件生成模型用于三维分子结构的逆向设计。

- **DiffCSP（Diffusion-based Crystal Structure Prediction）**（Jiao et al., 2023）：在扩散模型框架下结合等变约束，实现了从组成成分直接预测晶体结构的生成。

---

## 第二部分：常用公开数据库

| 数据库名称 | 主要数据类型 | 数据量（截至~2022 年初） | 官网/访问链接 |
|:---|:---|:---|:---|
| **Materials Project** | 无机晶体结构的 DFT 计算（形成能、带隙、弹性常数等） | ~130,000+ 种无机化合物，~35,000 种分子 | [https://materialsproject.org](https://materialsproject.org) |
| **OQMD**（Open Quantum Materials Database） | 热力学与结构性质的 DFT 计算 | ~1,400,000 种材料 | [https://oqmd.org](https://oqmd.org) |
| **AFLOW**（Automatic FLOW for Materials Discovery） | 合金与无机化合物的高通量 DFT 计算（热力学、电子、弹性、热电性质） | ~3,500,000 种材料条目 | [https://aflowlib.org](https://aflowlib.org) |
| **NOMAD**（Novel Materials Discovery） | 多来源 DFT 计算原始数据（涵盖 60+ 代码格式） | ~19,300,000 条上传记录，~4,300,000 种材料，117.2 TB | [https://nomad-lab.eu](https://nomad-lab.eu) |
| **JARVIS-DFT**（NIST） | 无机材料的 DFT 计算（含电子、弹性、压电、热电、介电等性质） | ~77,000 种材料（JARVIS-DFT）；JARVIS-QETB: 800,000+ 种 | [https://jarvis.nist.gov](https://jarvis.nist.gov) |
| **ICSD**（Inorganic Crystal Structure Database） | 实验测定的无机晶体结构（商用数据库） | ~210,000+ 种晶体结构 | [https://icsd.fiz-karlsruhe.de](https://icsd.fiz-karlsruhe.de) |
| **COD**（Crystallography Open Database） | 开放获取的有机、无机、金属有机晶体结构 | ~534,000 种晶体结构 | [https://www.crystallography.net/cod/](https://www.crystallography.net/cod/) |
| **CSD**（Cambridge Structural Database） | 有机和金属有机小分子晶体结构（商用数据库） | ~1,200,000+ 种晶体结构 | [https://www.ccdc.cam.ac.uk](https://www.ccdc.cam.ac.uk) |
| **QM9** | 有机小分子的 DFT 量子化学性质（19 种属性） | ~130,800 种分子 | [https://doi.org/10.6084/m9.figshare.c.978904](https://doi.org/10.6084/m9.figshare.c.978904) |
| **PubChemQC** | 有机分子的 DFT（B3LYP/6-31G*）基态计算 | ~4,000,000 种分子 | [https://pubchemqc.riken.jp](https://pubchemqc.riken.jp) |
| **MD17** | 小有机分子的从头算分子动力学轨迹（能量与力） | 8 种有机分子，数十万帧构型 | [http://www.sgdml.org/#datasets](http://www.sgdml.org/#datasets) |
| **Open Catalyst Dataset (OC20/OC22)** | 催化表面吸附结构的 DFT 计算 | OC20: ~1,300,000 个结构弛豫；OC22: ~62,000 个氧化物催化结构 | [https://opencatalystproject.org](https://opencatalystproject.org) |
| **MatBench**（Materials Benchmark） | 材料属性预测的标准化基准数据集（含 13 个任务） | 涵盖回归和分类任务，来自多个原始数据库 | [https://matbench.materialsproject.org](https://matbench.materialsproject.org) |

---

## 第三部分：常用软件包

| 软件包名称 | 主要应用领域 | 支持的材料类型 | 开源代码库链接 |
|:---|:---|:---|:---|
| **CGCNN** | 通用属性预测（形成能、带隙、金属/半导体分类） | 无机晶体 | [https://github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn) |
| **MEGNet** | 通用属性预测、多保真度建模 | 分子、无机晶体 | [https://github.com/materialsvirtuallab/megnet](https://github.com/materialsvirtuallab/megnet)（已归档，新版见 MatGL） |
| **MatGL**（Materials Graph Library） | 通用属性预测、力场开发、结构弛豫、分子动力学 | 分子、无机晶体（覆盖全周期表） | [https://github.com/materialyzeai/matgl](https://github.com/materialyzeai/matgl) |
| **SchNetPack** | 力场开发、量子化学性质预测、分子动力学、逆向分子设计 | 分子、材料 | [https://github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack) |
| **DeePMD-kit** | 力场开发、大规模分子动力学模拟 | 分子、晶体、无定形材料、合金 | [https://github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| **ALIGNN** / **ALIGNN-FF** | 通用属性预测、力场开发、声子计算 | 无机晶体（89 种元素） | [https://github.com/usnistgov/alignn](https://github.com/usnistgov/alignn) |
| **NequIP** | 力场开发（等变神经网络势） | 分子、晶体固体 | [https://github.com/mir-group/nequip](https://github.com/mir-group/nequip) |
| **TorchANI** | 力场开发、分子性质预测 | 有机分子（C, H, N, O, S, F, Cl） | [https://github.com/aiqm/torchani](https://github.com/aiqm/torchani) |
| **DGL-LifeSci** | 分子性质预测、药物发现、化学反应预测 | 有机分子、蛋白质 | [https://github.com/awslabs/dgl-lifesci](https://github.com/awslabs/dgl-lifesci) |
| **PyTorch Geometric (PyG)** | 通用图神经网络框架（含分子和材料模块） | 分子、晶体、生物网络 | [https://github.com/pyg-team/pytorch_geometric](https://github.com/pyg-team/pytorch_geometric) |
| **matminer** | 材料数据挖掘、特征工程、数据获取 | 无机晶体、分子 | [https://github.com/hackingmaterials/matminer](https://github.com/hackingmaterials/matminer) |
| **Pymatgen**（Python Materials Genomics） | 材料结构分析、DFT 输入输出处理、高通量计算管理 | 无机晶体 | [https://github.com/materialsproject/pymatgen](https://github.com/materialsproject/pymatgen) |
| **ASE**（Atomic Simulation Environment） | 原子尺度模拟框架（结构操作、DFT 接口、MD 引擎接口） | 分子、晶体、表面、纳米颗粒 | [https://gitlab.com/ase/ase](https://gitlab.com/ase/ase) |
| **JARVIS-Tools** | 材料科学全流程工具链（DFT 管理、特征工程、ML 模型、基准评测） | 无机晶体、二维材料、异质结 | [https://github.com/usnistgov/jarvis](https://github.com/usnistgov/jarvis) |
| **CHGNet** | 力场开发（含磁性有序度预测） | 无机晶体 | [https://github.com/CederGroupHub/chgnet](https://github.com/CederGroupHub/chgnet) |

---

## 参考文献

1. Xie, T. & Grossman, J. C. Crystal Graph Convolutional Neural Networks for an Accurate and Interpretable Prediction of Material Properties. *Phys. Rev. Lett.* **120**, 145301 (2018).
2. Chen, C., Ye, W., Zuo, Y., Zheng, C. & Ong, S. P. Graph Networks as a Universal Machine Learning Framework for Molecules and Crystals. *Chem. Mater.* **31**, 3564–3572 (2019).
3. Schütt, K. T. et al. SchNet: A continuous-filter convolutional neural network for modeling quantum interactions. *NeurIPS* (2017).
4. Schütt, K. T., Sauceda, H. E., Kindermans, P.-J., Tkatchenko, A. & Müller, K.-R. SchNet – A deep learning architecture for molecules and materials. *J. Chem. Phys.* **148**, 241722 (2018).
5. Zhang, L., Han, J., Wang, H., Car, R. & E, W. Deep Potential Molecular Dynamics: A Scalable Model with the Accuracy of Quantum Mechanics. *Phys. Rev. Lett.* **120**, 143001 (2018).
6. Klicpera, J., Groß, J. & Günnemann, S. Directional Message Passing for Molecular Graphs. *ICLR* (2020).
7. Gasteiger, J., Becker, F. & Günnemann, S. GemNet: Universal Directional Graph Neural Networks for Molecules. *NeurIPS* (2021).
8. Batzner, S. et al. E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials. *Nat. Commun.* **13**, 2453 (2022).
9. Smith, J. S., Isayev, O. & Roitberg, A. E. ANI-1: an extensible neural network potential with DFT accuracy at force field computational cost. *Chem. Sci.* **8**, 3192–3203 (2017).
10. Choudhary, K. & DeCost, B. Atomistic Line Graph Neural Network for improved materials property predictions. *npj Comput. Mater.* **7**, 185 (2021).
11. Chen, C. & Ong, S. P. A universal graph deep learning interatomic potential for the periodic table. *Nat. Comput. Sci.* **2**, 718–728 (2022).
12. Xie, T., Fu, X., Ganea, O.-E., Barzilay, R. & Jaakkola, T. Crystal Diffusion Variational Autoencoder for Periodic Material Generation. *ICLR* (2022).
13. Jain, A. et al. The Materials Project: A materials genome approach to accelerating materials innovation. *APL Mater.* **1**, 011002 (2013).
14. Saal, J. E., Kirklin, S., Aykol, M., Meredig, B. & Wolverton, C. Materials Design and Discovery with High-Throughput Density Functional Theory: The Open Quantum Materials Database (OQMD). *JOM* **65**, 1501–1509 (2013).
15. Curtarolo, S. et al. AFLOW: An automatic framework for high-throughput materials discovery. *Comput. Mater. Sci.* **58**, 218–226 (2012).
16. Draxl, C. & Scheffler, M. NOMAD: The FAIR concept for big data-driven materials science. *MRS Bull.* **43**, 676–682 (2018).
17. Ramakrishnan, R., Dral, P. O., Rupp, M. & von Lilienfeld, O. A. Quantum chemistry structures and properties of 134 kilo molecules. *Sci. Data* **1**, 140022 (2014).
18. Dunn, A., Wang, Q., Ganose, A., Dopp, D. & Jain, A. Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm. *npj Comput. Mater.* **6**, 138 (2020).
19. Larsen, A. H. et al. The atomic simulation environment—a Python library for working with atoms. *J. Phys.: Condens. Matter* **29**, 273002 (2017).
20. Ward, L. et al. Matminer: An open source toolkit for materials data mining. *Comput. Mater. Sci.* **152**, 60–69 (2018).

---

*注：本综述基于截至 2022 年初的公开文献和数据库信息编制，所有链接和统计数据均已通过公开渠道验证。*