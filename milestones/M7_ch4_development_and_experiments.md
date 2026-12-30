# M7 第四章开发与实验

## 当前进度

M7 继续，未 Closed，未进入 M8。D11 诊断、S11 冻结取证、v12 实现和受限 CPU 入口修复均已获 ChatGPT 接受。scaleread-v12 已完成生产与技术核账，累计 453 次开发 test。单 seed，非独立盲测。D12 技术、结果、边界及两份文档已获 ChatGPT 接受，v12 未最终采用。forecasttransport-v13 已获工程审核、完成生产，D13 本地技术核账确认累计 475 次开发 test。用户认为已有好转，各数据集仍需提升。UrbanEV 尽量保持最优或次优、CHARGED 与 PEMS 具有竞争力是判断参考，不设硬门槛。D13 及两文档增量已获 ChatGPT 接受，v13 未最终采用。hiddenpair-v14 的 I14 工程审核、双提交收口、正式授权及生产均已完成。D14 的技术、标量、分析、图表映射及公共文档增量已获 ChatGPT 接受，累计 487 次开发 test。用户认为 v14 的 CHARGED 表现仍一般，v14 未最终采用。§11.14 messagegate-v15 的 I15 工程审核、C15 双提交收口、正式授权与生产已完成。D15 本地技术核账通过，累计 509 次开发 test。用户认为 PEMS 效果仍不好。D15 及公共文档增量已获 ChatGPT 接受，v15 未最终采用。§11.15 nullread-v16 已通过 I16 审核，完成 C16 双提交、正式授权和生产。D16 本地技术核账通过，累计 527 次开发 test。用户认为 UrbanEV 和 CHARGED 退化严重。D16 及公共增量已获 ChatGPT 接受并精确收口，v16 未最终采用。ChatGPT 已接受 §11.16 innerpair-v17 实现、受限 CPU 合成验收、缓存准入、执行准备及首次送审的公共文档增量。E17M-r1、r2 均已获 ChatGPT 复审接受。C17 已完成双提交收口与正式授权，v17 已完成生产。D17 核账确认累计 549 次开发 test。ChatGPT 已接受 D17、D17R，公共文档已收口。ChatGPT 已接受 routedcenter-v18 工程实现、整模块删除接口、最终受限 CPU 验收和资源差异评估。ChatGPT 已接受 E18M 方法论与引用增量。C18 双提交、正式授权及 v18 生产已完成。ChatGPT 已接受 D18 技术核账、独立复算和公共候选，文档收口完成。累计开发 test 571 次。ChatGPT 已接受 I19 工程。E19M-r1、r2 均已获 ChatGPT 接受。C19 已完成双提交及正式授权，basisview-v19 已完成生产。D19 核实新增 22 次开发 test，累计 593 次。ChatGPT 已接受 D19 研究证据和公共候选，文档已精确收口。v20–v22 原批次已完成，累计开发 test 659。CHARGED 独立数据包与 r2 训练链已审核收口。去零 132 项已封存发布，累计开发 test 791。当前历史五候选和 ST、MP 的追加实验处于实现及协议送审阶段。用户认为各域效果仍需改善。M7 继续，v18、v19 均未最终采用，未进入 M8。

### 五候选消融、三版实绩与 ST / MP 接入（当前送审）

[统一报告及来源](../../amd-execution-evidence/m7/M7-candidate-set-three-tasks-implementation-r1/REPORT.md)记录去零实绩和 [v20–v22 复算表](../../amd-execution-evidence/m7/M7-candidate-set-three-tasks-implementation-r1/audit/research2/TABLES.md)。上一链代码 7ad109867da17e4ed9b108f83b07b3aa80bdec20，132 个 best/claim、264 份收据、4862 对 test 批次事件闭合。实际 5469 epochs、1649286 updates，训练 worker 257095.73 秒，累计 659+132=791。唯一 test 表保留 485 条版本实绩，补入独立时间参照和分协议等权结果。v20、v21 在 Urban 四 H 各自固定 18 池的双指标均第一，但四 H 宏均落后历史 v17。两种 CHARGED 协议均有城市与指标分歧。v20 的 Urban H9 删除 D、PEMS08 删除 B 有反例。v22 在 AMS 两协议最佳轮的验证交互项能量均为零。无新增评价，不据此认定因果或推进新版本。

按 §10.1、§12–16，v4/v5/v7/v15/v17 复用 50 个 full 和 16 条独立时间参照。追加 16 个设置逐模块删除及六城去零 full，共 190 项。v4/v5 删除 D 以零初始化 1536→1 线性接续。ST 和 MP 的八份固定来源已核，按 C10/d_s18、C6/d_s10 生成训练与验证前缀、训练图、日型及模式。ST 首套保留一次合法更新后回滚，MP 首套空簇，第 2 套完成 5 次更新，保留原惯性回滚。两个预处理进程分别用时 125.70、26.50 秒。五个新增预测设置各 32 项。总计 350 fresh、70 组、700 波，上限 17500 epochs/2844700 updates。追加范围不改变将来 30/36 项模板。

首轮受限验收因两种作者归一化的原地除法导致额外输入梯度检查失败，耗时 76.647 秒。仅修正合成检查，另核原生产路径的预测及参数梯度。entry-02 同轮 9 项、88 个子项全部通过，耗时 76.536 秒。新协议、代码、公共候选及未授权草案待 ChatGPT 审核。尚未启动，真实新增训练、validation、test 和 claim 为 0。未最终采用，M7 继续。

### CHARGED 去零数据完成与独立训练链送审（历史时点）

用户批准 §16 的首次更新空簇有界重试，变更仅涉及初值供给。SPO 原 10 次失败保留（87.147 秒），复用首套失败结论，第 2 套重复跳过，第 3 套首次更新空簇，第 4 套通过，4 次合法更新保留 3 次。JHB 沿用原成功产物，AMS、LOA、MEL、SZH 均首套通过。五城续行共 1661.553 秒，含 SPO 新失败。初始化合成检查首轮检出失败路径残留输入引用，修复后 6/6 通过。完成时间写入异常已单独补签，未重算资产。六城[数据包](../../amd-execution-evidence/m7/M7-CHARGED-remove-zero-data-preparation-r1/complete.json)保留原始非精确比较与限定接纳，24 份官方临时文件已逐件核删。

[独立链 r2](../../amd-execution-evidence/m7/M7-CHARGED-dual-protocol-v18-v22-implementation-r2/REVIEW.md)仅校验和复用冻结包。合成首轮模拟评价缺少支持文件，修复后 entry-02 同轮 6/6 通过，入口合计 144.778 秒。132 项、6 组 264 波及选轮预算保持。当前仅有草案，未启动模型，累计开发 test 659。待补跑后合并审计 v20–v22。

### CHARGED 独立准备与 SPO 拟合阻断（历史停止记录）

用户仅接纳已绑定的 60389 处来源精度差异，保留 raw_exact=false。六城地理和语义邻居、FP32 邻接、边支持、PDFormer top5 掩码及 pattern 候选一致。六城固定图与项目 DTW 已生成。JHB 拟合通过。SPO 单次正式拟合内 10 次原生尝试均在首次更新后出现空簇 11，合法更新为 0，不适用回滚成功。其余四城未拟合。24 份临时文件保留，未签发完成记录。准备入口已改为显式绑定候选源码和核验后 DTW。待 ChatGPT 审核[失败证据](../../amd-execution-evidence/m7/M7-CHARGED-dual-protocol-v18-v22-implementation-r2/REPORT.md)，独立训练链接线未启用。累计开发 test 仍为 659。

### CHARGED 双版本协议与去零补跑实现送审（r1 历史记录）

ChatGPT 已接受 v20–v22 工程及公共候选，代码 0060229ab0c8c17cd904d7b179b4d9b58c18fe0d、文档 2c325c64f47b4d5934b8af7a704ddb05a076bf2e 已收口。原批次 27 组、132 波、4839 epochs、1959452 updates、训练 worker 303046.6511341883 秒。按组冻结与 66 次新增开发 test 对账，累计 593＋66＝659，development_feedback_not_blind。技术完成不代替三版研究评价。

本次[实现与验收](../../amd-execution-evidence/m7/M7-CHARGED-dual-protocol-v18-v22-implementation-r1/REPORT.md)限定 remove_zero 六城，17 个参照和 v18–v22 full 共 132 fresh，不补历史消融。正式训练前先核项目投影与官方固定版本的全量同阶段一致性，差异保留并阻断。启动最低空闲 65536 MiB。首轮合成纯时间 fixture 缺少公共图输入，保留错误及修复。第二轮原 7 项通过。最终同轮 8 项通过，含官方对照、264 波模拟与发布，三轮入口合计 355.571878 秒。[唯一 Test 表](../../amd-execution-evidence/m7/CH4_Version_Test_Results.md)已按真实来源回填 v1–v22 的 455 项和 60 条 Urban 等权宏，后续完整封存后自动发布。r1 送审时真实对照与补跑均未执行，尚无正式 AUTH。

后续新模型两版六城均执行并分析，UrbanEV 领先优先、其次逐城、再看 PEMS。可侧重更有希望的数据版本。优化完整模型竞争力，同时用逐模块贡献指导改造，保留负向结果。18 full，加 Urban 四 H 与 LOA 两版分别整模块删除，共 30 项。实际有第三模块才为 36 项。论文六城统一展示一版，LOA 消融同版，另一版完整保留作内部研究。M7 继续，未最终采用，未进入 M8。

### v20–v22 三条独立路线联合实现（原送审记录）

[D19 文档收口](../../amd-execution-evidence/m7/M7-BD-basisview-v19-postrun-review-closure-r1/closure.json)只提交已审 canonical 和 M7，thesis-docs 从 f51f68921d7701b8d22c28ea7b641fc407883de5 到 0b3c1f809500dea601554b0b8c98ab319aa4ddc2，普通推送。收口时 Wd、W19 各自 HEAD、tracking、实时 origin 相同，均为 0/0、clean。W19 保持 9f786ad4e90439e93f3f402a7ae0333ed0cb769a。

v19 在 Urban 宏和 PEMS08 的正向删除差额与相对 v17 的整体差距并存。用户指定从同一 D19 起点固定三条独立路线，见 canonical §11.19 和[联合实现证据](../../amd-execution-evidence/m7/M7-BD-threepaths-v20-v22-implementation-r1/REPORT.md)。v20 将 MS-FLOW、GATv2 的关系思想与 PNA 分布统计串接，关系权重直接定义统计，区别于 PNAGMDA 分支融合。v21 将 BernNet 四带与 Polynormer 乘积组织为六对互调，放弃与 PolyFormer 过近的注意力初稿。v22 将 SOFTS/STAR 汇总改成排除自身的分组同伴信息，用 MUTAN 式低秩交互实现零同伴零响应。共同在原完整时间块后一次注入。每版独立 full、整删 B、整删 D，保留公共 V_s/O，未增其他对照。

首轮 entry-01 受限合成 CPU 24/24 通过，用时 107.717765 秒。首轮小图在默认边块下只触发单块重算。为直接检出多块反向的索引晚绑定，仅在原第 12、18 项加入同输入的小块重算与独立稠密 VJP 对照。生产实现、公式、容差和 24 个 ID 不变。最终 entry-02 的 51 个受测输入与快照一致，24/24 通过，耗时 110.035841 秒。两轮共 48 次、217.753606 秒，包含 132 波模拟监督、技术失败停止与凭证阻断。来源读取工具初次缺 curl，改用标准库核回六个固定文件。计划生成前静态解析发现 worker 条件分支拼写错误，修复后重新生成，保留报错与差异。这两次准备失败未进入模型验收，未单独计时。资源基于既有证据复用与差异评估接受；本轮未重新实测。

三版按 v20→v21→v22 固定串行，每版 12+5+5 fresh，上限 1700 epochs、681400 updates。全链零缓存，共 66 项、27 组、132 波，上限 5100 epochs、2044200 updates。未按中间效果调整后续任务。原送审时只有草案，代码和当时公共增量未收口，无正式 AUTH、生产 attempt 或新评价。累计 593 次，效果未知，M7 继续。

### basisview-v19 生产完成，D19 已审

ChatGPT 已接受 I19 实现、整模块删除接口、entry-02 最终受限 CPU 验收、执行计划、资源差异评估及首次送审的公共候选。ChatGPT 已接受 E19M-r1，方案设计当轮新增独立的“论文式相关工作介绍与本版模块引出”。相近工作按核心解决思路比较，实质重合时须列明重合与剩余差异，重新考虑实际改造并说明依据。用户进一步明确，论文式介绍采用论文作者的论证立场，突出有依据的来源局限、实际改造、设计优势和创新贡献。E19M-r2 的上述增量和引用已获 ChatGPT 定向复审接受，当时累计开发 test 571 次。

ChatGPT 已接受 D18 技术核账、独立指标复算和公共候选。[D18 公共收口](../../amd-execution-evidence/m7/M7-BD-routedcenter-v18-postrun-review-closure-r1/closure.json)仅提交已审两文档，thesis-docs 从 b5ace499c455dd1b3477ac5a5f0b53b48efb60f3 到 f566d5668de2c658844693884268e246dbb62ea7，正常推送。收口时该分支与 W18 的 HEAD、tracking、实时 origin 分别一致，均 0/0、clean。W18 仍为 288950ea30839c3270ac5455a319559241ab5321。D18 的 TRAINING.md 开头统写 patience 20，按原计划和 22 份 resolved 核实为 EV 20、PEMS 40，实际执行正确。保留封存原文。

v18 的 Urban 四 H 宏与 PEMS08 整体 test 中，两项整模块删除均优于 full，但并非所有任务或 split 同向。两个 PEMS 在全部位置落后 v17，同范围 full 的训练 worker 耗时增加约 51.7%。据此比较改换来源的研究价值，不否定原来源的普遍效用。[I19 实现](../../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/REPORT.md)见 canonical §11.18。B 从 Sumba 改为保共同量的有界有符号结构基，D 从 ACM 改为历史条件三视图。完整时间块后只注入一次。no_B 整删后用同槽有效均值，no_D 整删后直接使用 M，均保留公共适配器。不增加插点对照、第三模块或缓存。

[合成验收](../../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/cpu-results.json)两轮各执行 18 项。entry-01 用时 44.672948 秒，I19-04/05 在无效位置的输入求导起点不一致，出现 8 个子测试失败。统一在净化前比较输入梯度并加强边界断言，生产公式和容差不变。entry-02 用时 42.652352 秒，最终同一组 47 项输入与快照核对，18/18 通过，无失败、错误或跳过。两轮共 36 次，入口累计 87.325300 秒，保留两轮证据。资源基于既有证据复用与差异评估接受；本轮未重新实测。

计划 12 full、5 no_B、5 no_D，九组 44 波，上限 1700 epochs、681400 updates。I19 实现送审时仅有未授权草案，未执行真实负载。

[C19 收口](../../amd-execution-evidence/m7/M7-BD-basisview-v19-review-closure-r1/closure.json)绑定代码 9f786ad4e90439e93f3f402a7ae0333ed0cb769a 与公共文档 f51f68921d7701b8d22c28ea7b641fc407883de5。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/AUTH.json)与初始准入、实际提交及原计划匹配。22 项 fresh、零缓存，九组 44 波完成，4 项按 cap、18 项按 patience 结束。累计 1283 epochs、510156 updates，训练 worker elapsed 62668.428362 秒，含验证等开销。训练／测试生命周期合计分别为 62756.254666／162.145073 秒，首末 worker 跨度 62925.221681 秒，未独立测量 GPU 时间。22 个 best、22 个 claim、44 份成功收据及 1264 对 test 批次事件闭合，登记范围内未见生产技术失败或额外访问，累计开发评价 571＋22＝593，development_feedback_not_blind。

[D19 研究证据](../../amd-execution-evidence/m7/M7-BD-basisview-v19-postrun-diagnosis-r1/REPORT.md)已获 ChatGPT 接受。按标准化 MAE/MSE，Urban 四 H 等权、CHARGED 六城等权、PEMS04、PEMS08 的固定 18 池 test 名次依次为 1/2、7/3、7/6、8/8。相对 v18，Urban 与 PEMS08 双退，PEMS04 双改善，六城 MAE 降而 MSE 升。删除 B 或 D 后 Urban 宏与 PEMS08 整体 test 双指标均升高，但 H9、H12 删除 D 后 validation 和 test 均双改善。独立重训差额仅反映配置净效应。模式熵、分支幅值和节点误差集中仅作 validation 描述，不能外推 test 节点成因。生产数值文件复用封存摘要和 stat，未重读内容。离线审计无新增评价。M7 继续，v19 未最终采用，未进入 M8。

### routedcenter-v18 生产完成，D18 已审

§10.1 第 9 项已按用户要求细化。继续改造、保留并重组有效部分或改换来源，按预期研究价值、支持与反证、可行性和机会成本比较。既有机制与问题匹配不足、收益反复或代价偏高时，应主动检索并实质比较新来源，无须先穷尽旧来源的改法。此次澄清不改变 v18 方案。

[D17R 收口](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-postrun-review-closure-r1/closure.json)由公共父提交 0f5d9e683daf7b96c88d3be05bd3657145816525 推进至 05234571360250a0cbef58a6f7ba1efd2b20029f，保留用户确认的 §10.1 第 4 项增量。I18 从 v17 生产提交 67fe8429f45640503b6a791b3befaca7e445ecb1 独立开发。

按公共 §11.17 在完整时间块后接入 BiFormer 改造的节点与历史两级 B、GNN-FiLM 改造的逐源条件中心差 D。保留公共 V_s/O，no_B 整体删除路由，接同槽全有效源均值，no_D 整体删除条件中心响应，由 B 直接读值。12 full，Urban 四 H 和 PEMS08 各做两种删除，共 22 fresh、零缓存、九组 44 波。上限 1700 epochs、681400 updates。原 v17 插点诊断不补记为模块删除。

[受限 CPU 记录](../../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/cpu-results.json)共 5 轮、90 次登记用例，入口累计 197.892782 秒。首轮缺少比较辅助函数、夹具原地修改掩码、保存张量上界误判，另有 no_B 稠密参考反向不一致。第二轮以解析导数定位参考偏差，第三轮用等价 erf 表达式独立求导后通过。补充保护源码、无效值反向与草案拒绝检查后，第四轮通过。操作说明的一处旧模式名已更正并加入接线断言，最终 entry-05 用时 39.329435 秒，18/18 通过，失败、错误、跳过均为 0。普通 FP32 前向及具名 VJP 沿用 atol=1e−6、rtol=1e−5，初始时间输出 exact。未测真实负载。

**I18 送审时点（历史）**　资源按 q1/T2 和原 batch 评估，未来首次准入最低空闲 57344 MiB。基于既有证据复用与差异评估接受；本轮未重新实测。[I18 实现与执行准备](../../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/REPORT.md)已获 ChatGPT 工程审核接受，涵盖整模块删除接口、entry-05 最终合成验收和资源差异评估。I18 尚未收口，两个实际提交和 closure 引用均未填入草案，批准位均为 false。未创建正式 AUTH 或运行目录。累计开发 test 549，新增训练、validation、test、claim 均为 0。未来完成 22 次新 test 且排除额外访问后才可记 571。v17 未最终采用，v18 效果未知，M7 继续。

**C18 与生产实绩**　E18M 定向复审获 ChatGPT 接受。[C18 收口](../../amd-execution-evidence/m7/M7-BD-routedcenter-v18-review-closure-r1/closure.json)确认代码 288950ea30839c3270ac5455a319559241ab5321、公共文档 b5ace499c455dd1b3477ac5a5f0b53b48efb60f3。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/AUTH.json)绑定上述提交。九组全部完成，22 项均有冻结 best、claim 及成对成功收据。12 项达到上限，10 项按 patience 停止，合计 1604 epochs、667846 updates。训练 worker 累加 111499.326430 秒，含 validation，未独立测量 GPU 时间。登记范围内未发现额外 test 或生产技术失败，开发 test 549＋22＝571。

**[D18 整轮审计](../../amd-execution-evidence/m7/M7-BD-routedcenter-v18-postrun-diagnosis-r1/REPORT.md)**　按标准化 test MAE/MSE，相对 v17，Urban 四 H 等权增加 0.84%/2.05%，各 H 仍居固定 18 池双第一。六城等权 MAE 增加 3.31%，SPO 对增量贡献最大，MSE 下降 0.34%，MEL 改善抵消部分城市退化。PEMS04、08 全部预测位置双退，两域整体分别增加 6.26%/10.29%、5.99%/10.05%，仍优于独立纯时间 v10。

**整模块删除与观测边界**　按删除相对 full 的 test 误差变化，Urban 四 H 等权 no_B 为 −0.153%/−0.050%，no_D 为 −1.097%/−1.611%。PEMS08 整体依次为 −0.256%/−1.004%、−0.984%/−0.796%。逐任务方向有反例，PEMS08 no_B 的 validation 两项更差。独立训练净差不能拆解同权重贡献。六城和 PEMS04 没有删除实验。路由与隐藏统计描述选择分布及量级，399 次严格刷新保留的节点聚合只支持 validation 分析，无法定位 test 事件或因果。D18 无新增训练、validation、test 或 claim。D18 送审时研究证据与文档候选待 ChatGPT 审核，v18 未最终采用，M7 继续，未进入 M8。

### innerpair-v17 生产完成，D17 与 D17R 已获接受

[研究证据补充 D17R](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-design-evidence-review-r1/REPORT.md)已获 ChatGPT 审核接受。保留 v17 生产与 D17 核账结果，重审新增训练、validation、test 均为 0，累计开发 test 549。post_filter 与 late_injection 仅比较插点，未删除整 B 或整 D，历版局部控制不能补记为整模块删除。从下一版起，每版须在 UrbanEV 四 H 与 PEMS08 配对同版 full 及分别完整删除两个必需第四章模块的配置，若采用第三模块也须单独删除。接口和预算随当版方案预定，I18 送审时 v18 已实现，尚未运行。

[D16 收口](../../amd-execution-evidence/m7/M7-BD-nullread-v16-postrun-review-closure-r1/closure.json)将公共提交 `ad064398894d383de2703166c9ca84f5c8339d53` 推进至 `db04c15eba449180785fa0a517481371f6405a66`，只提交原两份已审字节。D16 审核接受。Urban 四项在所有完成轮的同权重验证中都因读出降低双误差，跨版仍退化，无法推断直接关闭即可恢复。D16 的 final-verification.json 中 method=33 源于局部变量在方法论断言后被模型池循环复用。以 method-check.json、method.diff 及逆向字节核验为据，原包未改。

以 W16 `80248f109870475434b171e54d0d79d11ce2e943` 为工程父提交，按公共 §11.16 实施。v14 B/D 读取 FFN1 后目标 h，分别在 V 前、V 后 FFN2 前、块后注入。保持 H0，沿统一预测路径输出。历史 v14 从完整块后读取，区别于 late_injection。原 validation 同前向按历史槽统计隐藏量级和内积，不能据此判预测贡献或梯度冲突。

12 full、5 post_filter、5 late_injection 和五个缓存，共 27 格。九组 44 波，1700 epochs、681400 updates 上限。本轮逐项核对 22 次新评价及访问事件，登记范围内未发现额外访问，累计开发 test 527＋22＝549。按原合同独立训练及选轮，CHARGED 和 PEMS04 只做 full。

[I17 实现与受限 CPU 验收](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/REPORT.md)首轮 14 个登记 ID 各执行一次，失败、错误、跳过均 0。入口 41.408603 秒含 unittest 38.171 秒，40 份受测输入与快照一致，71 个 Python 子进程继承保护。三种插点完成非零前向、具名 VJP 和合成优化核验。EV、PEMS 各四步 v14 reference exact 通过。原 v14 producer `271732a39da3cde54111b37b555edb68221f2449` 的五项引用已核，不新增派发、评价、claim 或成本。资源结论为“基于既有证据复用与差异评估接受；本轮未重新实测。”未测 v17 GPU 峰值、速度或恢复。首次送审时仅有实现候选和 AUTH 草案。ChatGPT 已接受 I17 工程与原公共文档增量。随后两次方法论和引用增量送审时，尚无正式授权、生产 attempt 或新评价。两次增量后来均获接受。

**改造程度**　I17 直接复用 v14 的 B/D 核心机制，重组读取点、注入点和响应后续经过的时间算子，属于接口与架构组织重组，新增可训练参数为 0。预期价值是让空间响应参与后续时间特征处理，正式实验的取舍见下文。块内时空交错已有先例。

**方法论增量**　E17M-r1 按用户要求仅替换公共 §10.1 第 9 项正文。后续由 ChatGPT 在构思阶段广泛筛读多领域文献和关键代码，比较模块机制、架构组织与融合路径，形成方案后再补查直接来源以外的相近工作。汇报时区分复用与改造程度、预期优势与已验证收益，说明代价及实际阅读范围。本次未新增检索，I17 原四篇相近工作对照范围保持。原验收和缓存证据继续有效。[E17M-r1 文档与引用增量](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-methodology-update-r1/REPORT.md)已获 ChatGPT 定向复审接受。r2 将方案设计当轮的回复要求独立列入公共 §10.2。按当时条款，仅当 ChatGPT 提出新的空间模块或架构方案时，在常规回复之外分别增设“相对来源论文的改造说明”和“相近工作对照”两个部分。日常审核和 Codex 回执不套用这一结构。[E17M-r2 新增字节及引用](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-methodology-update-r2/REPORT.md)已获 ChatGPT 定向复审接受，原计划和生产目录不变。

**C17 与生产实绩**　[C17 收口](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-review-closure-r1/closure.json)绑定代码 `67fe8429f45640503b6a791b3befaca7e445ecb1` 和公共文档 `0f5d9e683daf7b96c88d3be05bd3657145816525`。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/AUTH.json)与[首次联网准入](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/run-v17-r1/initial-admission.json)对应同一生产批次。九组 44 波，22 项 fresh 各冻结一个 best、各一个 claim，共 44 份成功收据，5 个 v14 缓存无新增成本。实际 1552 epochs、651459 updates，7 项达上限、15 项按 patience 停止。训练 worker 合计 76987.849506 秒，含验证。未单测 GPU 时间。1264 对 test 批访问事件覆盖 21709 次窗口访问、37532362 个有效监督元素，重叠及重复访问不作为独立样本。未发现生产技术失败。

**[D17 诊断](../../amd-execution-evidence/m7/M7-BD-innerpair-v17-postrun-diagnosis-r1/REPORT.md)**　按标准化 MAE/MSE 顺序，固定 18 池中 Urban 四 H 各自双第一，等权 0.401912/0.363231。CHARGED 六城等权 0.051423/0.089486，排名 1/3。AMS、JHB 双输独立纯时间，另四城双赢。MEL、SPO 的 MSE 分列第 11、8。PEMS04、08 分列 3/3、5/6，对 STAEformer 分别高 5.7954%/7.6500%、4.8357%/8.0648%，两域相对纯时间均改善，相对 v11、v16 均仍有差距。

**插点与解释边界**　核对读源、注入、任务、选轮和分组后未见取数或身份混淆。相对 full，Urban 四 H 等权 test 上 post_filter 为 +0.2153%/+0.6019%，late_injection 为 −0.2153%/−0.3496%。PEMS08 上分别为 −0.5064%/−0.8731%、+0.1747%/−0.2258%。保留主配置落后和两指标分化。独立训练的插点对照不能证明 B、D 分别必要，也不能分离 V、FFN2 的因果贡献。20176 条历史槽及合计观测只支持量级和对齐分析。单 seed 开发评价，D17 已获 ChatGPT 接受，v17 未最终采用，M7 继续。

**本轮方法论澄清**　整体分析覆盖完整时空模型。结构调整限第四章模块、连接与接入融合，保护第三章既定时间结构。第四章两个必需模块各须有明确文献来源与针对性改造，改造可含局部原创。第三模块按需增设、职责开放，可借鉴改造或直接原创。设计当轮分别说明来源与改造，并对拟用模块及整体组织作相近工作对照。本次澄清未选定下一结构。

### nullread-v16 生产完成与 D16 诊断（已获 ChatGPT 接受）

I16 实现与受限验收已获 ChatGPT 接受。[C16 收口](../../amd-execution-evidence/m7/M7-BD-nullread-v16-closure-r1/closure.json)绑定代码 `80248f109870475434b171e54d0d79d11ce2e943` 与公共文档 `ad064398894d383de2703166c9ca84f5c8339d53`。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/AUTH.json) SHA-256 为 `f3341a990531f6210289eed39b0bfa869246dd7e896f39cc883224f9c4fc033e`，[初始联网准入](../../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/run-v16-r1/initial-admission.json) SHA-256 为 `8cb0dd4a6c66a913ddba8448582718762750af34fcbcd1173109e8299178b064`。准备计划保留原授权位和历史来源。

[D16 本地核账](../../amd-execution-evidence/m7/M7-BD-nullread-v16-postrun-diagnosis-r1/REPORT.md)通过。18 fresh 与 10 缓存共 28 格，九组 36 波，18 个冻结 best、18 个 claim、36 份成功收据。1210 对 test 事件覆盖 20043 个窗口访问、37074212 个有效监督元素，含重叠和跨模式重复。无额外访问，509＋18＝527。9 项达 cap，9 项正常早停，生产技术失败 0。426 个封存文本重核，240 个数值文件复用生产摘要并核 stat。当前后审未重新确认实时 origin。

|模式|epochs|updates|训练 worker 秒|
|---|---:|---:|---:|
|full|822|360173|48381.802916497|
|no_null|385|153880|17952.696038998|
|shared_horizon|198|132462|8537.469383792|
|合计|1405|646515|74871.968339287|

训练 worker 时间含验证，训练和 test 生命周期分别为 74942.176416 秒和 150.795560 秒，可见跨度 75099.094477 秒，计时重叠，GPU 时间未独立测量。OneCycle 沿原计划，1320 次裁剪前全模型范数超过 5。缓存与 D16 新增训练、validation、test、claim 均为 0。

**完整模型**　以下按 MAE / MSE。Urban 四 H 相对 v15 的 test 均双退，等权 +11.0463% / +5.3300%，固定 18 池第 2 / 1。H9 的 MAE 增幅最大，四项 MAE 均落后独立时间。CHARGED 六城 MAE 全退，等权 +18.6738% / −2.4669%，第 9 / 2。LOA 对 MAE 净增量贡献最大，验证双优于 v15 而 test MAE 增 49.75%。AMS 仍双输时间，JHB 的 MSE 已优于时间，SPO 的 MSE 改善抵消 MEL 的部分代价，SZH 仍双第一。PEMS04 和 PEMS08 分别为 −3.3789% / −5.4865% 和 −3.6925% / −5.3676%，第 3 / 3 与 4 / 3。相对 v14、v15 两域验证和 test 全位置双改善。对 v11，PEMS04 近段赢、远段输，PEMS08 验证整体双优但 test 整体双退，末三位置 MAE 更低。

**读出与控制**　1405 轮共 10150 条位置观测通过计数、正式指标和 effective 误差分解核对。同权重验证中，Urban 四项正式点的读出均降双误差，AMS 均升，JHB、MEL、SPO 升 MAE 降 MSE。PEMS08 正式点平均 gain 约 1.004，effective RMS 约 0.268，接近中性的均值仍可伴随较大修正。test 无 Ybase，不据此归因共同训练或分支梯度。独立训练 no_null 的 Urban 等权 test 仅改善 0.0352% / 0.1837%，PEMS08 整体略好但末端反向。shared_horizon 在 PEMS08 的 test 全点双退，验证保留局部反例。单 seed 开发反馈。D16 送审时等待 ChatGPT 审核，用户判断效果，审核接受不等于最终采用。

本轮已在公共 §10.1 第 9 项落实 C16 留待实质更新的论文访问受限协作要求，其他方法论保持。

#### I16 原送审记录（以下为当时状态）

ChatGPT 已接受 D15 技术核账、结果、控制反例、门统计、共同瓶颈、图表数值映射及公共文档增量。图表核验不等同于逐像素审核。[收口回执](../../amd-execution-evidence/m7/M7-BD-messagegate-v15-postrun-review-closure-r1/closure.json)记录从 30cb3235d8dbdd115eec049453b4091d999e22ff 精确提交并推送两份已审文档至 7eef8f3fde760f82565e942beda4c785381f592b。D15 当时离线，收口时 W15、Wd 已分别联网核对。1055 次裁剪前全模型范数超过 5。D15 两次工具失败及修复保留，离线 68.58066990971565 秒含失败 11.223492324352264 秒。门趋近 0.5 只说明门未将消息通路置零，未观测实际 m、O 输出及其预测贡献的非零大小，也不表示两端饱和。

W16 的代码基点为 W15 producer 75d61d65d3f45e7b66aa4ee9b92a6b762c141656，文档开发基点为上述 D15 收口提交。按公共 §11.15 复用 v11 完整 B 和 v14 隐藏接口，原有符号 contrast 投影按目标内容、预测位置与历史槽调制，提供零消息选项。不继续 v15 消息门，不增加第三模块，§10.1 保持 8299 字节。full 12、no_null 5、仅 PEMS08 的 shared_horizon 1 共 18 fresh，另有 v11/v14 full 各五个历史引用。九组 36 波、1500 epochs / 659700 updates。无额外科学字段漂移。

[实现包](../../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/REPORT.md)的受限 CPU 两轮各执行 12 个唯一 ID。首轮 32.223208 秒，计数未区分原时间闲置参数、梯度对照未处理 None，1 failure、1 error。修正用例后最终独立一轮 39.458837 秒，12 项通过，0 failure/error/skip。两轮入口合计 71.682045 秒。每轮父进程和 55 个 Python 子进程有保护记录。另存外置补丁匹配、历史聚合 CSV 与 I14 exact 字段适配。无生产故障。两 reference 四步 exact 后十格准入通过。计划 523 项来源含 431 文本和 92 冻结身份，缓存另核 80 项二进制 stat。q1/T2 资源基于既有证据复用与差异评估接受，本轮未重新实测。

验证仅同次按位置汇总历史读取和输出修正，不新增遍历、测试派生输出或选轮条件。代码和文档候选未提交，正式双提交尚空。无正式 AUTH、attempt、GPU 查询或负载。新增真实训练、validation、test、claim 均为 0，累计仍 509。未来真实 18 次且访问闭合后才可记 527。待 ChatGPT 实现审核，授权后仍由用户最后启动。

### messagegate-v15 生产完成与 D15 原送审记录（当时待 ChatGPT 审核）

I15 已获 ChatGPT 审核接受。[C15](../../amd-execution-evidence/m7/M7-BD-messagegate-v15-closure-r1/closure.json) 的实际代码提交为 75d61d65d3f45e7b66aa4ee9b92a6b762c141656，公共文档提交为 30cb3235d8dbdd115eec049453b4091d999e22ff。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/AUTH.json) SHA-256 为 23015a42439886624be1f54cda8bf28526837d7a9edf37c9758b6861b85db3ac，[初始联网凭证](../../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/run-v15-r1/initial-admission.json) SHA-256 为 621b94ca2f4dfd7499d9fd707af2b8db5865b82416598301c297852ee8cf1513。送审时未授权的记录保留为历史。

[D15 本地核账](../../amd-execution-evidence/m7/M7-BD-messagegate-v15-postrun-diagnosis-r1/REPORT.md)确认 1607 epochs、668563 updates，训练 worker 耗时 81437.59984565992 秒（含验证），test 生命周期合计 166.323373 秒。未独立测量 GPU 时间。新增 test 22 次，487＋22＝509。生产文本 509 项重核，272 项二进制沿用原封存摘要并核文件身份与大小。离线后审依据原凭证和本地提交，未重新确认实时 origin。

九组 44 波中 full、static_gate、headwise 分别完成 826/391/390 epochs、359620/154528/154415 updates。22 个冻结 best、22 个 claim、44 份收据、1264 对 test 事件闭合。13 cap、9 patience，生产失败 0。绘图标签和历史标量行数公式的离线工具错误已修复，原件与成本留在 D15。后审没有新增真实评价。

Urban 四 H 固定池均双第一，等权双指标较 v14 略退。六城宏 MAE/MSE 排 1/3，MSE 相对 v14 改善但 AMS、JHB 仍双输独立时间。PEMS04/08 排 4/5、7/7，依然优于纯时间，较 v14 两划分各位置均双退。固定门和逐头门各有局部优势。部分头趋近常量，不能据此归因。详细位置、控制和门轨迹见 D15。单 seed 开发反馈，不据此自动采用、补训或启动下一版。

用户允许后续方案按证据选用第三模块，未指定用途或组织方式。数量条款已同步至公共 §1.2 和 §10.1 第 9 项，后者同时落实 ChatGPT 形成方案后补充相近工作结构与机制对照的要求。v15 的 B、D 及实际预算不变。

#### I15 原送审记录（以下为当时状态）

[D14 公共收口](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-review-closure-r1/closure.json)在 0046b4c68f11b8cacf2d60d99d58be4200922d95 上仅提交已审两文件，实际提交 918c6d6bf855fb9bfcc4254cc37d1002e238002a。D14 当时未查实时远端，收口另核 W14 与公共三端一致、0/0、clean。D14 已审图表覆盖 9 组输入、筛选、脚本及 552 条序列的 2550 个值，未作逐像素审查。分析工具时间精度修复与成本保留。710 对 test 事件闭合，累计 487。

I15 代码基点 271732a39da3cde54111b37b555edb68221f2449，文档基点为上述收口。依公共 §11.14 保留 v14 完整 B 及隐藏注入接口，借鉴 Gated Attention 的位置与粒度，用融合后条件消息门替换旧 D。无 contrast，按 39038 私有初始化，三模式仅门计算不同。full 12 项，static_gate、headwise 各 Urban 四 H 和 PEMS08 共五项。22 fresh、零缓存、九组 44 波，原序预算 1700 epochs、681400 updates。validation 随原前向聚合每头历史可用位置矩，训练与 test 不采集。后审保持 §10.1，包括六城逐项和净变化贡献、两 PEMS 逐位置以及四 H 等权消融。

[候选与日志](../../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/REPORT.md)登记 13 项、执行 13 次、通过 13，失败、错误、跳过各 0。入口 37.021129 秒，unittest 34.681 秒。父进程和 71 个 Python 子进程保护成立。合成技术失败、来源漂移和凭证损坏均按预期阻断。357 项文本核摘要，92 项数值来源沿用冻结身份并核 stat。q1/T2 基于既有证据复用与差异评估接受；本轮未重新实测。当时的代码与公共候选未收口，草案双提交为空、审核和执行位为 false。真实训练、validation、test、claim 各新增 0，不预记 509，不启动。等待 ChatGPT 实现审核。

### hiddenpair-v14 完成生产与 D14 后审（审核已接受）

I14 最终实现、11 项 CPU 验收、三组缓存及资源评估已获接受。[C14](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-closure-r1/closure.json) 代码提交 271732a39da3cde54111b37b555edb68221f2449，公共文档提交 0046b4c68f11b8cacf2d60d99d58be4200922d95。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/AUTH.json) SHA-256 为 51471779d1048d715d2c900045071b9836c553482b9a22829cc66efd9894f9d1，[初始联网准入](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/run-v14-r1/initial-admission.json) SHA-256 为 36b6158cfcbb377b03f0dc306aa22a2a9b92d984ad3f3af7739f97cfecb5a000。

[唯一生产目录](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/run-v14-r1/complete.json)按原序完成 12 fresh、九组 24 波。另 15 cached 的生产身份及原成本保留，零新增。839 epochs、363700 updates，8 项 cap、4 项 patience，训练 worker 合计 47486.832382 秒，12 次测试的监督生命周期合计 110.439235 秒。未单测 GPU 时间。所有成功更新的 lr 与 beta1 和原周期一致，全局裁剪前范数超过 5 有 367 次。H3、H6、SZH 最后十轮仍刷新 best，不据此追加训练。

[D14 技术核账](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-diagnosis-r1/REPORT.md)核对 12 个冻结点、24 份成功收据、12 个唯一 claim 与 710 对测试批记录，12 次新 test 闭合，未见额外访问或生产失败，累计 475→487。生产 300 份文本 payload 重核，192 个二进制沿用封存 SHA 并核当前 stat。计划 487 文本与 92 冻结数值身份、缓存另 120 个二进制引用分列。离线工具初次将整秒文件时间与进程小数秒直接比较而失败，改为同时间来源核序并结合冻结摘要及访问链复验通过，保留失败原件。按启动凭证和当前本地 Git 离线核对，本轮未确认实时 origin。D14 新训练、validation、test、claim 均为 0。

[主比较](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-diagnosis-r1/RESULTS.md)按 MAE / MSE 排列。Urban 四 H 等权 0.399378 / 0.361180，固定 18 池各 H 双第一，H12 仍比 v8 高 0.1810% / 0.6253%。[六城](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-diagnosis-r1/CHARGED.md)等权 0.0515885 / 0.0910270，固定第 1 / 3。MAE 仅比 PatchTST 低 0.1493%，MSE 比 D2STGNN 高约 10%。相对 v13，六城 MAE 降 13.9411%，MSE 升 9.1272%。MEL、SPO 各贡献约 +0.003742、+0.003091 宏 MSE 差额。JHB、AMS 两项仍高于纯时间。LOA 固定双第二、SZH 双第一。单 seed 汇总不能归责到节点或梯度。

[位置分析](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-diagnosis-r1/POSITION.md)显示相对 v13，PEMS04 整体 +0.1182% / +0.4053%，近端双好、远端双差。PEMS08 整体 +0.8081% / +2.1558%，P1 双好，其余双差。两域仍胜纯时间。[四格](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-diagnosis-r1/ABLATION.md)在 Urban 四 H 等权及 PEMS08 整体 test 上均支持两种 contrast 状态下的 pair 净收益。contrast 在两种 pair 状态均提高 Urban 误差、降低 PEMS08 误差。Urban 无 contrast 时 pair 的验证 MSE 略升。配置差额不能替代冻结干预，不外推到 CHARGED 或 PEMS04。完整历史比较仅内部研究。以上为 D14 原送审时点事实，后续审核与收口见本页当前进度。

### hiddenpair-v14 实现与准备（I14 送审时点）

[D13 公共收口](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-review-closure-r1/closure.json)为 9a3a1d4a22a0e0a54c710c6b45dfcc4211626717，作为 I14 文档基点。D13 的技术核账、数值分析及图表映射链已获接受，保留送审时点事实。v13 未显式参数化或输出道路边时滞，现有标量不足以识别所学时滞，完整历史状态和节点身份仍可能隐含滞后规律。

代码分支 M7-v10-BD-v14 从 v13 producer d2d8f4404a96ba33c021f8076504b950034a429c 建立。按 §11.13 复用 v11 B 和原条件隐藏响应，仅一次目标隐藏注入，U 消费已修改目标状态，绕过 contrast 图并保留注册。检验能否恢复早期 Urban 长距离 MAE 优势并保留 PEMS 收益。S11 是损失风险的反证，不能预推重训差值。

[唯一任务账](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/task-ledger.json)列 E10 full 12 fresh，E00 原 v8 full、E11 原 v11 full、E01 原 v11 no_pair 各五项引用。只在 Urban 四 H 和 PEMS08 有四格，原 producer、科学字段和 best 链见[缓存准入](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/cache-admission.json)。九组 24 波，900 epochs / 370400 updates。缓存零新增训练、验证、test、claim 和成本。

[受限 CPU 验收](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/cpu-results.json)一轮 11 个唯一 ID，执行 11 次，全部通过，失败、错误和跳过均为 0。入口耗时 27.102169 秒，含父进程与 35 个受保护合成 Python 子进程。覆盖四组合公共语义、FP32 具名前向与 VJP、三个控制各四步 exact、完整调度及故障阻断。复用既有保护器、v12 方法提取等价链和 v11 生产资源证据。准备脚本初次查找超出 E01 映射范围，按五项范围修正后重核，未改变训练合同或验收断言。579 项来源中 487 项文本核 SHA，92 项数值引用只核冻结身份与 stat。另对缓存 120 条二进制引用核原封存与大小。q1/T2 资源基于既有证据复用与差异评估接受；本轮未重新实测。

[实现报告](../../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/REPORT.md)所列代码差异 SHA-256 为 22e49e2d3451d994a331fdfdf2cb35291269800684fc8325511c3cdffbcb9ff1，计划为 a6799dcf10896a8e3ef8f0df0f3e0db0c2ab78e337f44ac690c570edbeea716f。两份公共候选摘要在外置清单核定。未提交 I14 代码或文档，只有 AUTH 草案。未建真实 attempt，新增真实训练、validation、test、claim 均为 0。待 ChatGPT 实现审核，后续精确收口与正式授权完成后由用户最后启动。

### forecasttransport-v13 生产完成与 D13 核账（已接受）

I13 实现、受限 CPU 验收及执行准备已获 ChatGPT 接受。[C13 双提交](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-closure-r1/closure.json)为代码 d2d8f4404a96ba33c021f8076504b950034a429c、公共文档 4ea6732c04db85cae1bb15a0eb056f70bbd0a35a。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/AUTH.json) SHA-256 为 66eb97163fa7f188c9bf5362e64a1a41a1212d83402d0ff40897e8ffcb6a11d2，唯一生产目录为 [run-v13-r1](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/run-v13-r1/complete.json)。 固定计划 SHA-256 为 c6d3d631f00b64d5bb5742d8668c9b1cac0b7679fed3523346bf6494d19ea677，初始准入 SHA-256 为 df5eec2993cdde1e07eebe6bfb631d6d60f32d8422aee704676d59fbec8593b6。原送审记录和计划准备位保留原时点。

[整轮审计](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/REPORT.md)核回九组 44 波，22 项全 fresh，无缓存格。每组完成全训练和 validation、冻结整组 best，随后同序各 test 一次并技术核验。44 份收据、22 个 claim 和 1264 对 test 前后批次记录闭合，训练未访问 test。未见额外访问、残留运行或技术失败，453＋22＝475。重核封存的 509 项文本及控制文件，272 项二进制沿用生产校验与当前 stat，本轮未读权重或数组。

[训练与成本](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/TRAINING.md)按 epochs / updates / 训练 worker 秒计，full 795 / 342655 / 41304.868364，history_transport 369 / 139810 / 16325.295579，linear_response 383 / 153664 / 16756.901966。共 1547 / 636129 / 74387.065909，含验证和保存等开销。14 项耐心早停，8 项达 cap。636129 次更新按原完整 OneCycle 周期核回，裁剪前全模型范数超过 5 共 888 次。各项末 10 轮均无新增最佳。H12、PEMS04、PEMS08 full 验证双指标最低轮分别为 18、173、157，均与正式选轮相同。

[主比较](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/RESULTS.md)按标准化 MAE / MSE 记 v13 full 相对 v12 full 的 test 变化。Urban 四 H 等权 +1.3380% / +1.1376%，固定 18 池逐 H 名次为 1/1/3/5 与 1/1/2/1。H3 验证双差、test 双好，其余三个 H 两划分双退。H12 MAE 高于纯时间 v10 约 5.1574%。六城等权 +0.4484% / −4.9357%，相对 v11 full 则为 −4.0472% / −6.6751%。MEL、SPO 对 v12 的宏 MSE 下降贡献最大，AMS 相对升幅大而绝对贡献小。

[位置分析](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/POSITION.md)中 PEMS04 对 v12 full 为 +1.1094% / +1.0107%，PEMS08 为 +0.3012% / +0.3809%。后者验证双好，test 的 P4–6 双好、P7–9 MAE 升而 MSE 降，其余位置双退。两域对 v11 full 均为全位置双退，对纯时间 v10 仍保留整体双指标收益。

[同版控制](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/ABLATION.md)相对 v13 full 的 Urban 四 H 等权 test 变化为 history_transport +0.0411% / −0.7712%、linear_response +1.1455% / +0.8763%。PEMS08 两控制验证和 test 全位置双退。六城和 PEMS04 未做同版控制。[共同瓶颈](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/CAUSE-MATRIX.md)区分联合训练的 qT 与独立时间基准。缺少 qT 单独误差、消息与分支梯度，不能断定机制或按域择优。D13 仅离线统计，新增训练、真实验证、test、claim 均为 0。D13 送审时等待审核，后续决定见 §11.13。

### forecasttransport-v13 实现与准备（I13 送审时点）

[D12 公共收口](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-postrun-review-closure-r1/closure.json)提交 596f017cad4d8e9128b6632aa77eb26ff57517e9 是 I13 文档基点。代码分支 M7-v10-BD-v13 从独立 v12 producer 69f76820608cca7d8371e6386633053326235fa7 建立。当时两处增量均未提交。见[实现报告](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/REPORT.md)和[独立计划](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/development-plan.json)。

v12 的 EV 恢复有限，PEMS08 相对 v11 全位置双退。按 §11.12 重组两个空间部分。完整时间路径先产生 qT，B 用整窗关系传输同位置预测表示，D 只加相对本节点的条件中心修正。full 12、history_transport 5、linear_response 5，均从头联合训练，旧缓存不入账。九组 44 波，上限 1700 epochs/681400 updates。先组内全训练和 validation、全 best 冻结，再同序各 test 一次。保留原科学设置和 q1/T2。两个控制只分别检验 B 联合条件、D 局部响应形式。旧双路径冲突与效果改善均未经本版实证。

[受限 CPU 记录](../../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/cpu-results.json)登记 14 个唯一 ID。入口三次合计 73.354 秒，首次无扩展名许可文本被拦截，导入中止，执行 0 项。第二次 14 项中 12 通过，原时间模型未用层的梯度判断失败 1 项，严格校验命令格式被保护层拒绝 1 项。按独立时间图核对梯度连接，并保留原命令与逐路径保护。最终同字节 14 项一次全通过，入口耗时 35.883 秒。两轮实际执行共 28 次，跳过 0。合成失败停止、漂移拒绝和离线接续与生产分账。350 项文本重核，92 项冻结来源仅核身份与大小。资源基于既有证据复用与差异评估接受；本轮未重新实测。

I13 准备阶段的训练、真实 validation、test、claim 全为 0，当时累计开发 test 仍 453。正式许可、实际双提交、用户启动均未发生，只有未来实增 22 次且排除额外访问后才登记 475。当时约定先审实现与两文档，独立收口并绑定实际提交后才由用户启动。

### scaleread-v12 生产与整轮诊断（已审历史）

[双分支收口](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-closure-r1/closure.json)对应代码提交 `69f76820608cca7d8371e6386633053326235fa7` 与公共提交 `c4ba4230e731adbfed15c0e08334f017959eed78`。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1/AUTH.json) SHA-256 为 `f2bef07e2d697b19515acf249523b50b13fb999839984e6050b36059e59427c7`。[唯一 run-v12-r1](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1/run-v12-r1/complete.json) 的初始联网准入绑定上述生产身份；本次后审按本地身份及封存证据核验，不声称当前实时远端一致。

[D12 审计与诊断](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-postrun-diagnosis-r1/REPORT.md)覆盖 27 个逻辑格。九组 44 波按组训练、冻结全部 best、同序 test-once、技术核验后接续。22 fresh 对应 22 个 claim 与 22 次开发 test，未见额外访问，431→453。五项原 v11 full 缓存保持原 producer，新增成本和访问均为零。full、unbounded、constant_condition 的 epochs/updates 依次为 766/328862、365/151711、345/133846，训练 worker elapsed 各 41544.116451、16220.111769、15453.831872 秒。共 1476 轮、614419 次更新、73218.060092 秒，非纯 GPU 计时。17 项正常早停、5 项到 cap，未见技术失败。实际优化事件有限且 lr/beta1 与原周期一致。509 个生产文本 payload 重核 SHA，272 个二进制仅核文件身份与 stat，复用原封存证据。

固定 17＋当版 full 为 18 池，29 个完整模型共同池仅内部诊断。以下按开发 test 的 MAE/MSE、相对 v11 full 计，正值为误差上升。Urban 四 H 等权 −0.2379%/+0.3008%，H3/6/9/12 的 MAE 名次 1/1/2/4，MSE 均第一。H6 双改善，H12 双退，H3/H9 分歧。H12 MAE 比固定 17 最佳纯时间 v10 高 3.7469%，比次佳 iTransformer 高 0.2443%。六城等权 −4.4755%/−1.8297%，固定池 8/2。MEL、LOA 主导 MAE 改善，SPO、MEL 主导 MSE 改善；仅 JHB、MEL 双改善，AMS/LOA/SZH 的 MAE 好而 MSE 差，SPO 相反。

PEMS04 −0.3493%/−0.2444%，固定池 3/3，P9、P10 MSE 反向。PEMS08 +1.7988%/+2.3528%，固定池 5/4，验证及开发 test 全位置双退，但两域整体仍优于 v8。PEMS08 的 constant_condition 相对当版 full 在 test 全位置双好，整体仍比 v11 高 0.3369%/0.8049%；unbounded 则全位置双差。Urban 四 H 综合的 constant_condition 比 full 双差，unbounded 的 MAE 差、MSE 好。没有六城和 PEMS04 同版控制。真实 A 利用率、分支梯度和具体样本责任未观测；不能把有界系数、冻结尺度干预或单一域胜负当作跨域因果或切换依据。

### scaleread-v12 实现送审历史

代码分支 M7-v10-BD-v12 从原 v11 producer `510b916ace3dc0bce08f869f112e688cf44f0653` 建立。公共基点为 D11 [文档收口](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-postrun-review-closure-r1/closure-receipt.json)实际提交 `18b1d1303f9e3ac70b7d7b18391fdef9283284c6`。见[实现报告](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1/REPORT.md)与[操作草案](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1/OPERATIONS.md)。

按公共 §11.11 保留 v11 full 的 B、D 隐藏响应及原 r0，只在 D 内从同一 f 新增零初始化 A 产生 r1，读出 r0+g(σ)r1。full 取 (σ−1)/(σ+1)，unbounded 取 σ−1，constant_condition 取 1。12＋5＋5 fresh，另五项直接引用 v11 full。九组 44 波，预算 1700 epochs／681400 updates。计划 SHA-256 为 `772872d5d00344fb43f37ce5322f1f0235df423d97f28fcb9d23e8e8d47324d7`。该送审时点未生成正式 AUTH、真实 attempt 或启动负载。彼时待实现审核、双分支精确收口、实际提交绑定及用户最后启动。仅在全部完成且无额外访问后才可能累计 453。

合成 CPU 18 个唯一案例、18 次执行，模型与监督各 9 项全过，无非预期失败。两批驱动 elapsed 9.424 和 71.943 秒，包含进程开销。故意注入的离线准入失败、身份漂移、技术停止等属于拒绝验收。reference 非零 Wo/W/A 下与 v11 full 四步精确等价，fresh 不承诺轨迹相同。沿用 q1/T2 并评估增量，本次未重新实测 GPU。

#### 受限 CPU 入口修复送审历史

ChatGPT 已接受模型与保护边界、reference 四步 exact、任务与科学合同、五缓存、617 项来源、资源评估及生产执行链增量。原入口在导入前限制 ID，但缺少真实文件读取拒绝与 Python 子进程继承机制。未发现读取真实权重或数组的证据。W12 的 15 条候选字节未变，原 18 项仅复用其模型和监督功能证据，未在新入口重跑。

[修复报告](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-cpu-entry-repair-r1/REPORT.md)与[定向回执](../../amd-execution-evidence/m7/M7-BD-scaleread-v12-cpu-entry-repair-r1/cpu-repair-results.json)独立保存在 E12R。新增 3 个 ID，执行 3 次，失败、错误和跳过均 0，驱动耗时 1.325 秒。缺失、重复、未知 ID 在导入前拒绝。原 fixture 显式重设环境后，单个合成子进程仍在导入前继承保护，父子各拒绝 7 次哨兵读取，合法合成读写通过。计数和异常收尾反例另记。未新增真实训练、validation、test 或 claim。当时修后授权草案在 E12R，计划与预定唯一运行目录仍属原 E12，待复审后方可另行收口和绑定。

### S11 冻结 validation 取证

见[完成记录](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-scale-validation-r1/run-validation-r1/complete.json)、[总体](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-scale-validation-r1/run-validation-r1/summary.csv)与[配对](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-scale-validation-r1/run-validation-r1/matched.csv)。12 full＋5 receiver_scaled 各冻结 best 一遍，987 个 batch、51 组派生输出，268 项原指标精确回放。累计 16465 个窗口、29795528 个有效监督元素含跨权重及重叠窗口。worker elapsed 94.444121 秒，非 GPU 时间。无运行失败，无新增训练、test 或 claim。准备阶段历史失败及修正仍见原包。

Urban 四 H 等权的 full 权重从 Y1 改 Ys，MAE/MSE 由 0.402623/0.334530 升至 0.409022/0.382663。独立 scaled 权重原 Ys 为 0.377953/0.329711，去掉 σ 后为 0.711867/1.186115。即时干预不能复现独立训练收益。PEMS04/08 的 full 即时乘 σ 后全部 12 位置双退，整体分别升 44.40%/85.04% 与 49.56%/91.07%。Y0 为共同训练后的基础输出，不替代 v8。

六城即时 MAE 降约 3.603%，MSE 升约 15.388%。AMS 双好，JHB/SPO 的 MAE 好而 MSE 差，LOA/MEL/SZH 双差。MEL 的 σ≥2 组约占 1.511%，对即时整体 MSE 变化贡献约 +0.065030。最大节点占各节点变化绝对贡献之和的 99.449%，不代表占原误差的比例或 test 责任。尺度、训练适应与 best 选择需分开解释，未观测共享梯度责任。

### v11 生产与诊断

[联合收口回执](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-review-closure-r1/closure-receipt.json)对应代码提交 `510b916ace3dc0bce08f869f112e688cf44f0653` 与公共文档提交 `3ba8b53e4feed13c9166be0e121b386daea6933e`。[正式 AUTH](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-implementation-r1/AUTH.json) 的 SHA-256 为 `054e10a79cbead7c9777463b4546aa74bf3a1df372abf934a1485cc6c341aa0f`。原[完成记录](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-implementation-r1/run-v11-r1/complete.json)与[离线诊断](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-postrun-diagnosis-r1/REPORT.md)分别保存。

九组 44 波依序完成。full、no_pair、receiver_scaled 分别完成 807/359098、382/153556、380/153340 epochs/updates。合计 1569 轮、665994 次更新、80563.075094 秒训练 worker elapsed。22 项新训练与 22 次唯一开发 test，未发现额外访问或技术失败成本。原 v8 full 五项仅引用，累计由 409 增至 431。准入、44 份收据与封存身份一致，二进制沿用既有证据，未重读。

相对空间 v10，PEMS04/08 的 MAE、MSE 分别下降 4.270%/6.376% 和 3.833%/6.053%，固定 18 池分别从 6/6 到 3/3、7/7 到 4/3。对 v8 的两个划分全部位置均双改善。PEMS08 对 STAEformer 在 P1 双领先、P2 的 MAE 领先，后半段仍有缺口。Urban 四 H 等权误差比空间 v10 升 8.967%/3.599%，尽管各 H 的 MSE 固定池仍第一。六城 MAE 升 17.810%、MSE 降 1.122%。AMS、JHB、LOA、SPO 的 MAE 升而 MSE 降，MEL 双退、SZH 双改善。LOA 对 MAE 退化、SPO 对 MSE 改善贡献最大。

以 full 为分母，no_pair 的 Urban 综合 test 升 0.972%/0.884%，PEMS08 升 1.360%/2.590%。receiver_scaled 的 Urban 降 8.331%/3.174%，略优于 v8，PEMS08 升 1.858%/2.897%。验证方向一致。当前 D 下 pair 组合有净收益，显式乘 σ 的方向跨域反转。D11 当时未观测真实修正幅度和分支责任，不能据此按域硬切或推断 CHARGED、PEMS04 的机制归因。

### v11 实现送审时点与来源

当时用户仍不满意 v10。v11 实现送审时尚无正式 AUTH、真实 attempt 或新增评价，后续批准与实绩见上。

v10 诊断的公共文档已从 `dff4fc0199b314218a504fd13ba7dbf1c26e7938` 精确提交至 `0614ac478a62117db975e25449aa38978a962d08`，见[收口回执](../../amd-execution-evidence/m7/M7-BD-sourcelag-v10-postrun-review-closure-r1/closure-receipt.json)。该提交是公共文档基点。独立 M7-v10-BD-v11 代码从 v10 producer `a821a48d5988b136a72f0e504fe1606f32953863` 建立。科学起点为原 v8 full。

按 §11.10，B 融合原共享路由和整窗直接核，D 同时输出目标隐藏响应与相对本节点的预测修正。12 full、5 no_pair、5 receiver_scaled 沿用原九组与 44 波，另引 v8 full 五项，不计算四角交互。计划上限 1700 run-epochs、681400 updates。送审时累计为 409，当时约定 22 次新评价无额外访问且经核实后才记 431。

[实现与准备证据](../../amd-execution-evidence/m7/M7-BD-pairscale-v11-implementation-r1/REPORT.md)记录 16 个唯一合成 CPU 用例、22 次执行，全通过。首轮监督 9 项与模型 6 项通过，补入非零常量载荷和双末层非零绕过断言后模型 7 项通过。临时远端失联属于预期拒绝场景。检查了 473 项文本 SHA 和 92 项冻结数值身份及大小。基于既有证据复用与差异评估接受；本轮未重新实测。当时要求审核、双提交及正式 AUTH 后由用户最后启动。

### v10 诊断与生产记录

第四章 sourcelag-v10 的模型、科学合同、五项 v8 full 缓存及资源差异评估已获 ChatGPT 接受。修后实现已获审并完成正式生产。技术审计、负向结果及证据限制和两份公共文档诊断增量均已获 ChatGPT 接受。公共首提交为 `01dae118ca71473e431223796d0cc24402c22ad5`。15 个代码分支按 172 项范围完成清理，W9 清理提交 `400dd1ffd8c66f68ca69305d107c4274536ab84f` 是 W10 的开发基点；v9 生产仍定位到下述原提交。清理回执见[外置证据](../../amd-execution-evidence/m7/M7-BD-slotroute-v9-public-docs-closure-r1/authorized-cleanup/complete.json)。

实际代码提交 `a821a48d5988b136a72f0e504fe1606f32953863`，公共文档批准提交 `dff4fc0199b314218a504fd13ba7dbf1c26e7938`。正式 AUTH 的 SHA-256 为 `797d771260a90184563555bf2d0a7d0ebfca2bd8bc9278ea154929d4cda32082`。九组 44 波完成；12 full、5 仅 R、5 仅 I 分别为 826/361152、393/153622、375/152800 epochs/updates。合计 1594/667574，训练 worker elapsed 89190.274603 秒。22 个唯一 test 和 5 项 v8 既有引用分别记账，累计开发 test 为 409。未发现额外访问或失败任务成本。

相对 v9，Urban 四 H 等权 MAE/MSE 升 0.364%/0.231%，六城升 2.483%/2.180%。PEMS04 比 v9 双改善，仍略逊于 v8；PEMS08 对 v8 升 0.582%/1.252%，全部位置双指标均劣于 v8、v9。四角中 Urban 仅 R 在 validation 和 test 均最好；PEMS08 两划分均是双关最好，整体负交互仍伴随双开退步。源集合不变时静态位移在中心化历史增量内消去，实际发生频率未知。用户仍不满意，M7 继续。v11 方案由 ChatGPT 结合[整轮诊断和路线证据](../../amd-execution-evidence/m7/M7-BD-sourcelag-v10-postrun-diagnosis-r1/REPORT.md)决定。

### v10 实现送审历史

新模型从 v8 full 继承 H 读取、日历、D 及目标融合。B 的源身份仿射 I 和接收端历史读取 R 是两个独立开关，详见公共合同 §11.9。12 个最终合成 CPU 用例同轮通过：此前 11 项执行中有 1 次测试替身误拦系统 checksum 导致封存失败，修正仅限 fixture；随后 11 项通过，再补代码漂移用例并同轮执行全部 12 项。将后审规定固化进计划后，最终字节的 12 项再次全部通过。共 12 个唯一用例、46 次执行，45 通过、1 次上述 fixture 失败。两条禁用通路不进图。原 v8 full 五个控制通过本地合成四步 exact 和原生产来源核验。原实现送审时尚无正式 AUTH、真实 attempt 或新增 test，当时总账为 387。基于既有证据复用与差异评估接受；本轮未重新实测。实现、资源、科学字段、逐例日志及操作草案见[送审包](../../amd-execution-evidence/m7/M7-BD-sourcelag-v10-implementation-r1/REPORT.md)。

### v10 准入与封存修后送审历史

唯一修后执行包为 [admission-repair-r1](../../amd-execution-evidence/m7/M7-BD-sourcelag-v10-admission-repair-r1/REPORT.md)，其 `run-v10-r1` 是修后指定并随后使用的唯一 attempt。启动器将核准的 config/AUTH 字节摘要传至队列；队列核对固定目录与输入、独占保存原始配置，并以同一份初始凭证贯穿启动观察、owner/runtime、44 份任务收据和封存。最后一个 worker 退出后，监督器在发布 complete 前再次本地检查代码、来源、配置、授权、进程身份与 STOP。离线接续沿用 arm 固化的身份。

最终候选的 9 项定向合成检查、2 项启动交接与换授权检查、1 项旧 scope 回归全部通过。历次 12 个唯一 ID 共执行 31 次，其中 4 次用例失败；另作 1 次隔离故障定位。首轮替身访问日志缺少生产 schema 字段；次轮 owner 注入先由系统 checksum 拒绝，随后补验末次 payload 检查之后的拒绝位置。原始错误与测试版本保留。五缓存和资源评估复用，22 个 fresh 任务逐项相同，上限 1700 epochs／681400 updates。原送审包保留历史身份。修后送审时尚无正式 AUTH、真实负载或新增评价，当时累计 387 次开发 test。

### v9 已审结果

slotroute-v9 已完成生产。22 项 fresh 训练与开发 test、5 项历史缓存，累计 387 次开发 test。v9 技术审计和诊断已获 ChatGPT 接受。公共文档以 thesis-docs 的实际提交与推送记录为准。用户仍不满意效果，M7 进行中。

生产代码 88937b3f42aa205b6582a8b99a96ba33363c0eef，父提交 cc8ba82ba9070f75a64eae881f66373d0ac7fb13。原固定计划、正式授权、run-v9-r1、此次诊断位于共享 amd-execution-evidence/m7 下。v9 共 1558 epochs、654896 updates，训练 worker elapsed 76612.543397 秒；无技术失败成本。分块 full 807/352554，no_slot_key 375/152800，no_route_time 376/149542。九组依次完成训练、冻结与 test。新增 22 次；五个原 v8 full 只作缓存控制。

Urban 四 H MAE/MSE 均改善且固定 18 池均第一。CHARGED 两项等权误差改善，城市存在反向和分歧。PEMS04/08 均较 v8 退步，固定池分别第六、第七。PEMS08 双开相对双关 MAE/MSE 高 0.4227%/0.4392%，同尺度交互为负；Urban 综合联合最好。远期原始差距本来较大，追回比例未系统下降。v8 在两域 P6–12 两种误差及两个划分均居九版首位。v9 报告缺分层残差与隐状态观测；后续 v10 的两项机制按 ChatGPT 的固定方案验收。

[本轮审计与专项诊断](../../amd-execution-evidence/m7/M7-BD-slotroute-v9-postrun-diagnosis-r1/REPORT.md)｜[原始生产 complete](../../amd-execution-evidence/m7/M7-BD-slotroute-v9-implementation-r1/run-v9-r1/complete.json)。

## 历史计算、负向结果与来源

各版执行时的实际合同、临时故障和修复保存在原 SHA 及原运行目录。以下记录中的时序以该次生产为准。

- v1 ch4_v10_pdformer_him_v1，216 训练，13477 epochs，5521911 updates；[生产入口](../../amd-execution-evidence/m7/M7-q1-t2-resource-adoption-and-formal-preparation-r1/run-formal-r1/complete.json)，commit 791ab775e808f3ed0c9a93136d26b37774f99fb3。
- v2 ch4_v10_bd_histstate_v2，12 训练，832 epochs，350692 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-histstate-v2-implementation-r1/run-v2-r1/complete.json)，commit 01e6abb04fc937b165298650b9f7d612842b0845。
- v3 ch4_v10_bd_msgcond_v3，12 训练，844 epochs，364276 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-msgcond-v3-implementation-r1/run-v3-r1/complete.json)，commit bbcc72dd85164e7ec874da35914e97abe9dc781c。
- v4 ch4_v10_bd_forecastcond_v4，32 训练，2418 epochs，983500 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-forecastcond-v4-implementation-r1/run-v4-r1/complete.json)，commit 7702237d043781f535f946cfe642331ba1dde1ca。
- v5 ch4_v10_bd_lagreadout_v5，22 训练，1608 epochs，671380 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-lagreadout-v5-numerical-repair-r1/run-v5-r1/complete.json)，commit 34c6862b79a86e1e2c9b5660b68e5c806d9af381。
- v6 ch4_v10_bd_globalroute_v6，27 训练，1964 epochs，800661 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-globalroute-v6-implementation-r1/run-v6-r1/complete.json)，commit 6f6780b3ca4b4500584873ccb06d0332af954ea8。
- v7 ch4_v10_bd_contextread_v7，22 训练，1562 epochs，666340 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-contextread-v7-implementation-r1/run-v7-r1/complete.json)，commit 7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2。
- v8 ch4_v10_bd_calread_v8，22 训练，1591 epochs，659019 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-calread-v8-implementation-r1/run-v8-r1/complete.json)，commit 893bbdaf108e93f00a9ac28a8ca4792e7325eacd。
- v9 ch4_v10_bd_slotroute_v9，22 训练，1558 epochs，654896 updates；[生产入口](../../amd-execution-evidence/m7/M7-BD-slotroute-v9-implementation-r1/run-v9-r1/complete.json)，commit 88937b3f42aa205b6582a8b99a96ba33363c0eef。

初始 216 包含固定 17 参照；v2/v3 各 12，v4 32（含一次性旧 v1 消融），v5 22，v6 27，v7/v8/v9 各 22。各版累计开发 test 依次为 216、228、240、272、294、321、343、365、387。

### 版本决策与失败记录

前一诊断轮核验216 train-result/216 test-result/216 resolved、432收据、216 claims与13477条history；原6388 payload及manifest/checksum覆盖一致，4564文本文件新鲜SHA通过，1824 checkpoint/数组未打开，其二进制SHA仅复用封存及交叉引用，不冒称本轮全二进制重验。432生命周期均确认退出0、216test计账完整，432线程身份符合q1/T2，原序全训练后全test且无worker生命周期重叠。test共12780批/202590窗口呈现，逐任务范围完整无重复；该诊断轮没有新增模型评价或test访问。349执行绑定/169来源快照中，388份去重非二进制来源新鲜SHA通过，83二进制缓存引用不打开。图邻居按允许范围只读geo/sem并核SHA；不解码原始test、prediction/truth或checkpoint。

实际13477 run-epochs、5521911 updates；train-result计时和668470.0578685198秒（185.686127小时），不是GPU忙碌小时。完整子进程/观察区间另见诊断成本表，不把worker累计秒冒充总墙钟。历史探针、技术失败和原结果保持原字节。分析脚本初次把test receipt返回值与新增task/best字段的test-result作同schema比较而失败；另有缓存二进制读取边界保护和成功train生命周期不含失败计账字段的工具schema错误；均核源码后更正分析工具、保留失败日志，不是模型/封存故障，不改生产门禁。

诊断证据在`amd-execution-evidence/m7/M7-spatial-BD-postrun-diagnosis-r1`：REPORT、216全表/名次、六城等权macro、PEMS逐位置、训练曲线、图/数据/来源核验。主模型Urban四H MAE/MSE均1/18；CHARGED等权平均名次2.833/4.333，六城逐项并非全胜；MEL为3/9、SPO为2/8，MAE与MSE分歧保留。PEMS04/08双9/18，相对v10 MSE改善21.41%/20.41%，但距STAEformer高35.20%/41.99%，差距主要在后段位置。best185/190、均到200，最后20轮best validation改善仅0.097902%/0.031372%，不据此自动加epoch。MEL/SPO训练损失下降而验证回升，须与PEMS平台问题分开。单seed，不称统计显著或目标已达成。

独立19模型池结果：Urban四H v2 MAE/MSE macro rank1.25/1.50，v1=1.75/1.50；H6双退、H9 MAE几乎持平而MSE退，H12双改善。CHARGED v1 macro3.166667/4.50→v2 5.00/7.00；v2逐城AMS4/6、JHB7/5、LOA1/1、MEL7/12、SPO10/12、SZH1/6。LOA双改善；SZH MAE改善4.5328%但MSE退步2.5201%，不能称全面改善。PEMS04/08相对v1 MAE/MSE改善0.9275%/1.7928%和2.2116%/4.4759%，v2均9/19；相对STAEformer仍高19.8327%/32.7730%和18.9133%/35.6339%。P12仍有更大差距，逐位置完整保留；单seed不称显著。

AMS/MEL/SPO最佳validation分别改善0.08996%/1.79432%/1.79208%，test MSE却退步8.88845%/6.31024%/5.87839%；属已验证方向分歧，不能直接写成已证过拟合根因。MEL/SPO后段train/validation分离提供过拟合样迹象，但test使用best而非last。PEMS best185/190、都200轮；末20轮best validation新增改善仅0.126833%/0.006941%，末10轮均0，不自动加epoch。v2 worker累计elapsed71036.203478秒（19.732279小时），v1对应12项57350.398530秒；不同epoch/早停，非GPU小时。首train启动至末test退出可观察跨度71221.354334秒，不冒充含全部准入/封存的总墙钟。

源码确认v2的finite offsets与共享c进入Q/K和D，source状态随节点/历史位置gather；固定支持内attention已动态，rank8仅限制条件增量，W0仍完整。无权重/激活观察，不断言lag稀释、gamma饱和或rank瓶颈已发生。有限历史竞争分工、关系与接收响应条件分工、预测位置响应是本轮有限研究候选，不是v3已批准规格；现有B/D仍有研究价值，但组合收益/退步不能拆成独立因果，是否继续由ChatGPT审核及用户决定。若现有机制无法合理解除主要限制，返回ChatGPT做多文献深读比较并选恰好两个新嵌入模块；Codex不选模块、不搜索论文、不实现下一版。

本轮仅消费既有文本和源码。12train/12test、12best冻结/claim、844 epochs、364276 updates与波次/生命周期/成本逐项一致；全训练结束后才进入原序test，训练访问中无test。原监督器和24worker的PID/start与命令关联均已退出、会话不存在，无所属running/staging/failure或重复任务。实际累计test从228至240，development_feedback_not_blind。生产473文件checksum成功声明复用；本轮逐份验证实际读文本SHA，192个二进制仅stat和封存引用，不打开/反序列化/重哈希。不是新增test评价或全包重新校验。

共同池为17固定参照＋v1/v2/v3＝20模型，240整体、480位置，所有rank重新计算，同值并列最小名次；既有标量SAE/SSE/count及位置合计核验通过。v3相对v2为AMS/SPO/PEMS04三项双改善、Urban四H/JHB/LOA/MEL/PEMS08八项双退、SZH MAE退/MSE改善。Urban macro rank2.75/2.75，v2为1.25/1.50；CHARGED v3为5.50/8.00，v2为5.333333/7.50、v1为3.50/4.666667，池变化引起旧rank变化不等于旧指标改变。v3六城等权MAE/MSE为0.05266291192/0.09299959003，MAE较v2改善而MSE略退；MEL MAE/MSE排名8/15，SPO8/11，双指标分歧不得省略。

983500新optimizer事件finite且与原OneCycle公式/history一致，未重扫旧优化日志；352二进制仅stat并复用生产1071项校验声明，不读权重/原始观测/预测数组。21完整模型252条、20消融、552位置及固定18池独立复算，标量SAE/SSE/count与表对账。v4相对v3为5双改善、6双退、1分歧；Urban等权MAE/MSE为0.4001673388/0.3650064407，21池macro rank2.5/2.5、固定18池1/1。六城macro为0.0513907295/0.0887943518、21池rank4.5/6.833333；JHB/MEL/SPO改善、AMS/LOA/SZH退，MEL MAE第1/MSE第12的弱项保留。PEMS04相对v3双退0.20943%/0.30675%，PEMS08 MAE改善0.02621%而MSE退0.01937%；短位置损失抵消后段小收益，PEMS04后段也退，不能概括预测条件主要改善长位置。

同版PEMS08 uniform相对full：v1双改善1.19257%/2.94246%，v4双改善0.15602%/0.57430%；Urban v4 uniform双退0.57110%/0.77069%，v1为MAE退0.20910%而MSE改善0.33646%，不据此全域uniform或称B无用。v4 no_forecast在PEMS08使误差增加2.94110%/4.19833%、全部位置双退；支持新增条件在当前融合内的价值，不分离q/u，不证明新融合优于旧融合。v3→v4条件、读出与插点组合变化不可拆为已证独立贡献；Theta秩、native head能力和U增量边界按实际接口分析，不把K=P=12认定必然压缩。用户认为PEMS仍不满意、CHARGED部分城市改善，效果由用户裁决；不设置自动通过线或进入v5。独立诊断`M7-BD-forecastcond-v4-postrun-diagnosis-r1`及本轮文档待ChatGPT审核，原complete科学Pending/封存包保持。

本轮canonical §10.1原位替换为“每轮主模型与消融结果分析及下一步指令生成方法”：任务矩阵推导计数、全链/九组核验、完整共同池及固定17参照视图、同版消融独立分析、全任务训练优化/分块成本、信息流数学审查、事实/推导/假设/未知分类、改造与替换决策及持续授权反馈。保留原v2/v3历史应用，不另建方法论或状态副本。主比较一张论文表，Urban消融只展示四H等权，开发版本比较仅内部诊断；一次性v1消融不自动延续。

审计脚本首次整轮执行通过；全部32任务实绩与64receipt/128生命周期、32claim、9组freeze/complete对账，所有test都在所属组全部训练退出及绑定best冻结后发生，组序自动接续且无跨任务重叠。文本消费逐份SHA；历史优化摘要复用，不重扫旧更新日志；未重新哈希/解码真实二进制。后续单文件metadata检查曾误写PEMS08-prefix-r2路径，在打开前FileNotFoundError；正确路径由固定计划取PEMS08-prefix-r1，前述正式审计一直使用计划路径并通过。该工具路径失误保留日志，不误报生产损坏，不修改任何producer。

ChatGPT本轮直读审查接受v5固定公式、任务科学合同、缓存来源、旧版本保护、方法论和执行接线；未授权代码closure或真实训练。§13原实施包48次执行、46通过2失败与各次中间精度检查是历史记录，E全包原字节保持。本轮唯一新证据及后续启动草案目录为`M7-BD-lagreadout-v5-numerical-repair-r1`，不把旧E计划或启动器混入新入口。

恢复原r1 A（分别square().mean()）及r3 B（共同linspace cotangent，不除numel），同fixture/seed/构造顺序/FP32及原atol1e-6/rtol1e-5。逐个m/gamma/Omega/W0/L/R梯度输出shape、超界数、最大差、索引、两侧值和逐元素容差。原A left.weight 2个超界；B w0.weight 1个、left.weight 3个。W0单项重排只解决W0差异，不能冒称A/B已闭合。实际最小修复在Omega路径将两项改为先W0(m)、R(low*gamma)投影再各自与Omega相乘求和，保留原共享w算序和全部B/gamma/q/u/Theta；不合并w/Omega，无自定义backward、FP64生产、hook、缩放、clamp、epsilon、detach或运行时回退。单p内两个向量不堆成完整T[B,P,K,N,64]；no_lag的W0(m0)每支复用一次，shared不做新增投影。

生产修后原A/B全部六组梯度通过，8个持久定向用例通过。两项外置诊断ID跨四阶段共8次，加持久8次，共10唯一ID/16执行、12通过4失败；失败来自修前原路径及W0单项定位，各次真实错误输出保留，5个具名gradient subTest超界不混为5个task。原48次历史不重跑/重记；归一化FP32与FP64只保留补充角色。邻近exact/空支持/有限反向/梯度启动/消融和投影计数通过；未受影响的B公式、初始化/旧分派及22-task合成监督按SHA复用。

当前固定17参照＋v5为18模型，历史完整版本共同池为22模型；264完整结果、10本轮消融，528完整模型PEMS位置＋24消融位置。标准化与物理辅助分离，并列最小名次。PEMS04/08相对v4 MAE/MSE改善0.16614%/0.43720%、0.43145%/1.36753%，固定18池均9/9；历史22池04为10/9、08为9/9，名次不变不等于误差不变。Urban四H等权MAE/MSE为0.40276721678764427/0.36916769309826764，较v4退；H3双改而H6/H9/H12双退。CHARGED六城等权为0.052057034998190595/0.08942016052376446，较v4退，固定18池平均名次为3.5/5（相对v4的3.0/5.166666666666667，MAE退步、MSE改善）；历史22共同池平均名次为4.666666666666667/6.666666666666667（相对v4的5.166666666666667/7.5，两项改善）。AMS/JHB/LOA/SZH双改、MEL/SPO双退，保留MSE弱项与尺度/名次口径差异；用户对PEMS排名仍不满意，效果由用户裁决，不设自动通过线。

四角E00=v4缓存、E10=shared_readout（仅新lag）、E01=no_lag（仅Omega）、E11=full。Urban两个单项test等权略优E00而组合退；PEMS08组合全部位置双指标最优，单项无稳定双改善。I_E用原误差尺度E11−E10−E01+E00：Urban为+0.0030872324491480474/+0.004820255440044663，PEMS08整体为−0.0011340587184602846/−0.0005763235609995213。PEMS08 I_MAE十二位置均负，I_MSE在P1为+0.000014061275068019685、其余负；full排序最优不等于交互处处同号。单seed、跨时段缓存和联合训练限制保留，不把验证/test分歧或组合效应冒称内部干扰/饱和/抵消的因果实测；CHARGED/PEMS04无完整四角。

训练worker elapsed合计167395.027371726秒；可观察首worker至末test退出跨度167681.80245113373秒，非GPU小时，不含初始准入/最终封存。PEMS04/08同更新数成本较v4增加42.43536%/45.88018%，不能只按参数量称轻量或全部归因Omega数值修复。full末20轮累计best收益仅0.0131982%/0.0560564%、末10为0；PEMS所有本版路径clip>5为0，不因best近cap加epoch。现有B/D相对纯时间仍有收益，但跨域退步与成本不支持默认继续小改；把现有机制实质改造、关系/消息/响应/融合接口重组和替代B/D多文献比较交ChatGPT作结构决定。本轮不选新模块/公式/插点、不建v6计划/AUTH/attempt，不模型计算、不新训练/test、不stage/commit/push；本轮诊断及两文档新增字节仍待审核，M7未Closed。

唯一CPU用例13，实际执行23次、21通过2失败；最后同一生产字节9模型（含直接原生v10前向/BN补强）＋4监督通过。r1因子化/dense VJP的WV[38,3]超差；r2按k/head矩阵收缩未解决。固定fixture、cotangent、FP32、atol1e-6/rtol1e-5及原错误输出均保留。FP64辅助定位代数一致，WV投影长归约贡献约8.16e-7；将WV按k各算一次后r3原用例通过，r4完整受影响8项通过。注册/科学公式不变，无升精度生产、改门槛或自定义backward。合成27项/27claim/九组封存及Urban完成后故障停止均通过，合成累计321是fixture、不是真实访问；失败成本为合成CPU，真实技术失败成本0，未启动真实负载。

PEMS04 MAE/MSE 0.13709073614684358/0.04574747238139609、08为0.11745366231859704/0.033124557328338744；较v5改善5.72134%/9.50603%及6.29026%/10.92984%，两池名次分别7/7与8/8。较纯时间改善17.8623%/30.7556%及18.3100%/32.9883%，较STAEformer仍高12.5452%/19.1269%及10.9652%/19.5493%；04前一名PDFormer差2.48269%/3.23847%，08前一名MegaCRN差2.54268%/1.98004%。全12位置均较v5双改善、也均仍劣于STAEformer，后段差距缩小但仍大于短位置。用户仍不满意PEMS效果，不设置自动达标线。

**三个同版干预**：ΔE=100*(消融/full−1)，正值更差；Urban只展示四H等权MAE/MSE，self/static/late分别+0.108261%/+0.262025%、+0.423046%/+0.821885%、+0.187087%/−0.009315%。PEMS08分别+15.417145%/+29.720576%、+0.907784%/+1.583158%、−0.203197%/−0.882175%。self_only保留本地WV/D/ER，绕过显式跨节点路径但不删除全部注册B或原BN统计影响；12位置双退，后段差距更大；它仍优于纯时间，支持本地适配也贡献收益。static只去条件低秩通路，保留B/W0/Wo；PEMS08 MSE每位置变差，MAE短P1—P3略优、P4—P12更差，不能分离S/m/c/ER责任。late仍从stem计算增量，各自fresh联合训练；PEMS08 P1—P2双差、P3—P4 MAE差/MSE优、P5—P12双优，整体略优full，Urban指标分歧；前置注入未显示稳定优势。没有组合关闭角，不套v5四角公式或声称分离三者交互；城市及PEMS04未做这些消融，不能外推已验证因果。

**训练/优化/成本**：800661条optimizer_completed全finite，实际lr/beta1逐点等于冻结OneCycle公式并与history一致；clip>5为1511次，PEMS五任务均0；只代表裁剪前全模型L2范数。旧优化日志不重扫，复用已审摘要，不称逐点新旧exact。完整27任务history及按epoch/截至best/之后优化摘要均保存。full04/08 best190/191，末20轮新增best收益0.00868917%/0.02315779%，末10轮0/0.000267686%；不因近cap加epoch。Urban static最佳validation好于full而test差，不能确证过拟合；CHARGED除SZH外最佳validation较v5差，MEL仍有MAE/MSE分歧。

full/self/static/late实际epochs 816/381/391/376、updates 350446/153438/154528/142249、worker elapsed秒41917.52271935064/15870.017055555247/16501.854215162806/16273.366199516691；全批90562.76018958539秒，无失败训练成本。首train到末test观察跨度90849.56993460655秒，不含initial admission/最终封存，不等于GPU小时。PEMS04/08同更新数worker耗时较v5减少68.7392%/69.5841%；固定设备/环境/q1/T2/batch一致，跨时段含validation/IO等，不是纯模型benchmark。PEMS08 late早停181轮、121089 updates，其总成本降低不能当单步更快；秒/update略高于full。未以v5全22对v6全27作加速比较。

24完整模型×12=288主结果、固定17参照＋v7的18池，PEMS full位置576＋本版消融24=600。未舍入值、并列最小名次、标准化与物理辅助分开。相对v6：Urban四H等权MAE/MSE为0.40208691043289796/0.36625841913797946，综合双退，固定18池四H仍双第一；CHARGED六城为0.05121038377799339/0.09013510272058603，综合双进但MEL MSE、JHB/SZH MAE退，SPO贡献主要净改善。PEMS04/08整体改善0.430883%/0.954537%及0.242043%/0.704569%，两池均双7/双8；对STAEformer P12仍高20.481425%/30.897118%和17.092048%/28.504753%，不把排名不变写成误差不变或效果达标。

同版ΔE=(ablation/full−1)×100%：Urban static −0.497085%/−1.318685%、late −0.092337%/−0.406713%、缓存no_context −0.546334%/−1.010397%；PEMS08 static +1.209964%/+2.078768%、late −0.106171%/−0.047046%、缓存no_context +0.242631%/+0.709568%。不支持全域去D；late仍读stem，未验证post-time读取。额外历史v6 static依据未改父类路径、共同初始化/RNG、已有no_context exact与static验收及任务科学字段相等，作组合代码推导的描述性第四角：E11=v7 full、E10=v7 static、E01=v6 full、E00=v6 static。Urban I双正、PEMS08整体双负但位置符号不同；组合本身未另行实测CPU/CUDA，不称显著或已识别内部责任，不改变原22fresh＋5cached或累计test。

full12/static5/late5实绩为798/391/373 epochs、359232/154528/152580 updates，worker elapsed为44637.47503197566/16983.247264751233/15961.378338485956秒，总77582.10063521285秒；可观察跨度77848.30572533607秒，不是GPU小时。PEMS04/08同更新数较v6 full耗时+3.4361%/+7.2859%，末20轮新增best收益0.02061976%/0.00323650%，末10轮均0；不据cap加epoch，不把成本变化归给单算子。

信息消费实核：Urban x含5项日历；PEMS/CHARGED state无日历。GraphWindows提供history_calendar，但v6/v7 predict仅传x/available；实际绑定STAEformer、D2STGNN、PDFormer adapter/native消费历史TOD/DOW。PEMS冻结builder以2018-01-01/2016-07-01为起点、5分钟零基行轴；metadata边界一致，README支持月份/采样聚合，精确起点是冻结构造定义，不冒充原始逐行时间观测。消费差异不自动等于漂移、泄漏、不公平或性能根因，新增字段消费须登记科学接口变化。

full/no_calendar/stem_read分别806/389/396 epochs、352444/153190/153385 updates、43485.70/16974.63/17458.83 worker秒。无技术失败成本，GPU时间无独立观测。

相对v7，PEMS04/08的MAE分别降低2.7954%/4.7796%，MSE降低4.7042%/8.3987%，固定18池双指标分别升至第6/7。两域全部位置双改善，P12仍比该位置最优参照高0.020319/0.011432 MAE。Urban四H等权MAE/MSE改善0.2506%/1.0352%；CHARGED六城等权MAE退步2.7656%、MSE改善0.6866%。SZH双改善、LOA/MEL双退步，AMS/JHB/SPO指标分歧。

同为block后注入时，PEMS08在两种读取源下均受益于新增日历，full去日历使MAE/MSE升4.8268%/8.5016%；关日历时H读取在P10–P12反而提高MAE。Urban开日历时H读取使四H综合MAE略升、MSE下降。不能拆分B/D各自日历贡献，CHARGED和PEMS04无四角。单seed开发反馈仅作条件描述。路线取舍应结合长位置领先差距、六城代价与可区分的接口假设，由ChatGPT决定。

新增2752个注册参数，A为1024，T为1728；关闭项无梯度及Adam状态。合成CPU 10个唯一ID，三轮共30例次，首轮9通过1报错，修正后10/10通过；将分发所用上下文写明确并重新绑定计划后，最终候选字节再次10/10通过。测试脚本另有一次解析错误，未执行用例。来源参考VJP首次重复释放共享图，修正图的保留方式，原fixture、cotangent与容差保持。原始日志与三轮快照均在实施包。非零Wo、四步Adam/OneCycle精确缓存准入、独立A/T参考、九组成功与失败停止均有记录。


### §10.1 的历史应用记录

历史应用（v2诊断时点）：v2在共同19模型池Urban四H MAE/MSE macro rank=1.25/1.50；CHARGED由v1的3.166667/4.50变为5.00/7.00，LOA双改善而SZH仅MAE改善、MSE退步；PEMS04/08相对v1改善MAE/MSE为0.9275%/1.7928%及2.2116%/4.4759%，均双9/19。AMS/MEL/SPO最佳validation改善但test MSE退步，暂不归为已证根因。PEMS末20轮best validation改善仅0.126833%/0.006941%，不据此加epoch。上述为已接受的v2诊断结果，用户仍不满意；原诊断候选不倒改为实施规格。后续用户明确同意的msgcond-v3以§11.2为唯一规格并已完成执行；上述v2历史数字不改写成本轮20模型名次。


历史应用（msgcond-v3完成后诊断，现已接受）：12训练/12test、12best/claim、844 epochs/364276 updates及累计240访问逐项对账；25个原监督器/worker PID与原会话已退出，无所属运行/失败任务。本轮仅重哈希实际消费文本，192个二进制只stat并引用生产封存身份，473文件全包校验复用生产声明，不读权重/原始观测/预测数组。20模型池独立重算240整体与480位置，SAE/SSE/count核对通过；不新增test评价。

v3相对v2为3项双改善、8项双退、1项分歧。Urban四H双退，等权MAE/MSE macro rank2.75/2.75；CHARGED为5.50/8.00，AMS/SPO双改善，JHB/LOA/MEL双退，SZH MAE退/MSE改善。PEMS04相对v2改善0.4247%/0.7219%、排9/20；PEMS08退0.03765%/0.30959%、排10/20；相对STAEformer整体误差仍高19.3238%/31.8144%及18.9580%/36.0538%。PEMS04长位置小改善而PEMS08 P8–P12双退，不能称统一解决多步差距。全部未舍入表和物理辅助独立结果见本轮外置报告，不跨域按绝对误差排名。

增量364276条optimizer事件finite且lr/beta1符合原完整OneCycle公式和history，旧714850条按已审摘要复用；没有优化协议漂移证据，不冒称本轮v3-v2逐点exact。PEMS均未触发clip5，末20轮best新增改善0.10165%/0%，末10轮均0，不凭cap加epoch。Urban验证best改善而test退、SPO相反；不是已证根因。worker elapsed合计77020.292421秒，首train至末test可观察跨度77224.563030秒，非GPU小时且不包含初始准入/最终封存。固定receiver时D新增实际消息条件能力已由源码确认，但Wm作用、gamma饱和及分支责任未知；共同B/U/V仍联合训练。仅保留聚合分布信息、状态相关lag先验两个待审研究问题，不选新模块或下一版规格。该次外置诊断及图形已获ChatGPT审核；两文档已精确closure，原报告送审时点不回填，效果由用户判断。固定下一结构以本轮§11.3为准，不由历史候选推定。


各轮完整细节与早期失败成本按原 v9 生产 commit 的 docs/milestones/M7_ch4_development_and_experiments.md §§5–19 检索，包括模式拟合失败、发布故障、线程探针和原队列失败恢复；原失败与重试不充作新实验。

## 早期工程失败与成本来源（原执行时点）

原 §5 记录行 83：UrbanEV新attempt `patterns/UrbanEV-r1`：train-only KShape16/长度3/max_iter5/seed2024，336合法历史×275节点=92400候选，实际n_iter3，16簇均非空，中心[16,3,1]有限；墙钟836.248804秒，user CPU878.344663秒，system CPU436.299158秒。未新增GPU小时或真实test访问。旧DTW仅引用，旧中断不改写为算法失败；其余AMS/JHB/LOA/MEL/SPO/SZH/PEMS04/PEMS08均未执行本轮拟合。

原 §5 记录行 95：附带现场事实：CPU缓存监督器PID64476已退出，AMS失败为“source KShape exhausted its native initialization attempts without a successful fit”。AMS墙钟12140.760329秒、user CPU12786.245508秒、system CPU6242.498447秒；后续七域未执行。仅登记现状，不将本并发政策授权扩大为缓存修复或重跑。旧CPU计划不更新、不自动重用。

原 §5 记录行 103：AMS先前失败诊断见`M7-AMS-PDFormer-KShape-diagnosis-r1/REPORT.md`（SHA `99b62ce017caeb43d8a1cc7badf8d16de47fa48efe3145de55ae9dc0d2e1044e`）：原822864候选中795545个全零三点；固定seed的10次原生初始化各16个中心均取到相同全零向量，按tslearn执行条件可推出首次分配空簇。这是保留现场加静态/确定性索引分析所得，不冒称日志逐次记录了内部状态。旧AMS墙钟12140.760329秒、user CPU12786.245508秒、system CPU6242.498447秒完整保留，DTW阶段包含在其中，CPU秒不算GPU小时。旧Urban成功墙钟836.248804秒不抹除。

原 §5 记录行 113：旧AMS重复常量中心用原生_assign的小型16点检查保留精确EmptyClusterError证据，新的16点见证检查确保首次分配每簇至少一池内样本。后续更新仍可能空簇；显式中心下原生内部重试重复相同起点，不能写成可消除所有确定性失败。原AMS wall12140.760329秒、user12786.245508秒、system6242.498447秒和旧Urban成功成本全部保持；DTW不重算。前轮方案B仅禁止初始化变更的条款已被本次批准取代，其历史回执不倒改。

原 §5 记录行 137：MEL原成本完整保留：wall818.402638秒、user CPU863.772010秒、system CPU425.886139秒、max RSS582536 KiB；DTW包含于其中，不重复加算。MEL DTW文件SHA `55829997ffc2bce2044dc14b51134f2559c03516d8e48b0c03b4b248394be759`由本轮失败诊断首次登记，63×63 finite/非负/对称/零对角检查通过，不伪称旧失败attempt已有最终pattern manifest。原DTW、中心、失败、日志和receipt保持原字节。整队列wall10485.494330秒不作为单域或GPU小时。

原 §5 记录行 147：MEL观测事件SHA `d981446aefd6b5c1301c0fd17278bdcc8e3d3f924b7073424c7e85e41cfa0ff4`：簇7初始478、第一次更新后508、第二次更新后0，原生_assign在空簇检查处抛EmptyClusterError，相关距离finite。用户审核指出第二次更新后簇7/5的SBD约1.98e-10，支持中心趋同。其触发阶段适用本策略，但本轮未实际运行新MEL fit，不预先宣布成功。原失败wall818.402638秒与单次观测wall86.642033秒分别保留，均为CPU技术成本；原DTW SHA `55829997ffc2bce2044dc14b51134f2559c03516d8e48b0c03b4b248394be759`、中心/日志/失败回执不变。前节“观测尚未执行”是当时提案记录，由本节新增实际结果承接，不倒改历史。

原 §5 记录行 151：新证据scope为`amd-execution-evidence/m7/M7-PDFormer-empty-cluster-rollback-r1`。18个定向测试用例最终覆盖通过：11项回滚状态机（含真实原生公式的小型2簇对照、16簇受控更新/实际原生归属、首次失败、正常max_iter/inertia回滚、非finite及其他异常、重复确定性），4项方案B合成范围/接线，3项身份/历史来源/DTW复用门禁。累计19次用例执行，曾因合成负例文件与policy侧车重名出现1次FileExistsError；只修复fixture路径后定向复验，没有删除断言、skip或放宽容差。测试累计wall43.747808秒、user CPU46.092560秒、system CPU3.491554秒，峰值RSS546820 KiB；2线程、CUDA不可见。只读审计脚本另有工作区导入路径和annotated tag对象/commit区分两处工具错误，已修正工具并保留记录，失败审计的完整CPU计时未采集，不伪造成本。正常/故障fixture通过不等于真实九域fit成功。

原 §5 记录行 194：五域监督器实际wall21896.097165秒（约6.08小时），包含调度/验证等开销，与各producer计时口径分开。原MEL失败818.402638秒、单次观测86.642033秒、旧AMS失败和所有此前成本继续保留，不从训练额度扣减或抹除。新五域results和preparation-finished均完整有效；旧结束记录scientific_or_engineering_review_passed=false保留其生成时事实，本轮用户转交的后续审核结论在本节承接，不改历史收据。

原 §5 记录行 204：本轮6项定向CPU测试通过，9.671秒：成功完整监督器→freeze→合成一次评价→seal且无失败回执；技术异常及后续停止；STOP、损坏日志、缺失成功receipt、SIGTERM负退出码；同wave失败使同伴STOP；监督器启动后异常；启动偏移及损坏history/截断负例。随后将“完整JSON但缺失事件类型”也明确判为损坏，新增该负例并仅复验对应日志解析用例通过，共6项独立用例、7次执行，无失败。仅少量合成子进程，无真实模型、数据或checkpoint。旧checksum/claim等既有验收复用，不机械重跑。生产216断言、原封存代码不变。

原 §5 记录行 238：r3旧错误将“PID/start变化或进程退出”合为同一文案，异常后即时poll=None即拒绝。已观察到四份完整结果、真实退出0和归属样本；源码确定缺少有界退出过渡。旧日志不足以证明具体内核分支为Z状态或PID替换，不为微时序重跑模型。占卡成本绑定原attempt收据：r1=6.6386255687102675秒，r2=101.2724538249895秒，r3 elapsed=289.0257544461638秒；沿用r3较保守的cumulative=396.9368384378031秒，原字段因不同monotonic采样与elapsed求和略有差异，cost-ledger.json分列。4小时剩余14003.063161562197秒，保留60秒收尾后有效deadline额度13943.063161562197秒；不再加wave/worker时间，不将整个r3记为无效失败成本。

原 §5 记录行 271：旧成本保守415.89825103618205秒，剩余13984.101748963818秒；8400/1800/1800秒分配和至少60秒最终预留，均是硬预算下有限搜索，不是完成保证。原r4 cost与complete采样毫秒差分别保留，不相加为两次执行。所有实际技术失败停止后续；容量预判排除、预算未覆盖、技术失败与实测分列。

原 §5 记录行 295：新准入先计所选对照所有尚缺的两次独立确认波次（含每波20秒清理裕量），通过后连续完成两轮、第二轮反向。全集合放不下则依次闭合赢家/相邻q、赢家/必要参照、赢家/其余；同组已完成候选结果可复用，不为另一对照重复执行，不混入初筛。混合三模式两轮最小1960秒不能进入1800秒预算，但q2/q4模式对最小840秒可进入；再补serial只预留其尚缺的1120秒。未覆盖模式保留，工作量完成不是自动确认通过，真实失败仍终止后续。

原 §5 记录行 297：新增5项推进假时钟的controller CPU用例全部通过：48组×q1/q2/q4、每波120+20秒预留/实际模拟10秒，闭合21组共126确认波，阶段实际模拟1260秒（旧轮次优先算法在该fixture闭合0组）；混合先闭合具体模式对并复用已完成模式，实际模拟120秒/波的分支保留serial预算未覆盖；第二轮首波失败保留首轮3波和确认阶段40秒模拟成本、不封存/不继续；另验证全局截止、每候选3波及扩展总12波。受影响既有3项controller用例通过，未重跑其它已审测试。日志为`revisions/selection-r3/cpu-final.log`、`affected-existing.log`，这些秒数为合成假时钟，不是实测GPU成本。

原 §5 记录行 306：r1 attempt墙钟2999.2392212999985秒；原累计415.89825103618205秒；失败回执保守累计3415.1374728847295秒，剩余10984.86252711527秒。基础阶段已用2998.604080704972秒、剩余5401.395919295028秒；混合/确认各1800秒上限不变，最终至少60秒清理。累计字段与分项直接相加的微秒级采样差照实保留，成本不加各wave/worker求和。原r1全部4799文件、267个登记进程身份检查（无同start存活者）保留；失败波部分更新不得采用completed，r1不补写complete。

原 §5 记录行 338：按r2较晚complete采样，历史保守占卡10439.34133428149秒、余额3960.6586657185107秒，至少60秒收尾。旧阶段剩余额度明确撤销隔离，统一用于缺项；同一次cost/complete采样差0.216899941675秒不相加。逐项最近同单元实测q墙钟外推，77项低/中/高情景约1759.13/3973.16/6729.74秒（不是置信区间；并发争用/OOM/启动/身份哈希开销未知），中间情景已逼近余额，不能保证补齐。按波超时及清理准入，预算不足正常列未覆盖；本轮无新增GPU成本。

原 §5 记录行 383：本轮只运行受修改影响的CPU假时钟/小文件/合成回执及必要普通CPU子进程检查；非零seal和失败整理耗时、新额度/批准身份/截止、原异常保护、低显存预警及硬归属/清场保持的结果记录于本scope cpu-final-r2日志与修订REPORT。原15项及r4证据按未变代码复用，不机械重跑历史模型/GPU验收。无GPU查询、模型/optimizer/validation/test或checkpoint解码；实际新增占卡0秒。预算和资源规则已批准，工程复审后用户一次启动，之后仍仅生成资源采用候选，不自动进入216正式训练。

原 §5 记录行 390：r2导入修复经ChatGPT增量审核后用户启动：resource-plan SHA dd4adb2b99b865c700276f3eeb773723b8756fd728e9dd1318262dfdcc605b23；group-results SHA afa59ea9a7b8f342cdfc5ba1e9437ce4334f174f8c905732adc2de29b1e8b5ef；complete SHA 310b37128ed71066b0c14b02af900d8dbff7cb21d6ec590ecd16c4874bd4ceb3。封存完整性只读核验通过：54组216真实task、324条件756波1296worker、32400更新均完成，无OOM/技术失败/预算未覆盖。本次terminal-card-cost-v2为8271.264713955112秒、累计18718.58358510118秒，包含此前r1导入失败7.977536864578724秒一次；原失败、not_admitted、producer、日志和成本不改。独立资源采用记录在M7-q1-t2-resource-adoption-and-formal-preparation-r1；不将探针38280秒预算移植为正式运行截止。
