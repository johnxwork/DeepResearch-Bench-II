# 深度学习在材料科学中的原子级应用综述

> **报告时间范围**：截至2022年初（部分方法在2022年上半年发表的也酌情纳入）
> **关注重点**：基于原子结构（atomistic structure）的深度学习预测方法

---

## 第一部分：应用综述

近年来，深度学习在材料科学领域取得了显著进展，尤其是在基于原子结构进行预测的任务中。与传统的密度泛函理论（DFT）计算相比，深度学习模型可以在保持接近量子力学精度的同时，将计算速度提升数个数量级。这主要得益于图神经网络（Graph Neural Networks, GNNs）等能够自然捕捉原子间相互作用关系的方法。以下从三个主要应用方向进行综述。

### 1.1 力场开发（Force Field Development）

传统的经典力场（如Lennard-Jones、EAM、ReaxFF）虽然计算速度快，但精度有限，难以描述复杂的化学环境。深度学习方法通过学习高精度量子力学计算（通常为DFT）产生的能量和力数据，构建机器学习力场（ML-FF），在保持接近DFT精度的同时大幅提升计算速度。

#### 代表性方法

**DeepMD（Deep Potential Molecular Dynamics）** 是这一方向最具代表性的工作之一。由鄂维南团队开发的DeepMD-kit通过深度神经网络学习原子环境的描述符，预测原子所受的力和系统总能量。DeepMD采用了对原子局部环境进行对称性保持的表示方法，其核心创新在于使用了一个基于原子间距离的平滑截断函数来构建局部坐标系。DeepMD已成功应用于水相图模拟、高温高压材料等体系，并支持与LAMMPS、GROMACS等主流分子动力学软件对接。该方法的DeePMD-SE（smooth edition）版本在2022年进一步提升了精度和稳定性。

**SchNet** 由Schütt等人提出，是一种基于连续滤波卷积（continuous-filter convolution）的图神经网络架构。SchNet采用连续卷积核来建模原子间距离，使得模型能够自然地处理连续的原子间距离信息，而不需要将其离散化。SchNetPack工具包集成了SchNet以及后续的PaiNN等模型，支持分子动力学、路径积分分子动力学等功能。

**NequIP（Neural Equivariant Interatomic Potentials）** 由Batzner等人于2022年提出，是一种基于E(3)等变图神经网络的力场模型。与传统的对原子坐标进行标量化处理不同，NequIP直接在旋转群上进行表示学习，使得模型天然满足三维旋转等变性。这一突破性设计使得NequIP在数据效率上显著优于传统方法——用更少的训练数据即可达到同等的精度，被认为是机器学习力场领域的里程碑式工作。

**PaiNN（Polarizable Atom Interaction Neural Network）** 是Schütt等人在SchNet基础上的改进，引入了等变消息传递机制，同时传递标量和向量信息，能够更准确地预测分子偶极矩和极化率等矢量性质。

**DimeNet/DimeNet++** 由Klicpera等人提出，引入了方向性消息传递（directional message passing），在分子图中同时利用原子间距离和键角信息构建消息。DimeNet++进一步优化了计算效率，比原版快约8倍同时精度提升约10%。其后续模型GemNet进一步扩展了这一思想。

**GAP（Gaussian Approximation Potential）** 由Csányi等人开发，采用基于核方法的高斯过程回归，结合SOAP（Smooth Overlap of Atomic Positions）描述符来构建原子间相互作用势。GAP在碳、硅、钨等单质系统中取得了与DFT相当的精度的力场。

**ANI（ANAKIN-ME）** 系列由Roitberg团队开发，使用修改的Behler-Parrinello对称函数作为原子环境描述符，结合深度神经网络预测分子能量。TorchANI是其PyTorch实现，ANI-1模型覆盖了C、H、N、O四种元素，ANI-2x扩展到更多元素。

**CHGNet** 由Deng等人于2022年提出，是一种基于电荷信息的图神经网络，引入了原子的电荷特征作为额外的物理约束，使模型能够更准确地描述带电体系的能量和力。

**M3GNet** 是Materials Virtual Lab开发的力场模型，在MEGNet基础上引入了三体相互作用，能够进行大规模分子动力学模拟和结构弛豫，被整合到MatGL库中。

### 1.2 直接材料属性预测（Direct Property Prediction）

在材料属性预测方面，深度学习模型直接从晶体结构（原子坐标和晶格参数）出发，预测材料的宏观或微观性质，省去了昂贵的DFT计算步骤。

#### 代表性方法

**CGCNN（Crystal Graph Convolutional Neural Networks）** 由Xie和Grossman于2018年提出，是该领域的开创性工作。CGCNN将晶体结构表示为图，其中原子为节点、原子间键为边，通过图卷积操作提取结构特征，然后预测材料的形成能、带隙、体积模量等性质。CGCNN在Materials Project数据库上的预测精度达到了可实用水平。

**MEGNet（MatErials Graph Network）** 由Chen等人于2019年提出，借鉴了DeepMind的图网络思想，在原子和键的基础上增加了全局状态向量（state attribute），使模型能够显式地编码温度、压力等全局信息。MEGNet在分子和晶体两种体系上均表现出色，可以预测分子QM9数据集上的13个量子化学性质以及晶体材料的形成能、带隙等性质。

**ALIGNN（Atomistic Line Graph Neural Network）** 由Choudhary和DeCost于2021年提出，在传统的二分图（bond graph）基础上引入了线图（line graph）来显式建模三体相互作用（键角）。ALIGNN在Matbench等多个基准测试中取得了当时最先进的性能。其力场版本ALIGNN-FF可覆盖元素周期表中89种元素的任意组合。

**iCGCNN（improved CGCNN）** 等改进方法在CGCNN的基础上引入了注意机制、多任务学习等策略，进一步提升了预测精度。

### 1.3 高通量筛选与逆向设计（High-Throughput Screening & Inverse Design）

深度学习模型的高计算效率使其成为高通量筛选和逆向材料设计的理想工具。

#### 高通量筛选

在材料筛选中，训练好的深度学习模型可以快速评估大规模候选材料库中的目标性质，大幅缩小需要后续DFT精确计算或实验验证的材料范围。例如，CGCNN和MEGNet已被用于筛选新型电池材料、热电材料和光伏材料等。结合主动学习（active learning），模型可以在迭代中不断选择最有价值的候选材料进行昂贵计算，实现高效的材料发现。

#### 逆向设计

逆向设计旨在从目标性质出发，反向生成具有该性质的材料结构。这一方向主要使用生成模型：

- **变分自编码器（VAE）**：将晶体结构编码到潜在空间，然后在潜在空间中进行优化或采样，解码生成新结构
- **生成对抗网络（GAN）**：用于生成新的晶体结构或分子结构
- **自回归模型**：如使用RNN或Transformer逐原子生成晶体结构
- **扩散模型**：在2021-2022年开始被引入到材料生成领域

此外，贝叶斯优化（Bayesian Optimization）与深度学习模型的结合也是材料设计中常用的策略，通过迭代优化来平衡探索（exploration）与利用（exploitation）。

---

## 第二部分：常用公开数据库

| 数据库名称 | 数据量规模 | 数据内容简介 | 官网/访问链接 |
|:---|:---|:---|:---|
| **Materials Project** | ~154,000种无机化合物 | DFT计算的晶体结构、形成能、带隙、弹性常数、压电性质等 | [materialsproject.org](https://materialsproject.org) |
| **OQMD**（Open Quantum Materials Database） | ~1,000,000+种化合物 | DFT计算的热力学和结构性质，支持相图构建 | [oqmd.org](https://oqmd.org) |
| **AFLOW**（Automatic FLOW） | ~3,500,000+种材料体系 | DFT计算的结构、电子、热力学、力学等性质 | [aflowlib.org](https://aflowlib.org) |
| **NOMAD**（Novel Materials Discovery） | ~19,000,000条计算记录，~4,300,000种材料 | 汇集多种代码的DFT计算原始数据，支持数据共享与再现 | [nomad-lab.eu](https://nomad-lab.eu) |
| **QM9** | 133,885个有机小分子 | B3LYP/6-31G(2df,p)水平下的几何结构、能量、偶极矩、极化率、频率等13个量子化学性质 | [quantum-machine.org/datasets/](https://quantum-machine.org/datasets/) |
| **MD17** | 8种小分子，每种150k-1M个构象 | PBE+vdW-TS水平下的分子动力学轨迹，包含总能量和原子力 | [sgdml.org/#datasets](http://www.sgdml.org/#datasets) |
| **ANI-1 / ANI-1x / ANI-1ccx** | ANI-1: ~20M非平衡构象；ANI-1x: ~5M构象 | ωB97x/6-31G(d)水平下的有机分子（C, H, N, O）能量和力 | [github.com/aiqm](https://github.com/aiqm) |
| **Open Catalyst（OC20/OC22）** | ~1,300,000个分子弛豫轨迹，~260,000,000次DFT计算 | 催化剂表面吸附分子的结构弛豫数据，用于发现新型可再生能源催化剂 | [opencatalystproject.org](https://opencatalystproject.org) |
| **Matbench** | 13个不同的材料性质预测任务 | 标准化基准测试集，涵盖晶体结构预测的各种任务（分类与回归） | [matbench.materialsproject.org](https://matbench.materialsproject.org) |
| **JARVIS-DFT** | ~55,000+种材料 | DFT计算的结构、电子、力学、光学、输运性质数据库 | [jarvis.nist.gov](https://jarvis.nist.gov) |

---

## 第三部分：常用软件包

| 软件包名称 | 主要应用领域 | 支持的材料类型 | 开源代码库 |
|:---|:---|:---|:---|
| **DeepMD-kit** | 力场开发、分子动力学模拟 | 分子、固体、液体、团簇（支持多种元素） | [github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| **SchNetPack** | 力场开发、分子性质预测、分子动力学 | 分子、材料 | [github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack) |
| **NequIP** | 等变力场开发、分子动力学模拟 | 分子、固体 | [github.com/mir-group/nequip](https://github.com/mir-group/nequip) |
| **CGCNN** | 晶体材料性质预测 | 无机晶体 | [github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn) |
| **MEGNet** | 通用性质预测（分子+晶体） | 分子、无机晶体 | [github.com/materialsvirtuallab/megnet](https://github.com/materialsvirtuallab/megnet) |
| **MatGL**（Materials Graph Library） | 通用性质预测、力场开发、分子动力学 | 分子、晶体、固体 | [github.com/materialsvirtuallab/matgl](https://github.com/materialsvirtuallab/matgl) |
| **ALIGNN** | 性质预测、力场开发（ALIGNN-FF） | 分子、晶体（覆盖89种元素） | [github.com/usnistgov/alignn](https://github.com/usnistgov/alignn) |
| **TorchANI** | 力场开发、分子性质预测 | 有机分子（C, H, N, O, S, F, Cl） | [github.com/aiqm/torchani](https://github.com/aiqm/torchani) |
| **GAP/QUIP** | 力场开发（高斯近似势） | 分子、固体、团簇 | [github.com/libAtoms/GAP](https://github.com/libAtoms/GAP) |
| **DimeNet** | 分子性质预测 | 有机小分子 | [github.com/gasteigerjo/dimenet](https://github.com/gasteigerjo/dimenet) |
| **AMP**（Atomistic Machine-learning Package） | 力场开发、性质预测 | 分子、固体、表面 | [gitlab.com/ampere/amp](https://gitlab.com/ampere/amp) |
| **PaiNN** | 力场开发、分子性质预测 | 分子、材料 | 集成于 [SchNetPack](https://github.com/atomistic-machine-learning/schnetpack) |
| **CHGNet** | 力场开发、分子动力学 | 固体（含带电体系） | [github.com/CederGroupHub/chgnet](https://github.com/CederGroupHub/chgnet) |
| **M3GNet** | 力场开发、分子动力学、结构弛豫 | 固体、晶体 | 集成于 [MatGL](https://github.com/materialsvirtuallab/matgl) |
| **QUANTUM ESPRESSO**（支持ML） | DFT计算（提供深度学习模型训练数据） | 分子、固体、表面 | [github.com/QEF/q-e](https://github.com/QEF/q-e) |

---

## 主要参考文献

1. Behler, J., & Parrinello, M. (2007). Generalized neural-network representation of high-dimensional potential-energy surfaces. *Physical Review Letters*, 98(14), 146401.
2. Schütt, K. T., et al. (2017). SchNet: A continuous-filter convolutional neural network for modeling quantum interactions. *Advances in Neural Information Processing Systems*, 30.
3. Xie, T., & Grossman, J. C. (2018). Crystal graph convolutional neural networks for an accurate and interpretable prediction of material properties. *Physical Review Letters*, 120(14), 145301.
4. Chen, C., et al. (2019). Graph networks as a universal machine learning framework for molecules and crystals. *Chemistry of Materials*, 31(9), 3564-3572.
5. Zhang, L., et al. (2018). Deep potential molecular dynamics: a scalable model with the accuracy of quantum mechanics. *Physical Review Letters*, 120(14), 143001.
6. Klicpera, J., Groß, J., & Günnemann, S. (2020). Directional message passing for molecular graphs. *International Conference on Learning Representations (ICLR)*.
7. Batzner, S., et al. (2022). E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials. *Nature Communications*, 13, 2453.
8. Schütt, K. T., Unke, O. T., & Gastegger, M. (2021). Equivariant message passing for the prediction of tensorial properties and molecular spectra. *International Conference on Machine Learning (ICML)*.
9. Choudhary, K., & DeCost, B. (2021). Atomistic line graph neural network for improved materials property predictions. *npj Computational Materials*, 7, 185.
10. Smith, J. S., et al. (2017). ANI-1: an extensible neural network potential with DFT accuracy at force field computational cost. *Chemical Science*, 8(4), 3192-3203.
11. Bartók, A. P., et al. (2010). Gaussian approximation potentials: The accuracy of quantum mechanics, without the electrons. *Physical Review Letters*, 104(13), 136403.
12. Ramakrishnan, R., et al. (2014). Quantum chemistry structures and properties of 134 kilo molecules. *Scientific Data*, 1, 140022.
13. Chmiela, S., et al. (2017). Machine learning of accurate energy-conserving molecular force fields. *Science Advances*, 3(5), e1603015.
14. Jain, A., et al. (2013). The Materials Project: A materials genome approach to accelerating materials innovation. *APL Materials*, 1(1), 011002.
15. Saal, J. E., et al. (2013). Materials design and discovery with high-throughput density functional theory: the open quantum materials database (OQMD). *JOM*, 65, 1501-1509.
16. Curtarolo, S., et al. (2012). AFLOW: An automatic framework for high-throughput materials discovery. *Computational Materials Science*, 58, 218-226.
17. Draxl, C., & Scheffler, M. (2019). The NOMAD laboratory: from data sharing to artificial intelligence. *Journal of Physics: Materials*, 2(3), 036001.
18. Chanussot, L., et al. (2021). Open Catalyst 2020 (OC20) dataset and community challenges. *ACS Catalysis*, 11(10), 6059-6072.
19. Dunn, A., et al. (2020). Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm. *npj Computational Materials*, 6, 138.
20. Deng, B., et al. (2023). CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling. *Nature Machine Intelligence*, 5, 1031-1041.

---

> **说明**：本报告内容基于截至2022年初的公开文献和在线资源整理。部分方法（如NequIP、CHGNet、M3GNet等）虽然在2022年正式发表，但其预印本在2021年已广泛传播，因此也酌情纳入综述范围。数据库规模数据以各数据库官方公布的最新统计数据为准，具体数值可能随时间变化。