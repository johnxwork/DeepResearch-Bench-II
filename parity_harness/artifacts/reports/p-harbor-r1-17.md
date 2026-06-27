# Deep Learning in Materials Science: A Survey of Atomistic Structure-Based Methods

**Report Date: June 2026 | Coverage Period: Through Early 2022**

---

## Part 1: Application Survey

Deep learning models that operate directly on atomic structures—treating materials as graphs of atoms connected by bonds—have become a transformative paradigm in computational materials science. By learning representations directly from atomic coordinates and chemical species, these models bypass the need for hand-crafted descriptors and achieve state-of-the-art accuracy across a wide range of prediction tasks. The dominant architectural family is the **Graph Neural Network (GNN)**, which naturally represents atoms as nodes and interatomic bonds as edges in a graph. Three major application areas have emerged:

---

### 1.1 Development of Machine Learning Force Fields (Interatomic Potentials)

A central challenge in atomistic simulations is the trade-off between accuracy and computational cost. *Ab initio* methods like density functional theory (DFT) are accurate but scale poorly with system size, while classical force fields are fast but limited in accuracy and transferability. Machine learning interatomic potentials (MLIPs) bridge this gap by learning the potential energy surface directly from high-level quantum mechanical reference data.

**Key principle**: An MLIP learns a function $E(\mathbf{R}_1, \ldots, \mathbf{R}_N)$ that maps atomic positions to total energy, from which forces and stresses are derived via differentiation. The model must respect fundamental physical symmetries: invariance to translation, rotation, and permutation of like atoms.

#### Representative Models and Methods

**DeepMD (Deep Potential Molecular Dynamics)** — Introduced by Zhang, Han, Wang, Car, and E (2018), DeepMD constructs a neural network potential by decomposing the total energy into atomic contributions. Each atom's local environment is described by a symmetry-preserving descriptor matrix, which is then fed into a feed-forward neural network. The resulting potential achieves DFT-level accuracy at a fraction of the computational cost. DeepMD has been successfully applied to water, metals, and complex multi-component systems. The **DeepMD-kit** software package integrates with major MD engines (LAMMPS, GROMACS, AMBER, CP2K, i-PI, OpenMM) and supports GPU-accelerated, distributed training and inference.

- **Reference**: L. Zhang, J. Han, H. Wang, R. Car, and W. E, *Phys. Rev. Lett.* 120, 143001 (2018).
- **Code**: https://github.com/deepmodeling/deepmd-kit

**NequIP (Neural Equivariant Interatomic Potentials)** — Published by Batzner, Musaelian, Sun, Geiger, Mailoa, Kornbluth, Molinari, Smidt, and Kozinsky (2022, *Nature Communications*), NequIP leverages E(3)-equivariant neural networks to achieve exceptionally data-efficient learning of interatomic potentials. By explicitly encoding rotational equivariance into the message-passing layers using spherical harmonics and tensor products, NequIP requires orders of magnitude fewer training data than invariant models while achieving superior accuracy. The model set new benchmarks on the MD17 molecular dynamics dataset and demonstrated transferability to complex materials systems.

- **Reference**: S. Batzner, A. Musaelian, L. Sun, et al., *Nature Communications* 13, 2453 (2022).
- **Code**: https://github.com/mir-group/nequip

**MACE (Multi Atomic Cluster Expansion)** — Developed by Batatia, Kovacs, Simm, Ortner, and Csányi (2022), MACE combines the Atomic Cluster Expansion (ACE) framework with higher-order equivariant message passing. The architecture achieves state-of-the-art accuracy and data efficiency for interatomic potentials. MACE provides pre-trained foundation models (MACE-MP) covering 89 elements of the periodic table, trained on the Materials Project trajectory dataset (MPTrj).

- **Reference**: I. Batatia, D. P. Kovacs, G. Simm, C. Ortner, and G. Csányi, *Advances in Neural Information Processing Systems* 35 (2022).
- **Code**: https://github.com/ACEsuit/mace

**SchNet and PaiNN** — SchNet, introduced by Schütt, Kindermans, Sauceda, Chmiela, Tkatchenko, and Müller (2017, *NeurIPS*), was one of the first continuous-filter convolutional neural networks for modeling quantum interactions in molecules and materials. It uses interatomic distances as continuous convolutional filters applied to atom-centered features. PaiNN (Polarizable Atom Interaction Neural Network, Schütt et al., 2021) extends SchNet with equivariant message passing, incorporating directional information to predict vectorial and tensorial properties such as dipole moments and polarizabilities. Both models are implemented in the **SchNetPack** toolbox.

- **Reference**: K. T. Schütt, P.-J. Kindermans, H. E. Sauceda, S. Chmiela, A. Tkatchenko, and K.-R. Müller, *NeurIPS* (2017); K. T. Schütt, O. Unke, and M. Gastegger, *ICML* (2021).
- **Code**: https://github.com/atomistic-machine-learning/schnetpack

**GAP (Gaussian Approximation Potential)** — An early and influential framework by Bartók, Payne, Kondor, and Csányi (2010), GAP uses Gaussian process regression with the SOAP (Smooth Overlap of Atomic Positions) descriptor to construct interatomic potentials. It has been applied to elemental systems (carbon, silicon, tungsten) and alloys with high accuracy.

- **Reference**: A. P. Bartók, M. C. Payne, R. Kondor, and G. Csányi, *Phys. Rev. Lett.* 104, 136403 (2010).

**ANI (Accurate Neural Network Engine for Molecular Energies)** — Developed by Smith, Isayev, and Roitberg (2017), ANI uses a modified Behler–Parrinello symmetry function descriptor with a deep neural network to predict molecular energies. The ANI-1x and ANI-2x potentials cover organic molecules composed of H, C, N, O, and additional elements with near-DFT accuracy.

- **Reference**: J. S. Smith, O. Isayev, and A. E. Roitberg, *Chemical Science* 8, 3192–3203 (2017).
- **Code**: https://github.com/aiqm/torchani

---

### 1.2 Direct Prediction of Materials Properties

Instead of learning the full potential energy surface, this class of models directly predicts target properties (e.g., formation energy, band gap, bulk modulus, superconducting critical temperature) from the crystal structure. These models are typically trained on large DFT databases and serve as rapid surrogate models, enabling property estimation in milliseconds rather than hours.

#### Representative Models and Methods

**CGCNN (Crystal Graph Convolutional Neural Networks)** — Published by Xie and Grossman (2018, *Physical Review Letters*), CGCNN was a landmark work that introduced graph convolutions to crystal structure representations. In CGCNN, atoms are nodes in a graph, and edges represent bonds between atoms within a cutoff radius. A convolutional operation aggregates information from neighboring atoms, and after several layers, a pooling operation produces a crystal-level feature vector for property prediction. CGCNN demonstrated accurate prediction of formation energy, band gap, Fermi energy, bulk modulus, shear modulus, and Poisson's ratio across tens of thousands of compounds from the Materials Project.

- **Reference**: T. Xie and J. C. Grossman, *Phys. Rev. Lett.* 120, 145301 (2018).
- **Code**: https://github.com/txie-93/cgcnn

**MEGNet (MatErials Graph Network)** — Introduced by Chen, Ye, Zuo, Zheng, and Ong (2019, *Chemistry of Materials*), MEGNet adapts DeepMind's graph network framework to materials science. MEGNet updates three levels of information—atomic (node), bond (edge), and global state attributes—through iterative message passing. Pre-trained MEGNet models achieved state-of-the-art accuracy for predicting formation energy, band gap, bulk modulus, shear modulus, and Fermi energy for crystals from the Materials Project, as well as 13 molecular properties on the QM9 dataset. A key innovation was the use of multi-fidelity training, where models can learn from data at different levels of theory.

- **Reference**: C. Chen, W. Ye, Y. Zuo, C. Zheng, and S. P. Ong, *Chemistry of Materials* 31, 3564–3572 (2019).
- **Code**: https://github.com/materialsvirtuallab/megnet (archived; superseded by matgl)

**DimeNet (Directional Message Passing Neural Network)** — Developed by Klicpera, Groß, and Günnemann (2020, *ICLR*), DimeNet introduced directional information into message passing by considering both interatomic distances and bond angles. By embedding messages in a Fourier–Bessel basis and incorporating angular information, DimeNet achieves state-of-the-art accuracy on molecular property prediction benchmarks including QM9 and MD17. DimeNet++ further improved computational efficiency.

- **Reference**: J. Klicpera, J. Groß, and S. Günnemann, *ICLR* (2020).
- **Code**: https://github.com/klicperajo/dimenet

**ALIGNN (Atomistic Line Graph Neural Network)** — Introduced by Choudhary and DeCost (2021, *npj Computational Materials*), ALIGNN explicitly models both two-body (pair) and three-body (triplet) interactions by constructing a line graph from the bond graph of the crystal structure. Edge-gated graph convolution layers are applied sequentially to the line graph and bond graph. ALIGNN achieved state-of-the-art performance on the JARVIS-DFT benchmark (formation energy MAE of 0.033 eV/atom) and the Materials Project 2018 dataset. It supports prediction of over 50 properties including electronic, mechanical, thermal, and thermoelectric properties.

- **Reference**: K. Choudhary and B. DeCost, *npj Computational Materials* 7, 185 (2021).
- **Code**: https://github.com/usnistgov/alignn

**matgl (Materials Graph Library)** — Developed by the Materials Virtual Lab (2022, ongoing), matgl is a unified PyTorch + DGL (Deep Graph Library) framework for graph-based materials property prediction. It implements multiple architectures including MEGNet, M3GNet (incorporating three-body interactions), CHGNet (Crystal Hamiltonian Graph Network for atomic charges and magnetic moments), and TensorNet (O(3)-equivariant message passing using Cartesian tensors). matgl provides pre-trained models and serves as the successor to the original MEGNet codebase.

- **Code**: https://github.com/materialsvirtuallab/matgl

---

### 1.3 High-Throughput Screening and Materials Discovery

The third application paradigm uses deep learning models as surrogate engines to rapidly screen vast chemical spaces for materials with desired properties. By replacing expensive DFT calculations with millisecond-scale neural network predictions, researchers can evaluate millions of candidate materials and identify promising leads for experimental validation.

**Key approaches include:**

- **Virtual screening of known compounds**: Models trained on databases like Materials Project and OQMD are used to predict properties of compounds from the ICSD, COD, and hypothetical structures generated by elemental substitution. This approach has been used to discover new battery cathode materials, thermoelectrics, and photocatalysts.

- **Generative and inverse design**: Rather than screening existing candidates, generative models propose new materials with desired properties. Notable examples include:
  - **cG-SchNet** (Gebauer et al., 2019): A conditional generative model that places atoms in 3D space to produce molecules with target properties.
  - **CDVAE** (Crystal Diffusion Variational Autoencoder, Xie et al., 2022): Generates periodic crystal structures with desired formation energies and symmetries.
  - **FTCP** (Fourier-Transformed Crystal Properties, Ren et al., 2022): An inverse design framework that generates crystal structures with target properties using a property-structured latent space.

- **Active learning and Bayesian optimization**: These frameworks iteratively refine model predictions by selecting the most informative candidates for DFT validation, dramatically reducing the number of expensive calculations needed. This has been applied to discover new stable materials, high-entropy alloys, and solid-state electrolytes.

- **Benchmarking efforts**: The **Matbench** suite (Dunn et al., 2020, *npj Computational Materials*) provides 13 standardized benchmark tasks spanning mechanical, electronic, thermal, and structural properties, enabling systematic comparison of models across property types and data regimes.

---

## Part 2: Public Databases for Materials Science

The following table summarizes the major publicly available databases used for training and evaluating deep learning models in materials science. Data sizes reflect the state as of approximately early 2022.

| Database | Description | Approximate Size (Early 2022) | URL |
|----------|-------------|-------------------------------|-----|
| **Materials Project** | DFT-calculated properties of inorganic crystalline materials (energies, band structures, elastic tensors, piezoelectric constants, etc.) | ~130,000+ inorganic compounds, ~35,000 molecules | [https://materialsproject.org](https://materialsproject.org) |
| **OQMD** (Open Quantum Materials Database) | DFT-calculated thermodynamic and structural properties of inorganic compounds, with emphasis on phase stability and formation energies | ~1,000,000+ compounds | [https://oqmd.org](https://oqmd.org) |
| **AFLOWLIB** (Automatic FLOW for Materials Discovery) | High-throughput DFT calculations of inorganic compounds, including electronic, thermal, mechanical, and thermodynamic properties | ~3.5 million compounds | [http://aflowlib.org](http://aflowlib.org) |
| **NOMAD Archive** | Repository of computational materials science data, aggregating input and output files from many electronic-structure codes | ~50 million total-energy calculations, >10 million uploaded entries | [https://nomad-lab.eu](https://nomad-lab.eu) |
| **ICSD** (Inorganic Crystal Structure Database) | Experimentally determined crystal structures of inorganic compounds; the definitive source for known crystal structures | ~200,000+ crystal structures | [https://icsd.fiz-karlsruhe.de](https://icsd.fiz-karlsruhe.de) (commercial license required) |
| **COD** (Crystallography Open Database) | Open-access collection of crystal structures of organic, inorganic, and metal-organic compounds | ~475,000 entries | [https://www.crystallography.net/cod/](https://www.crystallography.net/cod/) |
| **JARVIS-DFT** | DFT calculations for materials property prediction, part of the NIST-JARVIS infrastructure | ~75,000 materials with DFT calculations | [https://jarvis.nist.gov](https://jarvis.nist.gov) |
| **QM9** | Geometric, energetic, electronic, and thermodynamic properties of ~134,000 small organic molecules at DFT level; a standard benchmark for molecular property prediction | ~134,000 molecules | [https://doi.org/10.1038/sdata2014.22](https://doi.org/10.1038/sdata2014.22) |
| **Matbench** | Curated benchmark datasets for evaluating ML models on materials property prediction (13 tasks including mechanical, electronic, thermal, and structural properties) | Various, derived from Materials Project | [https://matbench.materialsproject.org](https://matbench.materialsproject.org) |
| **MPTrj** (Materials Project Trajectories) | DFT relaxation trajectories from the Materials Project, providing energy, force, and stress data for training interatomic potentials | ~1.5 million relaxation steps across ~150,000 materials | [https://materialsproject.org](https://materialsproject.org) |

---

## Part 3: Software Packages for Deep Learning in Materials Science

The following table summarizes widely used software packages for applying deep learning to atomistic materials science problems. All packages listed are open-source.

| Package | Primary Application | Supported Material Types | GitHub Repository |
|---------|--------------------|-------------------|-------------------|
| **CGCNN** | Property prediction (formation energy, band gap, elastic moduli, etc.) | Inorganic crystalline solids | [https://github.com/txie-93/cgcnn](https://github.com/txie-93/cgcnn) |
| **MEGNet** | Property prediction with multi-fidelity support | Crystals and molecules | [https://github.com/materialsvirtuallab/megnet](https://github.com/materialsvirtuallab/megnet) (archived; superseded by matgl) |
| **matgl** | Unified framework for property prediction and interatomic potential development (MEGNet, M3GNet, CHGNet, TensorNet) | Crystals and molecules | [https://github.com/materialsvirtuallab/matgl](https://github.com/materialsvirtuallab/matgl) |
| **SchNetPack** | Force field development, property prediction, and molecular dynamics | Molecules and materials | [https://github.com/atomistic-machine-learning/schnetpack](https://github.com/atomistic-machine-learning/schnetpack) |
| **DeepMD-kit** | Interatomic potential development and molecular dynamics simulations | Molecules, crystals, metals, semiconductors, and extended systems | [https://github.com/deepmodeling/deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| **NequIP** | E(3)-equivariant interatomic potential development | Atomistic systems (molecules, crystals, surfaces) | [https://github.com/mir-group/nequip](https://github.com/mir-group/nequip) |
| **MACE** | Higher-order equivariant interatomic potential with pre-trained foundation models | Inorganic crystals, organic molecules, surfaces, and molecular liquids | [https://github.com/ACEsuit/mace](https://github.com/ACEsuit/mace) |
| **ALIGNN** | Property prediction and force field development (ALIGNN-FF) | Crystalline solids and molecules | [https://github.com/usnistgov/alignn](https://github.com/usnistgov/alignn) |
| **TorchANI** | Neural network potential for molecular energies (ANI-1x, ANI-2x) | Organic molecules (H, C, N, O, S, F, Cl) | [https://github.com/aiqm/torchani](https://github.com/aiqm/torchani) |
| **DeepChem** | General-purpose deep learning for drug discovery, materials science, quantum chemistry, and biology | Molecules, proteins, materials | [https://github.com/deepchem/deepchem](https://github.com/deepchem/deepchem) |
| **matminer** | Data mining and featurization for materials science; data retrieval from public databases | Inorganic crystalline solids | [https://github.com/hackingmaterials/matminer](https://github.com/hackingmaterials/matminer) |
| **pymatgen** | Materials analysis and DFT I/O (not a DL package per se, but foundational for data preprocessing in virtually all the above) | Crystalline solids | [https://github.com/materialsproject/pymatgen](https://github.com/materialsproject/pymatgen) |

---

## Summary

By early 2022, the field of deep learning for atomistic materials science had reached a mature stage with several clear trends:

1. **Graph neural networks are dominant**: CGCNN, MEGNet, ALIGNN, and related architectures provide a natural and effective framework for learning from crystal structures.

2. **Equivariance is key**: The incorporation of rotational equivariance (NequIP, MACE, PaiNN, TensorNet) dramatically improves data efficiency and accuracy for force field development.

3. **Foundation models are emerging**: Pre-trained models (MACE-MP, M3GNet universal potential) that cover the entire periodic table are beginning to democratize access to ML interatomic potentials, similar to the role of large language models in NLP.

4. **Infrastructure is maturing**: High-quality databases (Materials Project, OQMD, AFLOW, NOMAD) and software frameworks (matgl, SchNetPack, DeepMD-kit, NequIP) provide a robust ecosystem for research and applications.

5. **Convergence of application areas**: Models originally developed for property prediction (e.g., ALIGNN) are being extended to force fields, and force field models (e.g., MACE) are being applied to property screening, blurring the traditional boundaries between these application areas.

---

*This report was compiled based on published literature (2017–2022), GitHub repository documentation, and database project websites. All URLs and repository statistics were verified as of June 2026.*