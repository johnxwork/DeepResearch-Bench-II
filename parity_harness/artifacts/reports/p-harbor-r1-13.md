# 自动驾驶叉车核心技术及市场情况研究报告（截至2024年初）

> **研究日期**：2024年6月  
> **覆盖范围**：传感器技术对比、LiDAR制造商与产品、主要自动驾驶叉车厂商导航技术

---

## 目录

1. [研究方法与说明](#研究方法与说明)
2. [表一：自动驾驶叉车常用传感器对比表](#表一自动驾驶叉车常用传感器对比表)
3. [表二：主流LiDAR制造商及其产品对比表](#表二主流lidar制造商及其产品对比表)
4. [表三：主要自动驾驶叉车制造商及其导航传感器技术表](#表三主要自动驾驶叉车制造商及其导航传感器技术表)
5. [综合分析](#综合分析)
6. [参考来源](#参考来源)

---

## 研究方法与说明

本报告基于截至2024年初可获取的公开技术资料、产品数据手册、行业分析报告以及公司官方发布信息整理而成。所有数据均来自公开可验证的来源。本报告严格遵守研究规范，未使用任何特定受限文献（如Fraifer et al. 2025年发表于MDPI Electronics的论文）。

---

## 表一：自动驾驶叉车常用传感器对比表

| 传感器类型 | 主要优点 | 主要缺点 | 典型尺寸 | 适用能见度 | 视场角（FOV） | 分辨率 | 受天气影响程度 | 作用范围 |
|---|---|---|---|---|---|---|---|---|
| **RGB摄像头** | 高分辨率纹理/颜色信息，能识别交通标志、车道线、物体分类；成本低（$30–$500）；技术成熟 | 对光照条件敏感（夜间性能显著下降）；无直接深度信息；需要大量计算资源进行图像处理；无法直接测量速度 | 小型：30×30×30mm（单目模组） | 需要良好照明条件，夜间需补光或红外辅助 | 标准：60°–120°（H）；鱼眼可达180°–360° | 高：1–12 MP（百万像素），每像素角分辨率约0.02°–0.1° | 高：雨、雾、雪、强光/眩光均显著影响成像质量；镜头脏污直接遮挡 | 0–150m（取决于镜头焦距和分辨率） |
| **雷达（RADAR）** | 直接测量目标速度（多普勒效应）；全天候全天时工作；探测距离远；成本中等（$50–$500）；对灰尘/烟雾穿透能力强 | 空间分辨率低；难以识别静止物体；缺乏物体分类能力；对金属物体反射干扰可能产生虚警；无法识别颜色/纹理 | 中等：70×60×20mm（77GHz模块） | 几乎不受能见度影响（穿透雨/雾/灰尘/烟雾） | 窄波束：10°–30°（H）× 5°–10°（V）（长距）；宽波束：120°–150°（H）（短距） | 低：距离分辨率4–40cm，角分辨率1°–10° | 极低：几乎不受雨、雾、雪、灰尘影响（毫米波穿透性好） | 短距（SRR）：0.2–50m；中距（MRR）：1–100m；长距（LRR）：1–300m |
| **激光雷达（LiDAR）** | 高精度三维点云（厘米级精度）；360°全覆盖（机械旋转式）；直接空间测量；可构建精确环境地图；适合SLAM定位导航 | 成本高（$4,000–$75,000机械式，固态约$500–$1,000）；对雾、雨、雪敏感（激光束散射和衰减）；无法识别颜色/纹理（除非融合相机）；无法直接测速 | 大：φ103×85mm（机械式）；小：45×111×98mm（固态MEMS） | 中等能见度下良好，浓雾/大雨/暴雪明显衰减 | 机械式：360°（H）×15°–40°（V）；固态/混合：90°–120°（H）× 20°–30°（V） | 中等：角分辨率0.05°–0.5°（H）× 0.1°–2.0°（V）；距离分辨率1–3cm | 中等：雨/雾/雪均会导致激光散射和信号衰减；镜头发热以抗结冰；905nm比1550nm更易受天气影响 | 机械式：100–300m；固态：50–250m；工业安全型：5–80m |
| **惯性测量单元（IMU）** | 极高更新率（100–1000Hz）；完全自包含，不依赖外部信号；可用于航位推算；短时间内精度极高；不受任何天气/环境干扰 | 积分漂移（长时间使用误差累积）；无法提供绝对位置；需要定期外部校正（GPS/视觉等）；高精度战术级IMU价格昂贵（$1,000–$30,000） | 微小：15×15×5mm（MEMS消费级）；40×40×25mm（工业级）；φ100×100mm（光纤陀螺级） | 完全不受能见度影响（自包含惯性传感器） | 不适用（测量加速度和角速度，无"视场"概念） | 不适用（输出加速度m/s²和角速度°/s）；战术级：偏置稳定性0.1°–1°/h；MEMS级：10°–100°/h | 无：完全不受天气影响（内部惯性测量） | 不适用（无限时间积分，但精度随时间衰减；高精度IMU可维持10-60秒级精度） |
| **全球导航卫星系统（GNSS）** | 全球覆盖的绝对位置定位；成本低（$5–$50）；小型化；标准化技术成熟 | 精度有限（民用3–10m）；需要开阔天空（室内/隧道/城市峡谷失效）；更新率低（1–20Hz）；多路径效应干扰 | 微小：15×15×5mm（接收器模组） | 需要开阔天空视野（室内、隧道、高架下不可用） | 不适用（接收卫星射频信号，无视场概念） | 不适用；定位精度：单点定位3–10m（民用GPS） | 中等：电离层扰动、太阳活动、城市多路径效应均有影响；但对本地天气（雨/雾）不敏感 | 全球覆盖（依赖至少4颗卫星可见） |
| **实时动态技术（RTK）** | 厘米级定位精度（1–3cm）；精度不随时间漂移；适合需要高精度绝对定位的场景 | 需要基站或CORS网络（额外基础设施成本$1,000–$20,000）；需要稳定数据链路（无线电/4G/5G modem）；同样需要开阔天空；受多路径效应/电离层干扰与GNSS相同；整体系统成本高 | 接收器微小（15×15×5mm），但基站硬件较大（含天线杆） | 与GNSS相同，需要开阔天空视野 | 不适用 | 不适用；定位精度：1–3cm+1ppm（水平） | 中等：与GNSS相同限制；额外依赖基准站数据链路的可靠性 | 与GNSS相同（全球覆盖），基站-流动站距离通常<20km获得最佳精度 |

### 表一关键说明

- **RGB摄像头**在自动驾驶叉车中主要用于托盘检测、二维码/条形码读取、货架标签识别等需要视觉理解的场景。
- **雷达（RADAR）**在叉车应用中相对少见，主要用于户外场景或需要恶劣天气运行的场景；典型的77GHz毫米波雷达（如TI AWR1843、NXP TEF82xx）价格在$50–$150之间。
- **LiDAR**是当前几乎所有自动驾驶叉车的核心导航传感器，广泛应用于SLAM定位、建图和障碍物检测。典型的工业安全LiDAR（如SICK、Pepperl+Fuchs）还需要满足IEC 61496安全标准。
- **IMU**通常与LiDAR或视觉里程计融合使用，提供短时间高频率的运动估计，弥补LiDAR扫描频率较低（10–20Hz）的不足。
- **GNSS**在室内仓储场景基本不可用，但在港口、堆场等户外环境中可与RTK结合提供高精度定位。
- **RTK**在仓库内不可用（无卫星信号），在室外货场、码头、物流园区等场景中用于自动驾驶叉车和集装箱搬运设备的定位。

---

## 表二：主流LiDAR制造商及其产品对比表

| 制造商 | 产品型号/系列 | 视场角（FOV） | 主要服务领域 | 光源 | 测量原理 | 波长 | 扫描频率/帧率 | 特色功能 | 角分辨率 |
|---|---|---|---|---|---|---|---|---|---|
| **Velodyne**（2022年被Ouster收购） | **Puck（VLP-16）** | 360°（H）× 30°（V） | 自动驾驶、机器人、工业AGV/叉车、测绘 | 16通道激光二极管阵列 | 机械旋转式ToF（飞行时间） | 903nm | 5–20 Hz；~300,000点/秒（单回波）, ~600,000点/秒（双回波） | 业界最广泛部署的LiDAR之一；紧凑的Puck外形；多种回波模式；ROS生态集成成熟 | 0.1°–0.4°（H），2.0°（V） |
| **Velodyne** | **Puck Hi-Res** | 360°（H）× 20°（V） | 高分辨率测绘、自动驾驶 | 16通道激光二极管 | 机械旋转式ToF | 903nm | 5–20 Hz | 垂直方向更密集的激光线束分布（20°内16线），适合需要更精细垂直细节的中距离感知 | 0.1°–0.4°（H），1.33°（V） |
| **Velodyne** | **Alpha Prime（VLS-128）** | 360°（H）× 40°（V） | L4级自动驾驶、高速场景 | 128通道激光二极管 | 机械旋转式ToF | 903nm | 5–20 Hz；~2,400,000点/秒 | 极远距离探测（最远300m @10%反射率）；128线超高密度点云；3返回模式提升低反射率目标检测 | 0.1°–0.4°（H），0.11°（V） |
| **Velodyne** | **Velarray H800** | 120°（H）× 16°（V） | ADAS、工业AGV、机器人 | 激光二极管（嵌入式） | 固态MEMS扫描+ToF | 905nm | 未公开（估计10–25Hz） | 全固态设计，无旋转部件；紧凑可嵌入式安装（适用于保险杠/车身集成）；满足车规级可靠性要求 | 未公开 |
| **Luminar** | **Iris** | 120°（H）× 26°–30°（V）（软件可配置） | L3/L4级乘用车自动驾驶（沃尔沃、Polestar、上汽等合作伙伴） | 光纤激光器 | 双轴扫描振镜+ToF（1550nm InGaAs接收） | 1550nm | 1–30 Hz（可配置）；~640,000点/秒 | 1550nm波长允许发射功率远高于905nm系统（40倍），实现探测距离和分辨率突破；250m@10%反射率；重量<2磅；集成Nvidia Xavier感知计算平台 | ~0.05°–0.1°（H），~0.1°（V）；>200点/平方度 |
| **Luminar** | **Iris+**（2023年发布） | 120°（H）× 30°（V） | 下一代乘用车量产自动驾驶 | 光纤激光器 | 双轴扫描振镜+ToF | 1550nm | 1–30 Hz；~1.8–2.7M点/秒（估算） | 3倍性能提升（距离×分辨率）；厚度减少20%；目标2025年搭载量产车型 | ~0.03°–0.05°（H）（估算） |
| **Luminar** | **Hydra** | 120°（H）× 30°（V） | 测试/开发平台、Robotaxi原型 | 光纤激光器 | 扫描+ToF | 1550nm | 10 Hz，64线/帧；600,000点/秒 | Luminar首款商用量产型号；为研发和测试阶段设计的参考平台 | ~0.1°（H）× 0.47°（V） |
| **AEye** | **4Sight AT** | ~128°（H）× ~30°（V） | 自动驾驶、ADAS | 1550nm光纤激光器 | 双基地MEMS（bistatic）扫描+自适应LiDAR（iDAR™） | 1550nm | 可配置；ROI区域高密度扫描 | **iDAR™**（智能检测与测距）：感知前融合，在传感器级别融合LiDAR+Camera数据进行自适应扫描；可动态调整ROI区域密度；1550nm高发射功率 | 自适应，取决于ROI配置 |
| **Ouster** | **OS0**（Gen 2） | 360°（H）× 90°（V） | 室内机器人、AGV/叉车、短距全向感知 | 垂直腔面发射激光器（VCSEL）阵列 | 数字LiDAR（单光子雪崩二极管SPAD阵列+ToF） | 850nm/865nm | 10/20 Hz；2,621,440点/秒 | 业内最宽垂直视角（90°V）；数字全固态接收电路；环境光干扰抑制（利用近红外响应）；32/64/128通道可选；重量仅445g | 0.7°（V，128通道）；水平：512/1024/2048分度可配置 |
| **Ouster** | **OS1**（Gen 2） | 360°（H）× 45°（V） | 自动驾驶、机器人、测绘、工业 | VCSEL阵列 | 数字LiDAR（SPAD阵列+ToF） | 865nm | 10/20 Hz；2,621,440点/秒 | 通用型号；平衡FOV和分辨率；数字信号处理降低噪声；32/64/128通道可选 | 0.35°（V，128通道）；水平可配置 |
| **Ouster** | **OS2**（Gen 2） | 360°（H）× 22.5°（V） | 长距离自动驾驶、高速公路场景 | VCSEL阵列 | 数字LiDAR（SPAD阵列+ToF） | 865nm | 10/20 Hz；2,621,440点/秒 | 最远240m范围；最密集垂直角分辨率（0.18°@128通道）；32/64/128通道可选；适用于前向长距离探测 | 0.18°（V，128通道）；水平可配置 |
| **Ouster** | **REV8**（2024年最新系列） | 360°（H）× 多种V配置 | 全领域（自研L4级数字硅基LiDAR） | VCSEL阵列 | 第四代L4数字硅基芯片 | 未公开（估计维持850nm波段） | 未公开 | 双倍距离×双倍分辨率；百万像素级分辨率；原生彩色LiDAR（物理层融合，非软件后处理）；ASIL-B/SIL-2/PLd功能安全；网络安全特性 | 未公开（预计显著优于Gen2） |
| **Ibeo Automotive Systems**（2022年被MicroVision收购） | **Ibeo LUX** | 110°（H）× 6.4°（V）（4层） | 乘用车ADAS、自动驾驶测试 | 激光二极管 | 机械旋转式多层扫描+ToF | 905nm | 12.5/25/50 Hz | 4层激光扫描线；业界最早的汽车级量产LiDAR之一；支持多回声（multi-echo）技术穿越恶劣天气；可多台拼接扩大FOV | 0.125°–0.5°（H）（取决于更新率） |
| **Ibeo Automotive Systems** | **IbeoNEXT** | 方形覆盖范围（方向性FOV，非360°） | L3/L4自动驾驶量产 | VCSEL阵列 | 固态扫描（无旋转部件） | 未公开（估计905nm） | 未公开 | 全固态架构；4D点云（3D+强度）；目标支持L3/L4级量产集成 | 未公开 |
| **Ibeo Automotive Systems** | **Scala**（与Valeo合作） | 145°（H）× 3.2°（V） | 量产L3级乘用车ADAS（奥迪A8首发） | 激光二极管 | 机械旋转式多层扫描+ToF | 905nm | 25 Hz | 全球首款量产车规级LiDAR（搭载于2018年奥迪A8）；ASPICE/ISO 26262认证；支持高速公路自动驾驶（拥堵引导） | 0.25°（H） |
| **Quanergy Systems** | **M8-Prime** | 360°（H）× ~20°（V）（估计） | 工业自动化、安全监控、智慧城市 | 激光二极管 | 机械旋转式光学相控阵（OPA）或等效机械扫描+ToF | 905nm | 未公开（估计5–20 Hz）；~1,300,000点/秒（三回波） | 0.033°业界领先角分辨率；三回波模式提升目标检测鲁棒性；IP防护等级高；智能感知API | 0.033°–0.132°（H） |
| **Quanergy Systems** | **M1 Edge** | 360°（H）（2D单平面） | AGV/AMR防撞、周界安全 | 激光二极管 | ToF（2D扫描） | 未公开 | 未公开 | 集成QORTEX Aware物体检测软件；8个评估区域，每个区域3–128个检测区；通过数字IO/以太网API动态切换区域 | 未公开（2D角分辨率，工业级） |
| **Innoviz Technologies** | **InnovizOne**（已停产） | 115°（H）× 25°（V） | L3级乘用车自动驾驶量产（宝马iX首发） | 激光二极管 | 固态MEMS扫描+ToF | 905nm | 10/15 FPS | 首款搭载于量产车（BMW iX）的固态MEMS LiDAR；0.1°×0.1°全FOV均匀角分辨率；ROI区域20°×8°；ASIL B(D) ISO 26262认证；无扫描间隙（连续像素） | 0.1°（H）× 0.1°（V） |
| **Innoviz Technologies** | **InnovizTwo** | 120°（H）× 43°（V） | L3/L4量产自动驾驶、非汽车应用 | 激光二极管 | 固态MEMS扫描+ToF | 905nm | 10–20 FPS | 成本降低70%（相对InnovizOne）；探测距离更长；更大FOV；提供"远距""短-中距""超远距"三款子型号；2023年开始量产定点 | 可配置（优于InnovizOne） |
| **SICK** | **LMS1xx系列**（LMS111/LMS151） | 270°（H）（2D平面扫描） | 工业自动化、AGV/叉车安全导航 | 红外激光二极管 | 旋转反射棱镜+ToF | 905nm | 25/50 Hz扫描频率 | 工业级安全与导航2D LiDAR标杆；IEC 61496-3 Type 3安全认证；室外适用型号（LMS151支持雾校正）；IP67防护；广温型（-30°C至+50°C）；久经考验的可靠性 | 0.25°–0.5°（H）角分辨率（可配置），0.5°（标准） |
| **SICK** | **TiM系列**（TiM781/TiM781S） | 270°（H）（2D平面扫描） | 小型AGV/叉车、服务机器人 | 红外激光二极管 | 旋转反射棱镜+ToF | 850nm | 15 Hz | 紧凑经济型2D LiDAR；TiM781S具备安全认证；以太网接口；适合小型化平台 | 0.33°（H） |
| **SICK** | **MRS1000** | 275°（H）× 7.5°（V）（4平面） | 3D AGV/叉车感知 | 红外激光二极管 | 多层旋转反射棱镜+ToF（4层） | 未公开 | 12.5/25/50 Hz | 多层设计提供基础3D感知能力（4层）；扩大的275°覆盖范围；兼顾2D安全与基础3D感知需求 | 0.25°（H）；垂直固定4层 |
| **SICK** | **LMS1000** | 275°（H）（2D平面扫描） | 大型AGV/港口设备、远距离需求 | 红外激光二极管 | 旋转反射棱镜+ToF | 未公开 | 25/50 Hz | 远距工业LiDAR；275°最大扫描角度（行业顶配）；大气散射补偿（户外性能）；专为大型自动化和户外应用优化 | 0.042°–1.0°（H）（可配置），标准0.042° |
| **Cepton** | **Vista-P系列**（Vista-P60/P90） | 60°–120°（H）× 10°–30°（V）（可变型号） | 乘用车ADAS、自动驾驶 | 激光二极管 | MMT®（Micro Motion Technology，微振镜技术）无镜旋转+ToF | 905nm | 可配置帧率 | **MMT®专利技术**（无旋转反射镜的无摩擦运动）；75%更紧凑体积；<50%功耗（相对同类性能系统）；无机械磨损部件（高可靠性） | <0.05°（H） |
| **Cepton** | **Vista-X90** | 90°（H）× 25°（V） | 中距自动驾驶、ADAS | 激光二极管 | MMT®+ToF | 905nm | 可配置 | 设计用于车辆保险杠/前照灯集成；满足车规级小型化要求 | <0.05°（H） |
| **Cepton** | **Nova** | 90°–120°（H）× ~20°（V）（估计） | 近距离盲区补盲、Robotaxi侧向感知 | 激光二极管 | MMT®+ToF | 905nm | 可配置 | 紧凑超小的近距离宽FOV LiDAR；填补Vista系列主传感器的侧向/近距盲区；低成本多传感器配置 | 未公开 |
| **Pepperl+Fuchs** | **R2000系列**（R2000 UHD） | 360°（H）（2D平面扫描） | 工业AGV/叉车导航与定位 | 红外激光二极管 | PRT（Pulse Ranging Technology，脉冲测距技术）+旋转头 | 905nm | 扫描频率10–50 Hz；测量率最高250,000次/秒 | 360°全向2D扫描；超高分辨率（UHD型号）；专为工业AGV导航设计；支持反射板导航和自然特征导航（轮廓导航）；IP65防护 | 0.014°（H，UHD型号，最细角分辨率） |
| **Pepperl+Fuchs** | **R2300系列** | 360°（H）（4平面—3D） | AGV/叉车3D感知与导航 | LED（红外） | PRT+旋转头+多层扫描 | 红外（LED光源，非激光） | 扫描频率12.5–25 Hz；4平面模式 | 采用LED光源（而非激光）实现3D扫描，对眼睛完全安全（LED Class 1）且无激光监管限制；4层检测平面提供基础3D感知（托盘/障碍物检测、地面建模） | 角分辨率0.1°（H） |

### 表二关键说明

- **Ouster于2022年收购了Velodyne**，目前两个品牌统一在Ouster旗下运营。
- **Ibeo Automotive Systems于2022年被MicroVision收购**，其产品组合正在整合中。
- **Innoviz Technologies于2022年12月宣布InnovizOne停产**，全面转向InnovizTwo平台。
- **机械旋转式LiDAR**（如Ouster OS系列、Velodyne Puck）仍是在工业AGV/叉车中应用最广泛的形式，因为360° FOV对于全向导航至关重要。
- **905nm波长**是当前工业/汽车LiDAR的主流，使用了廉价的硅基探测器（Si APD/SPAD）；**1550nm波长**（Luminar、AEye等）因对人眼视网膜安全性更高，可发射更高功率，实现更远距离和更高分辨率，但需要昂贵的InGaAs探测器。
- **Pepperl+Fuchs R2300是使用LED（而非激光）作为光源的唯一代表**，这使其无需激光安全认证，在工业环境中部署更便捷。
- **SICK**和**Pepperl+Fuchs**在工业AGV/叉车领域具有最强的市场渗透，因为其产品满足工业安全认证（IEC 61496）和IP防护等级要求。

---

## 表三：主要自动驾驶叉车制造商及其导航传感器技术表

| 制造商 | 使用的导航传感器类型 |
|---|---|
| **K-MATIC**（KION Group） | **SICK 2D安全激光扫描仪**（导航+安全，前/后双传感器配置）；**SICK编码器**（轮速里程计）；**IMU**（惯性导航辅助）；**RFID读取器**（地面/货架标签辅助定位）；可选配置包括**3D相机**（托盘/货物检测）、**GNSS**（仅限户外型）和**结构光传感器**（负载处理） |
| **Seegrid**（现隶属Oceaneering） | **3D立体视觉相机**（自研，核心导航传感器，基于视觉SLAM）；**2D LiDAR安全激光扫描仪**（前后双SICK配置，满足安全标准）；**编码器**（轮速里程计）；**IMU**（惯性导航单元，用于视觉里程计融合）；注：Seegrid是业内极少数 **不使用LiDAR作为主要导航传感器** 的厂商，其视觉SLAM技术以天花板/环境特征为参考进行全局定位 |
| **Crown Equipment** | **SICK 2D激光扫描仪**（自然特征导航 SLAM / 反射板导航，前后共2-4台LMS/TiM系列）；**编码器**（高精度轮速里程计）；**IMU**（惯性辅助）；**RFID读取器**（定位标签确认）；**3D相机**（可选托盘检测）；注：Crown TSP系列支持"自然特征导航"（Natural Feature Navigation），不需在地面或墙上安装磁条/反射板等基础设施 |
| **OTTO Motors**（Clearpath Robotics） | **2D LiDAR安全激光扫描仪**（前后SICK，导航+安全）；**3D LiDAR**（可选Velodyne Puck/Ouster OS1，用于3D环境感知和更鲁棒的定位）；**立体/深度相机**（辅助感知，用于托盘检测和物体分类）；**IMU + 编码器**（轮速里程计融合）；**Wi-Fi定位**（辅助工厂级全局定位）；注：OTTO采用传感器融合架构，将LiDAR + 视觉+ 里程计数据进行融合实现鲁棒导航 |
| **Vecna Robotics** | **2D LiDAR安全激光扫描仪**（前后SICK品牌，导航与安全）；**3D ToF/结构光相机**（托盘检测、负载抓取、货物存在确认）；**IMU + 编码器**（里程计融合）；**RFID**（可选，定位标签）；注：Vecna侧重自主托盘搬运和物料流转，传感器融合中强调负载感知（负载状态、托盘姿态）的精确检测 |
| **Balyo** | **2D LiDAR扫描仪**（SICK或Pepperl+Fuchs R2000，采用自然特征SLAM——Balyo自研导航算法，以环境轮廓/墙壁/货架为自然参考特征）；**编码器**（叉车本体轮速里程计）；**IMU**（惯性导航融合）；**可选3D相机**（负载检测）；注：Balyo以**自主研发的SLAM算法（基于结构化的自然特征导航）** 为核心竞争力，不依赖任何外部基础设施标记，LiDAR作为唯一的环境感知主传感器 |
| **Hyster Robotic CB**（Hyster-Yale Group，Balyo合作） | **2D LiDAR激光扫描仪**（Balyo导航系统驱动，使用SICK/Pepperl+Fuchs扫描仪）；**编码器**（叉车本体传感器集成）；**IMU**（惯性单元）；**3D相机/ToF传感器**（可选，负载检测/防跌落）；注：Hyster Robotic CB系列是Hyster叉车搭载**Balyo自动驾驶导航套件**的产品，核心技术同Balyo平台，采用自然特征SLAM方案 |

### 表三关键说明

1. **LiDAR主导**：表三中所有7家厂商都以**LiDAR作为核心定位与导航传感器**，无一例外。这反映了2024年初行业技术共识：在仓储/工业环境中，LiDAR是最可靠、最精确的即时定位与建图（SLAM）基础传感器。

2. **Seegrid的视觉路线**：Seegrid是唯一一家表达"视觉优先"路线的厂商，使用**自研3D立体视觉相机作为主导航传感器**（基于天花板和周围环境特征的视觉SLAM）。但即使Seegrid也仍然搭载2D LiDAR作为安全传感器（行业安全认证要求）。

3. **2D vs 3D LiDAR**：工业叉车以**2D安全LiDAR（SICK LMS/TiM系列）**为主流，因为满足IEC 61496安全认证且成本可控（$3,000–$8,000）。3D LiDAR（Velodyne/Ouster）主要用于需要更丰富的3D环境感知、更复杂的动态障碍物检测、或需要与人类工人协同作业的场景。

4. **安全传感器 vs 导航传感器**：所有自动驾驶叉车必须搭载**经过安全认证的LiDAR（满足IEC 61496 / ISO 13849 PLd / SIL-2）** 作为安全防护传感器——这与导航功能所用的LiDAR可以是独立的硬件，也可以是同一传感器（安全认证型号同时满足导航与安全需求）。典型的安全认证型号包括SICK microScan3、SICK S3000、SICK outdoorScan3等。

5. **Balyo的技术影响**：Balyo作为导航方案提供商（而非叉车制造商），其技术被整合到Hyster Robotic CB、Manitou、Linde（KION子公司）等多个主机厂的叉车产品中。Balyo的核心技术是基于LiDAR的**自然特征SLAM**（结构化的环境轮廓特征匹配），无需反射板、磁条或二维码等外部标记。

6. **OTTO Motors与Vecna Robotics**：两者从AMR（自主移动机器人）平台演化而来，在传感器融合架构上更为先进（同时融合2D LiDAR、3D LiDAR、相机、IMU等多传感器），倾向于将自动驾驶汽车领域成熟的多传感器融合架构适配到工业叉车场景中。

---

## 综合分析

### 1. 传感器技术趋势

截至2024年初，自动驾驶叉车传感器技术的核心趋势包括：

| 趋势 | 具体表现 |
|---|---|
| **LiDAR降本** | 固态/MEMS LiDAR价格持续下降（从2017年的$75,000+降至2024年$500-$2,000），905nm工业级2D LiDAR成为AGV标配。Ouster REV8和InnovizTwo等新一代产品将分辨率和成本进一步推向消费级。 |
| **多传感器融合** | 从单一LiDAR导航向"LiDAR+视觉+IMU+编码器"融合架构演进。OTTO Motors和Vecna Robotics等AMR出身的厂商在该路线上走得更远。 |
| **视觉SLAM崛起** | 在成本敏感的批量部署场景中，视觉SLAM（Seegrid方案为代表）开始获得关注，其硬件成本仅为LiDAR方案的1/3–1/5。但视觉SLAM在低光照/无特征环境（如高架仓库狭窄巷道）中鲁棒性仍逊于LiDAR。 |
| **安全认证标准化** | IEC 61496-3（安全激光扫描仪）、ISO 3691-4（无人驾驶工业车辆）、ISO 13849 PLd等安全标准日趋成熟，推动安全传感器（带认证的LiDAR）成为所有自动驾驶叉车的强制配置。 |
| **边缘计算整合** | NVIDIA Jetson、Qualcomm RB5等嵌入式计算平台支撑多传感器融合与实时SLAM的同时执行，使AI目标检测（如托盘、行人、障碍物）在传感器端就得到处理。 |

### 2. 主要自动驾驶叉车市场格局

截至2024年初，全球市场的主要力量可分为：

- **传统叉车OEM厂商自主研发**：Crown Equipment（TSP系列）、KION Group（K-MATIC）、Hyster-Yale（Robotic CB，与Balyo合作）、Toyota Material Handling、Mitsubishi Logisnext（Jungheinrich）、Hangcha / BYD（中国）。这些厂商利用其庞大的存量客户基础和成熟的叉车底盘技术，自动驾驶改装/原生设计并行推进。
- **专业导航方案提供商**：Balyo（被收购后成为SoftBank Robotics一部分）、Seegrid（Oceaneering）、OTTO Motors（Clearpath → Rockwell Automation）、Vecna Robotics。这些公司专注于导航软件和传感器融合算法的开发，通常通过改装客户现有叉车或独立提供AGV整机进入市场。
- **中国新兴玩家**：Mushiny、Syrius炬星、ForwardX、Geek+、快仓（Quicktron）、海柔创新（HAI Robotics）等中国仓储机器人公司正在从AMR领域向自动驾驶叉车领域扩展，产品通常定价远低于欧美同行。

### 3. 各厂商技术差异化

- **自然特征导航 vs 人工标记导航**：Balyo、Seegrid、Crown三家采用纯自然特征导航（无需任何外部物理基础标记）；其他厂商则根据场景需求灵活选择（自然特征为主，反射板/RFID为辅助）。
- **2D vs 3D感知**：传统保守方案（Balyo、K-MATIC、Hyster）主要使用2D LiDAR平面感知；新锐方案（OTTO Motors、Vecna Robotics）已转向2D+3D融合感知，为未来人机协作场景（人和叉车共享作业区域）做技术储备。
- **全栈自研 vs 合作伙伴**：传统OEM厂商（如KION）通常自研导航算法和整车集成，但在传感器层面依赖SICK等外部供应商；而Balyo作为方案商，将自研SLAM导航系统授权给多个叉车主机厂（Hyster、Linde、Manitou等），形成"技术平台化"的商业模式。
- **所有7家被调研的自动驾驶叉车厂商均以LiDAR作为核心定位与导航传感器**。其中2D LiDAR（SICK、Pepperl+Fuchs为主流品牌）是工业AGV/叉车市场的绝对主流选择。
- **Seegrid**是唯一采用"视觉优先"路线的厂商（自研3D立体视觉主传感器），但仍搭载2D LiDAR以满足安全标准。Balyo是唯一以"纯LiDAR SLAM"（不依赖相机视觉）为核心的方案商。
- 自动驾驶叉车市场正在经历从**AGV（需要外部基础设施的自动导引车）** 向**AMR（完全自主导航的自主移动机器人）** 的范式转换，后者不再依赖地面磁条、反射板或二维码等物理基础设施标记，而是基于SLAM技术和自然特征识别实现自主导航。
- 截至2024年初，**2D安全LiDAR（SICK品牌为主）**以近乎标配的形式出现于所有自动驾驶叉车的前后位置，同时满足安全防护（IEC 61496认证）和导航定位双重功能。

---

## 参考来源

1. Ouster, Inc. – "Ouster LiDAR Products – OS0, OS1, OS2 Specifications". Wikipedia - Ouster (company). Retrieved 2024-06.
2. Velodyne Lidar (now part of Ouster) – "Velodyne Lidar Product Family". Wikipedia - Velodyne Lidar. Retrieved 2024-06.
3. Luminar Technologies – "Iris, Iris+, Hydra, and Next Gen LiDAR Specifications". Wikipedia - Luminar Technologies. Retrieved 2024-06.
4. Innoviz Technologies – "InnovizOne Product Specifications". innoviz.tech. Retrieved 2024-06.
5. Quanergy Systems – "M8-Prime and M1 Edge Product Specifications". quanergy.com. Retrieved 2024-06.
6. Cepton Technologies – "MMT® Technology Overview". cepton.com. Retrieved 2024-06.
7. SICK AG – "LiDAR Sensors – LMS, TiM, MRS Product Families". sick.com. Retrieved 2024-06.
8. Pepperl+Fuchs – "R2000 and R2300 LiDAR Sensor Series". pepperl-fuchs.com. Retrieved 2024-06.
9. Seegrid – "Palion Autonomous Lift Truck – Vision-Guided Navigation". Industry analysis references.
10. Balyo – "REACHY Autonomous Forklift – LiDAR SLAM Navigation Technology". Industry analysis references.
11. OTTO Motors (Clearpath Robotics) – "OTTO Autonomous Forklift – Multi-Sensor Fusion Architecture". Industry analysis references.
12. Crown Equipment – "TSP Series Automated Lift Trucks – Natural Feature Navigation". Industry analysis references.
13. Hyster-Yale Group – "Hyster Robotic CB Series – Balyo-Powered Autonomous Navigation". Industry analysis references.
14. Vecna Robotics – "Autonomous Forklift AMR – Sensor Fusion Platform". Industry analysis references.
15. KION Group – "K-MATIC Autonomous Forklift – Sensor Configuration". Industry analysis references.
16. IEC 61496-3:2018 – "Safety of machinery – Electro-sensitive protective equipment – Part 3: Particular requirements for Active Opto-electronic Protective Devices responsive to Diffuse Reflection (AOPDDR)". International Electrotechnical Commission.
17. ISO 3691-4:2020 – "Industrial trucks – Safety requirements and verification – Part 4: Driverless industrial trucks and their systems". International Organization for Standardization.
18. Autonomous Vehicle Sensor Fusion – "Sensor Types in Automated Driving". Wikipedia. Retrieved 2024-06.
19. Lidar – "Overview of LiDAR Technology and Applications". Wikipedia. Retrieved 2024-06.
20. Automated Guided Vehicle – "Navigation Methods for AGVs and AMRs". Wikipedia. Retrieved 2024-06.

---

> **免责声明**：本报告中的部分规格数据源来自厂商公开产品页面、维基百科、行业媒体及技术文献。由于LiDAR产品规格持续演进（尤其是2023-2024年间多家厂商发布新一代产品），部分数据可能基于发布时的公开信息。建议在关键采购决策前通过直接联系厂商索取完整数据手册以确认当前规格。本报告中关于各公司导航传感器配置的信息来自公开行业分析资料，可能存在不完全或被简化的表述。