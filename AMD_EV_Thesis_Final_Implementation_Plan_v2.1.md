# 大论文实施与实验合同

<a id="current-research-contract"></a>
## 0. 研究与采用边界

研究对象以城市电动汽车充电需求预测为核心。第三章研究时间建模，第四章在完整ModernTCN-U+V v10基础上研究空间信息扩展；CHARGED六城是六个独立EV数据域，PEMS04/08为交通流跨域比较。论文正式名称和效果结论不由工程身份代替。

slotroute-v9 已完成生产。22 项 fresh 训练与开发 test、5 项历史缓存，累计 387 次开发 test。v9 技术审计和诊断已获 ChatGPT 接受。公共文档以 thesis-docs 的实际提交与推送记录为准。用户当时仍不满意效果，M7 进行中。第四章 sourcelag-v10 按 §11.9 完成 22 项训练和 22 次开发 test，累计 409 次；该版技术审计、负向结果和证据边界已获 ChatGPT 接受。pairscale-v11 已获正式授权并完成生产，累计 431 次开发 test。D11 技术对账和诊断、S11 冻结 validation 取证已获 ChatGPT 接受。scaleread-v12 实现与受限 CPU 入口修复已获审核，正式授权后生产完成。D12 技术核账确认累计 453 次开发 test，D12 的技术、结果、解释边界及文档增量已获 ChatGPT 接受。forecasttransport-v13 工程审核和生产已完成。D13 本地核账确认累计 475 次开发 test，D13 技术、数值、分析和图表映射及文档增量已获 ChatGPT 接受。§11.13 hiddenpair-v14 的 I14 工程审核、双提交收口、正式授权及生产均已完成。D14 的技术、标量、分析、图表映射及公共文档增量已获 ChatGPT 接受，累计 487 次开发 test。用户认为 v14 的 CHARGED 表现仍一般，v14 未最终采用。§11.14 messagegate-v15 的 I15 工程审核、C15 双提交收口、正式授权与生产已完成。D15 本地技术核账通过，累计 509 次开发 test。用户认为 PEMS 效果仍不好。D15 及公共文档增量已获 ChatGPT 接受，v15 未最终采用。§11.15 nullread-v16 已通过 I16 审核，完成 C16 双提交、正式授权和生产。D16 本地技术核账通过，累计 527 次开发 test。用户认为 UrbanEV 和 CHARGED 退化严重。D16 及公共增量已获 ChatGPT 接受并精确收口，v16 未最终采用。ChatGPT 已接受 §11.16 innerpair-v17 实现、受限 CPU 合成验收、缓存准入、执行准备及首次送审的公共文档增量。E17M-r1、r2 均已获 ChatGPT 复审接受。C17 已完成双提交收口与正式授权，v17 已完成生产。D17 核账确认累计 549 次开发 test。ChatGPT 已接受 D17、D17R，公共文档已收口。ChatGPT 已接受 routedcenter-v18 工程实现、整模块删除接口、最终受限 CPU 验收和资源差异评估。ChatGPT 已接受 E18M 方法论与引用增量。C18 双提交、正式授权及 v18 生产已完成。ChatGPT 已接受 D18 技术核账、独立复算和公共候选，文档收口完成。累计开发 test 571 次。ChatGPT 已接受 basisview-v19 工程实现、整模块删除接口、最终受限 CPU 验收及资源差异评估。E19M-r1、r2 均已获 ChatGPT 接受。C19 已完成双提交及正式授权，basisview-v19 已完成生产。D19 核实新增 22 次开发 test，累计 593 次。ChatGPT 已接受 D19 研究证据和公共候选，文档已精确收口。v20–v22 联合实现已审并精确收口，三版按原计划完成 66 项，累计开发 test 659。CHARGED 六城精度例外已限域接纳。独立数据包和去零链 r2 已审并完成 132 项，访问对账后累计 791。当前为历史五候选、v20–v22 实绩审计和 ST/MP 实施送审，见 §10、§12–16。用户认为各域效果仍需改善。用户认为 v13已有好转，各数据集仍需提升，希望 UrbanEV 尽量保持最优或次优，CHARGED 和 PEMS 具有竞争力。此为判断参考，不设硬性门槛。M7 继续，未最终采用，未进入 M8。

第三章当前采用入口为 [实验与数据索引](CH3_Experiments_and_Data_Index.md)。第四章进度、成本与历史 producer 见 [M7](milestones/M7_ch4_development_and_experiments.md)。M8 负责论文正文、图表与结果叙事；M9 负责终稿、复现与答辩。下文“迁移前原合同”和“迁移前原 M7”分别定位到 AMD Git 提交 `88937b3f42aa205b6582a8b99a96ba33363c0eef` 中的 `docs/AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md` 和 `docs/milestones/M7_ch4_development_and_experiments.md`，仅供追溯。

## 1. 第三章冻结来源与第四章权限

当前采用ModernTCN-U+V v10默认G5/R4（`moderntcn-uv-dev-v10`），真实执行及返回值见§8.0；原B_cfg、U/V公式、生产身份/权重/已完成指标和等价链不改。M7沿该time-only来源建立自己的空间候选身份，不能覆盖v10代码或权重，也不能用敏感性优胜点替换当前主模型。

<a id="m6-moderntcn-uv-v1"></a>
ModernTCN-U+V v1 的历史规格见迁移前原合同第 4180 行起，公式见第 4186 行起。第三章当前采用的模型完整保留 ModernTCN-U+V v10、默认 G5/R4、原生 head、U/V、原 RevIN 及冻结来源。v10 是第三章采用模型；第四章 fresh 联合训练使用相同结构与初始化合同。主表统一第二轮 MS；C.1 和历史候选保留真实来源。M6 暂停新增实验，尚未正式 Closed。

<a id="m6-timemixer-uv-dev-v1"></a>
TimeMixer 历史开发配置及未采用结果按迁移前原合同第 818 行起的 TimeMixer v1 记录和原生产绑定追溯。

第三章采用的 v10：最终post-block-skip目标H按D-major/N-minor展平，原head一次；tanh、固定G5/degree3/12knots/8basis及1/I复用v9。K=max(1,(P+3)//4)，coef[K,I,8]全零，q=F.linear(flatten_basis,flatten_coef)/I；P>1用固定端点线性M[P,K]得到delta=F.linear(q,M)，只加normalized target后一次denorm。P1直接用v9原SplineTargetReadout和原forward/_block，无M/额外乘法或state键；P而非标签H决定分支。P24为K6，M非负行和1、相邻至多两点、不循环/外推，约束仅样条修正而非完整线性预测。固定M/knots在恢复live写入前检查；结果等价引用不授权v9 checkpoint迁移。

### 1.2 第四章接口

第四章以完整第三章时间模型为基础形成一体化时空预测模型。第四章自身设计的部分必须包含两个各自具有明确论文或文献来源、并针对本研究问题作出改造的模块；B、D 等名称及职责按对应版本定义，不固定下一方案的分工。两个必需模块的改造可以但不必须包含原创结构，其整体文献基础与局部原创组成分别说明。当前允许按研究需要增加第三个模块，其职责不预先限定为空间建模、融合或其他单一功能；是否增加及怎样组织由整体分析决定。第三模块可以借鉴已有工作，也可以采用不以顶会论文或现成模块为必要来源的原创结构。功能可以重新分配，但仍须保有两个满足文献来源与改造要求的第四章模块。可设计和修改的范围为第四章模块及其相互连接、与时间主体的接入和融合方式；第三章已确定的 ModernTCN-U+V v10、默认 G5/R4、U/V、native head、RevIN 的既定结构、计算定义及来源保护保持。整体分析不自动授予跨章节结构修改权限；第四章 fresh 训练仍按合同完整联合优化，结构保持不等于冻结时间参数。下一结构由 ChatGPT 结合实验结果与机制证据确定。保留原支持和来源身份于各自版本。HSTGCN/core、ASTGRN/SADR、G-STAN/SC-SimGCA、PatchSTG 已排除。v9 的逐槽源选择和路由时间交互同属历史 v9 的 B。历史 v10 在 B 内分开控制与源载荷并在接收端读历史。历史 v11 回到 v8 full，B 融合共享路由和直接读源，D 保留隐藏响应并读出相对本节点的目标修正。历史 v12 保留该 B、隐藏响应与原预测修正，仅在 D 内以同窗尺度条件化第二个预测投影。历史 v13 在完整时间预测之后，由 B 传输对应位置的源预测表示，D 只作输出端条件修正。v13 未显式参数化或输出道路边时滞，现有标量也不足以识别所学时滞。历史状态和节点身份仍可能隐式包含滞后规律。历史 v14 复用 v11 完整 B，仅注入目标隐藏状态。历史 v15 保持相同 B 和插点，D 在融合消息上执行条件门控。v20–v22 三版按 §11.19 从完整时间块后读取目标表示，经公共适配、各版独立 B/D 后仅在目标隐藏注入一次。历史 v19 从完整时间块读取目标表示，B 保留有效节点共同量并传输偏差，D 按历史条件消费跨节点、差异及本地视图。仅注入目标隐藏一次，公共适配和删除接续见 §11.18。历史 v18 在完整时间块后读取目标表示，用 B 选择节点与历史，用 D 在聚合前计算同槽中心差，只在目标通道注入一次，再经原 head、U 和 denorm。模块删除与公共参数归属见 §11.17。历史 v17 按 §11.16 从原 FFN1 后读取目标，复用 v14 B/D，三种 fresh 仅改变响应相对 V 与 FFN2 的注入位置。H0 恒等分支保留。历史 v16 按 §11.15 保留 v11 的 B、隐藏响应与有符号投影，在 D 内按目标内容和预测位置读取各历史槽的中心化 contrast，可选零消息。第三章完整时间路径保持。

# 3. 冻结基准、Git 与 artifact 合同

本节保存第三章基准保护与M0历史执行合同；Git保护要求保持，既有基准身份不等于第四章选型或训练许可。以下历史模型入口、artifact和pass-through设计不自动继承为M7架构。

## 3.1 不可变基准验证

禁止无条件重复创建或移动 tag。M0-A 使用以下逻辑：

```bash
EXPECTED=fa9665627e6fcfb1d0c2bc22d943ca9666304fd6

# 本地不存在时才创建
if ! git rev-parse -q --verify refs/tags/amd_reproduced_baseline_v1 >/dev/null; then
  git tag -a amd_reproduced_baseline_v1 "$EXPECTED" \
    -m "Immutable paper-close AMD baseline before thesis modules"
fi

# 必须核验指向，不一致则立即停止，禁止移动标签
ACTUAL=$(git rev-list -n 1 amd_reproduced_baseline_v1)
test "$ACTUAL" = "$EXPECTED"

git push origin refs/tags/amd_reproduced_baseline_v1

git ls-remote --tags origin refs/tags/amd_reproduced_baseline_v1
```

M0 当时固定的后续开发分支为

```text
AMD-paper-repro-custom-modules-v1
```

## 3.4 artifact 路径

```text
artifacts/<variant>/<dataset>/<task_mode>/<target>/horizon_<h>/fold_<fold>/seed_<seed>/<run_id>/
```

受控字段固定为：

```text
标准 parallel multivariate：
task_mode=parallel_multivariate
target=all
fold=official

UrbanEV/CHARGED 纯时间：
task_mode=target_exogenous

第四章时空任务：
task_mode=graph_spatiotemporal
```

UrbanEV/CHARGED 的 `target` 与 `fold` 继续按真实目标和实验 fold 显式记录，不使用标准数据集占位符。

当时该范围的正式 run 要求原生保存下列文件，M7 按本文 §16 及实际获批计划执行。

```text
manifest.json
config.resolved.json
history.jsonl
metrics.json
best.pt
last.pt
sys.argv.json
command.txt
stdout.log
stderr.log
train.log
checksums.sha256
source_fingerprint.json
data_fingerprint.json
graph_fingerprint.json（第四章）
```

`sys.argv.json` 必须逐项保存运行时真实 `sys.argv`；`command.txt` 必须按 `shlex.join([sys.executable, *sys.argv])` 保存真实 Python executable 与完整 shell-escaped argv，形成可重放的等价命令。`stdout.log`、`stderr.log` 和 `train.log` 必须完整保留正式运行的真实捕获输出，不得用空占位文件或事后推断的命令冒充原始证据。

`checksums.sha256` 必须作为独立文件生成，至少覆盖 `best.pt`、`last.pt`、`config.resolved.json`、`history.jsonl`、`metrics.json`、`manifest.json` 和 `train.log`。增强 artifact 固定采用：隐藏 staging 目录写入全部可变文件 -> 关闭 stdout/stderr/train.log writer -> 写最终 completed manifest -> 生成 checksums -> Python verifier -> 实际执行 `sha256sum -c checksums.sha256` -> 同文件系统目录级 atomic rename 发布到最终 run 目录。最终 run 目录只代表已经验证且不可变的 completed artifact；校验或发布失败时最终目录必须不存在，staging 不得被 summarizer 接受。

resume 时必须核对 variant、dataset、task_mode、target、horizon、fold、seed、run_id、源码哈希、数据/图哈希和科学配置哈希；不一致时拒绝恢复。

# 4. 第三章数据接口记录与第四章版本接口边界

§4.1保留第三章原执行接口和历史合同，不是第四章DataLoader要求。第四章各版本已批准的输入组织与接线按§4.2、§11及§13执行；第四章 v20–v22 接口见 §11.19，历史 v19 接口见 §11.18，历史 v18 接口见 §11.17，历史 v17 接口见 §11.16，历史 v16 接口见 §11.15，历史 v15 接口见 §11.14，历史 v14 接口见 §11.13，历史 v13 接口见 §11.12，历史 v12 接口见 §11.11，历史 v11 接口见 §11.10，历史 v10 接口见 §11.9，历史 v9 接口见 §11.8，v8已执行接口见§11.7，v7及旧版本保留各自已执行合同。

## 4.1 TemporalRegionDataset：第三章纯时间训练

先按时间切分 train/val/test，再创建滑动窗口，最后把区域展开为独立样本：

```text
原始：X_graph [B_time,T,N,C]
展开：x_region [B_region,T,C]
标签：y_region [B_region,H_out] 或 [B_region,1]
```

训练集可以在窗口生成后 shuffle 区域样本；验证和测试保持确定顺序。禁止先从完整时间轴随机生成窗口后再切分。

该接口使 AMD-DDI 只在同一区域内部处理变量，不发生区域间消息传播。

UrbanEV `target_exogenous` 正式 runner 必须直接消费 M1 的共享数据对象：`UrbanEVRawData.load(data_root) -> UrbanEVFoldPreprocessor.fit_transform(fold,preset) -> one shared UrbanEVFoldBundle -> TemporalRegionDataset(train/validation/test)`。不得另建 scaler、split 或窗口逻辑。固定 `seq_len=history_len=12`、`label_horizon in {3,6,9,12}`、`model_pred_len=1`、`fold in {1,...,6}`；artifact 的 `horizon_<h>` 使用 `label_horizon`，而非 `model_pred_len`。

## 4.2 第四章接口的版本边界

**v1–v3历史接口**：`X[B,12,N,C] → x[BN,12,C] → 单次原RevIN norm → stem/patch与包含V3的全部时间block → H[BN,C,64,12]`。target恢复为`Ht[B,12,N,64]`，按各版历史规格执行空间计算后仅替换target切片；其它C切片不变。原head和原U共同读取H*，U输出只加回target预测，使用同次norm统计denorm一次，恢复`[B,P,N]`。

**v4/v5历史已执行接口**：按§11.3/§11.4先完成原时间block、原head及原U，得到标准化目标预测q[B,P,N]；B/D读取最终target H、已批准历史状态和预测条件，产生delta_q，只加到目标预测。最终H不回写空间增量，再使用同次RevIN统计对完整多通道输出denorm一次。此接口不改写v1–v3的历史结构身份。

**v6/v7历史已执行接口**：`X→原norm→原stem→H0[BN,C,64,12]`，取原target `S[B,12,N,64]`及既有history_state计算一次Delta_H，通过独立clone融合张量仅注入target H0，再执行原`_block(H0*,flat,Z)`、原head、U和完整多通道denorm各一次。flat/Z仍是原输入及同次RevIN结果，无q预测前跑。late_injection仍从同一原stem计算一次增量，但在原block之后加到target H。非target保护仅指注入瞬间；原FFN2跨变量交互后，非target latent可变化，不要求最终非target等于纯时间。

**v8已执行接口**：原norm/stem得H0[BN,C,64,12]，原block一次得H；full/no_calendar从H的target视图S_H[B,12,N,64]读B关系摘要/value/Wc和D接收状态；stem_read及双关闭仍从原stem算delta，再跑block。所有角仅在block后的target H注入一次delta，非target在注入瞬间不变，原head/U/denorm各一次。双关闭直接复用原v7 late路径及先delta后block顺序；仅新增历史calendar[B,12,2]显式接口，无future/y或第二次时间前向。

各版均只由M7 wrapper组织受保护模块的调用，不修改v10/v9/v3、原head/U、models/tsAMD.py，不全局monkey patch，不先完整forward再重复读出。N是区域/站点数，K=12是patch数，两者不混同。保护结构与初始化不等于冻结联合训练中的时间参数。

**v20–v22 接口**　S、c、a 与公共 V_s/O 见 §11.19。v20 用有序分段与历史日历选同伴并计算分布，v21 在身份图分解空间频带并交互，v22 分组汇总其他节点后做条件交互。删除按各自接续执行。

**历史 v19 接口**　K=12。B 按样本与历史槽生成共享系数，同槽覆盖含自身的全部有效节点。D 对每个节点、每个历史槽混合三个独立变换。no_B 固定均值接续，no_D 直接读 M，均保留公共 V_s/O 和时间路径。P 不参与门控。

**历史 v18 接口**　历史 K=12。整窗选源后逐头读取已选源的全部合法历史。full 聚合逐源条件中心差，no_B 取同槽全有效源均值，no_D 按 B 读取原值。均使用完整时间块输出，预测位置轴 P 不参与路由。

**历史 v17 接口**　按 §11.16 从 h 计算一次目标隐藏响应。full 在 V 前注入，post_filter 在 V 后、FFN2 前注入，late_injection 在块后注入。原 head、U 和完整 denorm 各一次。无额外预测读出。

**历史 v16 接口**　B 后的 D 保留目标隐藏一次注入，原 head、U 与完整 denorm 后在标准化坐标加条件历史读出。详见 §11.15。

**历史 v15 接口**　按 §11.14 取完整 block 后目标隐藏与原历史状态，B 保留共享路由、直接核及融合。D 对 64 维融合消息门控后做无偏置投影，仅向有效目标隐藏注入一次。原 head、U、全通道 RevIN 路径保持。

**历史 v14 接口**　按 §11.13 从完整 block 后的目标状态读源。只注入目标隐藏通道，原 native head 和 U 均消费注入后的状态，原全通道 denorm 后取目标。预测端无额外修正。

**历史 v13 接口**　§11.12 保留原历史与时间输入。一次 norm、stem、完整 block、native head、U 和完整 denorm 得到 qT。B 读取目标隐藏状态但不写入，D 在训练集标准化坐标只修正目标预测。

**历史 v12 接口**　§11.11 复用 v11 全部输入和一次时间通路。D 从同一份特征产生两次无偏置投影，只有新增投影乘尺度系数。目标加法在原 denorm 后，非目标通道及 U/V 不变。

**历史 v11 接口**　按 §11.10 从完整 block 后 H 及原历史状态、日历计算一次 B/D。D 的两项输出分别用于目标 hidden 注入和完整 denorm 后的目标修正。原 head、U、全通道 denorm 各一次。

**历史 v10 接口**　读取 v8 full 的完整 H，以原 beta、alpha 和 C0 控制两项新增 B 计算。D 消费最终消息，同一目标融合、一次原 head/U/denorm；详见 §11.9。

**历史 v9 接口**　slotroute-v9在v8 full的B内加入逐历史位置来源选择A和路由内中心化时间交互T。完整H读取、历史日历、D与block后target融合沿用v8 full。四角的完整时间block、head/U、denorm均按原路径调用一次。

## 4.3 定向验收边界

v20–v22 三版共登记 24 项受限合成验收，包括公共路径、三套独立参考、删除与串行监督，见 §11.19。历史 v19 以 I19-01 至 18 核对原时间图、因式与稠密参考、具名 VJP、整模块删除、观测、资源及合成监督。历史 v18 以 I18-01 至 18 核验原时间路径、分块与独立前向和具名 VJP、整模块删除、观察统计及合成监督。历史 v17 以 I17-01 至 14 核对块内接线、原图等价、梯度、观测、缓存及九组监督。历史 v16 以 NR16-01 至 12 核对 §11.15 的初始化、前向与梯度、观测、两条缓存和九组 36 波。历史 v15 核验公共初始化、独立时间图、B 与新 D 的前向及具名 VJP、条件控制、三步梯度启动、验证观测、九组 44 波及异常阻断，见 §11.14。

历史 v14 核验四组合的公共初值和 RNG、非零隐藏响应、独立 FP32 前向与具名 VJP、注入和 U 的输入、掩码与日历、禁用参数及三组四步缓存 exact，另核九组 24 波的合成监督和离线封存。详见 §11.13 与 M7。

历史 v13 核对独立纯时间前向、同次初始输出 exact、三模式注册及 RNG、逐位置显式参考与具名 VJP、缺失和轴边界、控制梯度与优化状态、无缓存九组监督、离线接续和漂移阻断。

历史 v12 核验三种系数、共同初始化和注册量、同次 σ、FP32 前向及具名 VJP、掩码与退化、调用次数、旧分派和九组监督。仅 reference 对原 v11 full 做四步专门 exact，新增 A 不入图。

历史 v11 核验每窗单核打包与逐槽 FP32 参考、具名 VJP、非零末层下的两种尺度、Wo 与 Wout 同时归零及 spatial_disabled、双关缓存四步 exact、九组监督及离线接续。仅 Wo 归零不能关闭预测修正。

历史 v10 验收新增源仿射、接收历史分数的朴素前向/VJP、非零 Wo 的零参数退化、双关四步 exact 及离线接续。历史 v9 核查来源与路由时间算子的独立FP32前向/VJP、遮罩与退化、非零Wo时初值精确恢复v8、双关闭四步优化exact及九组合成监督。

验收随已批准的版本接口适配：v1–v3检查spatial_disabled及实际执行空间但Delta_H=0的特征层路径；v4/v5检查spatial_disabled及Delta_q=0的预测端路径、最终H不回写和仅目标预测加法。检查冻结SHA/import绑定、P1/P12/P24适用形状、一次head/U/norm/denorm、target索引、各版非target保护、稀疏对dense、偏移与缺失/self、节点置换、实际梯度路径、baseline字段/输出/缺失及日历、统一协议、strict-best、OneCycle/optimizer/RNG恢复和一次test状态机。各版既有专门exact断言保持，普通浮点按适用政策，不删断言、增加skip或放宽容差。v6既有验收针对stem接口、调用次数、train/eval与BN、Wo零/disabled exact、因子化对显式alpha×beta前向/VJP、有限guard、节点身份/跨batch、梯度及三个消融；不把dense参考写成softmax(QK^T)。v7新增内容条件前向/VJP、Wc零数学退化、no_context原路径exact及短Adam/OneCycle缓存准入、22fresh＋5cached组序验收；full的新张量组织按原普通FP32政策，不替代缓存exact。v8检查三域共同初始化/RNG/注册量、双关闭非零Wo输出/公共梯度/clip/四步Adam-OneCycle exact、同读取源零日历投影exact、B/D独立日历公式与梯度、全部24/288合法槽及非法拒绝、H/stem读取和调用次数、mask/身份/批次边界与22fresh＋5cached九组监督。旧版本验收只复用适用证据，不因文档修正重跑；有限CPU检查不等于GPU容量、训练或效果复现。

# 5. 第三章任务模式、输入变量与目标输出合同

以下为第三章已执行协议及其历史调整，原数据、结果和访问边界不变。继承完整v10基础不使其中全部参数、目标、训练选点与test政策自动成为第四章协议；本轮已批准细节见§1.2及§10–16。

## 5.1 第三章统一 MS 精确合同与历史兼容边界（User confirmed）

第三章六个正式数据集统一采用“多变量历史输入、单个指定目标输出”的target_exogenous / MS精确任务合同，当时的用户确认见迁移前原合同 §9.1 与 M4 §50。第三章当前采用范围见 §9 和 §20.1。MS不是S-to-S、target-only input，也不表示pred_len=1。除明确的target-only输入消融外，保留各数据集全部既定历史变量、fold与horizon；字段确认不等于未完成正式接口已经可用。

~~~text
task_mode = target_exogenous
feature_type = MS
input = [B,T,C]                  # 一个指定目标历史 + ordered aux 历史
target_indices = [target_idx]
prediction = [B,H,1]             # 指定目标的完整 H 步；UrbanEV 的 H_out=1 另见 §5.4
~~~

固定目标（去掉时间列后的0-based feature index）为：UrbanEV volume/0；EPF-PJM业务名price ↔ 原CSV字段OT/2；ETTh1 OT/6；Weather T (degC)/1；ECL OT/320；Exchange OT/7。六项字段选择均为User confirmed，绑定M4 §49.3的数据版本/SHA、名称、索引及输入顺序，不改写CSV、不按模型表现重新筛选。数据准入按用户本次确认的M5 §16收口，替代M4 §50.2在这些事实上的旧复合mandatory：版本/字段/端点是硬约束，已接受来源依据和解释范围单列，未知业务解释不能写成Passed。Weather作者分发文件已有重复时间，仅该域允许非唯一但非递减时间，按原记录T/H建窗，逆序拒绝；原行、原序、原值及36887/42157/52696端点不变，禁止删除/去重/排序/插值/补时间/重采样，不声称每步严格10分钟或重复记录是新样本扩增。ECL 321列/OT320与Exchange 8列/OT7的作者benchmark文本身份已证，原split及train-only scaler不变；ECL原转换全链条/客户业务身份/物理单位恢复、Exchange币种/基准币/报价方向未知改为必须披露的解释限制，不要求客户实名，不推导物理用电误差或交易收益。两域只报告既定train-standardized指标。PJM使用TimeXer@76011909357972bd55a27adba2e1be994d81b327的已核验A类CSV，不换Zenodo文件；n=52416，端点36691/41933/52416。价格及系统/COMED负荷forecast角色沿TimeXer/原EPF；原EPF §4.1的d−1可得性是documented source assumption，非record-level vintage audit Passed。逐记录发行审计、TimeXer到原EPF完整转换重建及两forecast未明物理单位保留为限制，不再作为当前运行前置，不声称没有潜在源数据风险。仍仅输入既定历史窗口，不增加未来forecast；全部test隔离、版本/字段顺序/切分/目标/scaler硬约束保持。

原“ETTh1/Weather/ECL/Exchange 采用标准 M-to-M，输出全部变量”的正式矩阵，被本轮 MS 调整方向替代。parallel_multivariate 的既有实现、永久测试、checkpoint 与历史指标保留兼容和证据身份；它不再是当前第三章正式任务规划。迁移前原合同第 7 节的 parallel-TEB 仅属失败历史工程合同，不因为保留兼容代码而成为未来正式结构。

第四章各版输入、任务与输出合同见 §4.2、§11–14。

## 5.2 UrbanEV 第一版变量

历史输入候选：

```text
volume
e_price
s_price
weather_central.csv: T -> Ta
weather_central.csv: P -> P
weather_central.csv: U -> h
hour_sin, hour_cos
weekday_sin, weekday_cos
is_weekend
```

规则：

- 非日历变量只使用历史窗口内观测值；
- UrbanEV 第一版天气固定使用 `weather_central.csv` 的 `T/P/U`，分别映射为 `Ta/P/h`；
- UrbanEV 第一版暂不使用 `P0`、`nRAIN`、`Td` 和 `weather_airport.csv`，不包含降水；
- 不输入未来真实天气；
- 所有公平比较模型获得同一组可用变量；
- 第一版不把 occupancy、duration 作为主输入；
- POI、区域面积、道路长度和桩数量留到第四章附加实验；
- 辅助变量选择只使用训练/验证集。

## 5.3 target-only 输出与 RevIN

第三章所有 MS 任务的 AMD/AMD-Concat 与 EL-AMD 保留 AMD 的全部通道内部计算和 AMS 输出；完成 RevIN 全通道反归一化后，只返回显式 `target_idx` 对应的预测，并只在该目标上计算主 loss。下例的 B_region 对一般长序列数据即 B；第四章按全部节点恢复形状，不裁减节点。

```text
pred_all_norm_ch [B_region,C,H_out]
 -> transpose
pred_all_norm [B_region,H_out,C]
 -> RevIN full-channel denorm with slice(None)
pred_all [B_region,H_out,C]

pred_target = pred_all[:,:,target_idx:target_idx+1]
# [B_region,H_out,1]

loss = criterion(
    pred_target.squeeze(-1),
    y_target,
)
# y_target [B_region,H_out]
```

禁止把单通道预测直接送入要求 C 通道统计量的通用 RevIN `denorm`。若后续增加 target-specific denorm，必须先与“全通道 denorm 后选 target”做数值等价测试。

## 5.4 UrbanEV 标签

```text
history_len = 12
label_horizon in {3,6,9,12}
model_pred_len = 1
x = data[t:t+12]
y = volume[t+12+label_horizon-1]
```

四个 horizon 独立训练。禁止把 AMD `pred_len` 直接设为 3/6/9/12 并误做连续多步输出。

## 5.5 新正式任务的损失、信息集与身份（User confirmed）

正式训练合同（2026-09-19 User confirmed，M5 §17及§18取代此前所有baseline必须使用AMD数据集batch/LR的条款）：下表batch/eval batch/LR严格适用于A/J及既定N/S；epochs和early-stop仍适用于全部模型。DLinear、PatchTST、iTransformer、TimeMixer、ModernTCN、TimeXer仅允许经来源核定的batch/eval batch/LR覆盖，唯一映射为configs/ch3_formal_profiles.json的baseline_training_overrides，按共同项→dataset→外部覆盖解析；不得覆盖T、epochs、patience、scheduler、结构等其他项。论文初始LR作为项目固定LR，eval batch默认等于train batch，不线性缩放LR。§18已由用户明确选择本模型锁定官方脚本补值，57个来源待决run已清零；iTransformer/ECL采用脚本B16而非论文通用B32的差异明确保留。没有对应论文的迁移域维持既定项目值。新增未裁决来源仍Blocked，不能将缺省值冒称来源已核实。当时495任务范围沿M5 §13，无F0/TargetOnly；A/J输入消融与N/S匹配政策不变。

| dataset | train/eval batch | epochs | LR | early-stop |
|---|---|---|---|---|
| UrbanEV | 128/128 | fixed10 | 3e-5 | off |
| PJM | 128/128 | max20 | 5e-5 | patience5 |
| ETTh1 | 128/128 | fixed10 | 5e-5 | off |
| Weather | 128/128 | fixed10 | 5e-5 | off |
| ECL | 128/128 | fixed20 | 3e-4 | off |
| Exchange | 512/512 | fixed10 | 3e-4 | off |

共同使用Adam、betas=(.9,.999)、eps=1e-8、weight_decay=1e-7；固定LR，无scheduler/warmup/OneCycle；float32、梯度累积1、workers0、每进程4线程；train shuffle/drop_last=True，eval不shuffle且保留尾批。每任务每模型单配置、0额外搜索、from-scratch，formal seed=[2024]、std=N/A、稳定性Not evaluated；已登记匹配初始化子流不变。不改变既有TF32/确定性等环境设置，不新增AMP/compile。仅有限目标validation MSE严格下降更新best，相等保留早epoch；PJM严格改善重置耐心，连续5轮无改善的完整epoch结束后停止，最大20轮；其余按fixed预算完成，不早停。不以best更晚为目标，不择run/seed。论文称“统一T、训练轮数/停止及信息评价边界下，外部baseline有限batch/初始LR来源迁移比较”；不称完整作者recipe复现、每模型最优或纯结构差异被完全隔离，不以未经核实的“其他baseline必然做过搜索”解释差异。

PJM项目协议确认F=1：按时间顺序，train=floor(.7n)、test=floor(.2n)、val=n−train−test，无rolling、无train+val额外重训；T168/H24和原历史信息集不变。实际数据版本、市场/as-of/单位等事实和接口缺口继续blocked。合同及545-run规划不授予本轮正式训练；新身份/模型适配/早停/汇总能力须另行接入验收。

主预测 loss、validation best selection 和最终指标只覆盖指定目标。标准长序列任务保留 H=96/192/336/720，对每个窗口的全部未来 H 步评价；不采用 Sonnet 论文 §2 的仅末时刻评价。UrbanEV 则保持 label_horizon 与 model_pred_len=1 的单点语义，EPF-PJM 保持 168→24 完整区间。

原生多输出模型可保留 [B,H,C] 内部输出，但须在训练 loss、validation、final evaluation 三处显式选择同一个命名目标；不能监督所有未来变量后只在末端切目标并称为同一 MS 合同。AMD 的 MoE 等固有辅助正则单列，不能借辅助项引入其他未来标签。

同一数据任务内，各比较模型使用相同lookback：ETTh1/Weather/ECL=512，Exchange=96，UrbanEV=12，PJM=168。输入列、名称与ordered aux沿用M4 §49.3；标准CSV日期列只作索引，不给个别baseline额外calendar/time-mark，UrbanEV保留F4已有历史日历特征。输入列可因已登记的模型接口确定性重排，但须保存原列→模型列→目标的双向映射与ordered aux，不静默增删变量或仅靠“最后一列”定位。DLinear、PatchTST等无跨变量信息路径时如实说明，不擅加融合模块。未来真实天气、负荷、汇率、价格等协变量不得输入；特殊baseline所需未来占位/接口须另行验收，不由本次合同确认自动批准或启用未完成适配。

主指标空间确认metric_space=train-standardized。每run对全部有效目标元素累加SSE/SAE，再除以元素数Q；评价末尾不完整batch全部覆盖，不平均batch均值。标准任务评价所有H点，PJM为24点，UrbanEV为指定未来偏移单点及全部区域样本。仅当目标validation MSE严格下降才更新best，等值保留较早epoch；不以test或事后改用原单位指标选best。

正式汇总先列逐fold/horizon未舍入指标：UrbanEV每个horizon对六fold等权macro，再对四horizon等权macro；标准数据对四horizon等权macro。pooled SSE/SAE÷全部元素数仅作明确加权的补充，另列；不同数据集原始误差不直接平均。原单位指标若后续列报，须使用目标scaler，UrbanEV还须绑定node，单独注明metric space和可信单位。正式test只在M5冻结后使用，冻结前接入须隔离test；ETTm1 development例外不扩散，旧development artifact不升级为正式结果。上述正式macro不把P2 development的fold6扩为六fold，不追溯修改S2等既有development指标、门槛、hash或结论。

正式任务合同名确认 **ch3-ms-specified-target-full-horizon-v1**；该历史时点只锁定文档语义，不注册生产入口或宣称正式管线可用。未来formal purpose与M4 development purpose分开，按M4 §49.6绑定数据版本/SHA、task/目标字段/原始身份/索引、输入顺序/重排与ordered aux、split/scaler、T/H及标签位置、loss/metric scope、metric space/macro、test policy、formal seed list、模型/模块初始化及训练身份。配置、科学/比较hash、checkpoint、manifest、resume和summarizer须一致；跨task、target、metric scope、purpose、schema等不一致时，在权重反序列化/写参前拒绝恢复，同shape不等于同协议。历史U/M、M-to-M、S2、v1身份及hash不重定义，旧checkpoint/指标不改名复用为新MS结果。

## 6–7B. 已停止的第三章历史路线

PMCR 的局部卷积重参数化与 TEB 的目标—外生交互合同、禁用等价、checkpoint 和梯度证据归 M2/M3。T2、T2G、T3、Frozen-AMD rescue、Early/Late CCE 的原实现、筛选、真失败和 paired 裁决归 M4；未取得新候选资格。保护 baseline tag、可审参数身份、严格冻结/恢复及公平对照的要求继续有效。

历史原文按 AMD Git 对象 88937b3f42aa205b6582a8b99a96ba33363c0eef 的 docs/AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md §6–7B 定位。

# 8. 第三章v10已实现事实，不是第四章接口合同

<a id="v10-time-interface-current"></a>
## 8.0 第三章v10代码事实（普通时间batch语义）

以下为第三章冻结源码事实（原交接时仅静态读取）：`moderntcn_dev_v10/model.py`继承v9的forward/_block执行，按pred_len选择v9的P1样条或v10多步horizon-coupled U；v10/v9的modules均引用v3的ConditionalTemporalFilter。第四章分段wrapper在独立ch4包落实§4.2，不改变以下原实现。

```text
x[B_time,T,C] → 单次RevIN norm → native stem/patch → H0
 → native DW/BN/FFN1 → h → h + V3(h,Z,x) → FFN2 + block skip → H
H[B_time,C,D,N_patch] → native head → y0[B_time,P,C]
H[:,target_idx,:,:] → flatten → U → delta[B_time,P]
y0 target + delta → 原RevIN denorm → y 或 (y, diagnostics)
```

B_time表示普通时间模型batch，不预设为图节点展开。target latent为`[B_time,D,N_patch]`，N_patch是patch数。U在head端修正target输出而不写回H，第三章原forward不提供AMD式三元state_source或公开返回H的wrapper；M7另设分段执行。其它通道输出不是新增监督标签。

D64、N_patch=L//patch_stride、原UrbanEV L12/P1与EPF L96/P24等是第三章既有spec/任务事实，不能据此自动指定第四章全部任务参数。完整v10默认G5/R4是既定时间基础身份；第四章已批准的fresh初始化、H接口、原head/U和联合训练按§4.2及§10–16。此处不授权更改第三章冻结实现。

迁移前原合同 §8.1–8.3 是历史M3/CCE接口与当时审核记录，不指导第四章选型，也不恢复旧接口资格。原第三章代码、状态与审核不改。

## 9. 第三章实验口径

第三章按实验索引中的七类采用结果组织。主比较为统一第二轮 MS 的 9 任务×8 模型；模块消融 B/U/V/UV 按 9 任务组织，保留等价引用。Urban 输入消融 F1–F4×四 H，以 F4 复用完整模型；F3 为 F1 加天气。敏感性为四 H 与 NP，效率条件为 Urban H6/PJM，区域案例与五市场 P24 使用封存来源。历史 EL-AMD/F0、C.1 与旧 M-to-M 不替代这些结果。原科学合同和数据单位见 [七类结果](CH3_Experiments_and_Data_Index.md)。

## 10. M7 执行与诊断

§11.19 三版各 22 项 fresh，已按 v20→v21→v22 完成 27 组 132 波。原三版及随后去零 132 项均已完成技术核账。当前五候选补跑和两新域协议见[统一实施与审计入口](../amd-execution-evidence/m7/M7-candidate-set-three-tasks-implementation-r1/REPORT.md)、§12–16。上一链见[独立准备记录](../amd-execution-evidence/m7/M7-CHARGED-dual-protocol-v18-v22-implementation-r2/REVIEW.md)。历史 §11.18 的 v19 计划 12 full、5 no_B、5 no_D，22 项均 fresh，九组 44 波，无缓存。上限 1700 epochs、681400 updates。实际 1283 epochs、510156 updates，22 个 best、22 个 claim、44 份成功收据及 1264 对 test 批次事件闭合。[D19 整轮审计](../amd-execution-evidence/m7/M7-BD-basisview-v19-postrun-diagnosis-r1/REPORT.md)核实累计 571＋22＝593，沿用 development_feedback_not_blind，D19 已获 ChatGPT 接受。历史 §11.17 的 v18 计划 12 full、5 no_B、5 no_D，22 项均 fresh，九组 44 波，无缓存。上限 1700 epochs、681400 updates。实际 1604 epochs、667846 updates。[D18 整轮审计](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-postrun-diagnosis-r1/REPORT.md)核对 22 次新增 test，累计 549＋22＝571，沿用 development_feedback_not_blind。

历史 §11.16 的 v17 为 22 fresh（12 full、5 post_filter、5 late_injection）与 5 个 v14 full 历史引用，共 27 格。九组 44 波，计划上限 1700 epochs、681400 updates。该轮逐项核对 22 次新评价及访问事件，登记范围内未发现额外访问，累计开发 test 527＋22＝549。

v18–v22 在 UrbanEV 四 H 与 PEMS08 执行了同版 full 与逐个完整删除第四章模块的比较，含实际采用的第三模块。插点等内部诊断另列。

历史 §11.15 的 v16 固定 12 full、5 no_null、1 shared_horizon，九组 36 波已完成，10 个历史引用未派发。18 个 best、18 个 claim、36 份成功收据和 1210 对 test 前后事件闭合。开发 test 从 509 增至 527，D16 离线核账无新评价。

历史 v15 已完成 12 项 full、5 项 static_gate、5 项 headwise，均为 fresh，九组 44 波，零缓存。全组训验后冻结，再按原序各 test 一次。22 个 best、22 个 claim、44 份收据、1264 对 test 事件闭合。13 项达到 cap、9 项正常早停，技术失败 0。实绩和诊断见 §11.14。

历史 v14 已完成 12 个 full，实绩 839 epochs、363700 updates。Urban 四 H 后依次执行 AMS、JHB、LOA、MEL、SPO、SZH、PEMS04、PEMS08，共九组 24 波。三组各五项控制仅引用原生产结果。每组完成全部 train/validation，冻结全部 best，再同序各 test 一次，技术核验后接续。v13 沿用九组顺序，Urban12、AMS/JHB/LOA/MEL/SPO/SZH 各1、PEMS04 一项、PEMS08 三项。22 fresh 预算 1700 epochs／681400 updates，实绩 1547 epochs／636129 updates。v13 无缓存格，历史 v12 的五个 v11 full 引用只留原账。原 216、v2/v3 全批冻结合同只用于历史重建。中途 test 不改变计划。

## 10.1 每轮主模型与消融结果分析及下一步指令生成方法（现行）

Codex 的完成后审查以向 ChatGPT 提供足以支持整体研究判断的可核验实现与训练证据为目标。用户指出的性能不足是研究线索和改进目标，不限定审查范围，也不将审查组织成对这些现象的答题任务。审查须覆盖完整模型、当轮全部任务、可比历史正负结果、训练过程、信息流与证据缺口；已有充分证据按身份复用，仅补必要缺口。ChatGPT 负责综合判断、文献阅读和后续方案形成，Codex 不以未确定候选反向筛选证据或自行确定下一结构。

1. **任务矩阵先行**：每轮从获批计划生成唯一task ledger，区分fresh主模型、fresh当版消融、明确追加实验与复用历史结果；计划、完成、失败、未完成、新test和复用评价分别记账。总任务数由唯一task身份集合推导，不永久固定为12、22或32；同一full在主比较和消融比较中引用不重复计数，缓存复用不冒称新训练或新评价。上一批 132 项仅补去零版 full。此次按 §15 对 v4、v5、v7、v15、v17 追加历史消融及两个新域。逐模块消融表必须同时列独立原时间模型 ModernTCN-U+V v10（G5/R4）、同版 full 和各整模块删除。合格的独立时间结果可在多版间引用。协议采用后的新模型每版主实验覆盖 UrbanEV 四 H、CHARGED 六城各 full 与 remove_zero、PEMS04 和 PEMS08。必须在 UrbanEV 四个 H 与 LOA 两个数据版本登记同版 full、分别删除两个必需第四章模块的对照；实际增加第三模块时，还须登记删除第三模块的对照。模块名称按当版定义，当前可表述为 w/o B、w/o D、w/o 第三模块。同一 full 不重复训练或计数，具体删除接口、任务身份及预算在当版实现前固定。额外机制或架构诊断单列，不能占用或替代这组必需模块消融；一次性旧版追加实验不自动延续的规则，不免除此后的每版必需集合。
2. **全链身份与技术完成**：核验全部fresh task的producer、源码/config/data绑定、train/validation/best、冻结、claim、test、访问记录、manifest/checksum、进程归属及完成状态；按当版批准数据组核对train→组内全部best冻结→对应test→技术核验→下一组，不依中途效果取消、改参或选择后续任务。先读真实schema，不把test专属字段硬套train；区分本轮文本核验、原封存二进制证据复用与真实内容读取，诊断包不是新producer。身份冲突先停止报告。
3. **主模型完整比较**：同一任务同时分析标准化MAE/MSE、绝对差值、相对变化和排名；Urban四H与CHARGED六城分别等权综合，PEMS整体及全部预测位置，物理辅助单列，不跨域按绝对误差排名。保留当轮全部已完成完整版本与固定17参照的历史共同池诊断，并补固定17参照＋当前full的排名视图；声明池大小、并列最小名次规则，区分误差变化与入池变化，部分任务消融不入完整主模型池。论文完整主比较集中一张表，跨页同表号；历史版本只内部诊断和溯源，不形成论文版本演进实验、章节、表或图。CHARGED 按相同数据版本、节点、时间与 scaler 协议分别建立固定 17 参照池，逐城列双指标、差额及排名，各版分别六城等权。两套结果均完整参考，禁止跨版本直接相除称模型提升或混为总分。后续性能优化按 UrbanEV → CHARGED 六城 → PEMS 的顺序安排研究重点。首先保持 UrbanEV 各预测时距及整体表现的领先地位，争取在既定对比池中位居首位；其次提升 CHARGED 六城各自的 MAE、MSE 和排名，以逐城表现为重点，同时参考六城等权综合；PEMS 的性能提升放在最后考虑。CHARGED 完整版与去零版继续同时训练、共同分析，研究投入可以侧重更有希望取得六城竞争优势的版本，不要求两版同步达到同等水平。
4. **独立消融分析**：论文所需的模块消融必须删除对应第四章模块的完整功能，按同版 full 与 w/o 各模块分别配对；两个必需模块均须覆盖，实际增加第三模块时还须覆盖第三模块。删除后必须由 ChatGPT 在方案中预先定义合法且必要的接口接续，说明保留的信息、支持、公共适配与参数归属，不能保留被删除模块的实质计算后仅改名称，也不能用新的可训练替代模块冒充删除。余下模块须有有效预测路径。接续优先用恒等或简单聚合，确有接口断裂才用预先固定的必要普通线性映射，单列参数、初值、输入输出和替代计算。v4/v5 的 w/o D 使用下述新线性读出，不能等同独立时间模型。各配置独立从头训练、按原规则选 best 和 test；合法历史复用须有专门身份与等价准入，不能用旧版局部控制自动占位。插点、尺度、门控、条件或模块内部子机制对照实验属于训练中添加的可选的内部诊断，不替代上述模块删除实验，不作为论文所需模块消融展示。当前以提升完整模型的对比竞争力为主要优化目标，逐模块消融同步用于指导设计。以完整模型优于纯时间基座、并分别优于各模块删除配置为研究目标，结合消融结果判断模块职责、互补关系及下一步改造方向。若某模块删除后反复表现更好，应及时研究其改造、职责调整或协同方式；个别小幅反向结合整体证据判断。开发阶段允许完整模型性能与模块贡献逐步改善，接近定稿时综合选择完整模型有竞争力、各模块贡献也有充分支持的方案。各配置真实正负结果完整保留，不为获得正向消融重训择优。统一ΔE=(E_ablation/E_full−1)×100%，正值更差；零分母记null。Urban正文展示仅四H等权MAE/MSE，逐H原值及SAE/SSE/count保留核验和内部定位，不池化计数冒充等权；LOA 完整版与去零版分别配对各自 full，保留双指标和反例。PEMS04/08 主模型仍分析整体及所有位置。历史 PEMS08 删除和局部控制保持原性质。具体关闭接口随当版结构明确，但不得取消第1项规定的必需集合。未消融某域时不把其他域结论当该域已验证因果；独立训练比较不冒充同权重干预或单个子机制的独立贡献。

   本批 v4/v5 删除 B 时移除 Q/K/V、偏移偏置与学习关系，v5 同时移除预测条件 lag。保留 Wp、节点嵌入与完整 D。第一关系分支 offsets=(0,1,2,4)，语义分支 (0,1)。同位置对原支持内所有合法源与偏移组合等权平均共享 z，空集或无效接收者为零。删除 D 时保留完整 B（含 v5 条件 lag），不留响应网络、条件低秩交互、历史加权或原标量读出。以分支、历史槽、通道顺序展平每节点的 B 消息，v4 用 m[s,k,n,c]，v5 用 m[s,p,k,n,c]，仅对 s,k,c 以 C[p,s,k,c] 加权求和。单位置 P=1，C 为 1536→1 无偏置、全零初始化，增加 1536 个跨样本和节点共享的参数。mode=no_D，adapter=linear_readout。保留 q 和原插点，对 q+Δq 只作一次 RevIN 逆变换。

   本批 v7/v15/v17 删除 B 时去掉值投影和全部路由、配对及其混合门等专属设计，同槽对原隐藏的全部有效源等权平均，广播给有效接收者。空集为零。D 保持本版条件和真实共享输入。删除 D 后不留条件响应与映射，直接注入掩码后的 B 消息，以上接续均不新增参数。v7 保留目标 stem 插点。v15 保留时间块后插点，B 负责路由与节点对消息及混合，D 负责 Q、C_D、G、O 的条件门控输出。v17 在 FFN1 后、V 前注入，保留 H0、V、FFN2。各版沿原初始化流和 head/U/RevIN，完整模型无替代器。
5. **训练与优化分析**：主模型和全部消融均覆盖完整history、best、早停/cap、末10/20轮新增best、validation-test方向和实际优化记录。按producer语义检查finite、lr/beta1、裁剪及原周期公式；区分冻结best前后，共同update前缀使用原计划周期，不因早停重新归一化。全模型范数不是B/D分模块或Adam更新量；best靠近cap不自动支持加epoch，正常早停及效果差不是技术重跑择优理由。原统一科学合同保持，新增实验或实质改参另按权限处理。
6. **成本比较**：主模型、当版消融、明确追加实验按数据版本与任务类型分块报告实际epoch/update/耗时与失败成本。版本比较采用相同任务范围，必要时给每epoch/update描述性成本并说明可比性限制；worker elapsed、可观察运行跨度与GPU时间分别表述，不混用，不把前者除updates称纯GPU步时。历史复用结果不重复计新成本。
7. **信息流与机制审查**：沿一体化时空模型的完整信息流，审查第四章全部模块的实际职责、信息消费、协同路径及其与既定时间主体和输出端的接口，检查shape、有效输入、graph/lag支持、归一化、训练梯度路径及信息边界。审查softmax不变性、等价重参数化、固定条件可吸收性和真实接口秩。组合变化不能拆成独立已证贡献；条件在当前融合内的消融收益不等于该融合优于其他融合。可用信息和支持范围未改变时，不得声称仅靠模块计算变更获得图支持外、窗口外或原输入中缺失的信息；不把U增量约束套到整个native head。逐数据域核对数据管线可提供、实际传入和模型最终消费的信息集合，包括观测、历史日历、节点与位置身份及合同允许的已知未来标记。区分信息来源、读取表示、交互算子、注入位置和输出接口。未消费某信号仅能确认代码上的信息差异，未经受控证据不得认定为性能根因或比较不公平；新增消费字段须作为科学接口变化显式登记。
8. **证据分类**：逐项区分已验证数值事实、源码/数学推导、合理机制假设与未知。单seed不称统计显著，MAE/MSE不直接定位具体异常样本，全模型日志不冒充B/D分模块观测；相关性不当因果。需要真实权重、激活、观测或预测数组的问题列证据缺口，不越权读取或自动新增实验。
9. **改造与替换决策**：以第四章一体化时空预测模型为整体分析对象，评估整体及第四章全部模块的机制解释力、跨域收益/代价、职责划分与协同信息流、接口可行性、可检验性及失败风险，并分析与既定时间主体的相互作用。分析范围覆盖完整模型，结构修改范围遵守 §1.2 的第四章设计与第三章保护边界。

   “尚未证明必须替换”不等于“继续小改最优”。已有来源模块的改造方式通常开放且难以穷尽，研究中不可能通过有限轮实验排除它的一切有效改法。因此，是否重新寻找来源模块，不以先穷尽现有来源的改造空间、证明该来源在所有改造下都无效，或证明现结构绝无改进可能为前提。需要判断的是，在当前任务、证据、接口和成本条件下，继续沿该来源改造的预期研究价值，而不是对来源方法作普遍有效或无效的判决。

   结合当轮与可比历史结果、实际信息流及机制分析，若有较明确证据或有依据的研究判断表明：既有来源的核心机制与当前瓶颈匹配不足，连续改造的收益有限或不稳定，跨域代价反复出现，或继续改造需要承担与预期收益不相称的复杂度和验证成本，应主动重新检索、筛选并分析新的来源模块，将“新来源上的针对性改造”与继续改造现有来源、保留有效部分、职责重分配及架构重组进行实质比较。不能只把换来源列成抽象备选，也不能仅以“还存在其他改法”作为持续沿用同一来源的充分理由。无需预先保证新来源一定更优，但应说明其机制为何更贴合待解决问题，以及尚待验证的假设。

   决策时明确列出支持与反证，比较预期收益、已取得优势的保留、接口可行性、计算与实现成本、必要验证成本及机会成本，再说明为什么选择继续改造、重新组合或改换来源。不设置固定迭代次数或单项效果阈值强制换源，也不因一次负向结果自动否定原来源；在证据尚不完备时，可以作出有依据的研究选择，但须保留不确定性，不把“本项目中继续改造的预期价值不足”写成“该来源模块已经被证明无用”。新来源的采用仍遵守两个必需模块的文献基础与针对性改造要求、相近工作对照、第四章修改范围及第三章保护边界，已排除路线不自行恢复。

   具体下一结构由ChatGPT根据当轮实验结果和机制分析形成方案，Codex不自行选模块、公式、插点或超参数。方案构思阶段应主动扩大文献筛查范围，覆盖充电需求预测、交通时空预测、通用时间序列及其他可迁移领域，关注近年相关顶会论文与可核对的开源实现，不局限于既有来源或熟悉论文；弱相关工作也可先粗读，再按问题匹配、结构机制、接口可行性与计算代价筛选，集中深入阅读有价值的原文与关键代码，新模块或架构方案须结合多篇文献比较形成。比较同时覆盖第四章各模块的内部机制，以及这些模块彼此之间、与既定时间主体之间的架构组织和信息融合，包括串行、并行、分支交互、额外融合模块或轻量网络、块内接入、加性或乘性调制等；这些是开放选项而非穷尽清单，不预设任何方式优先。对有价值的组织方式说明各分支读取什么、是否互相依赖、表示如何对齐和融合、后续由哪些算子处理，以及相应表达能力、优化路径与成本。第四章必须保有两个各自具备明确论文或文献来源、并在来源方法基础上作出针对性改造的模块，同时允许根据机制与证据增加职责灵活的第三模块，不要求必须增加。

   对两个必需模块的针对性改造，可以借鉴、组合其他文献的思想，调整已有机制、接口和架构，或加入原创结构。上述路径可单独采用或组合，不预设优先级，依据问题匹配、机制依据、证据和成本选择。

   可选第三模块可以与两个必需模块一样，具备明确论文或文献来源，并在来源方法基础上作出上述针对性改造；也可以直接设计原创结构。选择后一种方式时，不要求以某篇论文或现成模块作为直接改造起点。其职责和组织方式由具体方案确定，设计依据、价值及相近工作对照仍按现行方法论说明。

   第四章各模块的名称及职责只描述对应版本。允许有机制依据地重新分配职责、减少或扩展某个模块承担的功能、将部分职责交给新模块，以及拆分或合并功能、替换模块、调整连接关系、插入位置与融合方式；重组后仍须保有两个各具明确文献基础与实际改造的必需模块，并分别说明其来源和改造。

   无论采用何种连接形式或结构规模，都应说明其问题针对性、机制依据与代价，不以形式变化、结构复杂度或参数增加本身替代论证。第三章既定结构及已排除路线边界保持。按原有方法论形成新的第四章模块或架构方案后，再围绕其结构和作用机制补充检索并阅读直接借鉴、改造来源以外的相近工作。对照以核心解决思路、机制和信息处理方式为重点，说明共同点、实质差异、优点与局限，不以全部公式、条件和接口完全相同作为判定重合的门槛。如果核心解决思路实质相同，就明确列出重合部分及剩余差异，并重新考虑模块改造，说明是否需要调整及其依据；不能仅凭名称、任务、维度或实现细节不同，或仅修改贡献措辞，就视为已经完成这一步。直接来源中已明确承认的继承部分与本版拟主张的新增部分分别判断，不要求为避开合理借鉴而刻意制造差异。该对照不替代构思阶段的广泛筛读。方案设计当轮的用户回复要求见 §10.2。阅读相关论文时，如因访问受限无法取得原文或关键材料，由 ChatGPT 提供论文标题、链接及待核对内容，请用户协助上传，并在收到后继续阅读与比较。

10. **下一轮指令与反馈**：明确方案后，ChatGPT可依用户持续授权直接给实现、必要验收及完整主模型＋当版批准消融的分组执行准备指令，不重复请求同一结构许可；用户可纠正、拒绝或不执行。新实现仍审核、精确closure、实际commit/AUTH绑定，长负载由用户最后一次启动；一次性追加旧版消融不自动延续。结果、失败成本和test访问累计，标development feedback非独立盲测；validation选best、test不自动选epoch。不设置自动效果通过线或事后门槛，效果由用户判断；Codex交付后停止，不自动下一版，不擅自新增seed/HPO/任务/实验额度或改变科学合同，不覆盖旧版本和封存来源。从本协议起，每轮全部完成技术核账和封存后自动发布唯一内部 test 表，失败只重试发布。

11. **跨版本共同瓶颈分析**：当多个连续版本在同一数据域、指标或预测位置持续存在明显差距，或者局部改造反复产生有限收益时，应开展跨版本共同瓶颈分析。基于可比的历史结果、训练及验证记录、同版消融和实际信息流，区分持续存在的结构限制、已经改善的部分、反复出现的跨域取舍及尚未验证的机制假设。不得仅依据相邻版本结果继续局部叠加。允许重新审查第四章各模块的整体设计、职责划分、交互方式、表示空间、插入位置及输出融合，并评估实质性重构或替换的必要性。跨版本分析仅服务于内部研究决策及溯源，不进入论文版本演进展示。同时参考 CHARGED 两版同口径的逐城与综合证据，保留优势、退化和分歧，明确各自对下一方案的含义。

12. **预测任务形式与逐位置差距分析**：针对单点预测与多步联合预测，分别审查预测距离、输出维度、监督组织、位置相关信息、空间消息共享及最终读出方式。多步任务应分析各预测位置及近中远期的绝对误差、相对差距、对整体差额的贡献，并比较validation与冻结best的test方向。必要时利用既有validation历史检查整体最佳轮与分位置、分区间最低误差轮之间的差异，仅用于诊断，不改变正式best选择规则，不新增test，不据此事后择优。不得将预测位置差距直接认定为特定结构缺陷的因果证据。

## 10.2 方案设计当轮的汇报要求（现行）

ChatGPT 在提出新的第四章模块或架构方案的那轮对话中，保留常规的证据分析、设计方案、实验安排及下一步说明，并在回复中另设以下三个独立部分；不能仅以 Codex 回执、指令附件或内部阅读记录代替这三部分的用户汇报。以下要求适用于方案设计当轮，不扩展为日常审核或 Codex 工程回执的固定模板。

### 相对来源论文的改造说明

对两个必需的第四章模块，分别说明明确的论文或文献来源、来源方法的关键结构和机制、保留与修改的部分、修改理由及改造程度；如复用已有第四章改造，保留其原始文献和改造链，不能仅把历史版本名称当作文献来源。区分直接复用的成分、局部适配、接口或架构重组与核心机制改造，交代实际变化针对的问题、预期价值及代价，并区分预期优势与已验证收益。若改造包含局部原创结构，单独说明其作用，不把它列为必需条件，也不据此免除整个必需模块的文献基础。对可选第三模块，如有来源则说明借鉴与改造；如为没有直接来源的原创结构，则如实说明设计依据，不牵强指定来源。

### 相近工作对照

汇报方案形成后对直接借鉴、改造来源以外的相近工作所做的检索与阅读，覆盖两个必需模块、拟采用的第三模块（如有）及其整体组织方式，列出最接近的工作及出处。用用户无需通读原论文也能理解的语言，说明已有工作解决什么问题、采用什么核心办法，我们与其哪些地方相同、哪些地方有实质改变、为什么这样改，以及对应的预期价值和代价；不能只列论文名称或符号、维度、接口差异。比较核心解决思路、结构机制和信息流，不以全部公式、条件和接口完全一致作为判定重合的门槛。如果核心解决思路实质相同，就明确列出重合部分及剩余差异，并按 §10.1 第 9 项重新考虑模块改造，报告重新考虑后的判断和依据；不能只调整贡献措辞而跳过对实际改造的重新评估。直接来源中承认的继承部分、本版拟新增部分、通用算子或连接形式以及项目内部历史复用分别说明，不将合理借鉴自动判为不能采用，也不把名称、任务场景或参数变化包装为新机制。结论注明实际检索与阅读范围和未核实之处，不将“本次未检索到”表述为已证明不存在。可用简表呈现，保持简明，并区分预期优势与已验证收益。

### 论文式相关工作介绍与本版模块引出

本部分采用论文作者的论证立场，以有说服力地呈现本研究的必要性、设计优势和创新贡献为目标。围绕当前任务，主动分析并突出来源论文及相近工作在信息利用、机制假设、适配条件或计算组织上的具体局限，按照“已有方法的局限—本研究需求—针对性改造—设计优势与贡献”的顺序展开。对本版实际形成的机制差异、信息使用能力及结构优势，用积极、明确的语言充分说明，避免逐段重复让步、自我否定或审核式免责声明，也不要求对自身方法与已有方法作机械对称的优缺点评述。已有工作评价应针对其与当前问题的具体不匹配，来源准确归属，实验收益据实际结果表述；必要的反证、代价和未解决问题在研究分析、相近工作对照或专门说明中交代。核心解决思路实质重合时，仍按 §10.1 第9项重新考虑实际改造。

假设正在撰写论文，以连贯、自然的段落，介绍与设计直接相关的工作及模块来源，再引出本版模块或架构。至少说明已有方法怎样处理相关问题，局限和不足是什么, 直接沿用模块来源在当前任务和整体模型中的可行性、适配局限或尚不具备的目标性质，为什么进行本版改造，实际改变了什么信息处理、约束或组织方式，以及与来源和相近工作的实质差异、预期价值和代价。两个必需模块分别交代，实际采用第三模块时同样适用。文字应形成自然的研究论述，不能只重复前两部分的对照表或工程清单，也不把内部版本演进结果写成论文的研究叙事。

明确已有思想的继承与本版针对性改造，不把任务变化、名称变化、普通实现细节或全部公式不完全相同自动视为创新。设计动机与改造必要性须给出具体依据；证据只支持合理选择时，如实表述为研究假设。未经实验支持的收益使用研究目的或待验证判断表述，不提前写成性能、泛化或稳定性已经改善。本部分是 M7 方案论证的论文式表达，不据此推进 M8 或宣布方案最终采用。

# 11. 空间实现规格：历史 v1–v19 与 v20–v22

## 11.0 已封存v1公式（历史身份，不用于覆盖v2）

工程身份`ch4_v10_pdformer_him_v1`不是最终论文命名。时间部分与完整v10参照同为U/V开启、G5/R4、D64、单block、ffn_ratio1、patch_size/stride1、L12/K12、large7/small3、dropout0.1、head_dropout0、RevIN affine0、不融合大小核。Urban继承cfg_adapted_v1；CHARGED/PEMS仅迁移C/P，不采用EPF patch8。P1使用原v9 U类，P12使用v10已有多步U；均从头初始化、全参数联合训练。

对最终target状态Ht[B,K,N,64]，z=Ht Wp；s为RevIN前目标历史mean与log1p总体方差。数据层已标准化时s在该标准化坐标系，不称原始物理量。geo/sem独立Q/K输入[z;s]66维、V输入z64维，各4头×16维。geo偏移{0,1}，sem{0}；score=q·key/sqrt(16)+偏移bias+mask，只有geo δ1每头可学习bias、初值0，δ0固定0，无距离bias。softmax沿合法节点×偏移联合归一化，支持/偏移越界/数据可用性共同约束；有效query保留self，全不可用输出零增量并记有效性，不做全-inf softmax。稀疏邻居gather与dense数学参考一致，偏移只解释为隐藏表征对齐。

各头拼接m64，无额外输出投影。接收端gamma=tanh(g([z;e;s]))，e16，g为82→32 GELU→8；T=mW0+((mL)⊙gamma)R，W0 64×64、L64×8、R8×64，geo/sem全部独立。ΔHt=concat(Tgeo,Tsem)Wo，Wo128×64；Ht*=Ht+ΔHt。除MLP保留bias外投影均无bias；不增LN/FFN/门控/辅助loss，不生成U/V参数或逐边64²矩阵。Wo零，W0可训练单位阵，其余线性及L/R Xavier uniform，MLP bias0，node embedding Normal(0,.02)，L/R不同时置零。先原路径初始化v10，空间初始化用局部RNG，保证主模型与v10参照时间初值相同。

## 11.1 histstate-v2唯一固定实现规格（已审核、closure并完成12-task；保持该producer身份）

revision=`ch4_v10_bd_histstate_v2`，scope=`m7-bd-histstate-v2-12-v1`；只扩展现有B/D的信息通路，不换来源、不增空间层。保留最终target H插点、Wp64→64、4头×16维、V64→64、原Wo128→64、原head/U和一次norm/denorm。旧model key仍分派v1或纯v10，不默认执行v2。

geo offsets=(0,1,2,4)，sem=(0,1)。每支每个非零offset每head独立bias，共16参数（比v1多12）；offset0固定0、不注册参数。bias初值0，偏移只解释隐藏历史位置对齐，不是道路传播分钟。geo/sem支持、节点顺序、self及padding -1不变，不改图/缓存。

共享状态使用RevIN之前现行已处理x[B,12,N,C]，不重新拟合scaler。state_profile须与域、task features和原metadata共同核对，不按C猜域：UrbanEV F=[volume,e_price,s_price,Ta,P,h]，G=[hour_sin,hour_cos,weekday_sin,weekday_cos,is_weekend]；CHARGED F=[volume,temp,humidity,pressure]、G=[]；PEMS F=[flow,occupancy,speed]、G=[]。不更改x及字段顺序，不读独立history/future calendar或未来实测变量。

沿用v1目标历史mean、log1p总体方差的计算/填补口径；连续字段delta_x[0]=0，其余delta_x[k]=x[k]-x[k-1]，boundary[0]=0、其余1。唯一拼接顺序c=[target_mean,target_log1p_var,x_current_F,delta_x_F,x_current_G,boundary]，c[B,12,N,d_s]，Urban/CHARGED/PEMS的d_s=20/11/9。日历只取当前历史值、不差分；首位置不读窗口外。boundary是固定差分边界标志，available仍仅target_valid[B,L,N]，不冒充全变量mask或可靠性；差分只是已处理输入变化，不是原始观测变化率。不增可靠性门控、状态编码器、额外归一化或截断。

B两支独立Q=Wq([z;c])、K=Wk([z;c])，输入84/75/73→64、无bias；V=Wv(z)。receiver Q用c[i,k]，source K/V用节点j、位置k-delta且source c也取[j,k-delta]。score=dot(Q_i,k,K_j,k-delta)/4+offset_bias；softmax沿合法邻居×offset联合归一，message64。D两支各自gamma=tanh(MLP([z;e;c]))，共享同一receiver c；MLP分别100/91/89→32 GELU→8，bias规则保留。T=mW0+((mL)⊙gamma)R，W0=64×64、L=64×8、R=8×64、e16、rank8；两支concat后经原Wo输出target增量。无新attention输出投影、边MLP、层数或额外残差。

消息合法须同时满足邻居有效、k-delta>=0、source target可用、receiver target可用；全无效行安全softmax和零增量保持，padding不成为节点，非finite拒绝。先原路径初始化完整v10；新增空间用局部CPU RNG seed39025，不消费时间初始化RNG。W0单位阵、Wo全零、其它Linear Xavier uniform、MLP bias0、embedding Normal(0,.02)、offset bias0。空间关闭与实际执行但Wo零两条exact合同保持；非target H不直接回写；时间和空间fresh联合训练。

新配置仅12task、900最大run-epochs/370400 updates，严格继承原主模型12task顺序及科学字段，只改revision/task ID/固定space规格和来源身份。原216断言保留，新增明确12项scope而非任意任务数。全12train/validation→全best冻结→12test各一次→封存；test标开发反馈、按原216加本版实际访问累计，不自动续训、重测或训练17基线。资源继续q1/T2、原batch；E_old=2Sg+Ss，E_new=4Sg+2Ss，是gather/logits主项2倍而非全模型倍数。delta_params=320(d_s-2)+12，分别5772/2892/2252。实现准备时的资源结论为“基于既有证据复用与差异评估接受；本轮未重新实测”，保留当时身份；之后本版已完成正式12-task，不能把旧探针峰值改名为新版峰值。v2诊断/补审已结束且获接受；历史v3边界见§11.2、v4见§11.3，历史v5见§11.4，不补GPU测量。未来实际OOM等按正式失败策略停止，不降batch或追加探针。

## 11.2 msgcond-v3固定实现与完成身份（历史；实现及完成后诊断已接受）

revision=`ch4_v10_bd_msgcond_v3`，scope=`m7-bd-msgcond-v3-12-v1`。保留histstate-v2来源及两个空间模块，B的geo=(0,1,2,4)、sem=(0,1)、4头×16维、Q/K/V、state、source节点/偏移对齐、联合softmax、图支持/self/padding/available全部不变。最终target H插点、原head/U、一次norm/denorm、完整时间U/V及fresh联合训练不变。

D每支只消费该支实际聚合消息m[B,12,N,64]。令r=[z;e;c]，严格采用a=condition[0](r)+F.linear(m,Wm)，gamma=tanh(condition[2](GELU(a)))，T=mW0+((mL)⊙gamma)R。geo/sem各自独立Wm[32,64]、无bias，共新增4096参数，各域相同；原condition首层weight/bias、GELU、第二层/bias、hidden32、rank8、W0/L/R、e16和Wo保持。r宽度Urban100/CHARGED91/PEMS89，a32、gamma8、T64。无m-z、rho、额外归一化/dropout/loss、horizon/lifting/lag gate或第三模块，不detach消息。

先完成v2全部共同参数的原构造和初始化，再注册两份直接零nn.Parameter；新增项不消费随机数。三profile共同初值和全局RNG exact一致，Wm均进入named_parameters/state_dict及原统一optimizer。Wm=0退回v2函数，已在相同合成非零Wo下验证D和完整输出exact；默认Wo=0时Wm首步零梯度属预期，合成非零Wo时两支梯度有限且非零。W0单位阵、Wo零及原局部CPU RNG seed39025保持，不加载旧checkpoint。

v2仅提取默认行为不变的分支工厂和condition_gamma(context,message)扩展点；B计算共用原代码。v3薄wrapper和精确revision分派独立，v1/v2/纯v10仍走原路径。定向合成CPU验收11个唯一用例、11次执行均通过（10新增＋1受影响v2稀疏/dense参考），含一次最小12-task合成监督器、全best冻结/test-once/封存；无真实观测、权重、GPU查询或真实optimizer更新。专门exact保持，普通参考沿原atol=1e-6/rtol=1e-5；不将合成结果称CUDA数值轨迹或生产恢复实测。

独立development-plan严格继承冻结v2原序12任务，除revision/ID/scope、D消息规格及来源/执行身份外科学字段不变；q1/T2、batch、seed2024、Adam/OneCycle/FP32、50/20与200/40保持，最大900 run-epochs/370400 updates。363项实际依赖绑定，不强套旧356。全12训练/validation→全best冻结→原序12test各一次→封存。上述准备计划已实际执行完成：12训练/12test、844 epochs/364276 updates，累计240开发test；本轮20模型共同池含240项整体/480项PEMS位置既有结果，不是新评价。

资源以v2正式12-task成功及既有q1/T2证据复用：权重/梯度/Adam双动量FP32新增64KiB；每支额外投影激活[B,12,N,32]，两支前向4096·B·12·N MAC，反向及临时量另评估，不增加attention邻居/lag主张量。按保守临时buffer情景最大额外271MiB，不是实测峰值或严格allocator上界，不只按参数量推全模型成本。结论：基于既有证据复用与差异评估接受；本轮未重新实测。未来启动仍核验合法GPU分配、归属和当前空闲显存，正式技术失败停止，不降batch或追加探针。

实现与原送审快照位于`amd-execution-evidence/m7/M7-BD-msgcond-v3-implementation-r1`，既有材料保持当时状态。后续实际closure/producer为`bbcc72dd85164e7ec874da35914e97abe9dc781c`；AUTH SHA=`864dba1d9b2f66352deec705c322dcece81aa6fc6de1931d39cb9b7103c4d25b`，计划SHA=`1ba756f36158b17848874af8958d89f609628006a9e64462ff66ca2e353a8a9a`。本轮新诊断见`M7-BD-msgcond-v3-postrun-diagnosis-r1`，不改封存complete/manifest/checksums、AUTH或363项绑定；无新模型运行、AUTH、attempt或commit。

## 11.3 forecastcond-v4固定规格与四个消融（历史；实现、完成后诊断及文档已接受）

revision=`ch4_v10_bd_forecastcond_v4`。先走完整时间路径：原norm→时间H[B,K=12,N,64]→native head+U的标准化多通道预测，取目标q[B,P,N]（不detach）。H不写空间增量；仅目标预测加delta_q后原完整多通道denorm一次，非目标预测不加增量，head/U/norm/denorm各一次，U/V及第三章源码不改。Urban四H仍各自P1独立任务，六城P1，PEMS真实P12；全参数fresh联合训练，不加载旧权重。

B严格复用v2/v3：geo offsets=(0,1,2,4)、sem=(0,1)，4头×16、原Q/K/V、20/11/9维history_state、source节点/偏移、图/self/padding/availability及联合neighbor×offset softmax。窄接口`aggregate`明确返回未经D的m_b[B,12,N,64]与valid_b[B,12,N]，旧forward仍调用原D，不能二次执行D。

D每支a_b=W_r([z;e;c])+W_m m_b，32维，保留v3首层bias、节点e16和零初始化W_m[32,64]。P1时u=0、不注册w_p；P12时u_p=2(p−1)/(P−1)−1。gamma_b[p,k,i]=tanh(W_2 GELU(a_b[k,i]+w_p u_p+w_q q[p,i]))，W_2为32→8含原bias，w_q及P>1的w_p为1→32无bias、两支独立。T_b=W_0 m_b+R((L m_b)⊙gamma_b)，W0 64→64、L64→8、R8→64，原bias规则不变。逐k先响应后汇总，不能先平均消息。

Theta[P,12]跨分支/节点/样本共享；A_b=safe_masked_softmax_k(Theta,valid_b)，有效支持和为1，全无效为零且forward/backward finite。最终w128→1无bias分两段w_b，delta_q=sum_b,k A_b dot(w_b,T_b)。生产采用dot(w_b,W0 m)+dot((Lm)⊙gamma,R^T w_b)收缩，历史投影一次，不物化完整[B,P,K,N,64]。读出/汇总/融合仍属D，不新增第三模块。

先完整初始化v3公共参数，随后移除旧Wo128→64参数注册及有效路径。Theta、w_q、最终w全零，W_m仍零；P12的w_p在隔离CPU RNG seed39026下Xavier，原公共初始化seed39025及时间全局RNG不变。最终w零与关闭路径均须对纯时间exact；首步只要求w梯度，合成一次更新后检查内层梯度，禁止串联旧零Wo。相对v3参数变化−8192+128+12P+64+64I(P>1)：P1为−7988、P12为−7792；参数减少不证明显存/速度改善。

固定revision后缀：`_uniform_relation_ablation`只把B在合法neighbor×offset内改均匀权重，保留V/状态/D/读出/融合；`_no_forecast_condition_ablation`只关闭w_pu+w_qq，保留历史/节点/消息条件、低秩、Theta和预测端融合，称“去新增预测条件”，不称去整个D或分别验证q/位置。仅本次原v1追加`ch4_v10_pdformer_him_v1_uniform_relation_ablation`及`ch4_v10_pdformer_him_v1_static_response_ablation`：前者仅均匀原关系，后者仅移除条件低秩增量、保留T=W0m；坚持v1 geo0/1、sem0、两维目标统计和历史H融合，无v2 state或v3 Wm。各消融fresh且公共参数初值相同；未参与前向的注册参数单列，不计有效容量。

实现送审时的小型合成CPU覆盖参数/RNG/exact、原始消息独立参考、P1/P12、目标/时间调用、safe mask、显式T与收缩forward/gradient普通容差、q/u条件及消融、梯度启动、旧分派和32-task分组监督。该实现准备阶段未读取真实checkpoint/观测/预测数组或执行真实GPU训练/评价；后续已按独立AUTH完成本版32任务。资源采用原q1/T2与batch，复用v3完整正式成功和历史余量，并核算P维条件激活/反向/临时量；不只按参数量判断。结论：“基于既有证据复用与差异评估接受；本轮未重新实测”。独立实施材料`M7-BD-forecastcond-v4-implementation-r1`，基点为v3文档closure `0e3ea7c646a588f8cb8a043f4d7ec1ffe2d3b112`，原准备时点index空、无正式AUTH/attempt；其后已完成精确closure及授权执行，实际producer为`7702237d043781f535f946cfe642331ba1dde1ca`，不回填原实施包Pending。当前只做完成后审计与文档更新，无新AUTH/attempt或实验。

## 11.4 lagreadout-v5固定规格（历史；实现与22任务诊断已接受）

本版继续现有两个空间部分B/D，不替换来源、不增第三模块。完整ModernTCN-U+V v10、原head/U/RevIN、标准化预测目标q[B,P,N]及最终目标预测加法插点完全继承v4，H不回写空间增量。q不detach，fresh联合训练，时间结构不变不代表训练后时间权重相同。K=12、4head×16、消息64、geo offsets=(0,1,2,4)、sem=(0,1)、原state/图/节点/availability保持；Urban/CHARGED/PEMS state_dim=20/11/9，PEMS任务仍H1/P12，Urban四H各为P1独立任务。

**B条件化lag校正**：每支共享一次Q/K/V、gather及含原offset bias的联合logits s[h,j,o]；必须保留v4原运算顺序得到m0，不能用分层重建冒称exact。另算 alpha[j|o,h]=safe_softmax_j(s)、mu[o,h]=sum_j alpha V、logZ[o,h]=guarded_logsumexp_j(s)、pi0= safe_softmax_o(logZ)，mu[o]拼接四头为64维。a[o]=Uz[z;c]+Um mu[o]+bias；e[p,o]=E GELU(a[o]+wq_B q[p]+wp_B u[p])；pip= safe_softmax_o(logZ+e)；m[p]=m0+concat_h sum_o((pip−pi0)mu[o,h])。receiver仅[z;c]，不加node embedding。q/u在GELU前混合，不改成softmax会消去的共享线性加项；P>1时u=-1+2p/(P−1)，P1无wp_B。每支Uz[32,64+d_s]、Um[32,64]、bias[32]、wq_B[32,1]、E[4,32]，P>1再加wp_B[32,1]，只有指定bias。新能力来自per-lag消息与非线性条件校正；logZ竞争仍保留，不能称完全解除候选数量/匹配强度效应。同lag内相对邻居权重不变，不恢复完整邻居分布、图外或窗外信息。

**D的p/k专属读出**：用m[p,k,i]进入原D，gamma=tanh(W2 GELU(Wr[z;e;c]+Wm m[p]+wq_D q[p]+wp_D u[p]))，T=W0 m+R((L m)⊙gamma)，rank8/width32/e16及原W0/L/R/condition保持。A_b[p,k,i]=safe_masked_softmax_k(Theta[p,k],valid_b[k,i])；新增Omega[2,P,12,64]，delta_q=sum_b,k A_b*(dot(w_b,T_b)+dot(Omega[b,p,k],T_b))。仅目标预测增加delta_q后走原完整denorm一次。原w收缩顺序不变，Omega项单独收缩再加，生产不物化T[B,P,K,N,64]。 Omega修后FP32实现采用sum(W0(m)⊙Omega)+sum(R((Lm)⊙gamma)⊙Omega)，在单p内分别投影再归约，不先计算Omega@W0或Omega@R；不拼出完整T，不改旧共享w算序。no_lag下W0(m0)每支只算一次并保留原梯度；shared_readout不执行Omega投影。新增计算与autograd跨全部P、两分支保存的64维投影量纳入资源差异，不只按单份临时量估算；参数、初始化/RNG、生产FP32/AMP/TF32和科学合同不变。w+Omega常量分量有参数冗余，注册参数不是独立功能维度；该参数化本身不作为创新，不宣称增加native head或U输出秩。m随P变化会增加D投影成本，不以参数量代表全模型成本。

**初始化、空支持与精确合同**：先完成v4全部公共初始化，再用隔离CPU RNG子流39027注册新B参数，Uz/Um/wq_B/wp_B Xavier，bias/E/Omega零；实验seed仍2024、外部RNG及公共初值逐字节不变。E=Omega=0且旧w人为非零时正常新路径前向exact恢复v4。空lag须在logsumexp/softmax前有限guard，非法权重/消息零、空分支输出零且前后向finite；不靠epsilon、非法self或放宽mask。p无关投影在循环外，禁止P倍gather及[B,P,K,N,S,O,64]张量。增参Urban B9856+Omega1536=11392；CHARGED9280+1536=10816；PEMS9216+18432=27648，均与合成实例核账一致。

**两个fresh消融与缓存第四角**：`ch4_v10_bd_lagreadout_v5_no_lag_correction`关闭新B校正、m=m0而Omega开；`ch4_v10_bd_lagreadout_v5_shared_readout`关Omega、保留新B及旧w/Theta/全部D条件。二者注册参数保留，实际生效参数分列。双关闭直接走不变v4空间forward，只作等价与缓存来源映射，不入fresh队列；5项v4控制保持原producer/task/scalar SHA。功能/初始化/科学合同等价不保证未来重训逐位复现原指标。四角为11/01/10/00，Urban仅四H等权、PEMS08整体及全部位置；交互I_E=E11−E10−E01+E00使用同一误差尺度或固定分母，单seed描述不称显著。CHARGED和PEMS04无完整四角，不作相同归因。

## 11.5 globalroute-v6历史已审执行规格（27-task及完成后诊断已接受）

**接口与来源取舍**：采用§4.2的前置stem target注入，不用v5 lag校正/q/u/Theta/Omega，不用geo/sem硬支持，不增第三模块。B计算思想按ChatGPT指定的[Efficient Attention, arXiv:1812.01243](https://arxiv.org/abs/1812.01243)，完整历史关系组织参照[D2STGNN, arXiv:2206.09112](https://arxiv.org/abs/2206.09112)；比较名单为STAEformer、AGCRN、Graph WaveNet、MTGNN、Crossformer。实现送审时仅读取前两者官方摘要页，未新读全文或比较名单论文，不冒称文献复现/重新选型；精确公式以本次获批规格为准。D是本项目HimNet启发的条件响应家族，不是原生HimNet公式或整网复现。该版实验与同版消融见迁移前原合同 §10.H6D 及 M7 历史记录；不将技术完成宣称为创新成立或效果达标。

**B公式**：K12、64消息、4heads、每head16routes×16value。S[B,12,N,64]来自原stem target；c直接复用history_state（Urban20、CHARGED11、PEMS9），a=target availability bool[B,12,N]。`t_i=GELU(Wh vec_k([where(a,S,0);c;float(a)]))`，按k和原特征顺序展开，Wh[32,12*(65+ds)]有bias。E_R/E_S[N,16]独立；`route_query=Wq[t;E_R]`、`route_key=Wk[t;E_S]`，两者无bias [64,48]，reshape为4×16。`alpha_ihr=softmax_r(query)`；`beta_khrj=safe_softmax_j(key_jhr,a_kj)`；`value=WV[S;c]`无bias[64,64+ds]→4×16。`context_khrd=sum_j beta_khrj value_kjhd`，`m_kihd=sum_r alpha_ihr context_khrd`，concat为64。

包括self、不减对角线或1−Aii归一化；不同样本独立。全空源先finite guard再softmax并显式清零，receiver不可用时注入为0；无epsilon/clamp/nan_to_num补救。a不是全变量可靠性，0不是缺失；c保留原填补/摘要语义。Q/K在窗口内共享，k差异来自源mask归一化；隐式每head关系rank≤16，不是任意图或dense softmax(QKᵀ)的exact替代。生产只收集/分发，无N²、无P循环。每k的WV投影各一次，逐k/head矩阵乘保留因子化计算；代价包含12个投影调用及累加，不承诺比单flatten GEMM更快。

**D公式**：`gamma=tanh(W2 GELU(W1[S;m;c;E_R]))`，W1[32,144+ds]与W2[8,32]有bias；`T=W0 m+R((L m)⊙gamma)`，`Delta_H=Wo T`。W0[64,64]、L[8,64]、R[64,8]、Wo[64,64]无bias。全空间仅最终Wo零、W0单位阵；其余linear Xavier、bias0，两个embedding Normal(0,.02)。先原样构造时间模型，再隔离CPU子流39028构造B/D并恢复调用者RNG；实验seed仍2024，全部fresh联合训练。W2/L/R不得同时零；Wo首步梯度有效，上游首步零为预期。

**三个消融**：`_self_only`用m=WV[S;c]绕过跨节点聚集/分发，保留D/前置注入和全部注册参数，名为去跨节点通信；不把原训练BN当作B/D显式通信。`_static_response`固定gamma=0、不执行condition/L/R，保留B/W0/Wo及前置注入，名为去D条件调制。`_late_injection`仍只从原stem S/c算一次Delta_H，原block消费未注入H0，在block输出target加增量后head/U；比较F(H0+Delta_H)与F(H0)+Delta_H的插点，联合训练后增量数值不保证相同。三者公共初始化及参数注册一致；注册数与生效数单列，不新增双关闭fresh或旧消融。

**参数与代价**：相对纯时间，B=35232+448ds+32N，D=14120+32ds，总49352+480ds+32N；实际实例独立核对，和v5净差另见parameters.json，不能把此总数写成相对v5增参。self_only未生效history/E_S/Q/K；static未生效condition/L/R。主要传播O(BKN×4×16×16)；完整历史摘要另有O(BN×12(65+ds)×32)，value/D及原时间block照算。保存beta[B,12,4,16,N]、mask/softmax、摘要、value/D、融合H副本及反向临时量；无P响应展开。原实现资源评估时旧余量不等于v6实测；其后用户启动的initial admission及正式运行已完成。本轮只比较保存的worker成本，不追加GPU查询或将其冒称独立GPU性能实测。

**能力与风险**：扩大全节点支持并在原时间block前提供消息，可能让原时间/变量交互利用空间输入；同时低秩路由可能过平滑、完整历史摘要可能丢细节、共享Q/K无法逐k按内容另选关系，原填补状态可能影响关系。跨节点信息也可能伤害局部域；late与self/static仅检验所定义干预，不识别全部内部责任。不能由新支持推出道路方向/物理cost语义、窗口外信息或已有效果。三种消融只在Urban四H/PEMS08，城市与PEMS04无同样因果证据。效果由完整实际结果交用户判断。

## 11.6 contextread-v7固定规格（历史：实现、22fresh及完成后诊断已接受）

**唯一变化与接口**：B从v6原始receiver logits ell[B,N,4,16]出发，增加汇聚内容条件分发；不取log(旧alpha)，不改原v6 relation API。原stem S[B,12,N,64]和既有c[B,12,N,ds]（Urban20、CHARGED11、PEMS9）输入Wc=Linear(64+ds,64,bias=False)，reshape为u[B,12,N,4,16]。原collector beta[B,12,4,16,N]与每k独立WV投影V[B,12,N,4,16]保持：

```text
C[b,k,h,r,d] = sum_j beta[b,k,h,r,j] * V[b,k,j,h,d]
u[b,k,i,h,d] = heads(Wc concat(S[b,k,i],c[b,k,i]))
score[b,k,i,h,r] = ell[b,i,h,r] + dot(u[b,k,i,h,:],C[b,k,h,r,:])/4
alpha_new = softmax_routes(score)
message[b,k,i,h,d] = sum_r alpha_new[b,k,i,h,r] * C[b,k,h,r,d]
```

C在score和value两条路径都可微；full即使Wc=0仍执行新图，不按权重值回退。新query不加ER；原ell和D中的ER保留。source_softmax直接复用v6全空源finite guard，源集合空时C/message/delta均0；receiver按原target availability屏蔽。a不是全变量可靠性、0不是缺失；c填补/摘要语义不变。无N×N生产分配、无P循环/预测q/u/Omega、无未来或窗外信息，无新温度/gate/Norm/MLP/dropout/loss。

**D及注入不变**：`gamma=condition([S;message;c;ER])`，`delta=Wo(W0(message)+R(L(message)*gamma))`，rank8/width32及全部bias、初始化沿v6。主模型原norm→stem→一次B/D→target H0独立融合→原block(flat,Z)→head/U→denorm；所有原模块调用次数不变、无detach。非target保护仅指注入瞬间，后续原FFN2可改变。late仍从原stem算一次delta，在block后注入，不用最终H重算；各变体fresh联合训练不保证最终权重或delta相同。

**初始化与参数**：先完成v6全部公共构造/初始化，再在隔离CPU RNG子流39029中构造并清零Wc，恢复外部RNG；v6私有子流39028及experiment seed2024不变。公共参数字节、注册相对顺序、BN初值及外部RNG一致；无额外优化器组。仅新增Wc[64,64+ds]，Urban+5376、CHARGED+4800、PEMS+4672。B注册量=`35232+448ds+32N+64(64+ds)`，D保持`14120+32ds`；空间总量=`53448+544ds+32N`。逐任务完整模型、空间注册与实际生效量见parameters.json，不把缓存v6成本/容量写成v7实测。

**两个fresh消融和一个缓存控制**：`_static_response`不执行condition及L/R，只算Wo(W0(message))；不是gamma=1或删除整个D，相关参数仍注册。`_late_injection`保持新B/D输入定义，只改变前/后block插点。`_no_context`显式跳过Wc/新score，直接调用未改的v6 aggregate/relation；Wc grad=None且不建立Adam状态，不伪造零梯度。5项缓存为v6 full Urban四H与PEMS08(H1/P12)，绑定原producer `6f6780b3ca4b4500584873ccb06d0332af954ea8`、计划/AUTH/complete/manifest/冻结best/claim/收据及SAE/SSE/count，不读权重、不重test，不制造fresh收据。v6 self_only仅历史机制证据，不作为本版干预。

**能力、来源与成本**：新增能力是当前接收S/c对实际route内容C的非线性softmax分发选择；同一输入下每head仍经16条route分解，rank≤16，不是任意dense softmax或突破秩上界。相同route内容时score可能只产生共享常量，不要求该退化情形有路由收益。多路径共同训练的跨域取舍现由完整结果及同版消融诊断；路由相似性及内部责任仍未知，不能预称效果达标或创新成立。[Efficient Attention Eq.(3)–(4)](https://arxiv.org/html/1812.01243v10)的因子化思想与softmax非exact限制、[Set Transformer MAB/ISAB Eq.(6)–(10)](https://proceedings.mlr.press/v97/lee19d/lee19d.pdf)的内容汇聚/读取、[Agent Attention Eq.(3)–(4)](https://arxiv.org/html/2312.08874v3)的代理A与聚合内容VA区分已定向读取官方正文；本版把C用于score是本项目固定改造，不复制其完整模型或附加结构。

传播仍O(BKN×4×16×16)，增加Wc投影O(BKN(64+ds)64)、全K score/softmax[B,12,N,4,16]、C参与score反向及拼接/保存。沿原v6正式成功、资源准入与余量，差异场景包含全部K和两条C反向依赖、原时间激活及optimizer，最小估计剩余约27099.88MiB；这是静态场景，不是实测峰值或上界保证。资源结论“基于既有证据复用与差异评估接受；本轮未重新实测”；不预言加速，不改q1/T2或batch，不查询GPU。计划22fresh＋5cached、九组和1700/681400上限见原 v7 计划；该实现送审时未stage/commit/push、无正式AUTH或负载的历史边界保留在原包；随后已完成实际closure/AUTH及运行。v7 的历史诊断已获审核，详见迁移前原合同 §10.7。

## 11.7 calread-v8已执行规格（实现与诊断已接受）

**信息流与两轴**：ChatGPT已固定“完整时间编码读取”和“新增显式合法历史日历”两轴；Codex不再选论文、B/D、宽度、插点或矩阵。X[B,12,N,C]经原RevIN norm/stem得H0[BN,C,64,12]，执行原`H=T(H0;flat,Z)`一次。full/no_calendar以H的target视图S_H[B,12,N,64]统一作为B摘要、WV、Wc及D接收输入；stem_read与双关闭以原stem S_0算delta，严格先delta再block，复用原v7 late顺序。四角均clone H、仅target加delta，再原native head/U/完整多通道denorm各一次。非target保护限定注入瞬间；不改V内部、原残差/BN、第三章G5/R4或U/V结构，不冻结fresh联合训练的时间参数。availability仍为target_valid[B,12,N]，不能因读H改为全true；c继续原pre-RevIN processed history_state 20/11/9维与原x/C/统计。

**新增历史接口**：仅显式传入GraphWindows既有history_calendar[B,12,2]，列为TOD和DOW。Urban/CHARGED每天M=24，PEMS M=288；索引为round(TOD*M)，验证finite、0≤TOD<1、整数槽范围0..M−1、距整数≤1e−4，DOW为finite整数0..6；不clip/mod纠错、不重建冻结时间轴。E_tod[M,8]与E_dow[7,8]形成g[B,12,16]，B编码且D复用，不是第三模块。不消费future_calendar、y、未来观测或窗口外信号。Urban原x/c五项日历保留，no_calendar只关闭新增通路；PEMS/CHARGED新增消费既有合法历史身份，不推定旧性能根因或比较不公平。

```text
h_pre[b,i] = history_linear(vec_k([where(a,s,0);c;a]))  # 原bias
summary[b,i] = GELU(h_pre[b,i] + A_B(g[b,11]))
ell,beta = 原query/key+ER/ES、有限source mask归一化(summary)
V = 逐k WV([s;c]); C = beta @ V
u = heads(Wc([s;c]))
alpha = softmax_routes(ell + u @ C^T / 4)
m = heads_concat(alpha @ C), 按receiver availability屏蔽
pre_D[b,k,i] = condition[0]([s;m;c;ER]) + A_D(g[b,k])
gamma = tanh(condition[2](GELU(pre_D)))  # 原W2及bias
delta = Wo(W0*m + R((L*m)*gamma)), 无效receiver注入0
```

A_B/A_D均Linear(16,32,bias=False)；A_B每窗口投影一次广播N，A_D每k投影一次广播N，不在value或Wc追加日历。4heads×16value、每head16routes、width32/rank8、节点embedding、原W0/L/R/Wo/condition bias与数值归约保持v7，C在score路径可微，不detach。全空source保持原softmax前finite guard，C/m/delta=0；不加epsilon/nan_to_num、门、温度、Norm、Dropout、loss或预测头。无N×N/P循环、q/u预测前跑或第二次block。日历在GELU前和节点历史交互，一般可改变源间相对分数，并非共享线性logit常量；节点/参数退化可能消去作用，不保证效果。固定输入每head仍经16条route分解，不称dense softmax等价或秩瓶颈已证。

**初始化与关闭**：完整v7公共构造/初始化后，在`torch.random.fork_rng(devices=[])`的CPU39031子流构造新增表和投影，恢复外部RNG；experiment seed2024与v6/v7私有初始化不改。表Normal(0,.02)，A_B/A_D零、无bias，原Wo零。新增Urban/CHARGED1272、PEMS3384；空间注册总数=`53448+544*ds+32*N+8*(M+7)+1024`，B分配两表+A_B，D增加A_D。no_calendar显式绕过日历图，四个新增参数grad=None，不用零输入假装关闭；开启即使投影全零也执行新图。双关闭直接调用未改v7 late forward/aggregate/D，不重写数学等价替代；日历中间量仅显式参数传递，无跨forward module临时状态。

**矩阵与缓存**：full=H读/新日历开12fresh；no_calendar=H读/新日历关5fresh；stem_read=stem读/新日历开5fresh；no_calendar_stem_read仅缓存原`ch4_v10_bd_contextread_v7_late_injection`的UrbanH3/H6/H9/H12与PEMS08 H1/P12。五项真实producer为`M7-BD-contextread-v7-implementation-r1/run-v7-r1`/`7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`，不替换为v7full/v6/no_context；plan/AUTH/complete/manifest/claim/best/receipt/scalar来源绑定，best只stat，不读权重。共同初始化/注册相对顺序/外部RNG、train/eval输出/BN、公共具名梯度/clip、四步Adam具名状态/OneCycle exact已验；新增未用参数不建立Adam状态。CPU等价不冒称真实CUDA轨迹重演或未来重训指标必然逐位相同。缓存不进入调度，无新claim/test/成本。

## 11.8 slotroute-v9固定规格与实验边界（已执行）

四角均从原RevIN、stem、完整时间block各一次得到的H读取target视图S[B,12,N,64]。历史状态c为原pre-RevIN的20/11/9维，a为原target_valid；仅使用既有历史TOD/DOW及24/288槽校验。沿用calendar_B(g_last)、calendar_D(g_k)、节点身份、WV逐k投影、Wc、原分发ell。D按v8的原gamma、W0/L/R/Wo计算，clone H后仅target注入一次，原native head、U、完整多通道denorm各一次。保持G5/R4、U/V、残差、BN与原dropout，时间参数参与fresh联合训练。

A在原窗口来源分数L[b,h,r,j]上加Z[h,r]·V[b,k,h,j]/4，用同一V同时求分数和聚合值。按a在来源j轴归一化得到beta，C=beta V，形状[B,12,4,16,16]。Z[4,16,16]共1024个参数。两有效来源的对数权重比从L_j−L_l变为L_j−L_l＋Z·(V_kj−V_kl)/4，可以随k改变；相同的来源增量会消去。包括self，空来源先保护softmax输入再输出零。

T按每个batch/head/route独立处理C。live_t表示该槽至少一个来源有效。对于live_k，J={t≤k且live_t}；s_kt=C_kᵀ M_h C_t/4＋λ_hr[k−t]，其中λ_hr[0]固定零。C̃_k=C_k＋Σ_{t∈J}(softmax_J(s)_t−softmax_J(0)_t)C_t。当前空槽输出零，单合法槽保持C。匹配用ell＋Wc([S;c])·C̃/4，分发值也用C̃，接收端依原availability屏蔽。M[4,16,16]及λ[4,16,11]合计1728个参数。同一head各route共享M，各route单独学习11个相对偏置。无预测轴循环、节点两两矩阵或新增模块。历史方向t≤k限于该内部算子，H和窗口摘要仍消费完整历史窗。

v8公共初始化之后直接注册三个全零张量，合计2752，无新增随机抽样。零M/λ令合法softmax与均匀项相消；Wo非零时，非恒定消息可使M、λ、Z收到梯度。真实Wo零初始化下首步上游受阻。四角注册相同参数；仅A关/T关/双关分别停用1024/1728/2752，双关沿原v8 full计算次序及D前向，缓存保留其真实producer和test身份。固定输入、固定权重时每头每个(k,t)节点对映射仍通过16条route；整网另含非线性和跨变量时间路径。动态来源可能削弱跨槽route的一致性，中心化差分也可能放大噪声；跨域收益和对长位置差距的影响仍待实证。

后审沿用§10.1。固定17参照＋full为正式18池，另报v8、纯时间v10及完整历史共同池；10个时空模型子池仅用于内部机制诊断。Urban主模型列四H与等权综合，消融正文只列等权综合；PEMS04/08列整体及全部位置，PEMS08四角分近远期和领先差距。CHARGED列六城对v8和纯时间v10的MAE/MSE、等权macro及城市贡献。四角E(A,T)记录同尺度条件差异E10−E00、E11−E01、E01−E00、E11−E10，交互I=E11−E10−E01＋E00，另列相对full的误差变化。单seed、局部消融和开发test限制保留；full最优并不能确定每个位置的交互符号。论文完整主比较一张表，跨页同号；历史版本只作内部诊断。效果由用户判断。

## 11.9 sourcelag-v10 历史已执行规格与结果

本节 v10 是第四章空间模型 `ch4_v10_bd_sourcelag_v10`。结构起点为 §11.7 的 v8 full。第三章纯时间 ModernTCN-UV-v10 继续作为同一基线，时间参数与 B/D 一起 fresh 联合训练。v9 保留其生产身份并参与内部主比较。各域执行同一结构。

**控制与载荷。** 历史长度 K=12，4 头，每头 16 路、16 个 value 通道。S[B,12,N,64] 取完整时间 block 输出的目标视图；X=[S;c]，c 取 pre-RevIN 状态，三域 ds=20/11/9。a 取 target_valid，真实零仍合法。ES、ER 各为原 16 维源、接收节点嵌入。v8 历史 TOD/DOW 及 24/288 槽校验、关系摘要的 calendar_B(g_last)、D 的 calendar_D(g_k) 保留。各开关均执行原始 ell、beta、逐槽 V0=heads(WV X)、C0=Σj beta·V0、u=heads(Wc X) 与 alpha=softmax_r(ell+u·C0/4)。图外信息、未来日历和观测均不进入。重新训练允许公共权重变化。

**源身份仿射 I。** F_s、F_b 各 [64,16]，无偏置。对源 j 的通道执行 VI=(1+tanh(F_s ES_j))⊙V0+F_b ES_j。尺度与偏移跨历史位置共享。开启时 CI=Σj beta·VI；关闭时直接取 CI=C0。alpha 和接收端时间分数始终以 C0 打分，CI 只承载读出的内容。在固定的等权双源例子中，交换两个观测时，乘性项产生与 (scale₁−scale₂)⊙(V₁−V₂) 成比例的差；当观测相同，源比例仍可通过相异 shift 改变载荷。I 的单项对照只检验整个仿射通路。

**接收端历史读取 R。** W_R[64,64+ds] 无偏置，L_R[4,11,16] 只注册滞后 1…11 的向量，滞后 0 固定零。qR=heads(W_R X)。对于 J_k={t≤k 且 any_j a_tj}，分数 s_khirt=(qR_khi·C0_thr+ER_i·L_R[h,k−t])/4。d=softmax_J(s)−softmax_J(0)，两者的精度、轴、遮罩与全空保护相同。消息 m_khi=Σr alpha_khir CI_khr + Σr,t alpha_khir d_khirt CI_thr；R 关闭时只算首项。空集在 softmax 前保护，非法位置清零，单合法时刻及恒定载荷的中心化校正为零。逐 k 在路由×历史轴进行矩阵归约，无 N² 关系、无节点×路由×时间×值通道的展开、无预测位置循环。不同接收节点可在同一路由上产生不同的带符号修正。该读取仅限制 t≤k；H 与关系摘要仍见完整合法历史窗，不能由此识别逐边物理时滞或未来步特有选源。

**响应与初始化。** 头拼接后按 a 屏蔽，D 沿 v8 的 gamma=calendar_gamma(S,m,c,ER,g) 和 Wo(W0 m+right((left m)⊙gamma))。仅在 block 后 clone H 并向目标切片加一次增量，原 native head、U、完整多通道 RevIN denorm 各一次。保持 G5/R4、原 stem、BN、dropout 和非目标切片注入瞬间的字节。公共初始化后依序追加全零 F_s、F_b、W_R、L_R，不消耗 RNG。I 增 2048；R 增 64(64+ds)+704；Urban、CHARGED、PEMS 的 B 注册增量分别 8128、7552、7424，D 增量零。关闭的参数保留注册、无梯度或 Adam 状态。Wo 初始为零可阻断首步上游主损失梯度；已用非零 Wo 单独验收。

**计划与后审。** E11=full 12 fresh；E01=no_source_value（仅 R）、E10=no_receiver_lag（仅 I）各 5 fresh；E00 双关直接走原 v8 full，引用其 Urban 四 H 与 PEMS08 五项既有收据，新增评价与成本均为零。九组顺序为 Urban 的 full 四 H、仅 R 四 H、仅 I 四 H，再逐城 AMS、JHB、LOA、MEL、SPO、SZH 的 full，再 PEMS04 full，最后 PEMS08 的 full、仅 R、仅 I。每组全训练验证、全部 best 冻结、同序 test-once、技术核验后再转组。22 fresh 上限 1700 epochs、681400 updates；实绩为 1594 epochs、667574 updates，训练 worker elapsed 合计 89190.274603 秒。九组 44 波完成；累计开发 test 从 387 增至 409。初始采用与 v9 对应任务逐字段一致的 §13–16 科学设置、q1/T2 和原 batch。技术失败停止后续；中途指标不改变合同。

v10 当轮按 §10.1 比较固定 17 参照＋该版 full、历史完整池、v8、v9 与纯时间 v10。论文主比较保持一张表，跨页同号。Urban 消融正文只列四 H 等权综合，PEMS08 列整体、P1–12 和近远段。报告 E10−E00、E11−E01、E01−E00、E11−E10、同尺度 I×R 差分 E11−E10−E01+E00、消融相对 full 百分比及双开相对双关变化。v9 T-only 仅作历史参照。PEMS04 与六城没有当版四角，单 seed 开发 test 不支持统计显著性、站点责任或时滞归因。效果由用户判断。

实际代码 producer 为 `a821a48d5988b136a72f0e504fe1606f32953863`，批准的公共文档提交为 `dff4fc0199b314218a504fd13ba7dbf1c26e7938`。PEMS04、PEMS08 在固定 18 池的 MAE/MSE 名次分别为 6/6、7/7；PEMS08 全部位置双指标均落后 v8 和 v9。仅 R 的 Urban 四 H 等权误差最低，PEMS08 则以 v8 双关最低。六城综合双指标相对 v9 退步，各城方向有别。用户仍不满意效果；本轮不作最终选型。[逐位置和跨版本诊断](../amd-execution-evidence/m7/M7-BD-sourcelag-v10-postrun-diagnosis-r1/REPORT.md)。

## 11.10 pairscale-v11 历史规格与对照

模型键 `ch4_v10_bd_pairscale_v11`。科学基点为 §11.7 的 v8 full，代码基点为 §11.9 的实际 producer。无 v9 A/T 或 v10 I/R。每项 fresh 重置模型与优化器，完整第三章 ModernTCN-U+V v10 G5/R4 时间参数与 B/D 从头联合学习。只用原 x、target_valid 掩码 a[B,12,N]、原历史日历 TOD/DOW（24 或 288 槽）及身份。零值有效，不加图、筛选、未来信号、窗外字段或辅助损失。

**B 的 pair 读源。** 以完整时间编码的目标 S[B,12,N,64] 与 pre-RevIN 原状态 c 拼成 X，UrbanEV、CHARGED、PEMS 的 ds 分别为 20、11、9。u[B,N,32] 仍由整窗有序 [where(a,S,0),c,a] 的原线性层加 calendar_B(g_last) 后经 GELU 得到。按原节点顺序取 ER、ES 各 16 维。逐 k 的同一份 V=heads(WV X)[B,12,N,4,16] 保持 v8 归约顺序。原 beta 的合法源软最大、C=beta V、alpha=softmax_route(ell+Wc(X)·C/4) 和 G=alpha C 保留，空源按 v8 保护。

独立无偏置 Wq、Wk 各 48→64，Q=heads(Wq[u;ER])，K=heads(Wk[u;ES])。每窗一次 F=exp(8 phi(Q) phi(K)^T)，phi(x)=x/sqrt(1+Σ_d x_d²)。四头各 16 维。固定样本和头，den_ki=Σ_j F_ij a_kj，T_ki=Σ_j F_ij where(a_kj,V_kj,0)/den_ki。零分母先替换为 1 再显式清零该消息。合法自源保留。把每源每头 12 份 [masked V,a] 打包成 [B,4,N,204]，一次乘 [B,4,N,N] 核还原逐槽分子、分母，禁止 K 套关系、边×值张量或按 P 重算。Wg 为带偏置的 (64+ds)→4，λ=sigmoid(Wg X+bg)。逐槽逐接收逐头融合 m=(1−λ)G+λT，接收无效清零，拼接成 64 维。原条件矩阵 alpha beta 每头秩至多 16，指数核可超出该界。基础分数跨槽共享，逐槽变动来自可用源及门。实际秩、利用和效果未知，无道路传播断言。

**D 的 contrast 读出。** gamma=tanh(W2 GELU(W1[S;m;c;ER]+b1+calendar_D(g_k))+b2)，宽 8。delta_H=Wo(W0 m+right(left(m)⊙gamma))，无效接收清零。在 H 的 clone 上仅向 target 加一次 delta_H。原 native head、U、完整原 RevIN denorm 后得到目标 Ybase[B,P,N]。共享同一次 gamma 和无偏置 left[8,64]。Vself 是聚合前同节点四头 V 的拼接。z=where(a,(1+gamma)⊙left(m−Vself),0)。按 k 主序再按通道将 z 展成 96 维，无偏置 Wout 一次映射到 P，转置得 r[B,P,N]。EV 单点 P=1，PEMS 联合 P=12。无末槽二次遮罩，全窗无效时 r=0。该读出属于 D，wrapper 只处理轴、尺度和加法。

full 与 no_pair 在训练集标准化目标尺度取 Y=Ybase+r。receiver_scaled 仅改成 Y=Ybase+sigma·r。sigma[B,1,N] 取本次原 RevIN norm 的 detached target stdev，affine=0、subtract_last=0、eps=1e−5、总体方差。无二次逆变换。固定权重与输入时两式差 (1−sigma)r，对 r 的局部导数分别为 1 与 sigma。训练后差异含适应和优化。原状态已有历史统计，差分不提供新观测。spatial_disabled 绕过两种贡献。

**初始化与规模。** v8 公共构造后隔离 CPU 随机流 39034，依次构造 Wq、Wk、Wg、Wout，随后前两层依序 Xavier uniform，门权重与偏置、Wout 全零，恢复外部 RNG。实验 seed 2024。初始门 1/2，原 Wo 为零。初始预测对齐不代表训练等价。各组同注册，B 增 6144+4(65+ds)，D 增 96P，共增 6580/6544/7592。关闭项不进图。q1/T2 与 §13–16 统一设置不变，按二次矩阵、反向保存与工作区评估资源。

**调度与后审。** full 原 12 项，后缀 `_no_pair`、`_receiver_scaled` 各 Urban H3/6/9/12 和 PEMS08 五项。Urban 组及 PEMS08 组按上述模型顺序执行，Urban 组内每模型按 H 升序，九组共 44 波。另有 v8_reference 五项只引用原 v8 full，绕过 pair 和新增读出，不派发、不新建 claim 或评价。实绩为 22 项训练、1569 epochs、665994 updates、22 次新 test，未发现额外访问，累计开发 test 由 409 增至 431。

按 §10.1 比较固定 17＋full、纯时间 v10、v8、空间 v10 及内部历史完整池。论文主比较跨页同一表号，不展示版本演进。Urban 消融正文和图仅四 H 等权，PEMS08 保留整体、全部位置及近远段。full 对 no_pair 检验新 D 下直接读源与融合的净作用，full 对 receiver_scaled 只比较显式 sigma 缩放。以 full 为分母报告 100×(消融误差/full误差−1)，正值更差。以 v8 误差为分母辅报 no_pair 和 full 的变化，分别反映原 B 下新增读出和整套改造。零分母记空。缺少 pair 开且无 contrast 的角，不算因子交互，不分离 Q/K 与门。CHARGED 和 PEMS04 无同版消融。分别检查 EV 和 PEMS 的尺度差异，不能预设波动分布、误差责任或采用门槛。

来源与限制见[实现报告](../amd-execution-evidence/m7/M7-BD-pairscale-v11-implementation-r1/REPORT.md)。参考 STAEformer、FLatten 的时空表示与秩讨论、QK normalization 的范数约束、异配图的差分思路和 RevIN 假设讨论。具体核、融合和尺度对照为项目设计。以下为单 seed 开发反馈，不作独立盲测或最终采用结论。

**生产与结果。** 代码提交 `510b916ace3dc0bce08f869f112e688cf44f0653`，公共批准提交 `3ba8b53e4feed13c9166be0e121b386daea6933e`，正式 AUTH 的 SHA-256 为 `054e10a79cbead7c9777463b4546aa74bf3a1df372abf934a1485cc6c341aa0f`。见[本版审计与跨域诊断](../amd-execution-evidence/m7/M7-BD-pairscale-v11-postrun-diagnosis-r1/REPORT.md)。相对空间 v10，PEMS04 的 MAE/MSE 降 4.270%/6.376%，固定池名次 6/6 到 3/3。PEMS08 降 3.833%/6.053%，7/7 到 4/3。相对 v8，两域各 12 位置双指标均改善，对 STAEformer 的剩余差距多在中后段。Urban 四 H 等权相对空间 v10 升 8.967%/3.599%，CHARGED 六城等权 MAE 升 17.810%、MSE 降 1.122%。

当版 full 在 Urban 综合和 PEMS08 的验证与冻结 test 均双优于 no_pair，支持当前 D 下直接读源与融合的组合收益。receiver_scaled 相对 full 的 Urban test 降 8.331%/3.174%，PEMS08 升 1.858%/2.897%，验证同向。独立训练含参数适应和选轮差异，不能从终点差值反推 σ 分布或样本责任，不外推六城及 PEMS04 的单因素因果。

**冻结验证。** D11 诊断文档按审核字节提交至 `18b1d1303f9e3ac70b7d7b18391fdef9283284c6`。随后 [S11 配对统计](../amd-execution-evidence/m7/M7-BD-pairscale-v11-scale-validation-r1/run-validation-r1/matched.csv) 显示，固定 full 权重直接乘 σ 使 Urban 等权和 PEMS 两域双指标都变差，而独立训练的 scaled 在 Urban 更好。六城即时 MAE 与 MSE 方向分歧。推理干预、训练适应与选轮须区分，详见唯一 M7。取证未增加开发 test。

## 11.11 scaleread-v12 已执行规格与对照

科学基点与代码基点分别为 §11.10 的 full 与其 producer `510b916ace3dc0bce08f869f112e688cf44f0653`。保留整窗直接指数核、共享路由、混合门、日历、同一载荷、合法 self、原 availability 及空源保护。无新输入，无新增 N×N。D 隐藏响应、插点、left、gamma 与第三章完整时间路径不变。每项 fresh 从共同初始化联合训练，不载入历史权重。

**D 预测读出。** 令 a 为原有效历史掩码。沿原路径计算 z=where(a,(1+gamma)⊙left(m−Vself),0)，形状 [B,12,N,8]。按节点转为历史槽优先、通道次序展平的 f[B,N,96]。原 contrast.weight 即 W[P,96]，只增加独立 A[P,96]，均无偏置。A 全零注册，不消耗公共随机流。r0=linear(f,W)、r1=linear(f,A) 均由 [B,N,P] 转至 [B,P,N]。同次 RevIN norm 的 detached 目标 stdev 从 [BN,1,C] 还原为 σ[B,1,N]，统计和 epsilon 沿 §11.10。按 FP32 顺序取 correction=r0+g(σ)·r1，Y=Ybase+correction。Ybase 是原 hidden 注入、native head、U 和一次完整 denorm 后的目标预测。原 r0 与基础路径不乘 g。所有输出仍在训练集标准化尺度。

**同版模式。** 主键 `ch4_v10_bd_scaleread_v12` 取 g=(σ−1)/(σ+1)。同窗系数沿 P 广播，A 的每个预测位置有独立行。数学上 W_eff=W+gA=(W−A)/(1+σ)+σ(W+A)/(1+σ)。不物化逐样本权重，不训练两端矩阵。g(1)=0，g(1/σ)=−g(σ)，正 σ 时 |g|<1，FP32 可达端点。只有显式系数有界。近常量 σ 时接近线性重参数化，原状态与 gamma 已含相关信息，不新增未来查询或观测。

- 后缀 `_unbounded` 取 g=σ−1。W−A+σA 在 A=W 时数学上退化为 σW；不等于 v11 scaled 的计算顺序或训练轨迹。低 σ 区也有差异。
- 后缀 `_constant_condition` 取 g=1，仍执行两次投影且 A 可训练。数学上等价于 (W+A)f，检验新增可变条件相对冗余线性参数化的作用，原尺度信息仍在。Adam 和 clip 对重参数化不保证相同轨迹。
- 后缀 `_v11_reference` 直接走原 v11 full，绕过 A，不以零乘法模拟。仅引用原 Urban 四 H 与 PEMS08 五个 producer 结果，不新增训练、评价、claim 或成本。

**规模与执行。** B 增参 0。EV 单点 P=1 增 96，PEMS 联合 P=12 增 1152。三种 fresh 同注册，A 初值零保证初始输出相容，首步可有梯度并参与 clip5。full 12 项上限 900 epochs／370400 updates。两个 fresh 消融各 Urban H3/6/9/12 与 PEMS08，分别 400／155500。按 §10 九组 44 波，Urban 组内 full、unbounded、constant_condition 各依 H 升序，PEMS08 同模式顺序。沿用 §13–16 和 §21 原合同，q1/T2 不变。启动前累计 431 次开发 test。九组 22 项训练及 22 次组内冻结后的 test 均已完成，未见额外访问，累计 453 次。五项 v11 full 引用无新增训练、评价、claim 或成本。详见[独立计划](../amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1/development-plan.json)。

**生产与后审。** 实际代码提交 `69f76820608cca7d8371e6386633053326235fa7`，公共提交 `c4ba4230e731adbfed15c0e08334f017959eed78`。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-scaleread-v12-implementation-r1/AUTH.json) 对应唯一 run-v12-r1。实际 1476 epochs、614419 updates，训练 worker elapsed 合计 73218.060092 秒，未见技术失败。[D12 诊断](../amd-execution-evidence/m7/M7-BD-scaleread-v12-postrun-diagnosis-r1/REPORT.md)中，相对 v11 full 的标准化 MAE/MSE 变化依次为 Urban 四 H 等权 −0.2379%/+0.3008%，六城等权 −4.4755%/−1.8297%，PEMS04 −0.3493%/−0.2444%，PEMS08 +1.7988%/+2.3528%。Urban H12 的 MAE 退至固定池第四，MSE 仍第一。PEMS08 相对 v11 逐位置双退，constant_condition 优于当版 full 仍未超过 v11 整体 test。分项和证据边界见唯一 M7，技术完成不代表最终采用。

**解释边界。** 源于 S11 的项目假设，未认定尺度是退化根因。分别以 full 对 unbounded、constant_condition 和原 v11 full，按 §10.1 报 100×(对照误差/full误差−1)，不算因子交互。v11 scaled 与 pair 消融仅作原身份的历史证据。CHARGED 与 PEMS04 无同版消融，不作单因素归因。固定 17＋当前 full 全部主比较用同号一张表，历史共同池只供内部研究。Urban 消融正文及图只用四 H 等权，分 H 原值留审计。PEMS08 报整体和全部位置。最终消融按实际采用结构安排，无自动效果线。

## 11.12 forecasttransport-v13 已执行规格与对照

**研究问题。** D12 已审。v12 相对 v11 在 PEMS04 略有改善，但 PEMS08 全位置回退，Urban H12 与多城 MAE 仍有差距。I13 检验先完成本地时间预测、再传输相同位置预测表示、仅在输出端修正的职责划分。v4/v5 已尝试输出融合，v11 的 pair 证据只支持当时的组合。现有证据无法确认原两条路径冲突或本版一定改善。

**时间坐标。** 各任务从头联合训练，seed 2024。完整 ModernTCN-U+V v10 G5/R4 保持。取 block 后目标视图 S[B,12,N,64]，encoded 与 S 均无空间写入。沿原 native head、U、全通道 RevIN denorm 取得 qT[B,P,N]，不 detach，不再调用时间网络。qT 是本次联合训练时间通路的预测，与旧版含 hidden 修正的 Ybase 区分。原训练集 scaler 按变量跨时间和节点拟合。qT 与最终预测都在该标准化坐标中，不另乘 σ。Urban 四 H 各 P=1，CHARGED 下一小时 P=1，PEMS 联合 P=12。位置坐标 u 在 P=1 为零，否则 u_p=−1+2p/(P−1)，p 从 0 起。它不提供未来观测或日历。

**B 的窗口关系。** 省略 batch 和头下标，四头各 16 维、16 路。沿用历史 target_valid a（观测零有效），w_i=any_k a_ki，仅 w 有效的节点提供窗口预测和接收修正。原 pre-RevIN 状态 c 的 ds 为 20/11/9。按 k 主序，t_i=GELU(history(vec_k[where(a_ki,S_ki,0);c_ki;a_ki])+calendar_B(g_11))。history 为 12(65+ds)→32 加偏置，g_11 为最后历史槽 TOD/DOW 各 8 维拼接，保留 24/288 日槽、7 星期槽和原范围检查。calendar_B 为无偏置 16→32。按 node_indices 取各自 16 维 ER、ES，xR=[t;ER]，xS=[t;ES]。

ell、collector、pair_Q、pair_K、route_key 分别是独立无偏置 48→64，按头拆分。ℓ=ell(xR)，β=softmax_j(collector(xS),w) 为 [B,4,16,N]，无效源归零，全空先保护再清零。K̄=β route_key(xS)。Q=pair_Q(xR)，K=pair_K(xS)，φ(z)=z/√(1+Σ_d z_d²)。每窗一次 F=exp(8φ(Q)φ(K)ᵀ)，形为 [B,4,N,N]，允许合法自源。

**对应位置传输。** 空间条件 q=where(w[:,None,:],qT,0)，原 qT 保留。V_pj=GELU(value([xS_j;q_pj]))，49→64 加偏置。用 w[:,None,:,None] 在归约前以 where 清零无效 V，Vself 即同一份本节点表示。ξ_pi=output_query([xR_i;q_pi;u_p])，50→64 无偏置。α_p=softmax_r(ℓ+ξ_p K̄ᵀ/4)，C_p=βV_p，route_p=α_p C_p。固定条件每头 route 的源矩阵秩至多 16。q/u 只提供两个附加 logit 方向，不能推成任意逐位置图或全网秩界。

每头每源把 V 按 p 主序、通道次序展平并追加一列 w，形成 [B,4,N,16P+1]。一次 F 乘法得分子和共用分母，pair_pi=Σ_j F_ij w_j V_pj / Σ_j F_ij w_j。空行先换安全分母 1 再归零，正分母保留梯度，不加 ε。无按 P 复制的稠密核或常驻第二份归一化矩阵。η_i=sigmoid(pair_gate(xR_i))，48→4 加偏置，跨 p 共用。拼接四头 m=(1−η)route+η pair 为 [B,P,N,64]。不跨预测位置读取，不表示道路传播时滞。

**D 的唯一输出。** 一次计算 R=D_condition([xR;q;u])，50→32 加偏置。共享无偏置 M=D_message（64→32），分别投影 m 和 Vself。δ=w_o(GELU(R+M m)−GELU(R+M Vself))，w_o=D_output 为无偏置 32→1，仅 squeeze(−1)。最终 Y=qT+where(w[:,None,:],δ,0)。没有 hidden 注入、旧 contrast、A/g 或附加网络。相同输入的两支严格抵消，浮点归约后只作普通容差检查。GELU 接近线性时条件作用可能减弱。修正、预测和误差没有幅度保证。

**注册与初始化。** 时间模型先按原顺序构造。CPU 私有流 39035 内依次构造 history、ER、ES、TOD、DOW、calendar_B、ell、collector、pair_Q、pair_K、route_key、value、output_query、pair_gate、D_condition、D_message、D_output，再重置同一私有流按序初始化。嵌入 Normal(0,0.02)，线性权重 Xavier uniform，偏置全零，calendar_B、pair_gate、D_output 权重例外全零。公共 RNG 恢复。初始 η=0.5，Y 与同次 qT exact，首步 w_o 可获得梯度并参与全局 clip。三模式注册一致，B=47516+384ds+32N+8M_slot，D=3712。Urban 空间 67900，六城 55644+32N，PEMS04/08 为 66812/62428。零初始化不保证训练轨迹相同。

**矩阵与解释。** 主键 ch4_v10_bd_forecasttransport_v13。full 12 项上限 900 epochs/370400 updates。两个控制各限 Urban 四 H 和 PEMS08，各 400/155500。后缀 _history_transport 仅在 B 将源 q 与接收 q/u 置零，D 保留真实条件。相关列梯度为零，整块仍在图中。该对照不能拆分载荷和选源贡献。_linear_response 保持 B，D 严格按 δ=w_o(M(m−Vself)) 执行，绕过的 D_condition 1632 个注册参数无梯度和 Adam 状态。全网仍有非线性。没有二因素交互或历史缓存角。

九组 44 波，Urban 依次 full、history_transport、linear_response 各 H3/6/9/12，接 AMS、JHB、LOA、MEL、SPO、SZH、PEMS04 各 full，再 PEMS08 同序三项。每组采用 §10 的冻结及 test-once 顺序。沿用 §13–16 的统一科学设置和 q1/T2，22 项全 fresh，不用历史权重。I13 送审时累计 453，尚无正式授权或运行。[资源差异](../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/resource-assessment.json)基于既有证据复用与差异评估接受；本轮未重新实测。

**生产与本地核账。** I13 实现、受限 CPU 验收及执行准备已获 ChatGPT 接受。[C13 双提交](../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-closure-r1/closure.json)为代码 d2d8f4404a96ba33c021f8076504b950034a429c、公共文档 4ea6732c04db85cae1bb15a0eb056f70bbd0a35a。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/AUTH.json) SHA-256 为 66eb97163fa7f188c9bf5362e64a1a41a1212d83402d0ff40897e8ffcb6a11d2，唯一生产目录为 [run-v13-r1](../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/run-v13-r1/complete.json)。 [D13](../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-postrun-diagnosis-r1/REPORT.md) 从计划、冻结点、访问及收据核回 22 train、22 个唯一 claim 和 22 次完整开发 test，未见额外访问或技术失败，累计 453→475。训练 worker 共 74387.065909 秒，含验证等开销，未单测 GPU 时间。

**v13 结果。** 以下为 v13 full 的标准化 test 误差相对 v12 full 的变化，按 MAE / MSE 排列。Urban 四 H 等权 +1.3380% / +1.1376%，仅 H3 双好。六城等权 +0.4484% / −4.9357%，MEL 和 SPO 对 MSE 下降贡献最大。PEMS04 +1.1094% / +1.0107%，PEMS08 +0.3012% / +0.3809%。两域相对纯时间 v10 仍有双指标收益。PEMS08 两项同版控制对 full 在验证和 test 均逐位双差，未证明插点或单个组件具有独立收益。未记录 qT 单独误差或分支梯度。D13 送审时尚待审核，后续已获接受，并以公共提交 9a3a1d4a22a0e0a54c710c6b45dfcc4211626717 收口。图表审核覆盖输入、代码、数值映射和输出身份，论文排版另定。v13 未最终采用。

**后审。** 按 §10.1 先核身份、访问、训练和成本。固定 17＋当版 full，一张主表跨页同号。v1–v13 的共同瓶颈分析只供内部，保留负向结果。Urban 主比较逐 H，消融正文及图只报四 H 等权。六城分别与等权报告。PEMS 两域主比较均含全位置，PEMS08 控制看整体、各位置及近中远段，区分绝对差额、纯时间基座差距和追回比例。消融按 100×(对照/full−1)，分母零留空。六城与 PEMS04 无局部控制。单 seed、开发 test、冻结点与训练适应限制照实保留。不得由两个配对对照外推确定成因、自动效果线或最终选型。

**来源和反例。** 沿用项目已登记的路由与直接读源思路，参考 Perceiver IO 的输出条件查询和 SOFTS 的本地与聚合信息融合。DUET、TimeFilter 和 EV ST-Attention 的取舍见[实现报告](../amd-execution-evidence/m7/M7-BD-forecasttransport-v13-implementation-r1/REPORT.md)。未移植训练设置或外部成绩。整窗摘要仍压缩信息，源预测误差可能扩散，P1 没有位置变化，联合训练的 qT 也未必保持独立时间基准精度。

## 11.13 hiddenpair-v14 已执行规格、对照与 D14 审核

**问题与反证。** v1–v10 在 Urban H9/H12 的 MAE 均优于独立纯时间 v10，v11–v13 失去这项优势。v11 的同版比较支持当时 D 下的直接读源与融合，v13 的两个控制也支持该版组合在 PEMS08 的净作用。相邻版本同时改变多个因素，无法把 EV 退步单独归给 contrast。本版检验保留 pair、只让 D 修正隐藏状态能否恢复 EV 的 MAE 优势并保留 PEMS 收益。S11 表明冻结的 PEMS full 权重依赖原未缩放 contrast，移除后重训存在损失风险。JHB 的长期 MAE 差距和六城指标分歧也可能延续。

**唯一有效接口。** 原 ModernTCN-U+V v10 G5/R4 从头联合训练。沿 §11.10 的历史输入、12 个槽、原目标有效性、节点顺序与日历校验，真实零有效，pre-RevIN 状态 c 在 Urban / CHARGED / PEMS 分别为 20 / 11 / 9 维。原 norm、stem、完整时间 block 后取目标 S[B,12,N,64]。B 逐运算沿 v11 的共享路由、整窗摘要、四头直接指数核和融合门。每窗一次 [B,4,N,N] 关系核乘 [B,4,N,204]，逐历史槽用原合法源重归一并掩接收端，空集安全归零。不按 P 复制关系，不新增未来输入。

D 沿原模块计算 gamma=calendar_gamma(S,message,c,receiver,g)，response=w0(message)+right(left(message)⊙gamma)，ΔH=output(response)，无效接收端清零。克隆 H[BN,C,64,12]，仅令 H′target=Htarget+ΔH（恢复原轴）。一次 native head(H′) 后仅在目标通道加一次 U(H′target)，原全通道 RevIN denorm 一次后取目标 [B,P,N]，仍在训练集标准化坐标。full 直接绕过 contrast 差分、96 维展平与预测投影。无额外 qT、输出加零、A/g 或尺度乘法。共同参数和状态下可对齐 v11 Ybase，移除 contrast 会改变共享梯度。重训结果不能视作 S11 的冻结 Y0 或独立时间基准。

**四格身份。** 下表以 ch4_v10_bd_hiddenpair_v14 为键前缀。Pair 包括直接读源及原融合，Contrast 包括预测修正和经该路径传回的训练梯度。

| 格 | 键后缀 | Pair | Contrast | 运行或原来源 |
| --- | --- | --- | --- | --- |
| E10 | 无，full | 1 | 0 | 固定 12 项 fresh |
| E00 | _no_pair | 0 | 0 | 直接委托 v8 full，引用 ch4_v10_bd_calread_v8 |
| E11 | _with_contrast | 1 | 1 | 引用 ch4_v10_bd_pairscale_v11 |
| E01 | _no_pair_with_contrast | 0 | 1 | 引用 ch4_v10_bd_pairscale_v11_no_pair |

四格保持 v11 原 temporal 和 spatial 具名参数及顺序、私有 CPU 随机流 39028/39029/39031/39034、公共 RNG 和 dropout。无新增参数。无偏置 contrast.weight[P,96] 兼容注册，E10 的有效量比 v11 full 少 96P（EV 96、PEMS 1152）。E00 同时绕过 pair_query、pair_key、gate、contrast，E01 绕过前三项，E11 全开。禁用专属参数保持 requires_grad 设置，实际 grad=None、无 Adam 状态、无衰减或数值更新。共享 left、gamma 路径和时间参数按原设置训练。零末层初始预测 exact 不保证首步和后续轨迹相同。

**准入与预算。** 仅 Urban 四个独立 H3/6/9/12（P=1）和 PEMS08（P=12）各有三个缓存控制。E00 原 producer 893bbdaf108e93f00a9ac28a8ca4792e7325eacd，E11/E01 原 producer 510b916ace3dc0bce08f869f112e688cf44f0653。保留原任务、科学字段、冻结 best、claim、收据和标量。v11 两个方法经 v12 提取，按已审等价链和本版具名四步 exact 准入。共同算子普通 FP32 比较与缓存 exact 分列。任一不符停报，禁止自动改为 fresh。CHARGED 六城（P=1）与 PEMS04（P=12）只有 full。

[计划](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/development-plan.json)仅含 §10 的 12 项，另有 15 项零新增成本引用，合计 27 格。原 seed 2024、数据、batch/eval batch、FP32、损失、clip、Adam/OneCycle 完整周期、patience/cap、严格 validation MSE 选 best 与 test-once 不变。上限 900 run-epochs、370400 updates，技术失败另记成本。单 GPU q1、每 worker T2。I14 送审时累计 475 次，后续实现、受限 CPU、缓存和资源证据均获 ChatGPT 接受。

**执行与核账。** [C14](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-closure-r1/closure.json) 代码提交 271732a39da3cde54111b37b555edb68221f2449，公共文档提交 0046b4c68f11b8cacf2d60d99d58be4200922d95。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/AUTH.json) SHA-256 为 51471779d1048d715d2c900045071b9836c553482b9a22829cc66efd9894f9d1，[初始联网准入](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/run-v14-r1/initial-admission.json) SHA-256 为 36b6158cfcbb377b03f0dc306aa22a2a9b92d984ad3f3af7739f97cfecb5a000。

[生产封存](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-implementation-r1/run-v14-r1/complete.json)与 [D14 离线核账](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-diagnosis-r1/REPORT.md)对应九组 24 波、12 个冻结 best、12 个 claim 和 24 份收据。12 次 test 访问闭合，未见额外访问或生产技术失败，累计 475＋12＝487。15 项历史引用零新增。训练 worker 合计 47486.832382 秒，未单测 GPU 时间。

**D14 观察。** 按标准化开发 test 的 MAE / MSE 排列。固定 18 池中 Urban 四 H 均为 1 / 1，宏相对 v13 full 降 9.3995% / 4.6912%。六城等权第 1 / 3，MAE 降 13.9411%，MSE 升 9.1272%，增量主要来自 MEL、SPO。AMS 和 JHB 双项仍高于独立纯时间 v10。PEMS04 第 3 / 3，PEMS08 第 5 / 7，两者整体均高于 v13、低于纯时间。四格 test 的 Urban 等权与 PEMS08 整体均显示 pair 在两条件下降低双误差，contrast 在 Urban 增误差、在 PEMS08 降误差。该结果限于各自联合训练和选轮的单 seed 配置。六城和 PEMS04 不作四格归因。D14 送审后已获 ChatGPT 接受，[公共收口](../amd-execution-evidence/m7/M7-BD-hiddenpair-v14-postrun-review-closure-r1/closure.json)提交 918c6d6bf855fb9bfcc4254cc37d1002e238002a。原离线审计未查实时远端，收口时另行联网核同。M7 继续。

**比较。** 按 §10.1 以 100×(E_control/E10−1) 报误差变化，正值更差，零分母留空。Urban 消融正文与图只报四 H 等权，逐 H 原值仅供内部核验。PEMS08 报整体及全部位置。仅五个共同任务可另做内部分析，同任务同指标的原始误差上，pair 效应为 E10−E00、E11−E01，contrast 效应为 E01−E00、E11−E10，交互差为 E11−E10−E01+E00。相对百分比另列，不跨分母相减。各格分别训练，保留生产年代、best 选择及单 seed 限制，无法据此分摊梯度或外推其他域。

固定主比较使用 16 个外部 baseline、独立完整纯时间 v10 和预定 E10，禁止按 test 逐任务择优。历史 v8/v11 full 可入内部共同池，部分控制不入池。保留开发 test、负向结果和失败成本。论文最终只用采用模型与参照的一张同号主表，不列版本演进实验或图表。效果、采用和阶段关闭由用户判断。

## 11.14 messagegate-v15 条件消息门控（生产完成，D15 已审）

**研究问题与来源**

保留 v14 的 B 和目标隐藏接口，把 D 的固定主映射与低秩条件变化换成覆盖全部消息坐标的条件门，检验跨任务误差取舍。D14 未证明旧 D 的秩或幅度是退步根因。Urban 无 contrast 时加入 pair 的 validation MSE 略升，六城与 PEMS04 没有四格。AMS 两指标最低轮分离，JHB、SPO 重合，不统一改变选轮。

借鉴 [Gated Attention](https://proceedings.nips.cc/paper_files/paper/2025/file/904e89bb4e632e75fb47f093b620b257-Paper-Conference.pdf) §2.2、§4 的聚合后、输出投影前门控位置与粒度。此处 B 仍使用原消息组合，D 的条件包含本地隐藏、消息、历史状态、接收者和历史日历。未复现标准 SDPA，不作消除 attention sink 的结论。SOFTS 的 core 拼接可能另添本地输出，TimeFilter 的 patch 筛选会改变关系支持，STELLA 的地理先验超出现有输入。三者均未引入。移入时间 block 还会同时改变读取表示和插点。[来源与比较](../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/source-review.md)不变更 §10.1。

**有效接口与公式**

完整 ModernTCN-U+V v10、G5/R4、V、时间 block、native head、U 和 RevIN 保持，全部参数按原合同 fresh 联合训练。目标隐藏 S 为 [B,12,N,64]，pre-RevIN 历史状态 c 末维依次为 Urban 20、CHARGED 11、PEMS 9。历史可用性 a[B,12,N] 保留真实零。接收者 E_R[N,16] 按 node_indices 对齐，g[B,12,16] 为历史 TOD 与 DOW 各 8 维。无未来输入。B 原共享路由、内容查询、逐槽值、原融合和掩码分母不变，直接指数核每窗一次 [B,4,N,N]，打包宽度 204，不按 P 复制。m 与 S 同形，按四头各 16 维顺序拼接。B 融合门在两路消息间分配，D 的 h 只作用于融合后的消息。

```text
u = cat(S, m, c, broadcast(E_R))
pre = linear(u,Q,b_Q) + linear(g,C_D,None)[:,:,None,:]
logits = linear(GELU_exact(pre),G,b_G)
h = sigmoid(logits)
delta = where(a[...,None], linear(h*m,O,None), 0)
S_new = S + delta
```

Q[32,144+d_s]、G[64,32] 有偏置，C_D[32,16]、O[64,64] 无偏置。FP32 按上式顺序计算，条件不截断梯度。只回填目标一次，非目标隐藏不变，原 head 与 U 读取修改后隐藏，U 仅加到目标输出，原全通道 denorm 一次后取目标。无旧 D、contrast 注册或额外预测修正、σ 乘法、额外 loss 或无条件输出。m 为零时修正严格为零。FP32 门可到 0 或 1，不能推出输出有界。固定条件下旧 Wo(W0+R diag(gamma)L) 的条件变化秩至多 8，整个映射不受该界约束。新 O diag(h) 调节 64 坐标，列方向仍固定，门网络宽 32，无严格包含结论。

| 模型键前缀 ch4_v10_bd_messagegate_v15 | D 的有效计算 | fresh | epochs 上限 | updates 上限 |
| --- | --- | ---: | ---: | ---: |
| 无后缀 full | 逐特征 sigmoid 后乘 m | 12 | 900 | 370400 |
| _static_gate | 直接 0.5m，绕过 Q/C_D/G，B 与时间条件保持 | 5 | 400 | 155500 |
| _headwise | logits 末维拆为 4×16，头内先平均再 sigmoid，广播到该头 | 5 | 400 | 155500 |

共同时间/B 初值对 v14 exact，保留原私有构造顺序，仅转接共同参数。新 D 私有 CPU 种子 39038，按 Q、C_D、G、O 顺序创建，再对 Q 权重 Xavier uniform，其余及偏置为零。初始 h=0.5，delta=0，初始输出与独立时间图 exact，仅限初始化。D 注册量分别 12000、11712、11648，EV 总注册量比 v14 少 3368，PEMS 少 4424。三模式同注册，static 独占条件参数 grad=None、无 Adam 状态和更新，常数吸收不保证训练等价。headwise 仍注册 G 的 64 行，不作秩至多 4 的推论。

**观测与执行**

每个已完成 epoch 的原 validation 同一次前向，按历史 a 筛选 detached h。history.jsonl 内 validation.message_gate 绑定任务、epoch、代码提交及配置摘要，计数为重叠窗口有效历史槽与节点数。每头报告 16 通道合并均值、总体方差、位置内通道总体方差的均值及各通道跨位置总体方差的均值。设备批内稳定归约，仅固定大小矩移到 CPU，以 FP64 Chan 合并。全空计零、矩为 null。static 有效时均值 0.5、方差零，headwise 头内方差零。主动开启和 finally 清空，train/test 不开，不保存逐样本门值，不影响梯度、选轮或调度。

[计划](../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/development-plan.json)共 22 fresh、零缓存、1700 run-epochs、681400 updates。Urban 按表中模式各 H3→6→9→12，均 P=1。再按 AMS、JHB、LOA、MEL、SPO、SZH、PEMS04 各 full，最后 PEMS08 三模式。两 PEMS 的 H=1、P=12。九组共 44 个单任务波，每组训验全部完成、完整冻结、同序各 test 一次、技术核验后接续。seed2024，原切分、节点、训练集标准化、FP32、MSE、Adam、OneCycle 原完整周期、clip 5、严格较小 validation MSE 选 best。AMS/SZH/PEMS/其余 batch 和 eval batch 分别 4/8/16/32，EV cap/patience 为 50/20，PEMS 为 200/40。技术失败留账并停止后续，正常早停或效果差不重跑。

I15 受限合成验收见 [实现报告](../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/REPORT.md)。q1/T2 资源基于既有证据复用与差异评估接受；本轮未重新实测。I15 已获 ChatGPT 审核接受。[C15](../amd-execution-evidence/m7/M7-BD-messagegate-v15-closure-r1/closure.json) 的实际代码提交为 75d61d65d3f45e7b66aa4ee9b92a6b762c141656，公共文档提交为 30cb3235d8dbdd115eec049453b4091d999e22ff。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/AUTH.json) SHA-256 为 23015a42439886624be1f54cda8bf28526837d7a9edf37c9758b6861b85db3ac，[初始联网凭证](../amd-execution-evidence/m7/M7-BD-messagegate-v15-implementation-r1/run-v15-r1/initial-admission.json) SHA-256 为 621b94ca2f4dfd7499d9fd707af2b8db5865b82416598301c297852ee8cf1513。送审时未授权的记录保留为历史。

[D15 本地核账](../amd-execution-evidence/m7/M7-BD-messagegate-v15-postrun-diagnosis-r1/REPORT.md)确认 1607 epochs、668563 updates，训练 worker 耗时 81437.59984565992 秒（含验证），test 生命周期合计 166.323373 秒。未独立测量 GPU 时间。新增 test 22 次，487＋22＝509。生产文本 509 项重核，272 项二进制沿用原封存摘要并核文件身份与大小。离线后审依据原凭证和本地提交，未重新确认实时 origin。

**D15 观察与限制**

按 MAE / MSE，固定 18 池中 Urban 四 H 均为 1/1，四 H 等权误差相对 v14 增加 0.4593% / 0.3988%。六城宏排名 1/3，变化 +0.0911% / −1.0244%。LOA 和 SZH 双第一，AMS、JHB 仍双输纯时间。MEL 的 test MSE 改善被 SPO 部分抵消，六城验证宏 MSE 反而升高。

PEMS04、PEMS08 排名 4/5、7/7，相对 v14 分别 +2.4988% / +4.2741%、+1.1204% / +1.7787%。两划分全部位置双退，但各位置仍优于纯时间。相对 v11 的 test 反例是 PEMS04 P1 MAE 低 0.0967%。固定门在 PEMS08 test 前三步双优、其余双差，逐头门 P6–10 MAE 更低且 Urban 等权双指标略好。部分头由早期变化走向接近 0.5，门本身未将通路置零，也未在 sigmoid 两端饱和。未观测实际 m、O 输出或其预测贡献的非零大小。6428 条逐头记录反映验证历史位置，不能定位未来某步或确定退步原因。用户认为 PEMS 仍需提升，D15 送审后已获 ChatGPT 接受，文档收口提交 7eef8f3fde760f82565e942beda4c785381f592b。M7 继续。

后审执行 §10.1 全部项目。固定 17 参照加预定 full，历史版本只作内部共同瓶颈分析。六城逐城、等权宏误差和相对参照净差贡献分别看 MAE 与 MSE。两控制以 100×(control/full−1) 比较，零分母留空。Urban 消融正文和图只用四 H 等权，PEMS08 看整体和全部 12 位置，两 PEMS 同看近远期绝对与相对差。控制不外推至六城或 PEMS04，门统计不能分配因果责任。保留单 seed、开发 test、负向结果和失败成本。未确定采用及效果线，论文不展示版本演进实验或图表。

## 11.15 nullread-v16 条件历史读出（生产完成，D16 已获 ChatGPT 接受）

**选择与来源**　v14 的隐藏响应恢复 Urban 优势，v11 的原 contrast 在 PEMS08 四格中有净收益，v15 更细的通道门未统一改善。两条接口的分工值得检验，未证明能兼得两版效果。新职责位于 D 内部，本版不另设第三模块。工程基点是 v15 的实际 producer，科学接口沿 v11/v14，不注册 v15 消息门，不恢复 v12 尺度分支。后续第三模块仍可按证据选择。

[方案形成后的结构与机制对照](../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/source-notes.md)记录 CATS、GMAN、ASTGNN 的历史读取先例、ODConv 的动态核调制、Miller 技术文章的 softmax₁ 和 Quantizable Transformers 的少更新动机。直接借鉴固定零选项，结合有效数校准、内容与位置条件、已有中心化空间 contrast 和自由有符号投影。纯汇聚后接共享投影在 value 相同时难靠分配产生 P 差异，因此保留 W。组合价值尚待验证，不主张查询、零选项或调制原语原创。

**计算合同**　沿第三章 ModernTCN-U+V v10、G5/R4、stem、完整 block、BN/dropout、native head、U/V、RevIN 原配置与来源。fresh 从统一初值联合训练，不加载历史权重。历史 K=12，Urban H3/6/9/12 为独立 P=1，六城 P=1，PEMS H=1、P=12。目标隐藏 S[B,K,N,64]、pre-RevIN 状态 c（宽 20/11/9）、目标有效性 a、接收身份 ER[N,16] 和历史 TOD/DOW 嵌入 g[B,K,16] 沿原轴。真实零有效，无道路图、窗外历史、未来日历或新观测。

1. B 完整复用 v11 的共享路由、直接指数核、融合和逐槽掩码。每窗只建立一次 pair 核。取融合消息 m 和同次聚合前本节点 value Vself。仅重算原摘要 `u = GELU(history(vec_k[where(a,S,0),c,a]) + calendar_B(g_11))`，宽 32。
2. D 复用 `gamma=calendar_gamma(S,m,c,ER,g)`，将 `Wo(W0 m + right(left(m) ⊙ gamma))` 按 a 掩码后只加到完整 block 后的目标隐藏一次。原 head、消费修改后状态的 U、全通道 RevIN denorm 各一次得到 Ybase。共享 gamma 与 left，`z=where(a,(1+gamma) ⊙ left(m−Vself),0)`，末维 8。原无偏置 contrast.weight[P,96] 按 k 主序、d 次序 view 为 W[P,12,8]。
3. 每 b/i 先线性后加位置，`q_p=Q([u,ER])+E_p`，`key_k=K_R([S_k,m_k,c_k,g_k])+T_k`。g 仅沿节点广播。分数为 `q_p·key_k/4`，无效置负无穷，追加固定零分数、零值 null 后做 softmax，概率记 α。令 n 为合法历史槽数，`gain_pk=(n+1)α_pk`。FP32 逐 k 以 F.linear 先投影八维得 `slot_pk=Σ_d W_pkd z_kd`，再算 `r_pi=Σ_k slot_pk gain_pk`。不构建 [B,N,P,12,8]，不按 P 重跑 B。最终在原训练集标准化坐标加 `Ybase+r`，不乘 σ，不再逆变换。仅观测 detach。
4. Q[16,48]、K_R[16,144+ds]、E[P,16]、T[12,16] 在原模型构造后隔离 CPU RNG，以 39039 依序注册，再在同一隔离域重置该种子依次零、Xavier uniform、零、Normal(0,0.02) 初始化。Q/K_R 无偏置。相对已含 W 的 v11/v14，B 增参 0，D 增参 3264+16ds+16P，分别 3600/3456/3600。W 初始零，初始完整预测与独立时间图 exact。W 可先获任务梯度，随后 Q/E、再 K_R/T。零梯度仍可能有 Adam 状态和衰减，不承诺后续轨迹相同。

真实槽全空时仅 null 有质量，真实 gain、z、r 为零。末槽无效不屏蔽其他槽。m=Vself 时 r=0。有效分数全零时数学上 gain=1，FP32 归约不同，不能作缓存 exact。n>0 时固定相同真实分数和 z/W 有 `r_null=((n+1)/n)(1−α_null)r_no_null`。真实槽间相对分配不变，共同倍率界为 0 到 1+1/n。仅平移真实分数会改变含 null 的总量，相等非零分数不保证中性。单槽 gain 最多 13，槽内八维共享，不能翻转固定 W 单项符号，求和仍可抵消。不约束最终误差。固定且独立于输入和 mask 的系数可吸收到 W，动态系数一般不可。E/T 仅提供位置身份。查询与 gamma 可能重叠，B 聚合丢失的逐源时滞信息不能由读出恢复。

**计划与控制**　键前缀为 `ch4_v10_bd_nullread_v16`。[唯一计划](../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/development-plan.json)及相应 ledger 共 28 格。

|后缀|范围及作用|fresh / 缓存|epochs / updates 上限|
|---|---|---|---|
|无|上述 full，十二项|12 / 0|900 / 370400|
|_no_null|Urban 四 H 和 PEMS08，仅合法槽归一乘 n，全空在 softmax 前保护并清零，n=1 时 gain=1|5 / 0|400 / 155500|
|_shared_horizon|仅 PEMS08，E 各行均值广播，读取跨 P 相同，各行仍可获梯度，W 仍分位置|1 / 0|200 / 133800|
|_v11_reference|Urban 四 H 和 PEMS08，直接走 v11 full 原线性读出|0 / 5|0 / 0|
|_v14_reference|同五项，直接走 v14 full，绕过 W|0 / 5|0 / 0|

五模式同注册和初始化，reference 均绕过新算子，禁用参数 grad=None，无 Adam 状态或衰减更新。缓存原提交分别为 `510b916ace3dc0bce08f869f112e688cf44f0653`、`271732a39da3cde54111b37b555edb68221f2449`。零新增成本、评价与 claim。Urban 不补 shared_horizon。九组 36 波，Urban 先 full 后 no_null 各 H3→6→9→12，随后 AMS、JHB、LOA、MEL、SPO、SZH、PEMS04 各 full，最后 PEMS08 按表前三行。各组全部训验、冻结全部 best、同序 test-once、技术核验再接续。18 fresh 合计 1500 epochs、659700 updates。509 次开发 test 仅在真实新增 18 且排除额外访问后记 527。

沿 E15 同任务数据、节点、mask、scaler、seed2024、FP32、masked MSE、clip 5、Adam/OneCycle 原完整周期，validation MSE 严格更小才换 best。EV 和 PEMS 的 weight decay 分别 1e−5 和 1e−4，cap/patience 分别 50/20、200/40。训验 batch 为 AMS 4、SZH 8、PEMS 16、其余 32。q1/T2。技术失败停止，保留成本及现场，修复获审后仅补受影响任务。正常早停和效果差不重跑。

**同次观测与分析**　[定义](../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/observation.md)对应原每轮 validation 的 history.jsonl 中的 validation.null_read。按 p 分别按非空历史 context 与未来监督 mask 汇总。记录 null、真实 gain 均值之和、熵、均匀平方距离及空组数，final/Ybase 的 SAE/SSE 和 nominal r 的绝对值与平方和。用实际 FP32 输出分别转 FP64 后相减得到 effective delta，核交叉项与平方项。训练/test 关闭，异常清空，不参与选轮。Ybase 只表示同权重移除输出项的验证干预，不代表独立时间或 v14。权重变化、修正方向、同权重干预和重训效果分开，null 概率不代表置信度、贡献或因果责任。

执行 §10.1 全项，17 固定参照加预定 full。Urban 主表逐 H，消融正文与图只报四 H 等权。六城逐城、等权宏 MAE/MSE 与净差贡献，关注 AMS/JHB 对纯时间和 MEL/SPO 的 MSE。两 PEMS 整体、P1–12、近中远绝对与相对差，分别对纯时间、STAEformer 和完整 v11/v12/v14/v15。控制按 100×(control/full−1)，零分母留空。no_null 衡量共同幅度选项，shared_horizon 衡量新读取的 P 特异性。分别训练和选轮，不推断完整四角或外推其他域。保留单 seed、开发反馈、所有负向结果和成本，不拼赢家，不增加效果线。历史池仅供内部诊断，论文不列版本演进实验或图表。

[实现与验收](../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/REPORT.md)记录 NR16-01 至 12。首轮 32.223208 秒，原时间闲置参数计数和 None 梯度比较各一处问题，修正测试后整组 39.458837 秒，12/12 通过。两 reference 四步 exact 后核回 10 格原来源。外置补丁匹配与两项材料核验适配另记。资源基于既有证据复用与差异评估接受，本轮未重新实测。I16 原送审时的记录为“实现待 ChatGPT 审核，仅有草案，无正式授权、生产 attempt 或效果结论。”

I16 实现与受限验收已获 ChatGPT 接受。[C16 收口](../amd-execution-evidence/m7/M7-BD-nullread-v16-closure-r1/closure.json)绑定代码 `80248f109870475434b171e54d0d79d11ce2e943` 与公共文档 `ad064398894d383de2703166c9ca84f5c8339d53`。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/AUTH.json) SHA-256 为 `f3341a990531f6210289eed39b0bfa869246dd7e896f39cc883224f9c4fc033e`，[初始联网准入](../amd-execution-evidence/m7/M7-BD-nullread-v16-implementation-r1/run-v16-r1/initial-admission.json) SHA-256 为 `8cb0dd4a6c66a913ddba8448582718762750af34fcbcd1173109e8299178b064`。准备计划保留原授权位和历史来源。

[D16 本地核账](../amd-execution-evidence/m7/M7-BD-nullread-v16-postrun-diagnosis-r1/REPORT.md)通过。18 fresh 与 10 缓存共 28 格，九组 36 波，18 个冻结 best、18 个 claim、36 份成功收据。1210 对 test 事件覆盖 20043 个窗口访问、37074212 个有效监督元素，含重叠和跨模式重复。无额外访问，509＋18＝527。9 项达 cap，9 项正常早停，生产技术失败 0。426 个封存文本重核，240 个数值文件复用生产摘要并核 stat。当前后审未重新确认实时 origin。

|模式|epochs|updates|训练 worker 秒|
|---|---:|---:|---:|
|full|822|360173|48381.802916497|
|no_null|385|153880|17952.696038998|
|shared_horizon|198|132462|8537.469383792|
|合计|1405|646515|74871.968339287|

训练 worker 时间含验证，训练和 test 生命周期分别为 74942.176416 秒和 150.795560 秒，可见跨度 75099.094477 秒，计时重叠，GPU 时间未独立测量。OneCycle 沿原计划，1320 次裁剪前全模型范数超过 5。缓存与 D16 新增训练、validation、test、claim 均为 0。

**完整模型**　以下按 MAE / MSE。Urban 四 H 相对 v15 的 test 均双退，等权 +11.0463% / +5.3300%，固定 18 池第 2 / 1。H9 的 MAE 增幅最大，四项 MAE 均落后独立时间。CHARGED 六城 MAE 全退，等权 +18.6738% / −2.4669%，第 9 / 2。LOA 对 MAE 净增量贡献最大，验证双优于 v15 而 test MAE 增 49.75%。AMS 仍双输时间，JHB 的 MSE 已优于时间，SPO 的 MSE 改善抵消 MEL 的部分代价，SZH 仍双第一。PEMS04 和 PEMS08 分别为 −3.3789% / −5.4865% 和 −3.6925% / −5.3676%，第 3 / 3 与 4 / 3。相对 v14、v15 两域验证和 test 全位置双改善。对 v11，PEMS04 近段赢、远段输，PEMS08 验证整体双优但 test 整体双退，末三位置 MAE 更低。

**读出与控制**　1405 轮共 10150 条位置观测通过计数、正式指标和 effective 误差分解核对。同权重验证中，Urban 四项正式点的读出均降双误差，AMS 均升，JHB、MEL、SPO 升 MAE 降 MSE。PEMS08 正式点平均 gain 约 1.004，effective RMS 约 0.268，接近中性的均值仍可伴随较大修正。test 无 Ybase，不据此归因共同训练或分支梯度。独立训练 no_null 的 Urban 等权 test 仅改善 0.0352% / 0.1837%，PEMS08 整体略好但末端反向。shared_horizon 在 PEMS08 的 test 全点双退，验证保留局部反例。单 seed 开发反馈。D16 送审时等待 ChatGPT 审核，用户判断效果，审核接受不等于最终采用。

[D16 收口](../amd-execution-evidence/m7/M7-BD-nullread-v16-postrun-review-closure-r1/closure.json)将公共提交 `ad064398894d383de2703166c9ca84f5c8339d53` 推进至 `db04c15eba449180785fa0a517481371f6405a66`，只提交原两份已审字节。D16 审核接受。Urban 四项在所有完成轮的同权重验证中都因读出降低双误差，跨版仍退化，无法推断直接关闭即可恢复。D16 的 final-verification.json 中 method=33 源于局部变量在方法论断言后被模型池循环复用。以 method-check.json、method.diff 及逆向字节核验为据，原包未改。

## 11.16 innerpair-v17 块内空间融合（生产完成，D17 与 D17R 已获接受）

[研究证据补充 D17R](../amd-execution-evidence/m7/M7-BD-innerpair-v17-design-evidence-review-r1/REPORT.md)沿用 D17 技术核账和数值结果，补充完整信息流、训练观测与历版控制分类。post_filter、late_injection 保留 B 和 D，属于内部插点诊断。历史记录未证实整 B 或整 D 删除。重审新增训练、validation、test 均为 0，累计开发 test 549。逐模块删除合同见 §10.1，首次实现见 §11.17。

**问题与来源**　v14、v15 的末端隐藏接口曾恢复 Urban 优势。v11、v16 的预测读出对 PEMS 有价值，同时伴随 EV 取舍。结合 v13 预测空间重组、v15 通道门和 v16 零选项的反例，本轮考察融合位置。检验把空间响应交给原 V、FFN2 和统一预测路径继续处理能否兼顾各域。v6/v7 从 stem 读源并可能改变恒等分支，本版保留 H0。v14 从完整 block 输出取源，本版三项 fresh 均从 FFN1 后取源。第三模块仍可按证据选用，本版不增加，不预设任何连接形式更优。

工程父提交为 W16 `80248f109870475434b171e54d0d79d11ce2e943`。科学计算复用 §11.13 的 HiddenPairSpatial 与第三章完整 ModernTCN-U+V v10。原来源、排除路线和支持范围保持。[方案形成后的比较](../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/source-notes.md)将 Graph WaveNet、MTGNN 的内部交错，ST-Norm 的统计视图及 TimeFilter 的联合图与本方案区分。拟检验的价值在读取点、注入点与原时间算子的分工。时空交错已有先例，本版未发明新的传播原语。

**同次计算**　记空间节点数为 N，历史 K=12，隐藏宽度 64。Urban、CHARGED、PEMS 的特征 C 分别为 11、4、3，原 pre-RevIN 状态 c 宽度为 20、11、9。Urban 四 H 各为独立 P=1，六城 P=1，PEMS 为 H=1、P=12。时间侧按 batch、节点顺序展平，完整载体为 [B×N,C,64,K]。对原 X 作一次 RevIN norm 得 Z，原 stem 得 H0。单个 block 按原排列、激活和 dropout 执行 DWConv、norm、FFN1 得 h。V 的 router 只使用原 X/Z，保留目标均值、log1p 总体方差、epsilon 与 detach 语义。V 的 value 使用下表的输入。

取 h 的目标切片 S_mid[B,K,N,64]。按原节点身份、历史 TOD/DOW、c 和布尔 available，B 用共享路由、一次整窗直接指数核及原融合门，逐历史槽按有效源聚合为 m。四头 N×N 核与每头 204 打包宽度不变。D 从同次 S_mid、m、c、接收者身份与日历求原 gamma，计算 `δ(h)=where(available,output(w0(m)+right(left(m)⊙gamma)),0)`。真实零有效。每次只计算一次 δ。E 将其还原到 [B×N,64,K] 并只写入目标 C，实际加法在克隆张量上按 FP32 完成。H0、原 h 和共享视图保持。V 可跨槽传播，FFN2 可影响其他 C，注入后不再补掩码。没有未来字段、预测位置图、额外尺度项或 B/D 断梯度。

令 `z0=h+V(h;Z,X)`、`Henc=H0+F2(z0)`，F2 为原 FFN2 及其维度变换。模型键前缀为 `ch4_v10_bd_innerpair_v17`。下表各行只执行对应路径，full 不额外计算 z0。

|模式|实际主分支和输出隐藏|范围|fresh / cached|epochs / updates 上限|
|---|---|---|---:|---:|
|full|`u=h+E(δ(h)), z=u+V(u;Z,X), Hout=H0+F2(z)`|全部主任务|12 / 0|900 / 370400|
|_post_filter|`Hout=H0+F2(z0+E(δ(h)))`|Urban 四 H、PEMS08|5 / 0|400 / 155500|
|_late_injection|`Hout=Henc+E(δ(h))`|同上|5 / 0|400 / 155500|
|_v14_reference|原 v14 full 从 Henc 读 B/D，再加至 Henc 目标切片|同上|0 / 5|0 / 0|

Hout 进入原 native head，原 U 从目标隐藏读出并加在原目标位置，最后一次完整多通道 RevIN denorm 后取目标。无预测端加项。保留 v14 私有初始化与注册，contrast 始终绕过，grad=None 且无 Adam 状态。无 v15 门、v16 条件读出或新参数。spatial_disabled 仅供等价核验。fresh 按原 seed2024 从头联合训练，不加载历史权重。

**矩阵与执行**　[固定计划](../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/development-plan.json)对应 scope `m7-bd-innerpair-v17-with-ablations-22-v1`。先 Urban 按表前三模式，各 H3→6→9→12，再 AMS、JHB、LOA、MEL、SPO、SZH、PEMS04 各 full，最后 PEMS08 按表前三模式。九组 44 波，每组全训验、全冻结、同序各 test 一次、技术核验后接续。固定划分、节点、mask、scaler、FP32 masked MSE、全局 clip 5、Adam 和完整 OneCycle、每轮验证及严格更小验证 MSE 选 best。EV 与 PEMS 的 weight decay 分别 1e−5、1e−4，cap/patience 分别 50/20、200/40。train/eval batch 同值，AMS 4、SZH 8、PEMS 16，其余 32。单卡 q1/T2，首次联网准入核双提交、配置、授权、来源、设备、锁和进程，后台凭证与本地核验贯穿封存。技术失败停止并保留现场，正常早停或效果差不重跑。

**同次观测**　仅 fresh 原每轮 validation 前向写 [validation.hidden_fusion](../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/observation.md)，绑定任务、模式、轮次、插点、来源与配置。按历史槽 1–12 的目标 available 选取 FFN1 后目标 h、注入前载体 t（h、z0 或 Henc 的目标切片）、已掩码 δ 及实际 FP32 joined。detach 后以 FP64 累计 context_count、element_count=64×context_count 和 sum_h2、sum_t2、sum_delta2、sum_t_delta、sum_joined2。内积不乘 2。all 按槽求和。空组计数与和为零，空均值或零分母派生值为 null。训练和 test 关闭，异常清空，不参与优化、选轮或预测，不保留样本。只说明量级及整体对齐，不能识别纠错、预测贡献或梯度责任。

**解释边界**　按 §10.1 全项分析。固定 17 参照加 full，旧版仅作内部诊断。Urban 主比较逐 H，消融正文及图只用四 H 等权。六城逐城和宏差额贡献并列。两 PEMS 给整体、全部位置及近中远绝对与相对差。配对差按 100×(控制/参照−1)，零分母留空。full 对 post_filter 考察 δ 是否进入 V，post_filter 对 late 考察 δ 是否进入 FFN2。late 与 v14 读源不同。三项 fresh 独立训练、各自选轮，无法分离梯度贡献，也未形成完整二因素四角。允许 late 领先、三者相近、均落后于 v14 或跨域反向。共同改善也可能来自共同读源。六城与 PEMS04 无两个 fresh 控制。单 seed 开发反馈，用户判断效果。

[I17 实现与受限 CPU 验收](../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/REPORT.md)首轮 14 个登记 ID 各执行一次，失败、错误、跳过均 0。入口 41.408603 秒含 unittest 38.171 秒，40 份受测输入与快照一致，71 个 Python 子进程继承保护。三种插点完成非零前向、具名 VJP 和合成优化核验。EV、PEMS 各四步 v14 reference exact 通过。原 v14 producer `271732a39da3cde54111b37b555edb68221f2449` 的五项引用已核，不新增派发、评价、claim 或成本。资源结论为“基于既有证据复用与差异评估接受；本轮未重新实测。”未测 v17 GPU 峰值、速度或恢复。首次送审时仅有实现候选和 AUTH 草案。ChatGPT 已接受 I17 工程与原公共文档增量。随后两次方法论和引用增量送审时，尚无正式授权、生产 attempt 或新评价。两次增量后来均获接受。

**C17 与生产实绩**　[C17 收口](../amd-execution-evidence/m7/M7-BD-innerpair-v17-review-closure-r1/closure.json)绑定代码 `67fe8429f45640503b6a791b3befaca7e445ecb1` 和公共文档 `0f5d9e683daf7b96c88d3be05bd3657145816525`。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/AUTH.json)与[首次联网准入](../amd-execution-evidence/m7/M7-BD-innerpair-v17-implementation-r1/run-v17-r1/initial-admission.json)对应同一生产批次。九组 44 波，22 项 fresh 各冻结一个 best、各一个 claim，共 44 份成功收据，5 个 v14 缓存无新增成本。实际 1552 epochs、651459 updates，7 项达上限、15 项按 patience 停止。训练 worker 合计 76987.849506 秒，含验证。未单测 GPU 时间。1264 对 test 批访问事件覆盖 21709 次窗口访问、37532362 个有效监督元素，重叠及重复访问不作为独立样本。未发现生产技术失败。

**[D17 诊断](../amd-execution-evidence/m7/M7-BD-innerpair-v17-postrun-diagnosis-r1/REPORT.md)**　按标准化 MAE/MSE 顺序，固定 18 池中 Urban 四 H 各自双第一，等权 0.401912/0.363231。CHARGED 六城等权 0.051423/0.089486，排名 1/3。AMS、JHB 双输独立纯时间，另四城双赢。MEL、SPO 的 MSE 分列第 11、8。PEMS04、08 分列 3/3、5/6，对 STAEformer 分别高 5.7954%/7.6500%、4.8357%/8.0648%，两域相对纯时间均改善，相对 v11、v16 均仍有差距。

**插点与解释边界**　核对读源、注入、任务、选轮和分组后未见取数或身份混淆。相对 full，Urban 四 H 等权 test 上 post_filter 为 +0.2153%/+0.6019%，late_injection 为 −0.2153%/−0.3496%。PEMS08 上分别为 −0.5064%/−0.8731%、+0.1747%/−0.2258%。保留主配置落后和两指标分化。独立训练的插点对照不能证明 B、D 分别必要，也不能分离 V、FFN2 的因果贡献。20176 条历史槽及合计观测只支持量级和对齐分析。单 seed 开发评价，D17 已获 ChatGPT 接受，v17 未最终采用，M7 继续。

## 11.17 routedcenter-v18 两级历史路由与逐源条件中心响应（生产完成，D18 已审）

[D17R 收口](../amd-execution-evidence/m7/M7-BD-innerpair-v17-postrun-review-closure-r1/closure.json)由公共父提交 0f5d9e683daf7b96c88d3be05bd3657145816525 推进至 05234571360250a0cbef58a6f7ba1efd2b20029f，保留用户确认的 §10.1 第 4 项增量。I18 从 v17 生产提交 67fe8429f45640503b6a791b3befaca7e445ecb1 独立开发。

v17 在 Urban 保有优势，PEMS 相对 v11/v16 全位置双退，六城的指标与任务方向分化。原消息主要按同槽传输，聚合后已无法唯一恢复逐源信息。这里检验跨历史选择和聚合前条件响应能否改善取舍，不预设退化根因或 full 优势。保护 ModernTCN-U+V v10、默认 G5/R4，沿用既定输入、目标状态与历史日历。无新增图、未来字段、窗外历史、辅助损失或第三模块。所有 fresh 从头联合训练，不加载历史权重。

**来源和改造**　B 借鉴 BiFormer（CVPR 2023）两级路由，把图像区域改为整窗节点与历史槽，引入有效重叠、稳定身份和可导的入选分数。D 借鉴 GNN-FiLM（ICML 2020）接收条件和逐消息非线性，将同历史源与中心在同一条件下分别变换后作差。GRADE 已有非线性中心差，LHFNet 已有 patch 路由，不能单独宣称首次采用这些操作。原文、代码阅读范围与相近工作见[来源记录](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/source-notes.md)。公共 V_s、O 保留在三个配置中，均不归 B 或 D 专有。

模型键 ch4_v10_bd_routedcenter_v18，删除配置的后缀为 _no_B 与 _no_D。[计划](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/development-plan.json)使用 m7-bd-routedcenter-v18-with-module-ablations-22-v1，指标与选轮按 §10，test_usage 为 development_feedback_not_blind。

### 时间路径、读取位置与注入位置

沿原完整时间图计算到所有原 block 完成后的 H_enc，包括原 H0 恒等分支、DWConv、norm、FFN1、V、FFN2 及其原残差。**本版不在 block 内注入。**

从 H_enc 取目标通道的表示 S，shape 为 [b,K,N,64]。c[a]、历史 TOD/DOW、a 的构造复用 W17 已绑定的原实现；只取其既有历史状态与有效性，不调用旧空间模块。

第四章分支产生 δ[b,K,N,64] 后，只对 H_enc 的目标通道加一次 δ。其余通道保持原值；随后继续原 native head＋U＋完整 RevIN denorm。不增加预测端 head／contrast／σ 缩放读出，不将 δ 插到 denorm 以后，不再注册旧空间 B、D、contrast、v15 gate、v16 nullread 或 v17 插点控制的参数。

注入使用新的输出张量或必要的 clone 后写入目标通道，不原地修改已经被第四章分支读取的 H_enc/S；其他通道保持原值及原梯度连接。实际 clone 的存活计入资源估算。

时间源码尽量保持原字节，以第四章包装／接口接续实现。确需调整第四章公共分发代码时只做 v18 接线，不改变旧版本行为。不能通过复制后改写原时间算子绕过第三章保护。

### 记号、mask 与公共适配器

省略 batch 下标时：

- i：接收节点；j：源节点；
- k：接收历史槽；t：源历史槽；均为 1…K，K=12；
- P：预测位置轴，EV P=1，PEMS P=12，不能与 k/t 混用；
- a_ik：既有目标历史有效位；
- c_ik：既有历史状态，宽 d_c=20（Urban）、11（CHARGED）、9（PEMS）。

仅在第四章分支入口使用：

S^0_ik = where(a_ik, S_ik, 0)，c^0_ik = where(a_ik, c_ik, 0)。

用 where 清除无效值，不用“NaN 乘零”。不对受保护的时间主干额外施加此掩码，也不声称无效原始输入不能通过既有时间算子／BN 间接影响表示。

公共适配器：

\[ v_{ik}=V_s[S^0_{ik};c^0_{ik}],\qquad V_s:\mathbb R^{64+d_c}\to\mathbb R^{64}, \]

\[ \delta_{ik}=\operatorname{where}(a_{ik},O\,m_{ik},0),\qquad O:\mathbb R^{64}\to\mathbb R^{64}. \]

V_s、O 均无 bias，O 全零初始化。两者在三模式中相同注册、相同初值，不归入 B 或 D 专属参数，不声称它们本身经过了独立模块删除验证。

### B：整窗节点粗路由

B 专属参数：

- 接收／源节点嵌入 E_R^B、E_S^B，各 [N,16]；
- TOD_B [T_day,8]、DOW_B [7,8]，T_day=24（EV）或288（PEMS），历史拼接 g_t^B∈R16；
- W_sum：Linear(K(65+d_c),32,bias=True)；
- W_cal：Linear(16,32,bias=False)；
- W_rc、W_sc：Linear(48,32,bias=False)；
- W_q、W_key：Linear(96+d_c,64,bias=False)。

按现有 canonical 节点身份顺序，历史由早到晚，槽内拼接 [S^0,c^0,a] 后展开：

\[ u_i=\operatorname{GELU}\!\left( W_{\rm sum}\operatorname{vec}_{t=1}^{K}[S^0_{it};c^0_{it};a_{it}] +W_{\rm cal}g_K^B\right), \]

\[ q_i^r=W_{rc}[u_i;E_{R,i}^B],\quad z_j^r=W_{sc}[u_j;E_{S,j}^B],\quad \phi(x)=\frac{x}{\sqrt{1+\sum_d x_d^2}}, \]

\[ L_{ij}=8\,\phi(q_i^r)^\top\phi(z_j^r),\qquad n_{ij}=\sum_{t=1}^{K}a_{it}a_{jt}. \]

每个接收节点选 R=min(16,N) 个候选，源只在 n_ij>0 时合法：

1. 第一槽固定保留合法 self；接收整窗无有效值时 self 槽无效。
2. 其余 R−1 槽按 L_ij 从大到小选合法非 self。
3. 相同分数按 canonical 节点身份顺序稳定打破平分。不得向 logits 加小扰动伪造稳定性；节点置换验收同步置换身份及嵌入。
4. 不足 R 个时使用安全索引＋独立 false mask padding，不复制合法 self 充数。
5. top-k 的离散集合不求导，不使用 straight-through。被选中的 L_ij 必须以原计算图参与下一步 logits，不能 detach。

可以用 a 与其转置的乘法得到 n_ij，不形成不必要的 [b,N,N,K] 扩展。整窗粗路由只有一份 [b,N,N] 分数，不为四头重复建立四份粗核。

### B：所选节点全部历史的细读取

\[ q_{ik}=W_q[S^0_{ik};c^0_{ik};g_k^B;E_{R,i}^B], \quad z_{jt}=W_{\rm key}[S^0_{jt};c^0_{jt};g_t^B;E_{S,j}^B]. \]

各分成4头，每头16维。每个接收历史 k 对所选节点 j 的全部历史 t 计算：

\[ \ell^h_{ikjt} =\frac{\langle q^h_{ik},z^h_{jt}\rangle}{\sqrt{16}} +L_{ij}-\log(\max(n_{ij},1)). \]

合法项同时满足：候选槽有效、a_ik、a_it、a_jt。最后两个有效位保证 D 的源／中心在同一个 t 都有合法历史。所有 t 均在预测起点前；允许 t>k，不是访问预测未来。

\[ \alpha^h_{ikjt} =\operatorname{masked\_softmax}_{(j,t)}(\ell^h_{ikjt}). \]

必须在 softmax 前处理整行无合法项，采用安全行后归零，确保前向和反向 finite。不能先做全 -inf softmax 再遮盖 NaN。n=0 先用安全值计算 log，再按真实有效性排除。

减 log(n_ij) 只修正候选有效历史数带来的计数先验；当各 n_ij 都等于12时它会抵消，不能当作 PEMS 普遍收益的解释。没有显式 lag bias、预测 horizon embedding、额外 null token、噪声路由或其他新参数。

B 输出的是候选、合法性及四头 α；不先把源 value 聚合为单一消息后再交给 D。实际代码可以融合计算以省内存，但必须保留这一数学顺序。

### D：接收者条件非线性中心响应

D 的节点嵌入 E_D[N,16]、TOD_D／DOW_D 与 B **独立归属**，日历维度仍各8。删除 B 不得连带删除 D 所需条件。

对每个接收节点按 a 的有效历史均值形成条件：

\[ d_i=[\overline{S^0}_i;\overline{c^0}_i;E_{D,i};     \overline{g^D}_i;\tfrac1K\sum_t a_{it}] \in\mathbb R^{97+d_c}. \]

均值分母为 max(有效历史数,1)，空时相关均值置零。g^D 按该接收节点的 a 加权。条件 MLP 为 Linear(97+d_c,32,bias=True)→GELU→Linear(32,128,bias=True)，最后一层 weight/bias 全零。将128维分成 p_i、b_i 各64：

\[ \gamma_i=1+\tanh(p_i),\quad \beta_i=b_i,\quad \Phi_i(v)=\operatorname{GELU}(\gamma_i\odot v+\beta_i). \]

GELU 采用 PyTorch 原 exact 形式（approximate="none"），不在实现中换激活。先对每条源消息及接收者同历史 t 的值分别做同一个 Φ_i：

\[ e_{ijt}=\Phi_i(v_{jt})-\Phi_i(v_{it}). \]

按64维的连续四段分头，**每头 α 只作用于对应16维**：

\[ m^h_{ik}=\sum_{j\in{\cal J}_i}\sum_t\alpha^h_{ikjt}\,e^h_{ijt}, \qquad m_{ik}=\operatorname{concat}_{h=1}^{4}m^h_{ik}. \]

然后按公共投影经 O 得到 δ，并按上述时间路径注入。pair 差在 FP32 中先形成再归约。不能改为 Φ_i(Σαv)、Φ_i(v_j−v_i)、只在聚合后作 FiLM，或直接减去 Φ_i(v_ik)。

等价展开的中心扣除项是：

\[ \sum_t\left(\sum_j\alpha^h_{ikjt}\right)\Phi_i(v_{it})^h, \]

不是通常的 query k 单点扣除。仅可使用通过独立 oracle 验收的等价实现，不改变上述 FP32 pair 差先算的约定。

### 可主张和不可主张的性质

- j=i 时所有历史的 e 都为0；self 注意力质量是一个隐式零消息选择，不能称本版“没有任何 null 机制”。
- 同历史 t 的各源 value 与接收者 value 相等时，对应差为零。这个性质不等于对任意公共偏移不变，不等于预测不会受损，也不要求分别扰动两端的输入梯度为零。
- γ 有界不意味着 Φ、β、V_s/O 或完整模型整体有界、收缩或数值稳定。
- 同一条件下，共享线性变换可与聚合交换；本版逐源非线性一般不能如此交换。这是结构区别，不是已证实的收益原因。
- coarse 选中评分有梯度，不代表 top-k 集合本身可微。
- 当前 α 的 k、t 是历史表示索引，不是未来 P，也不能直接解释为物理传播时滞。
- O=0 使初始前向回到同参数的完整时间模型，不能保证独立训练结果不差于时间模型；新增分支梯度参与全模型裁剪，甚至不保证首步时间参数更新一致。

### 私有初始化

原时间模型按原 seed2024 及原构造顺序初始化。构造第四章部分时分别使用私有 CPU 随机流：

| 部分       | 私有 CPU seed |
| ---------- | ------------- |
| 公共 V_s/O | 39070         |
| B          | 39071         |
| D          | 39072         |

实现采用独立 CPU generator 或只保护 CPU RNG 的上下文；恢复公共 CPU RNG，不调用会初始化 CUDA 的操作。三模式构造结束后，公共时间参数、公共 V_s/O 及各自保留模块的初始字节必须匹配。不要为了对齐随机数注册被删模块或虚设参数。

各流内固定顺序：公共 V_s、O；B 的 E_R、E_S、TOD、DOW、W_sum、W_cal、W_rc、W_sc、W_q、W_key；D 的 E_D、TOD、DOW、第一线性、第二线性。嵌入 N(0,0.02)；非指定零初始化的线性 weight 用 Xavier uniform，bias 为0；O 和 D 第二线性全零。无新增 dropout、layer norm、batch norm 或其他随机分支。

框架构造器的默认随机消耗亦须局限在相应私有流，显式初始化后的输出是登记依据；独立构造 no_B/no_D 不影响其他流。

O 与 D 末层均为零会产生阶段性梯度：首先 O，再到 B/V_s 与 D 末层，之后可能到 D 前层及条件嵌入。使用至少连续4步的非退化合成优化验证，区分 loss 梯度、weight decay、Adam 状态和实际参数变化，不能要求每个参数首步都获得非零 loss 梯度。

### 参数账（解析与注册量已核对）

令 N 为节点数、T_day 为日内槽数：

\[ P_{\rm shared}=8192+64d_c, \]\[ P_B=32N+8T_{\rm day}+40920+512d_c, \]\[ P_D=16N+8T_{\rm day}+7416+32d_c. \]

| 域      | 时间注册量 | 公共接口 | B      | D     | full 总量 | no_B 总量 | no_D 总量 |
| ------- | ---------- | -------- | ------ | ----- | --------- | --------- | --------- |
| UrbanEV | 176645     | 9472     | 60152  | 12648 | 258917    | 198765    | 246269    |
| AMS     | 97797      | 8896     | 125112 | 47144 | 278949    | —         | —         |
| JHB     | 97797      | 8896     | 48248  | 8712  | 163653    | —         | —         |
| LOA     | 97797      | 8896     | 54072  | 11624 | 172389    | —         | —         |
| MEL     | 97797      | 8896     | 48760  | 8968  | 164421    | —         | —         |
| SPO     | 97797      | 8896     | 48248  | 8712  | 163653    | —         | —         |
| SZH     | 97797      | 8896     | 92984  | 31080 | 230757    | —         | —         |
| PEMS04  | 108304     | 8768     | 57656  | 14920 | 189648    | —         | —         |
| PEMS08  | 108304     | 8768     | 53272  | 12728 | 183072    | 129800    | 170344    |

“—”表示本轮无该域的删除任务，不是该模式不能构造。实际 22 项注册量及缩小节点数后核对的时间闲置键见[参数账](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/parameters.json)。

### 必做的真正模块删除实验

| 配置 | 完整保留                | 完整删除                                                    | 固定、无新增可训练参数的接续 |
| ---- | ----------------------- | ----------------------------------------------------------- | ---------------------------- |
| full | 时间主体、V_s/O、B、D   | 无                                                          | 上述完整路径                        |
| no_B | 时间主体、V_s/O、整个 D | B 的整窗摘要、粗评分、top-k、细 Q/K、全部专属嵌入与路由参数 | 同历史 k 的全有效源均匀聚合  |
| no_D | 时间主体、V_s/O、整个 B | D 的条件 MLP、专属嵌入、γ/β、逐源非线性及中心差全部删除     | B 对原始 v_jt 直接加权       |

no_B 的精确定义：

\[ m_{ik}= \frac{\sum_j a_{jk}\,[\Phi_i(v_{jk})-\Phi_i(v_{ik})]} {\max(\sum_j a_{jk},1)} \]

并对无效接收 a_ik=0 的行归零。self 包含在合法源数中，贡献零差。接续保留跨节点信息，从而使 D 仍完整运行；它不是“完全无空间模型”，而是用固定同槽均匀连接替代 B 的整套可学习选择、非均匀权重和跨历史读取。

不能用 self-only 或零消息将 D 连带关闭；也不能先均值 v 再应用 Φ，因为非线性不等价。没有 B 的对象、参数、Adam state、top-k 或细注意力。参数无残留、计算无残留，不能只置门为零或 detach。

no_D 的精确定义：

\[ m^h_{ik}=\sum_{j,t}\alpha^h_{ikjt}v^h_{jt}. \]

没有 D 的对象、参数、Adam state、γ/β、Φ 内的 GELU 和中心扣除。B 的摘要 GELU 与原时间主体非线性正常保留；“删除非线性”只指 D 专属响应。特别不能保留中心差却称“删 D”。

N=1 时 full/no_B 的空间响应为0，no_D 可以保留自历史修正；这是 D 整体职责删除后的实际差别。no_D 不等于纯时间模型。

各配置独立从头训练、独立 validation 选 best、独立冻结、同序 test-once。不是对 full best 临时关开关再跑 test。不同配置共享初始公共组件身份，不共享训练后权重。

论文模块消融仅使用同版 full 与这些真正删除配置；Urban 正文为四 H 等权，PEMS08 保留整体及全部 P。负向消融照实保留，不要求 full 必须赢，不按结果重命名配置／换 seed／重训。历史位置、缩放、null、门控等控制作为内部机制证据，不替代论文模块删除，也不强行展示版本演进。独立纯时间 v10 是固定外部参照，不冒称本版 no_B/no_D。

本轮不额外加 post_filter、late_injection、第三模块或其他诊断训练。新的科学控制需另有具体判断，不由 Codex 自动追加。

### 固定任务与预算

| 模式 | Urban H3/H6/H9/H12 | 六城各一项 | PEMS04 | PEMS08 | Fresh  | Epoch cap 合计 | Update cap 合计 |
| ---- | ------------------ | ---------- | ------ | ------ | ------ | -------------- | --------------- |
| full | 4                  | 6          | 1      | 1      | 12     | 900            | 370400          |
| no_B | 4                  | 0          | 0      | 1      | 5      | 400            | 155500          |
| no_D | 4                  | 0          | 0      | 1      | 5      | 400            | 155500          |
| 合计 | 12                 | 6          | 1      | 3      | **22** | **1700**       | **681400**      |

无缓存执行格，22 个逻辑任务全 fresh。不把历史 full 或独立纯时间引用计入本版 fresh／cache 队列。

九组固定顺序：

1. Urban：full H3→H6→H9→H12，然后 no_B 同序，再 no_D 同序；
2. AMS full；
3. JHB full；
4. LOA full；
5. MEL full；
6. SPO full；
7. SZH full；
8. PEMS04 full；
9. PEMS08 full→no_B→no_D。

每组全部训练／validation 完成→全部正式 best 冻结→按组内相同顺序各 test 一次→技术核验→下一组。共44个单任务 train/test 波，q1，不根据中途指标改后续任务。

### 按真实绑定复用的配置

| 域                 | N            | C    | P    | train/eval batch | epochs cap | patience | steps/epoch     |
| ------------------ | ------------ | ---- | ---- | ---------------- | ---------- | -------- | --------------- |
| Urban H3/H6/H9/H12 | 275          | 11   | 1    | 32               | 50         | 20       | 109/109/108/108 |
| AMS                | 2449         | 4    | 1    | 4                | 50         | 20       | 876             |
| JHB/LOA/MEL/SPO    | 47/229/63/47 | 4    | 1    | 32               | 50         | 20       | 110             |
| SZH                | 1445         | 4    | 1    | 8                | 50         | 20       | 438             |
| PEMS04             | 307          | 3    | 12   | 16               | 200        | 40       | 636             |
| PEMS08             | 170          | 3    | 12   | 16               | 200        | 40       | 669             |

原 seed2024、lr0.001、EV weight decay1e-5／PEMS1e-4、clip5及完整 Adam/OneCycle 细节一律从 E17 对应任务实际 config 绑定复制，逐字段对照，不凭记忆重填优化器其他参数。原历史窗口、单点 H 定义、联合 P 输出、特征列顺序、target_idx、节点顺序、标准化、拆分与有效监督语义保持。

### 观察、资源与停止点

[同次 validation 观测](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/observation.md)在训练与 test 关闭。按有效历史槽与 all，以 detached FP64 累加实际目标载体、响应和实际相加结果的平方和、载体与响应的内积以及上下文数和元素数。full/no_D 按头和槽对合法 query 等权汇总熵、self 质量、跨槽质量、绝对槽距与合法候选数。no_B 无路由统计。空分母记 null 和原因。节点 count/SAE/SSE 在原 validation 流式计算，PEMS 汇总全部 P，仅严格刷新 best 时按节点顺序保留。不增加遍历，不改变选轮。隐藏量级与对齐无法定位预测贡献或 test 节点误差。

**I18 资源评估时点**　[资源差异](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/resource-assessment.json)沿用 q1/T2、loader0、FP32 与固定设备。full/no_D 接收者块 16，no_B 接收者 16、源 64。分块仍保存反向所需 GELU 输入，Urban no_B 一份等价 7,434,240,000 B。规划包络最大约 46.03 GiB，计入余量后，未来首次准入最低空闲 57344 MiB。基于既有证据复用与差异评估接受；本轮未重新实测。真实峰值、速度和恢复未测。初次联网准入绑定实际双提交、授权和资源，后台凭证校验贯穿训练与封存，技术失败停止，效果不佳不重跑。

[受限 CPU 记录](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/cpu-results.json)共 5 轮、90 次登记用例，入口累计 197.892782 秒。首轮缺少比较辅助函数、夹具原地修改掩码、保存张量上界误判，另有 no_B 稠密参考反向不一致。第二轮以解析导数定位参考偏差，第三轮用等价 erf 表达式独立求导后通过。补充保护源码、无效值反向与草案拒绝检查后，第四轮通过。操作说明的一处旧模式名已更正并加入接线断言，最终 entry-05 用时 39.329435 秒，18/18 通过，失败、错误、跳过均为 0。普通 FP32 前向及具名 VJP 沿用 atol=1e−6、rtol=1e−5，初始时间输出 exact。未测真实负载。

**I18 送审时点（历史）**　[I18 实现与执行准备](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/REPORT.md)已获 ChatGPT 工程审核接受，涵盖整模块删除接口、entry-05 最终合成验收和资源差异评估。I18 尚未收口，两个实际提交和 closure 引用均未填入草案，批准位均为 false。未创建正式 AUTH 或运行目录。累计开发 test 549，新增训练、validation、test、claim 均为 0。未来完成 22 次新 test 且排除额外访问后才可记 571。v17 未最终采用，v18 效果未知，M7 继续。

**C18 与生产实绩**　E18M 定向复审获 ChatGPT 接受。[C18 收口](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-review-closure-r1/closure.json)确认代码 288950ea30839c3270ac5455a319559241ab5321、公共文档 b5ace499c455dd1b3477ac5a5f0b53b48efb60f3。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/AUTH.json)绑定上述提交。九组全部完成，22 项均有冻结 best、claim 及成对成功收据。12 项达到上限，10 项按 patience 停止，合计 1604 epochs、667846 updates。训练 worker 累加 111499.326430 秒，含 validation，未独立测量 GPU 时间。登记范围内未发现额外 test 或生产技术失败，开发 test 549＋22＝571。

**[D18 整轮审计](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-postrun-diagnosis-r1/REPORT.md)**　按标准化 test MAE/MSE，相对 v17，Urban 四 H 等权增加 0.84%/2.05%，各 H 仍居固定 18 池双第一。六城等权 MAE 增加 3.31%，SPO 对增量贡献最大，MSE 下降 0.34%，MEL 改善抵消部分城市退化。PEMS04、08 全部预测位置双退，两域整体分别增加 6.26%/10.29%、5.99%/10.05%，仍优于独立纯时间 v10。

**整模块删除与观测边界**　按删除相对 full 的 test 误差变化，Urban 四 H 等权 no_B 为 −0.153%/−0.050%，no_D 为 −1.097%/−1.611%。PEMS08 整体依次为 −0.256%/−1.004%、−0.984%/−0.796%。逐任务方向有反例，PEMS08 no_B 的 validation 两项更差。独立训练净差不能拆解同权重贡献。六城和 PEMS04 没有删除实验。路由与隐藏统计描述选择分布及量级，399 次严格刷新保留的节点聚合只支持 validation 分析，无法定位 test 事件或因果。D18 无新增训练、validation、test 或 claim。D18 送审时研究证据与文档候选待 ChatGPT 审核，v18 未最终采用，M7 继续，未进入 M8。

**D18 审核与收口**　ChatGPT 已接受技术核账、独立复算及两份公共候选。[收口回执](../amd-execution-evidence/m7/M7-BD-routedcenter-v18-postrun-review-closure-r1/closure.json)记录 thesis-docs 提交 f566d5668de2c658844693884268e246dbb62ea7。累计 571 次开发 test，v18 未最终采用。

## 11.18 basisview-v19 条件结构基与历史条件三视图（已完成生产，D19 已审）

模型键 ch4_v10_bd_basisview_v19，删除配置后缀为 _no_B 与 _no_D。E19 为[实现送审包](../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/REPORT.md)，含[计划](../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/development-plan.json)、[研究来源](../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/source-notes.md)、[受限 CPU 记录](../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/cpu-results.json)与[操作草案](../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/OPERATIONS.md)。本版无第三模块。保留第三章全部既定结构，从头完整联合训练。

### 11.18.1 决策依据与科学解释边界

D18 中 full 在 Urban 宏和 PEMS08 整体 test 均未优于两种整模块删除；PEMS 两域全部位置的 validation/test 双指标均落后 v17；同范围 12 项 full 的 worker elapsed 增加约 51.7%。这些结果支持比较新的来源和职责组织，不要求先穷尽既有路由/中心响应的所有改法，也不证明它们在所有任务都无用。

本版改变两项假设：

1. B 用有限结构模式描述空间作用，替代逐源两级概率路由和逐源条件变换；保留有效节点共同分量，对偏差分量作受约束的有符号传输。
2. D 不强制只消费中心差，分别处理跨节点表示、本地表示及两者差异，再按节点和历史条件混合。

节点 SSE 集中、历史隐藏范数或熵观察不构成异配、过平滑、脏数据或梯度冲突的已证根因。本版是可检验的研究选择，不保证 full 胜出、不保证六城或 PEMS 全面改善。

### 11.18.2 两个来源与实际改造

**B 直接来源：** Structured Matrix Basis for Multivariate Time Series Forecasting with Interpretable Dynamics，NeurIPS 2024，Sumba。

- 保留共享左右因子、模式专属对角增益、由内容与历史时间条件匹配模式、因式应用。
- 采用 rank 16 的薄因子，并增加每次 forward 的 reduced QR、有界有符号增益、按有效支持的双侧中心化和共同分量保留。作者代码本来已支持薄因子，不把低秩化本身列为本版新增机制。
- 来源的全节点展平 query 改为有效节点内容统计，条件在样本×历史槽共享。原 Sumba 的本地混合和输出卷积不迁入 B，表示消费由独立 D 承担。
- 不迁入来源时间卷积、预测头、损失或训练日程。

**D 直接来源：** Revisiting Heterophily For Graph Neural Networks，NeurIPS 2022，ACM。

- 保留聚合/差异/自身三类视图、各自独立变换、节点条件混合。
- 对当前时空接口重定义为 M、Z−M、Z；使用已有历史条件和固定历史日历编码；GELU、有效 mask、一次目标隐藏注入。
- 来源节点分类的标准低通/高通结论不直接沿用；本版 A 可有符号且非对称，三路只按实际计算命名。
- 不迁入来源分类头或作者实现的固定三倍输出系数；不另加图专家或辅助损失。

两模块都保留可追溯来源并有具体改造。B 的改造涉及算子约束与条件生成，D 涉及时空条件消费和接口组织；不得称原样复现，也不得把三路、低秩、均值保持或有符号计算本身写成首次创新。来源与相近工作见 E19/source-notes.md。两篇均为 NeurIPS 论文，固定作者代码分别取 chenxiaodanhit/Sumba@a1f8f45d2c89e4feb6c8e9399178c95157336f3b 和 SitaoLuan/ACM-GNN@75b4853f29b2ce0844283e4a64c4b1120feb295c。Sumba 该实现只有初始正交且增益未限幅。ACM 该实现有三倍输出。H2STGCN 等已涉及差异通道，J+CWC 是一般中心化分解，贡献边界限于本项目的具体条件、约束和组织，效果待验。

### 11.18.3 继承的时间路径与实际输入

第三章保持 ModernTCN-U+V v10：L=K=12、D=64、blocks=1、G5/R4、U/V、native head、完整 RevIN；patch_size/stride=1，large/small kernel=7/3，merge_kernels=false，ffn_ratio=1，dropout=.1，head_dropout=0，RevIN affine=false。

完整原时间 block 完成后，从 encoded[B*N,C,64,12] 的 target_idx=0 读取 S[B,12,N,64]。原链包括 DWConv、norm、FFN1、V、FFN2 和 H0 恒等分支，保持原运算定义和先后。第四章只在完整 block 后的目标隐藏通道注入一次；之后仍由原 native head、U 和完整 RevIN denorm 输出。

公共条件 c[B,12,N,d_c] 继承 history_state 的实际计算，不重写：

```
[target_history_mean,
 log1p(target_history_population_variance),
 current_F, delta_F, current_G, boundary]
```

它来自 pre-RevIN 的既有 finite 历史输入；target 均值/方差沿原 12 槽归约，delta_F 首槽为0，boundary 首槽为0，其余为1。该函数本身不是重新按 a 计算统计；不要暗改其定义。

| 数据域  | F 数 | G 数 |    C |  d_c | T_day |
| ------- | ---: | ---: | ---: | ---: | ----: |
| UrbanEV |    6 |    5 |   11 |   20 |    24 |
| CHARGED |    4 |    0 |    4 |   11 |    24 |
| PEMS    |    3 |    0 |    3 |    9 |   288 |

a 为既有目标历史有效位 bool[B,12,N]。在第四章计算之前用 where(a, value, 0) 净化 S、c；不能用 NaN×0。不得把新 mask 插进受保护时间主体，也不得声称原时间路径不会间接消费无效位置的预处理值。

history_calendar[B,12,2] 使用已有 [TOD,DOW]：TOD∈[0,1)，round(TOD*T_day) 与原值的离散对齐误差不超过原1e−4界限，DOW 为0…6整数。继续沿用原接口检查。只用输入窗口内历史标记，不加未来目标或未获准未来信息。

node_indices 若提供，只接受 canonical 节点身份的完整置换。P_s/Q_s 在 canonical 节点顺序做 QR 后再按 node_indices 取行；输入、mask、身份同步置换。生产最小 N=47，固定 r=16 不存在 N<r 的生产任务；不引入自动变 rank 规则。

### 11.18.4 公共适配器

三个配置均保留：

```
V_s: Linear(64+d_c, 64, bias=False)
O:   Linear(64, 64, bias=False)
```

令：

\[
Z=\operatorname{where}(a,V_s([S_{\rm safe},c_{\rm safe}]),0).
\]

V_s、O 不归 B/D 专属。公共私有 CPU seed 保持 v18 的 39070，沿用相同构造和初始化顺序，使同任务公共适配器初始字节与 v18 一致；V_s 为 Xavier uniform，O 为全零。不得为新模式变化额外初始化或补占随机数。

### 11.18.5 B：保共同分量的条件结构基

固定：r=16，模式数 m=5，query/key 宽度16，TOD/DOW embedding 各8维。B 的所有可训练参数包括：

- Theta_P、Theta_Q，各 [N,16]；
- Sigma [5,16]；
- TOD embedding [T_day,8]、DOW embedding [7,8]；
- query Linear(145+d_c,16,bias=True)；
- key Linear(16,16,bias=False)。

#### 11.18.5.1 共享左右因子和模式

每次模型 forward 对两个 raw 因子各做一次 reduced QR，得到 P_s、Q_s[N,16]，供该次所有 batch、历史槽和模式共享。不能在每节点、每槽或每模式重复 QR，也不能 detach 这些因子。

规定 QR 符号：s_j=−1 当 R_jj<0，否则+1；P_s=Q_P·s，Q_s=Q_Q·s，分别使用各自 R。sign 选择 detach，QR 本体保留梯度。s 只作列符号规范，不给 raw 因子做参数原地投影。

模式增益：

\[
s_m=\tanh(\Sigma_m)\in(-1,1)^{16}.
\]

它们是有符号模式增益，不称真实奇异值。

#### 11.18.5.2 内容和时间条件

以下统计都在每个样本 b、历史槽 k 的有效节点轴上归约，不能产生 receiver-specific 的 B 系数。

令 n=Σ_i a_i，den=max(n,1)，rho=n/N。计算有效节点的 mean(S)、population std(S) 和 mean(c)：

\[
\mu_S=\frac{\sum_i S_{{\rm safe},i}}{\mathrm{den}},\qquad
X_{S,i}=\operatorname{where}(a_i,S_{{\rm safe},i}-\mu_S,0),\qquad
v_S=\frac{\sum_i X_{S,i}^2}{\mathrm{den}}.
\]

所有减法、平方和归约只消费已经净化的 S_safe/c_safe，不能先对原始无效 NaN/Inf 做算术再用 where 遮掩。std_S=where(n>0,sqrt(v_S+1e−6),0)。mean(c) 同样用 safe c 和 den。输入顺序固定为：

```
g = [mean(S)[64], std(S)[64], mean(c)[d_c],
     rho[1], TOD_embedding[8], DOW_embedding[8]]
```

故 g[B,12,145+d_c]，query[B,12,16]：

\[
q=\mathrm{GELU}(W_qg+b_q),\quad
k_m=W_k s_m,\quad
\alpha_m=\mathrm{softmax}_m(q^\top k_m/4),\quad
d=\sum_{m=1}^5\alpha_m s_m.
\]

GELU 使用 PyTorch approximate='none'。keys 来自同组有界模式，不增加独立 key 表。alpha[B,12,5]、d[B,12,16] 在节点间共享；不能改成 [B,12,N,…]。

全无效槽的统计保持有定义，日历仍合法，内部 alpha 可计算；其消息为0、观测不计该槽的模式分布。不会把 all-invalid 内部 softmax 值冒充有效路由。

#### 11.18.5.3 空间作用的数学定义

对固定 b,k，n>0 时：

\[
J_a=\frac{aa^\top}{n},\qquad
C_a=\operatorname{diag}(a)-J_a,
\]
\[
A_a=J_a+C_aP_s\operatorname{diag}(d)Q_s^\top C_a,\qquad
M=A_aZ.
\]

n=0 时定义 M=0。n=1 时 M 在唯一有效节点等于 Z。禁止先除以0再用 where 遮掩 NaN。

生产实现必须因式计算，不构造 N×N：

1. mu=Σ_i Z_i/den；
2. X=where(a,Z−mu,0)；
3. G=Q_s^T X，形状 [B,12,16,64]；
4. T=where(a,P_s(d⊙G),0)；
5. M=where(a,mu+T−Σ_i T_i/den,0)。

五个模式先在16维混合，不产生五份 [B,12,N,64] 消息。实现以 (Xᵀ Q_s)ᵀ 计算 G，d 在 64 特征轴广播，随后以 ((d⊙G)ᵀ P_sᵀ)ᵀ 计算投影并按 a 清零。µ 和 T 的均值沿节点轴广播。仅合成小图独立参考可显式构造 A。

这是同历史槽的全有效节点作用，包含自身。相较 v18 的 top16×12 支持，实际支持及参数化已改变，须显式登记。本版没有显式 source-time 路由；S 由完整历史时间模型产生，不等于新增了可识别的物理传播时延或窗口外信息。

#### 11.18.5.4 可以和不可以声明的性质

对给定二值 mask 和条件 d，在实数精确算术下：

- 有效节点常量表示和有效节点均值保持；
- n>0 时算子2-范数为1，零均值部分范数不超过1；
- rank(A_a)≤1+min(16,n−1)。

这只约束当前隐藏 Z 的该次空间作用。d 依赖输入，不能因此称整个 B、D 或完整网络1-Lipschitz；D/O/预测路径也不继承均值保持。它不是原始需求守恒，不保证缺失鲁棒性、不保证防止全部信息压缩。

P_s≠Q_s 时一般非对称，不能称固定图拉普拉斯本征滤波。A 可有负项，不能称双随机概率矩阵，不能套用概率路由熵解释 A 的元素。

QR 的满列秩与反向数值敏感性单列风险；保留既有 nonfinite/技术失败停止机制，不自行加入新正则、raw 因子重置、梯度截断、伪逆或换算子修复。不得因缺少新版 CUDA 峰值或逐位证明自动加真实探针。

### 11.18.6 D：历史条件三视图消费

输入 Z、M、c_safe、a、rho 和已有历史日历。三个视图在特征轴分别独立变换：

\[
H_m=\mathrm{GELU}(W_mM+b_m),\quad
H_\Delta=\mathrm{GELU}(W_\Delta(Z-M)+b_\Delta),\quad
H_z=\mathrm{GELU}(W_zZ+b_z).
\]

每个 Linear 为64→64、bias=True。参数不共享，GELU approximate='none'。各分支输出用 where(a,…,0) 净化，避免 bias 在无效节点留下非零值。

固定无参数日历编码：

```
e_time = [sin(2*pi*tod_index/T_day), cos(2*pi*tod_index/T_day),
          sin(2*pi*dow_index/7),    cos(2*pi*dow_index/7)]
```

以输入的历史合法索引计算 FP32 特征，不用未来位置 P 生成条件，不依赖 B 的私有 embedding，因此 no_B 下 D 仍完整。

门输入顺序固定：

```
z_gate = [Z[64], M[64], c_safe[d_c], rho[1], e_time[4]]
Linear(133+d_c,32,bias=True) → GELU → Linear(32,3,bias=True)
→ softmax over 3
```

权重顺序为跨节点、差异、本地，即 [m,Delta,z]。权重按样本×历史槽×节点生成，每视图一个标量，对64特征广播。没有逐通道门、额外温度、门损失或新 dropout。

门不重复拼接 Z−M：因为进入第一层线性前，[Z,M,Z−M] 的第三块可被前两块线性吸收，保留它只增加冗余参数；这不删除 H_Delta 的独立非线性分支。

\[
U_m=\beta_mH_m,\quad U_\Delta=\beta_\Delta H_\Delta,\quad U_z=\beta_zH_z,
\]
\[
R=\operatorname{where}(a,(U_m+U_\Delta)+U_z,0),\qquad
\delta=\operatorname{where}(a,O(R),0).
\]

不加混合后的 ReLU、固定三倍系数、预测端 contrast、null-center、独立残差预测或辅助 loss。

将 delta 注入 encoded.clone() 的 target_idx=0 通道一次，其他通道保持原字节与梯度连接，再走原 head/U/RevIN。不可原地改掉已经供空间分支读取的 S/encoded。

“本地视图”是经独立变换的 Z，不等于严格恒等回退，也不保证训练后退回独立纯时间。M+(Z−M)=Z 是非线性之前的代数关系；独立非线性和条件混合不构成信息无损或净收益证明。三视图仍可能学到冗余，后续按真实消融和观测判断。

### 11.18.7 初始化和公共 RNG

原时间模型按全局 seed2024、原构造顺序先构造。新增模块初始化只用保存/恢复 CPU RNG 的私有流，不初始化 CUDA RNG，不污染后续全局随机序列。

| 组件       | 私有 CPU seed | 顺序与初始化                                                 |
| ---------- | ------------: | ------------------------------------------------------------ |
| 公共 V_s/O |         39070 | 原 v18 顺序和函数，V_s Xavier，O zero                        |
| B          |         39081 | Theta_P orthogonal_ → Theta_Q orthogonal_ → Sigma randn(5,16) → TOD embedding → DOW embedding → query Linear → key Linear |
| D          |         39082 | m view → Delta view → z view → gate first Linear → gate last Linear |

Theta_P/Q 注册 raw 因子；构造时 orthogonal_，forward 再按规定 QR。Sigma 为 N(0,1)，没有另加共同初始 gain 或交替符号模板。embedding 为 N(0,.02)。非指定零 Linear weight 为 Xavier uniform、bias0。D gate 最后一层 weight/bias 都为0，初始门等于1/3。其余 view 不置零。

构造器默认随机消耗包含在相应私有流中；新 B/D 依表顺序构造并立即按规定初始化，公共 V_s/O 完全沿用 v18 的既有函数和顺序，snapshot 记录最终字节。不同 mode 跳过删除模块，不创建占位模块或额外消耗其私有流。所有模式的时间参数、公共 V_s/O、保留 B 或 D 的初始字节分别一致。

O=0 只保证初始预测与同时间参数的原时间模型 exact；不保证联合训练轨迹相同，也不证明空间净收益。分支初始 loss 梯度可为0，连续多步验收区分 loss 梯度、weight decay、Adam state 和实际参数变化。

### 11.18.8 真正的整模块删除

| mode | B                                                            | D                                            | 预先固定的接口                                               |
| ---- | ------------------------------------------------------------ | -------------------------------------------- | ------------------------------------------------------------ |
| full | 全部保留                                                     | 全部保留                                     | 上述完整公式                                                 |
| no_B | 整个对象、专属参数、QR、模式、query/key、私有日历 embedding 均不存在 | 完整保留                                     | 外置无参数函数计算同槽有效 Z 的均值，广播到有效目标作为 M，含自身；无效目标0 |
| no_D | 完整保留                                                     | 三支 Linear/GELU、门及所有专属参数计算不存在 | R=M，直接经公共 O 注入                                       |

V_s/O、时间模型、已有 c 和历史日历公共输入在三种配置都保留。no_B 的均值接续不藏 B 的模式或学习计算；no_D 不把整个第四章输出清零。被删模块不得有 optimizer 参数或 Adam state。

论文可用 w/o B、w/o D，正文明确均值接续/直接读取。no_B 不是“完全无空间”，no_D 不是“纯时间”。no_B 比较检验受约束学习传输相对固定均值接续的净作用；不能把它解释为全部跨节点信息的必要性。

独立纯时间 v10 继续按既有主比较来源引用；本版不新增正式 no_BD，也不把旧独立基线未经等价核验冒称同版 fresh no_BD。

### 11.18.9 参数推导与实际核账

设 d_c=d，T_day=T：

\[
P_{\rm public}=8192+64d,\quad
P_B=32N+8T+2728+16d,\quad
P_D=16867+32d.
\]

| 形状             |   时间 | 公共 |     B |     D |   full | no_B（仅已登记任务） | no_D（仅已登记任务） |
| ---------------- | -----: | ---: | ----: | ----: | -----: | -------------------: | -------------------: |
| Urban 各 H，N275 | 176645 | 9472 | 12040 | 17507 | 215664 |               203624 |               198157 |
| AMS，N2449       |  97797 | 8896 | 81464 | 17219 | 205376 |                    — |                    — |
| JHB/SPO，N47     |  97797 | 8896 |  4600 | 17219 | 128512 |                    — |                    — |
| LOA，N229        |  97797 | 8896 | 10424 | 17219 | 134336 |                    — |                    — |
| MEL，N63         |  97797 | 8896 |  5112 | 17219 | 129024 |                    — |                    — |
| SZH，N1445       |  97797 | 8896 | 49336 | 17219 | 173248 |                    — |                    — |
| PEMS04，N307     | 108304 | 8768 | 15000 | 17155 | 149227 |                    — |                    — |
| PEMS08，N170     | 108304 | 8768 | 10616 | 17155 | 144843 |               134227 |               127688 |

22 项按真实形状逐项构造计数，注册量与上表一致。每项保留原时间 50504 个闲置参数，图可达量为注册量减 50504，连接由小合成图核验。真实形状没有执行前向。详见 E19/parameters.json。

### 11.18.10 观测：仅原 validation 同次前向

保留原 epoch history、优化记录、hidden_fusion 和严格 best 刷新时的节点 SAE/SSE/count，不新增验证遍历、不读取 test 逐样本值、不加载真实权重做额外干预。

以最小专用字段增加以下统计，FP32 实际中间结果 detach 后做 FP64 归约。按历史槽1…12及 all 汇总，历史槽不是预测位置。

**B 统计，仅 B 存在且 n>0 时：**

- 有效 context_count、n/rho 分布的 sum/sum2/min/max。
- 五模式 alpha 的 sum/sum2，模式分布 entropy，16维 d 的绝对值/平方和和 max_abs。entropy 只属于 alpha，不属于 signed A。
- sum_Z2、sum_X2、sum_G2、sum_M2、sum_(M−mu)2、sum_(M−Z)2，其中 X、G、mu 均为实际 B 中间值；用以区分模式权重和真实偏差传输量。
- 每 batch 得到的两组 QR 的 min_abs_diag_R 和列正交残差，仅作数值描述，不附加新的训练选择门槛或自动重置。
- 有效节点 mean(M) 与 mean(Z) 的差额范数/最大绝对值；不声称 FP32 逐位守恒。

no_B 的 B 专属字段明确为不适用/null，不伪造 alpha；可保留 M/Z 的公共量级。n=0 不计为有效模式观测。

**D 统计，仅 D 存在且目标有效时：**

- 每视图 beta 的 sum/sum2/count。
- 三个实际加权输出 U_m/U_Delta/U_z 的平方和和三组两两内积、R 的平方和；由此能看到高权重但小输出或分支相消，不将门权重直接当预测贡献。
- 各 view 和 delta 的有效元素计数、量级；原 S/delta/joined 统计沿实际注入点保留。
- 严格 best 保留节点 SAE/SSE/count。未增加可选的节点门值或 delta 统计。字段、分母及空值见 E19/observation.md。

no_D 的 D 专属字段明确不适用，不用假常量门占位。统计采用稳定的流式 sum/count，空值有明确语义，异常退出清空；train/test 全关闭。开关不改变预测、梯度、RNG 或正式指标，合成验收对照。不得扩建通用观测平台、另跑无训练“诊断负载”或把观测变成辅助 loss。

### 11.18.11 任务矩阵、科学字段与执行顺序

继承 E18 逐任务数据、顺序、节点、切分、标准化、mask、seed、训练与评价字段。计划来源：

```
/public/home/yueweiting/大论文/amd-execution-evidence/m7/M7-BD-routedcenter-v18-implementation-r1/development-plan.json
SHA-256 567fbf3a1335d26e54c57b65faaca65c96675cecd7e91f67e8a29c8c7952ccff
```

逐任务从上述计划继承，对同域同 H 的 full 和同模式记录分别核对。变化限于身份、结构、初始化与观测及相应资源，见 E19/scientific-diff.json。

| 配置 | fresh | 缓存执行格 | cap epochs 合计 | cap updates 合计 |
| ---- | ----: | ---------: | --------------: | ---------------: |
| full |    12 |          0 |             900 |           370400 |
| no_B |     5 |          0 |             400 |           155500 |
| no_D |     5 |          0 |             400 |           155500 |
| 合计 |    22 |          0 |            1700 |           681400 |

full 为 Urban H3/H6/H9/H12、CHARGED AMS/JHB/LOA/MEL/SPO/SZH H1、PEMS04/08；两个删除各为 Urban 四 H＋PEMS08。PEMS 任务身份 H1、预测 P12，不混淆两轴。

| 域              | train/eval batch | cap/patience | 每 epoch updates |
| --------------- | ---------------: | ------------ | ---------------: |
| Urban H3/H6     |            32/32 | 50/20        |            各109 |
| Urban H9/H12    |            32/32 | 50/20        |            各108 |
| AMS             |              4/4 | 50/20        |              876 |
| JHB/LOA/MEL/SPO |            32/32 | 50/20        |            各110 |
| SZH             |              8/8 | 50/20        |              438 |
| PEMS04          |            16/16 | 200/40       |              636 |
| PEMS08          |            16/16 | 200/40       |              669 |

九组：

1. Urban：full H3→H6→H9→H12，再 no_B 同四H，再 no_D 同四H；
2. AMS full；
3. JHB full；
4. LOA full；
5. MEL full；
6. SPO full；
7. SZH full；
8. PEMS04 full；
9. PEMS08 full→no_B→no_D。

每组先完成全部 train/validation，再冻结组内所有 best，再按同序各 test-once，核验该组后自动接续下一组。22训练＋22测试＝44单任务波。不得据中途指标取消后续任务或改科学设置。

本轮不增加插点对照：保留 v18/v14 完整 block 后的固定插点，主要检验新 B/D 的净作用；v17 位置诊断仅作既有证据。也不新增 CHARGED/PEMS04 删除、no_BD、多 seed 或搜索；不能将未做的域写成已验证模块必要性。

核心训练字段保持：

- seed2024；Adam lr=.001、betas=.9/.999、eps=1e−8、amsgrad=false、foreach=false；EV weight_decay=1e−5，PEMS=1e−4。
- FP32、AMP=false，accumulation1，全模型 clip_norm5；原 TF32/cudnn/determinism 设置、loader workers0、线程数和 shuffle/drop_last 不变。
- 统一 train_standardized_masked_mse；auxiliary={}；无 future_target_feedback/horizon_curriculum。
- 每完成 epoch 的原 validation MSE 严格下降选 best，min_delta0；MAE 只报告，不改变正式选轮。
- OneCycleLR 按原 cap×steps 完整周期：cos、max_lr .001、pct_start .1、div_factor25、final_div_factor10000、cycle_momentum=true、base_momentum .85、max_momentum .95、three_phase=false，successful_optimizer_update 后 step。不得按早停预计长度重缩周期。

I19 送审时累计开发 test 为 571。D19 已核实本版新增 22 次，累计 593 次。缓存/静态计数/合成测试不增加开发 test。

### 11.18.12 资源与执行边界

固定 GPU-3d365efd-300b-f527-e8fe-703fb0cfb738，q1、T2、interop1、loader0、FP32。CPU 亲和集 [8,9,10,11,40,41,42,43]，MKL/OMP 各 2，OPENBLAS/NUMBA/NUMEXPR/VECLIB 各 1。启动最低空闲显存保持 57344 MiB。B 两次收缩 O(BK N r D)，两次 reduced QR 每前向 O(Nr²)，D 为 O(BK N D²)。固定宽度时空间计算随 N 线性。按历史实测和新增张量估算，最大静态规划约 21.74 GiB，含时间反向、载体副本、QR、三支、门、优化器及验证暂存的差异评估。基于既有证据复用与差异评估接受；本轮未重新实测。未验证新版 GPU 峰值、吞吐、数值重演或恢复，仍须启动时核设备、分配和空闲量。

使用既有唯一总入口，初始联网准入绑定提交、公共字节、来源、配置、正式 AUTH 和设备，随后后台凭本地身份和凭证接续。技术失败阻断并保留访问与成本，正常早停和负向结果不构成重跑理由。entry-02 的 18 项受限合成 CPU 验收通过。ChatGPT 已接受 I19 工程实现、整模块删除接口、entry-02 最终验收、执行计划、资源差异评估及原公共候选。I19 送审时尚未收口、授权或生产。此后 ChatGPT 已接受 E19M-r1 及 E19M-r2 作者立场增量和引用。

**C19 与生产实绩**　[C19 收口](../amd-execution-evidence/m7/M7-BD-basisview-v19-review-closure-r1/closure.json)绑定代码 9f786ad4e90439e93f3f402a7ae0333ed0cb769a 与公共文档 f51f68921d7701b8d22c28ea7b641fc407883de5。[正式 AUTH](../amd-execution-evidence/m7/M7-BD-basisview-v19-implementation-r1/AUTH.json)与初始准入、实际提交及原计划匹配。22 项 fresh、零缓存，九组 44 波完成，4 项按 cap、18 项按 patience 结束。累计 1283 epochs、510156 updates，训练 worker elapsed 62668.428362 秒，含验证等开销。

**D19 已审**　按标准化 MAE/MSE，Urban 四 H 等权、CHARGED 六城等权、PEMS04、PEMS08 的固定 18 池 test 名次依次为 1/2、7/3、7/6、8/8。相对 v18，Urban 与 PEMS08 双退，PEMS04 双改善，六城 MAE 降而 MSE 升。删除 B 或 D 后 Urban 宏与 PEMS08 整体 test 双指标均升高，但 H9、H12 删除 D 后 validation 和 test 均双改善。独立重训差额仅反映配置净效应。原有 validation 的结构基、三视图、隐藏量和节点聚合不能分解单个机制的预测贡献。M7 继续，v19 未最终采用，未进入 M8。

## 11.19 v20–v22 三个独立候选与固定串行批次（原批次已完成）

用户只对本批指定从同一 D19 出发，预先固定 peerstat_v20、bandpoly_v21、peerinteract_v22。前版结果不改变后版。每版都有两个必需模块，不增加第三模块、插点控制、双删除、搜索或额外 seed。D19 的公共收口只接纳 v19 审计与记录。本批实际代码、合成验收、公共字节及执行准备待 ChatGPT 审核，无执行授权或真实结果。

### 公共接口与任务合同

沿用 ModernTCN-U+V v10，G5/R4、RevIN、stem、时间块及恒等支路、U/V、native head、目标选择、原初始化和闲置注册参数均保留。读取完整时间块后的目标 S[b,12,N,64]、历史目标有效位 a[b,12,N] 和既有 c[b,12,N,d]。d 依 Urban、CHARGED、PEMS 为 20、11、9，包含 RevIN 前目标窗均值和 log1p 总体方差、当前连续量及首槽为零的一阶差、原其他日历和边界标记。第四章支路按 a 屏蔽 S、c，公共 Z=a·V_s[S,c]，delta=a·O(R)。V_s 为 (64+d)→64 无偏置，O 为 64→64 无偏置。对原编码 clone，仅目标通道一次写入 S+delta，再经原 head、U 和完整 RevIN denorm。不读取未来日历、未来目标、geo 或 sem。历史槽 t 与预测位置 P 分开。

每格 seed 2024，从头完整联合训练，无跨版本热启动。公共私有随机流 39070，V_s Xavier uniform 增益 1，O 全零。各版 B/D 独立初始化且恢复外部 RNG，删除不改变剩余参数初值。下列新矩阵默认 Xavier uniform、一般偏置 0，LN0 为末维 64、eps=1e−5、无 affine。FP32，不增 dropout、BN、辅助损失或预测端修正。公共参数数 8192+64d，所有模式保留。删除模块无对象、专属参数、计算和 Adam 状态。

### peerstat_v20　分段历史关系与条件邻域分布响应

B（42020）取 MS-FLOW 的窗口稀疏通信与 GATv2 的查询依赖非线性打分。D（42021）将 PNA 多统计改成由同一关系定义的分布修正。PNAGMDA 已联合注意力与多统计，本版让关系权重直接参与统计及梯度，保留均值基底。

1. B 对 LN0(S) 作无偏置 64→16 投影 p。依次取 1–4、5–8、9–12 槽有效 p 均值 A1..3 与各段有效数/4 为 r1..3，取全窗有效 c 均值 cbar，空均值为零。节点嵌入 E[N,8] 正态标准差 .02。按 spatial_v18.calendar_indices 的历史索引，u=TOD/每日槽数（EV 24、PEMS 288），w=DOW/7，ψ_t=[sin(2πu),cos(2πu),sin(2πw),cos(2πw)]。新增消费仅为该编码。f=[A1,A2,A3,cbar,r1,r2,r3,E,ψ_12] 宽 63+d。q、k 各有偏置投影至 16，e_ij=attᵀLeakyReLU(q_i+k_j,.2)/4，att 按 1×16 Xavier 后取向量。
2. 每窗口选最多 min(32,N−1) 个至少一槽有效且非自身的源，分数降序、语义节点 ID 升序破同分，填充无效。K_i 为实际入选数。每槽对入选且该槽有效的源按原分数重做 masked softmax 得 α。索引离散，入选分数正常求导，无补选或 self 回退。空行先安全定义指数与分母，空同伴或无效接收者 R=0。
3. μ=ΣαZ_j，σ=√(Σα(Z_j−μ)²+1e−6)−.001，二次中心计算。upper=max Z_j−μ、lower=μ−min Z_j，极值取有效支持、不乘权重，并列仅向最小语义 ID 传该项梯度。T=[μ−Z_i,σ,upper,lower]。令 q 为槽内支持数，ρ=q/K_i，h=H(α)/log q，η=1/(qΣα²)，0log0=0，单源 h=0、η=1，空集三者为 0。保留梯度。g=sigmoid(C2 GELU(C1[Z_i,c_i,ψ_t,ρ,h,η]))，两层有偏置 (71+d)→16→64，C2 权重零、偏置 −2。Δ=g⊙W2 GELU(W1 T)，无偏置 256→64→64，R=μ+Δ。
4. no_B 删除评分、嵌入与选择，窗口 K_i 计全部曾有效的其他节点，逐槽全部有效其他源均匀、完整 D。no_D 删除 D 和分布修正统计，只读 B 的 μ。B 参数 3088+32d+8N，D 参数 22720+16d。接收分块评分 64、聚合 32，no_B 全源聚合块 8。训练纯块非重入 checkpoint，验证与测试不重算。

### bandpoly_v21　掩码感知图频带与跨带乘积

B（42120）改造 BernNet。E[N,16] 正态标准差 .25，按行除以 max(范数,1e−6)，点积 s_ij。每节点排自身取前 min(16,N−1)，并列按语义 ID 升序，取无向并集去重。每有向边权 exp(s_ij) 只计一次，自环固定 1。每前向共享一份身份评分，逐样本逐槽 A_ij=a_i a_j A⁰_ij，d_i=Σ_j A_ij，P=D^(−1/2) A D^(−1/2)。无效点安全度取 1，行列为零，屏蔽后不补边。离散边集不求导，保留权重、度与 E 梯度。含自环总有向边数≤33N，单点度可更高。三次 index_add 传播按 4096 边纯块非重入 checkpoint，固定索引，块外累加。

令 X0=Z，Xj=P X(j−1)（j=1..3）。四个 Bernstein 频带按下式计算。

    F0=(X0+3X1+3X2+X3)/8
    F1=3(X0+X1−X2−X3)/8
    F2=3(X0−X1−X2+X3)/8
    F3=(X0−3X1+3X2−X3)/8
    θ=2 sigmoid(Ω), M=Σ θ_k⊙F_k

Ω[4,64] 初始行值为 0、log(5/7)、log(1/2)、log(1/3)，故 θ 初值为 1、5/6、2/3、1/2，M 初始为 .75Z+.25PZ。四带相加恢复 Z，频带有重叠。P 在有效子图上谱位于 [−1,1]。有界滤波性质限于固定图的单通道 B。

D（42121）取 Polynormer 显式乘积思想，区别于 PolyFormer 多项式 token 注意力。G_k=U_k F_k，四个无偏置 64→32。按 01、02、03、12、13、23 顺序，J_kl=(tanh G_k⊙G_l+tanh G_l⊙G_k)/2，R=M+Σ W_kl J_kl/√6，六个独立无偏置 32→64。逐项绝对值上界为两输入绝对值均值，不能推出整网稳定性。

no_B 全删图与传播、频带参数，用四份 Z/4 及 M=Z 作本地接续，保留完整 D。no_D 整删乘积路径，R=M，保留可学习图滤波。B 参数 16N+256，D 参数 20480。

### peerinteract_v22　排除自身的同伴上下文与条件双线性交互

B（42220）改造 SOFTS/STAR。Z 连续四组，每组 16 维。e=GELU(W1 LN0(Z)+b1)，l=2 tanh(W2 e+b2)，64→32→4。u=a exp(l)。逐槽逐组 M_ih=Σ(j≠i)u_jh Z_jh / Σ(j≠i)u_jh。对分子分母均用排他前缀和加排他后缀和，不从总和减自身，不构造 N²。空分母先取 1，空同伴或无效接收者置零。训练与评价均确定性。

D（42221）改造 MUTAN 的低秩双线性融合。q=tanh(Wq[LN0(S),c]+bq)，(64+d)→32。v=tanh(Wm M)，64→32。J=Σ(r=1..4)tanh(A_r q)⊙tanh(B_r v)/2，四对独立 32→32。I=WJ J，32→64。仅 Wq 有偏置，R=a(M+I)。有限输入下 M=0 则 I=R=0，无额外本地输出。no_B 全删评分，以排他前后缀计算等权同伴均值，完整 D。no_D 全删交互，R=M。B 参数 2212，D 参数 14368+32d。

### 三版观测、矩阵与停止边界

仅原 validation 同次前向记录，FP32 载体 detach 后 FP64 求和，历史槽 1–12 与 all 保留计数、有限性与空值原因。共用 S、R、delta 的能量及内积，严格刷新 best 时才保留 validation 节点 count/SAE/SSE。v20 留窗口及槽支持、空源、α 熵、有效支持、最大质量、μ/σ/上下偏差/Δ 的能量、μ·Δ 和门值。v21 留四带能量与六内积、重构残差、M 与六项输出能量、θ、边与度、自环独占数。no_B 标为本地接续。v22 留分组支持、熵、集中度、M/I 与各秩交互能量、M·I。被删计算的字段缺省，保留合法接续实际量。训练和 test 不加观察，无逐样本隐藏存档。删除差额仅作同版独立联合重训比较，三版 no_B 保留信息不同。纯时间 v10 单列。

[总计划](../amd-execution-evidence/m7/M7-BD-threepaths-v20-v22-implementation-r1/development-plan.json)沿用 I19 各同任务的节点顺序、数据切分、标准化、特征、有效掩码、目标及原 batch。UrbanEV 四 H 独立单点 N275/b32，每轮 H3/6 各 109 步、H9/12 各 108 步。六城 H1/P1，AMS 2449/4/876，JHB 47/32/110，LOA 229/32/110，MEL 63/32/110，SPO 47/32/110，SZH 1445/8/438（N/b/步）。PEMS04、08 从 H1 联合 P12，307/16/636、170/16/669。EV cap/patience 50/20，PEMS 200/40。Adam lr .001、β=(.9,.999)、eps 1e−8、衰减 EV 1e−5/PEMS 1e−4，全局 clip 5。OneCycle 按 cap×步，max_lr .001、pct_start .1、div_factor 25、final_div_factor 10000、cos、cycle_momentum 开、.85/.95、three_phase 关。masked 标准化 MSE，validation MSE 严格下降选 best，早停不缩周期。

仅本批顺序 v20→v21→v22，每版 12 full（900 epochs/370400 updates），no_B 与 no_D 各 5（各 400/155500），共 22 fresh、零缓存、1700/681400。先 UrbanEV 按 full、no_B、no_D 各 H3/6/9/12，再 AMS、JHB、LOA、MEL、SPO、SZH、PEMS04 各单项 full，最后 PEMS08 依 full、no_B、no_D。每组先全部训练/validation、冻结全部 best，再同序各一次 test，技术核验后接续。每版单独配置、任务身份和结果封存。三版共 66 fresh、27 组、132 单任务波，上限 5100 epochs、2044200 updates。正常早停或效果差继续，技术失败、非有限、身份或凭证及封存损坏阻断后续，保留成本与产物。

单卡 GPU-3d365efd-300b-f527-e8fe-703fb0cfb738，启动最低空闲 57344 MiB，q1/T2、interop1、loader0、原亲和与锁。基于既有证据复用与差异评估接受；本轮未重新实测。原实施送审时约定工程审核、精确双提交与统一正式 AUTH 后由用户一次启动，初次联网准入后本地接续。该送审时点累计开发 test 593，仅待全部 66 次真实评价完成且访问审计闭合后登记 659，仍属 development_feedback_not_blind。

实际代码 0060229ab0c8c17cd904d7b179b4d9b58c18fe0d、公共文档 2c325c64f47b4d5934b8af7a704ddb05a076bf2e 已收口。原批次 4839 epochs、1959452 updates、训练 worker 303046.6511341883 秒。66 份新 test 与封存、访问对账后累计 659，技术完成不代表最终采用。

# 12. 空间关系与baseline结构

CHARGED 图及派生资产按数据版本隔离。按节点 ID 对齐原始距离后，在各版完整矩阵含对角零上重算总体标准差 σ、exp(−(D/σ)²)、小于 0.1 置零，再按下列原模型方向与归一化生成支持。禁止截取已归一化图。PDFormer 仅用 train，按原 DTW、候选、确定性中心、KShape 与异常策略重新生成。变体、顺序、scaler、来源与算法身份进入资产绑定。

v1–v5主模型的历史geo定义（v6/v7不消费此硬支持）：UrbanEV官方275区域distance.csv；CHARGED各城官方WGS84椭球距离；PEMS采用发布distance.csv的距离权重（单位及是否道路物理长度未核实），派生无向图、平行边取最小合法权重、最短路不可达∞。各节点取至多8个非self有限近邻，并列按固定node order，双向并集+self，不用∞补满，不静默修改原adj。对称支持不要求对称attention。

v1–v5主模型的历史sem定义（v6/v7不消费此硬支持）：仅相应任务train目标，24小时日内均值剖面；PEMS仅构图时按小时先聚合。去均值L2归一化，严格正cosine至多8个非self，保持有向row-top-k+self。norm(centered)<=1e-12 max(1,norm(profile))为常量，仅self且不作为别人候选；真实零参与、缺失独立mask，缺训练小时不得借validation/test补齐。缓存绑定数据版本、split/node order、来源及代码SHA、方法参数。

16个外部baseline为AMD、DLinear、ModernTCN、PatchTST、TimeMixer、TimeXer、iTransformer、PDFormer、HimNet、TESTAM、D2STGNN、MegaCRN、STDN、STAEformer、Graph WaveNet、AGCRN；另列完整v10及v1主模型，共18，指原216项比较集合；v2当时诊断共同池为19模型；v3历史共同池为20模型；v4诊断时加入完整v4为21完整模型，消融另列，固定17参照＋该轮v4另构成18模型排名视图，不改原216项集合。保持原生机制和全部批准历史字段输入，时间模型按BN计算、无显式跨节点传播。结构与训练配置分区保存。七时间baseline跨全部第四章数据域继续使用第三章当前采用的最新统一第二轮UrbanEV MS结构，只适配N/C/L/P、target、输入及日历；不恢复历史M、C.1或弃用版本，PatchTST按实际MS的e_layers=2，ModernTCN保持B_cfg。只有九个新增空间/时空baseline适用对应数据集作者结构→作者推荐完整默认/默认入口→构造器明确默认的回退，缺必需值则报告，不任选相近数据集。完整v10与已封存主模型结构不倒改；v2已完成§11.1实现审核及12-task训练/test，producer为`M7-BD-histstate-v2-implementation-r1/run-v2-r1`、commit=`01e6abb04fc937b165298650b9f7d612842b0845`，U/V结构保持保护；v3历史规格见§11.2，实现、运行及诊断已接受；v4固定规格及历史消融见§11.3，已审实现/closure/AUTH后完成32任务，诊断已接受；v5固定规格见§11.4，已完成22任务且诊断已接受；历史v6已审执行规格见§11.5，全节点因子化B为明确支持变化，正式AUTH及27项运行已完成；v6当时23完整模型池保留；历史已完成v7为24完整模型共同池和固定18池另列，不修改各历史集合。v6完成后诊断已接受；v7已执行规格见§11.6，22fresh结果及信息消费/接口诊断见迁移前原合同 §10.7，已接受并closure；v8已完成规格见§11.7，已核验25个完整模型×12任务的内部共同池及固定18池。三类来源均不能携带旧训练参数覆盖§14统一协议。

Graph WaveNet固定gcn_bool/addaptadj/randomadj=True、aptonly=False、adjtype=doubletransition，随机初始化仅指自适应参数，不随机化固定图。MegaCRN用model/traintest_MegaCRN.py默认结构；STDN PEMS08用作者默认入口conf/PEMSD4_1dim_12.conf结构，训练字段全部覆盖。PDFormer原生baseline保留train-only DTW/模式构造，v1–v5 主模型的 cosine 是历史改造，不能互相冒名。

**固定地理图迁移（用户批准的现行定义）。** CHARGED逐城以官方距离D按目标node_order显式对齐行列ID，核对有限、非负、对称、对角零。sigma=std(vec(D),ddof=0)包含完整矩阵全部元素及对角零；W=exp(-(D/sigma)^2)，严格小于0.1置零、等于0.1保留，得到基础加权A，Aii自然为1。float64计算、阈值后float32缓存；非self零距离有效，不减距离均值、不加2/epsilon、不跨城估sigma。缺失/负值/错位/sigma<=0阻断该城图准备。这是DCRNN来源高斯核向CHARGED的明确迁移，不称官方邻接或已验证最优关系，不搜索阈值。

令R(A)=diag(A1)^(-1)A，零度行输出零。Graph WaveNet消费[R(A),R(A.T)]；D2STGNN消费[R(A).T,R(A.T).T]，分别保存gwn_supports与d2_supports，不混用未注明方向的supports。即使对称A导致两槽重复仍保留两槽；D2后续动态关系、归一化及mask+1e-7按来源保留，固定先验阈值不意味着动态图外严格零。

PDFormer的CHARGED输入A已经是权重，不再高斯化；hop由A>0求有向跳数，对角0、不可达/截断511。若后续绑定结构实际使用dist，必须保留原始距离为代价，不能把相似度当距离；当前登记profile为hop。STDN非PEMS消费B=1[i!=j且Aij>0]再走原cal_lape维度32。不得因孤立点/维度不足缩编码、删节点或补边。仅本批 MP-EVData 七站在原归一化、特征分解、排序和跳过规则后保留实际可用列，再向右补零至原宽。实际两图孤立数均 0，PDFormer 取 6 补 2，STDN 取 6 补 26，映射维度不变。UrbanEV基础拓扑保持原adj.csv和节点顺序，不全局对称化/改成高斯；模型派生自环/二值化另记。PEMS预制连接来自发布有向边的0/1邻接，cost单列为距离权重；PDFormer来源PEMS bidir=True仅作用于其连接副本，v1–v5 的历史无向距离近邻规则不变。原生模型若实际需距离转权重，须记录来源流程，不能将更大cost作为更强连接。

HimNet/MegaCRN/AGCRN/TESTAM保持内部学习关系，STAEformer不增加固定图mask或图位置编码，七时间baseline及完整v10不注入空间图，v1–v5历史模型用自己的geo/sem，v6–v10 使用各版获批的全节点因子化支持。逐域保存距离/原邻接SHA、node_order SHA、sigma/阈值/dtype、自环政策、基础及模型派生SHA；排除自环后报告边数、密度、度分布、无外邻居、孤立点及强/弱连通分量。图密/孤立本身不授权改图；仅真实接口/数值不可执行阻断受影响项。地理构图不读取需求validation/test或据其调阈值。

TESTAM保留原生12输出槽，Urban四H独立训练选索引2/5/8/11，CHARGED选0，PEMS用全部12。本次 ST 四 H 也选 2/5/8/11，MP H3 选 2。主损失、全部专家误差、路由伪标签及mask同时选对应位置，无额外未来监督、不新增可学习P1头。历史TOD加L后选择H，小时周期24、五分钟周期288；不得改成加H后再选H。未监督槽不称已训练12步成果。

ST-EVCDP-v1 的基础图按 volume 列序对齐官方 adj.csv，保留发布自环语义，再按各模型既定方向、归一化、hop 和谱规则派生。v4/v5 第一关系分支按 information.grid 对齐 lon/la，以 FP64 Haversine 计算全对距离，半径 6371.0088 km。只表示发布坐标的近似球面距离，不转换坐标系。官方 distance.csv 只核来源和轴，非对角零不作零距离或最短路邻居。

MP-EVData 的七站仅在 train 原有效 power 上成对求 Pearson ρ，配对不足 2 或任一侧零方差时无定义，否则截到 [−1,1]。基础图对角 1，非对角 max(0,ρ)，无定义填 0，不另加阈值或高斯核。距离对角 0，其余为 sqrt(max(0,2(1−ρ)))，无定义取正无穷。v4/v5 第一分支为统计关联。两域第一分支沿原最近 8 非自身上限、索引并列排序、双向并集及自身支持，语义分支沿原 train 日型正相关近邻。MP 最多 6 个其他节点，宽度不足处用 −1 和无效 mask，无重复。保留原路由、秩、头数和隐藏维度。

# 13. 数据与主实验变体（历史 12 项与双版本 18 项）

UrbanEV 275区域fold6端点3475/3909/4344、L12、H3/6/9/12各P1；原train-only scaler及split-local窗口不重写。F4顺序volume,e_price,s_price,Ta,P,h,hour_sin,hour_cos,weekday_sin,weekday_cos,is_weekend，target0。只预测t+H，未来calendar对应t+H，不用案例测试周替代主比较完整test。

CHARGED v3 Hourly DOI10.5281/zenodo.15814263，2023-04-01至09-30共4392小时，端点3513/3952/4392，六城独立train/graph/eval、无参数共享。AMS2449/JHB47/LOA229/MEL63/SPO47/SZH1445完整站点，按volume列顺序核对距离/站点ID，此为 full 完整版，不作站点裁剪。并行的 remove_zero 使用 [官方固定提交](https://github.com/IntelligentSystemsLab/CHARGED/tree/ff13cefe0c9e15073d02ad1e57efb4054dd70c5a) data/{CITY}_remove_zero/sites.csv，分别保留 1388/35/224/62/41/1379 站。发布者依据全期 volume 与 duration 均全零确定静态集合，不属于 train-only 选择。项目不重筛、不 Top300，按原 volume 相对顺序投影同源数据及属性，不引入价格变更。两版均用项目统一预测协议。C4=[volume,temp,humidity,pressure]，volume为kWh，城市天气复制到节点；L12→下一小时P1。每城正式主表各保留MSE/MAE，不用汇总均值代替；额外六城等权相对改善只可描述，不是效果门槛。

PEMS来源为原始基准发布者wanhuaiyu/ASTGCN，固定commit `86efe627f8d7a1d461be9446a3c9d0960c301d0b`；data/PEMS04/pems04.npz、data/PEMS08/pems08.npz及各distance.csv。README明确flow,occupy,speed，分别[16992,307,3]和[17856,170,3]；时间轴2018-01-01起/2016-07-01起5分钟，L12→P12只监督flow。60/20/20端点10195/13593/16992及10713/14284/17856；整数边索引对应数组节点轴，不能推造GPS/传感器ID或距离单位。

新数据先切时间轴，标签完全在本split，历史可来自之前时点；每连续变量在train有效值跨时空拟合均值/总体std，城市天气按唯一时间统计，零方差scale1。缺失输入只因果ffill、无此前值用train均值；缺失目标不填监督，真实0有效。全部模型同节点/时间原点/标签/输入/scaler/mask；未来仅时间戳日历，不供实测未来天气/价格/需求。CHARGED发布端已有IQR/零序列插值等处理，PEMS为作者加工基准；train-only拟合不能写成整个数据生产链严格无未来信息。

两版各自在 train 有效值上逐连续变量跨时空拟合总体均值与标准差，天气按唯一时间，零方差 scale=1。真实零有效，沿原因果填补。每版各模型共用本版 scaler。dataset_variant 独立于模型 mode，进入任务、resolved、数据图缓存、claim、收据、聚合与来源键。

本次 CHARGED 去零数据保留 raw_exact=false。仅接纳[已绑定的差异清单](../amd-execution-evidence/m7/M7-CHARGED-remove-zero-data-preparation-r1/difference-ranges.csv)所列需求 557、站点汇总属性 38 和距离 59794 处末位差异。站点、顺序映射、时间轴和缺失位置须精确一致，train scaler、处理前缀 X/Y、掩码与坐标已精确一致。两侧按原精度分别核地理邻居、语义常量判定和邻居、加权邻接及边支持。DTW 使用固定平均日型、radius=6 和作者排序规则，保留中间差异，按 top5 成员与实际布尔 sem_mask 判定。六城上述使用结果及 pattern 候选池均一致。该精度例外不改变模型容差，也不预判正式 test 产物。独立批准的初值重试见 §16。

**本次追加的两个小时任务。** 时标均按 Asia/Shanghai 当地民用时间，不再平移。以最新完整小时 t 结束时的 [t−11,t] 预测唯一 t+H，stride=1，按标签归属划分，滚动历史可跨 split 引用此前已发生观测。Urban 原 split-local 规则保持。小时连续 F 沿本节 train 有效总体拟合和因果填补，仅目标 0 监督，保留原始 mask。G=[hour_sin,hour_cos,weekday_sin,weekday_cos,is_weekend] 按 24/7 周期、周一 0、周六日 1 编码，不拟合日历。MS/target_exogenous 输入为 F+G，历史状态 d_s=2+2|F|+|G|+1，候选的历史条件按实际 profile 构造。未来仅原接口可用的已知日历。

- [ST-EVCDP-v1](https://github.com/IntelligentSystemsLab/ST-EVCDP/tree/c9f048b3faf4a022724720c9610119d60010b338/datasets) 按 volume 列序取全部 247 区。2022-06-19 至 07-18，720 小时，端点 432/576/720。按发布时标 [h,h+1h) 分桶，需 12 条有效记录，FP64 累加 volume（kWh），对 price.csv 的 charging_price 直接算术平均。源未明确记录代表区间起点或终点。机场天气按小时键唯一对齐，取 T/P/U 后广播，P 为 mmHg。F=[volume,charging_price,Ta,P,h]，C10，d_s18。H3/6/9/12 分别训练，train 窗口 418/415/412/409，validation 与 test 各 144。与 UrbanEV 同为深圳相关来源。此为项目小时任务，不复现原论文占用任务。
- [MP-EVData v3](https://doi.org/10.6084/m9.figshare.29882366.v3) 的 file 57103439 真实 1h 工作簿按 A1,A2,A3,A4,A5,A6,A9 顺序，以 datetime 和 power 对齐 2024 全年 8784 小时，端点 7008/7896/8784。F=[power]（kW），C6，d_s10。H3，有 6994/888/888 个窗口。负荷来自真实运营记录衍生，不额外假设电表实测。不用 A7/A8、A10、合成记录、次年尾段或未核定价格、天气、地理字段。

# 14. 同数据域统一训练、评价与早停（最新patience）

CHARGED 两个版本共用下表各城 batch/eval、seed 2024、FP32、Adam、原辅助项、clip 5 与 cap×steps 完整 OneCycle 周期。以标准化 validation MSE 严格降低选 best。

| 数据域 | 初始候选同步全图batch | max_epochs | patience | weight_decay |
|---|---:|---:|---:|---:|
| UrbanEV四H | 32 | 50 | 20 | 1e-5 |
| AMS | 4 | 50 | 20 | 1e-5 |
| SZH | 8 | 50 | 20 | 1e-5 |
| JHB/LOA/MEL/SPO各城 | 各32 | 50 | 20 | 1e-5 |
| PEMS04/PEMS08各域 | 各16 | 200 | 40 | 1e-4 |
| 本批 ST-EVCDP-v1 / MP-EVData | 各32 | 50 | 20 | 1e-5 |

历史主比较 18 模型及本批同域所有配置共用本表，batch是B个同步原点×全部N，时间模型flatten BN，不切节点microbatch；train/eval同B，accumulation1，drop_last=False，train独立固定数据RNG shuffle，val/test不shuffle。

Adam constructor lr=.001、betas=(.9,.999)、eps1e-8，全可训练参数同衰减，无专属参数组；clip global norm5，FP32、AMP关闭、seed2024。TF32 matmul/cudnn关闭，cudnn benchmark=False、deterministic=True；线程/环境绑定实际资源。模型固有dropout保持来源结构。第一轮就监督完整批准P，关闭horizon curriculum与未来真值回灌/teacher forcing/scheduled sampling，保留自回归解码自己的预测。

OneCycleLR每成功optimizer.step后一次：max_lr=.001、pct_start=.10、cos、div_factor25、final_div_factor10000、three_phase=False、cycle_momentum=True、base_momentum.85/max_momentum.95、beta2=.999。初始lr4e-5、计划末端4e-9；beta1随OneCycle变化，不称始终.9。total_steps=max_epochs×真实steps_per_epoch，早停不重算、不补周期、不根据best重缩放。

本批两个新域严格采用表内 EV 参数，Adam amsgrad=False、foreach=False，train/eval 都为 32。七个时间参照按 ch4/temporal_sources.json 的 Urban MS 结构覆盖任务维度，九个时空参照按 ch4/baselines.py 的非 PEMS 通用来源；固有辅助项保持。ST 每 epoch 14/13/13/13 次更新，MP 为 219 次。ST 分 H 与四 H 等权，MP 报整体和逐站。不同数据协议不混成总分。

每完整epoch一次完整validation，以训练集标准化MSE严格“<”更新同一best，并列保留早best；只有严格改善清零stale，连续达到20/40轮未改善停止。无课程模型特殊延后。所有预测误差统一标准化MSE，AMD selector、TESTAM全专家/路由、MegaCRN记忆辅助项按固定来源分别记账，不用辅助loss选择best，不称总损失完全相同。正式指标仅标准化MSE/MAE；原物理单位MSE/MAE另标辅助。按有效元素SSE/SAE/count汇总，不平均batch均值，不计算RMSE。

原 216 项历史流程在全部训练技术完成后冻结所有配置和best清单，再各一次正式test，固定顺序自动接续；不逐epoch test，不据validation删模型，不用test择参。test执行身份不明则停止该项自动恢复，不重复后择优。Urban四H另作等权，PEMS整体及12位置来自同次预测，六城独立列示，不混不同物理单位作总平均。第三章Urban test曾参与开发的历史保留。

# 15. 预算、有限资源探针与恢复

已完成的216项fresh比较保留原task ID/原顺序：216个单任务训练波次→全best冻结→原序216次test→封存。v2/v3已按各自全批冻结/test流程完成；历史 v4–v22 按当版合同纳入完整主模型12task及当版批准消融，逐数据组完成train/validation→本组全best冻结→对应test，不重跑17基线；训练、validation、test仍不与另一任务GPU计算并行。

已完成的 132 项历史补跑只执行 remove_zero。AMS→JHB→LOA→MEL→SPO→SZH，每城按 AMD、DLinear、ModernTCN、PatchTST、TimeMixer、TimeXer、iTransformer、PDFormer、HimNet、TESTAM、D2STGNN、MegaCRN、STDN、STAEformer、GraphWaveNet、AGCRN、独立 ModernTCN-U+V v10、v18→v22 full 顺序。每城 22 项全部训验、冻结，再同序各 test 一次并技术核验。102+30=132 fresh，零缓存、264 波、上限 6600 epochs/1929400 updates。每城 steps 依次为 876、110、110、110、110、438。历史公式、节点相关参数初始化和私有 RNG 规则保持。无旧版 LOA 删除、额外 seed、插点或搜索。

**当前五候选追加范围。** 上一链 132 个冻结 best、132 个 claim、264 份成功收据和 4862 对 test 批次事件已核对，累计 659+132=791。[本批唯一任务账](../amd-execution-evidence/m7/M7-candidate-set-three-tasks-implementation-r1/development-plan.json)先按 v4→v5→v7→v15→v17，每版先 Urban 四 H no_B，再四 H no_D，同组冻结。随后完整版、去零版各按 AMS→JHB→LOA→MEL→SPO→SZH，每城每版每协议一组，按 full（仅缺口）、no_B、no_D。50 条旧 full 与 16 条独立时间实绩复用，160 项删除和 30 项去零 full 各运行一次，65 组、190 fresh，上限 2409500 updates。v20–v22 仅审计已有实绩，原 PEMS08 消融不变。

再按 ST H3→6→9→12、MP H3 共 5 组。每组依上列固定参照顺序执行 16 外部模型、独立时间 v10，再按五候选顺序逐版 full/no_B/no_D。每组 32 项，ST 共 128 项、84800 updates，MP 共 32 项、350400 updates。合计 350 fresh，70 组、700 个单任务波，上限 17500 epochs、2844700 updates。同组全部 fresh 训验并冻结后按原序各 test 一次，通过技术核验后离线接续。正常早停与负向结果不改变计划，技术失败停止后续。无额外 PEMS、v20、新插点、双删除或搜索。仅送审，未授权运行。全六城消融和两个新域只属这次追加范围。

后续新模型九组顺序为 Urban 四 H、上述六城、PEMS04、PEMS08。组内先全训验冻结再同序评价。Urban 按 full/no_B/no_D 各四 H；六城先完整版后去零版，LOA 每版有 full 和两种整模块删除，其余城仅 full；两 PEMS 仅 full。18 full 上限 1200/458100，两种删除各 6 项、300/32700，合计 30 fresh、60 波、1800/523500。实际采用第三模块时同域追加 6 项、300/32700，共 36 项。以唯一逐项 ledger 和合法窗口复算，参照池同版按身份复用。

用户已批准统一q1/T2：torch intra-op、OMP/MKL=2，interop=1，OPENBLAS/NUMBA/NUMEXPR/VECLIB=1，DataLoader num_workers=0。UrbanEV/JHB/LOA/MEL/SPO batch/eval_batch=32，AMS=4、SZH=8，PEMS04/08=16。原 216 项的资源适配仅将 training.threads 由1改2，其余科学字段完全保持：18模型、216项、seed2024、Adam/OneCycle/FP32、50/20与200/40，16200run-epochs、6667200最大更新不变。线程环境在子进程启动前设置，worker在任何模型/数据计算前核验环境、设置并读取torch实际线程；train/test同入口，生成器不退回T1。

启动时按合法单GPU分配、driver UUID/minor及预期设备核验，要求无已有GPU计算进程和必要空闲显存，不任选空闲卡或让用户手找UUID。当前8逻辑CPU、父quota未知证据不扩大为16核。正式调度统一q1，保持既定CPU亲和。排期可由逐task T2/q1训练段和实际更新量估算；validation/checkpoint/I/O及长任务差异单列假设，不作为新准入硬预算。

# 16. 启动、产物和职责

数据准备独立于训练 attempt，绑定固定来源、节点、处理规则、准备源码和资产。六城已按 §13 限定精度例外和实际输入核验通过，项目侧固定图、DTW 与模式已生成。已持久保存核验记录并按身份清理 24 份官方临时文件。[独立数据包](../amd-execution-evidence/m7/M7-CHARGED-remove-zero-data-preparation-r1/complete.json)完成记录 SHA-256 为 `6a2615a9f9f94260b1aa0974c1d6170ba14280af586b06275388229175a926cd`。r2 已用于完成 132 项生产。本批去零任务直接复用该包，历史启动命令不再执行。[处理现场与审核入口](../amd-execution-evidence/m7/M7-CHARGED-dual-protocol-v18-v22-implementation-r2/REVIEW.md)。

同一来源、节点和预处理合同的后续训练须复用已验收数据包。计划、正式 AUTH、初始凭证、resolved 与封存来源账须关联同一完成记录及资产摘要。缺失或漂移直接阻断，不由训练入口下载、重比原始数据、重建训练前缀、scaler、图或模式。新版本、工作区或训练提交本身不触发重做，获准的新增依赖单独准备。正式 test 仅在同城全部 best 冻结并独占 claim 后，按绑定来源、映射和 train scaler 构建并核对节点、特征、切分和图。初始联网准入后凭本地绑定接续，保留 STOP 和失败停止机制。

唯一输出为[第四章各版本 Test 结果](../amd-execution-evidence/m7/CH4_Version_Test_Results.md)。封存前写不可变片段和真实 producer/claim 关联，全部封存成功后窄锁、同目录临时写入、fsync、原子替换。冲突停止，回执在封存外。失败保留生产结果，只做幂等离线发布，不新增评价。可变表不绑定为运行源码或授权输入。上次去零补跑和当前五候选均固定原设备、q1/T2 和最低空闲显存 65536 MiB。当前整条链作为一个封存单元，完整成功后按实际 producer 合并，独立时间单列，保留 Urban、ST 四 H 等权、CHARGED 分协议六城等权及 MP 逐站值。消融配对、全参照指标和来源在同一封存单元保留。

历史 v20–v22 批次沿用以下准入与封存，新增版本接续核验，原送审操作草案见[三版操作说明](../amd-execution-evidence/m7/M7-BD-threepaths-v20-v22-implementation-r1/OPERATIONS.md)。basisview-v19 沿用 routedcenter-v18、innerpair-v17、nullread-v16、messagegate-v15、hiddenpair-v14、forecasttransport-v13、scaleread-v12、pairscale-v11 和 sourcelag-v10 的准入与封存机制，在 initial admission 联网核对实际代码、tracking、origin、clean 及正式授权，同时验证公共文档已审 commit 的两个 Git blob。公共后继提交如改变这两份文档，须有与固定计划、范围、后继字节对应的兼容审核，否则阻断。初始凭证绑定代码、计划、AUTH、任务序列、文档身份；runtime 绑定凭证，owner 绑定 runtime。后台校验本地代码/config/来源与凭证，不反复读取公共工作文件或联网。既有资源、STOP、锁、归属及封存要求继续适用。旧 scope 与已封存 AUTH 仍按其原 producer commit 和旧字节追溯。

此前工程审核、79路径/r4/原子发布及q1/T2接线closure均已完成；q1/T2生产commit为`791ab775e808f3ed0c9a93136d26b37774f99fb3`，外置AUTH及216任务运行身份已封存。comparison-plan的execution_authorized=false保持原设计，由真实外置AUTH承担当次执行授权，不为完成状态回填配置。现正式run complete记录216训练、216test；不修改原封存包或AUTH。原诊断及文档治理已完成；v2实现与增量文档已审核、精确closure及独立AUTH后完成12-task训练/test。v2诊断/补审已接受并完成文档closure；v3按§11.2完成实现审核、closure/实际身份/AUTH及用户启动的12-task运行；v3诊断文档现已closure；v4按§11.3完成实现审核、closure/AUTH及九组32-task运行，诊断文档已接受并closure。v5的22任务结果诊断与两文档澄清已获ChatGPT接受并closure，当时累计294开发test。globalroute-v6完成27项训练/test、1964 epochs、800661 updates，累计321开发test；其诊断与两文档已获ChatGPT接受，用户仍不满意PEMS效果。calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。v8 当时累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9 已执行，见§11.8。v6正式AUTH与唯一run-v6-r1历史身份见 M7 历史记录及原 v6 封存包，v7正式AUTH及run-v7-r1已完成绑定执行，run-v5-r1保留为历史producer。后续版本仍遵守§10/§10.1，不复用旧AUTH启动新模型。初始联网/合法设备/clean与来源门禁、tmux守护、对应批准scope的完整best冻结再test-once（后续开发按数据组执行，历史全批流程保持）、有界停止及失败计账机制保持；不自动重测test或恢复训练。B1仍仅helper与worker接口恢复证据，不冒称生产续跑已验收。

实际依赖绑定须覆盖主模型、全部baseline、数据准备/读取、worker/supervisor和封存的执行链，包含包初始化、函数内导入及实际读取的配置。M7的proc_start/JSON小工具独立隔离，不再为该工具导入旧launcher。静态保守依赖闭包、实际import审计、运行时读取/验证的资产与作者来源快照分列；历史参考不是执行入口。任何漏绑/篡改负例仅使用临时合成副本，不修改第三章文件。

最终封存严格按“写完关闭产物→任务/收据/claim/best/指标/集合核对→Python全部身份验证→系统sha256sum -c→原子发布complete.json”。manifest覆盖全部payload（含新汇总），排除manifest/checksums/complete控制文件；checksums覆盖payload+manifest，排除自身及complete；complete绑定manifest与checksums SHA，不做循环自哈希。失败保留现场且无成功标记。正式worker由supervisor记录每次启动/退出的UTC及Unix时间、monotonic墙钟、PID/proc_start、日志路径与SHA、config/runtime身份及真实退出码；墙钟截至supervisor观察到退出，包含轮询延迟，不称GPU小时。失败独立写入不可覆盖的failures/<task>-<phase>.json，不混入成功receipt集合；缺失/损坏成功receipt也拒绝技术成功。train的completed_updates只计启动偏移之后完整有效的optimizer_completed事件，事件在optimizer和scheduler均完成后、无关汇总前立即写入并flush；累计update最大值另记。completed_epochs及last_completed_epoch只取新增完整history，history位于完整训练、validation和best/last保存之后，不读取checkpoint推测恢复点。截断、损坏、范围不明的日志保留可确认计数并置accounting_complete=false及明确错误。异常类型采用结构化worker记录或明确的监督验证异常，信号退出保留负returncode，不据traceback猜根因。test使用独立test-access.jsonl及启动偏移：before_forward的0基batch=b与after_forward的batch=b+1配对，按同步预测起点样本计已开始、已完成和未确认范围，不使用train更新/epoch计数；成功receipt的batch/origin总数也须一致。缺失、损坏或未配对记录保持不完整，claim和已发生访问保留，不自动重测。正式worker使用独立session/进程组并绑定创建关系、PID/start；首失败、STOP、Supervisor异常和可处理SIGTERM/SIGINT统一进入有界收尾：合作STOP最多10秒，必要TERM后5秒，必要KILL后5秒，各slot共同轮询。发送信号前核对所属PID/start/组/session，不杀无关进程。上述常量只用于异常收尾，不给正常训练增加run/epoch超时。到限仍未确认退出时，保留returncode=null、exit_unconfirmed及accounting_complete=false；日志只读有限快照前缀并记录字节数，不追逐仍增长文件。失败回执及Supervisor failure.json保留原始异常、清理/计账错误、真实退出码或未确认状态，不能等待无界或继续调度/发布complete。首失败停止后续机制不变。SIGKILL/掉电/内核不可中断状态/监督器被强制终止不保证回收或最后回执落盘；事件未持久化不冒称已确认进度，不扩建自动恢复系统。生产216覆盖断言不因少量CPU夹具被放宽；集成测试须真实覆盖监督调度与seal，而非仅单worker。

外置资源探针跨进程JSON控制文件采用同目录唯一临时文件，完整写入/flush/fsync并关闭后，以原子hardlink create-if-absent发布并fsync父目录，拒绝覆盖；仅清理本调用且inode身份匹配的临时文件。ready、GO、calibration、身份及收据统一由该发布入口生成；消费者仍验证阶段、slot、wave-spec SHA和精确工作量，不忽略JSON错误或无界重试。r1非原子发布失败原字节保留；r2历史测量通过真实producer路径、receipt/GO/结果SHA纳入统一视图，不复制冒充fresh、不重跑q1。原子发布修复前只读定位的正式队列owner/runtime启动读取及STOP诊断竞态，此前已在runtime_io.write_new应用同目录临时文件+flush/fsync+close+原子hardlink的create-if-absent发布，保持原JSON序列化和字段，不改调用方、训练计算或test-once。只清理本次inode匹配临时文件；文件发布/目录fsync异常仍失败，不放宽身份。当时新增5项CPU用例及2项受影响正式队列合成用例通过；该五路径修复已审核并closure至3e387a9a3b52af4f0ab02763977ac399c475a6f9，不再列为待审；不扩建执行平台。

外置资源探针的退出监测采用逐slot状态：运行、退出待确认、已取得退出码、产物已验收。仅同一已登记Popen的明确退出迹象可进入2秒固定确认窗口，并受原wave/全局截止时间约束；实际PID/start/namespace/boot矛盾立即拒绝，不进入等待。状态推进融入监督循环，不能阻塞其它q2/q4 slot；未确认时不发新GO。退出0仍验收完整产物，非零退出仍失败。旧GPU样本中退出PID最多2秒等待刷新消失，不作为存活证明或永久白名单；未知PID仍拒绝。2秒是50ms循环的有限调度宽限，不保证所有内核状态能在期限内确认；超时安全失败。保留原始读取阶段、身份字段、异常类型、单调时间及前后poll，小型诊断不包含数值状态转储。正式队列不复制该namespace/NVML监测器。旧24项测量保留旧producer commit，其r4复用依据为当时计算路径字节/AST与任务身份不变；该修复审核、9路径closure及最后一配置现已完成。已完成的补充探针当时改变了updates/completed_worker等计时AST，其旧测量复用仅限当时认可的容量/成本及历史参考，不声称不同计时版本AST全等；此处不登记新的探针待办。

PDFormer固定图、候选选取、初始化与模式拟合通过分别绑定的identity引用，不能按默认目录/文件存在判断就绪。现行候选合同为用户选择的方案B：“PDFormer来源预处理的时间覆盖适配”，不称原论文未经修改的原生配置。用全部合法训练窗口的起点计数L_legal，固定K=min(cand_key_days×steps_per_day,L_legal)；K>1时i_k=floor(k×(L_legal−1)/(K−1))，k=0,…,K−1，以整数除法实现；K=1取0，无合法窗口则拒绝。PEMS08保留21×288个候选起点预算，PEMS04保留14×288，其余域14×24；这些天数现在只定义数量，不再限定训练期开头连续天数。KShape仍为16簇、max_iter5、random_state2024、模式长度3；原中心更新公式、SBD及空簇检测不变，仅按下述新策略处理更新后空簇。确定性显式中心规则保持；不搜索seed、初始化次数、簇数或窗口，不引入额外归一化。

确定性初始化版本为`native-sbd-farthest-first-v1`（ch4/pattern_initialization.py），九域同一规则。原候选先按tslearn实际输入转换为float64，不逐序列去均值/缩放。固定数值判定阈值tau=1e-12，只用于退化/距离并列，不搜索。初始中心候选须满足范数平方≥1e-9（对应原生相关分母的退化分支），且去均值后的范数>tau×max(1,原范数)；此处去均值仅作退化检测，传给距离和KShape的值不改变。零范数、常量及近常量不得作为中心，但全部原候选仍进入fit，不删零需求或站点。

首套的第一个中心取原展平顺序最早的合格候选；之后每次计算各合格候选到已选中心的最小原生形状距离，取该最小距离最大的候选。距离使用1−max(全线性滞后的归一化互相关)，不另做去均值；保持tslearn 0.6.3的FFT、滞后和范数乘积<1e-9时分母为∞约定。与最大距离相差≤tau视为并列，取原展平索引最小者；最大最小距离≤tau或不足16个合格候选即明确失败，不加噪声、不生成中心或换规则。数值不同但正比例/平移等价的候选不能仅凭索引不同重复选入。选定16个中心后，用实际KShape._cross_dists/_assign在这些池内样本上验证self距离接近0、每个样本对自身中心的严格归属余量>tau、16簇各有一个见证样本；失败则阻断，不能只检查中心数值互异。

选点以向量化单中心FFT实现，时间O(16×M×ell log ell)、内存O(M×ell)，本任务ell=3、FFT长度8；不建立M×M距离矩阵。选定中心原值经原生init=array接口传入；n_init=1、tol=1e-6等既有默认不变。不修改第三方库、原生中心提取与更新公式。初始化身份绑定规则/源码、库源码、方案B候选身份、展平索引、中心文件与数组SHA、原生16点归属见证；最终模式另绑定实际fit成功/参数及pattern keys。初始化通过只保证首次归属非空；原生更新后仍可能中心趋同或空簇，除下述去零版首次更新空簇例外外，失败时不自行另选中心。

用户已批准统一`post-update-empty-rollback-stop-v1`，由M7局部`ch4/kshape_rollback.py`适配tslearn 0.6.3，校验原库源码SHA。每次更新前复制上一合法中心、中心范数、标签、inertia及_iter/n_iter_存在性与值；继承原生更新和归属，仅捕获此次更新后_assign抛出的EmptyClusterError。恢复完整前态并重新验证16簇非空、中心/范数/inertia有限；已有至少一次完整合法更新时提前结束，失败更新不计入合法次数。首次更新即空簇时该套失败，不把初始分配冒充fit成功。初始化归属失败、更新函数异常、非finite、其他异常、来源不符均不转换为回滚成功；原生正常收敛与inertia比较/回滚路径保持。不重置空簇、不重分配或过滤候选、不放宽容差。其他数据路径保持既有内部失败处理。

CHARGED remove_zero 以及本次 ST、MP 的初值供给采用 `first-update-empty-original-ordinals-1-to-10-v1`。保留原首套。仅首次更新后重新归属出现空簇且尚无完整合法更新时，依次用首套选取顺序第 2 至第 10 个中心的原候选索引作为新首点，其余 15 点沿用原 farthest-first、退化、距离、tau、并列和见证规则。每套先验合法性，未通过不得拟合。忽略排列后完全重复的中心集合记录并跳过。每套不同合法中心在一次 fit 的原外层循环内至多尝试一次，首个完整通过即止。清单耗尽、零合法更新、非有限或其他异常均不得发布，不追加首点、不按效果择优。已有合法更新后的空簇沿原回滚。逐套记录首点、索引、初值摘要、占用、更新、失败和耗时，以实际成功初值绑定模式。SPO 原首套的 10 次同初值失败按已核记录复用。

新模式身份必须同时绑定方案B、确定性初始化、回滚策略及源码、kshape-policy.json和实际fit结果。记录触发迭代/空簇编号、更新前/失败后/恢复后状态摘要、尝试更新数、完整合法更新数、最终保留更新数、最终16簇占用/inertia/中心shape与finite、是否提前终止及原因。原生inertia回滚可能丢弃最后一次合法更新，完成次数与最终保留次数分列，原生n_iter语义不改；新空簇提前终止的n_iter只计已完成合法更新。不得将空簇回滚提前终止记为原生正常收敛；完整成功门禁与最终输出SHA仍必须通过。

合法窗口要求完整L12历史及批准目标均在train：L_legal=train_end−L−H−P+2。UrbanEV四H采用交集H12/P1，因此共同L_legal=3452；CHARGED各城H1/P1为3501；本次 ST 按 H12 交集 409、MP 按 H3 取 6994，各取 336 个起点，同域只拟合一次。DTW 用各自 train 的 18/292 个完整日，radius=6、原 top5 掩码。PEMS04/08 H1/P12分别10172/10690，保留5分钟轴。每个选定起点仍按来源取历史最前3点，按起点→固定node order→历史位置组织，保留所有节点和真实零。候选索引唯一递增并覆盖合法起点首尾（不是将最后一段不满足完整窗口的train行补入）；全部合法历史和标签边界检查只用train时间轴。候选identity绑定索引及SHA、规则/代码、数据版本、split/scaler元数据、节点顺序、频率与时间范围；模式identity必须绑定该候选，拒绝旧前缀候选缓存作为方案B结果。

**缓存准备阶段历史（回滚适配送审时点）**：以下“本轮”“审核通过后”及未执行/未授权描述仅指当时，不是当前缓存或正式运行状态。新模式尝试使用新目录。已有DTW仅在输入、节点/时间、radius6、生产源码快照和文件SHA核对后引用，不随候选、初始化或空簇策略变化而重算。旧UrbanEV成功、旧AMS失败和r2首失败停止等历史事实/成本保持。随后native-cache-launch-r1已完成UrbanEV、AMS、JHB、LOA四域，MEL失败后SPO、SZH、PEMS04、PEMS08未执行；四域按原pattern-identity完整SHA识别为未使用新回滚策略的历史生产，不补写身份、不重拟合、不自动采用。MEL失败、单次观测及DTW/中心/日志全部保留。本轮仅新回滚实现和合成CPU验收，不运行真实fit或九域初始化。方案B源码、九域候选身份与数量不变。审核通过后才为MEL及后续四域建立新attempt/队列、复用MEL DTW、刷新当前代码绑定并交用户最后启动，首技术失败停止；不执行旧CPU命令或重启旧r2目录。完成后须技术审计再显式采用。CPU线程/身份/墙钟/CPU消耗单独计账，守护不依赖持续SSH/代理；无GPU、正式训练/test、closure或正式AUTH授权。 **后续已完成事实**：五域补做、九域产物审核及缓存采用接线均已完成，来源及原失败/成本见迁移前原 M7 §5.J–K；原四域与新五域保留各自生产身份，并已用于原216项正式运行。前述首次失败和当时停止边界不倒改，当前不重拟合或重算DTW。

一个总启动器：旧216/v2/v3保留全部train/validation→完整best冻结→统一test；后续开发按§10逐数据组train/validation→组内全best冻结→组内test，技术完成后自动接续，最终全批校验/汇总/封存；历史v4 scope固定九组；历史v5独立scope为Urban12、PEMS08三项；v6历史scope固定Urban16、PEMS08四项；历史v7 scope固定Urban12、PEMS08三项；v8已按full/no_calendar/stem_read执行；历史 v9 按 full/no_slot_key/no_route_time 执行；历史 v10 按 full/no_source_value/no_receiver_lag 执行，五项v8 full缓存不派发。历史 v12 的分组、对照与缓存见 §11.11。历史 v13 按 §11.12 执行 22 项 fresh，无缓存任务。历史 v20–v22 批次按 §11.19 单次准入、版本间本地接续。历史 v19 已按 §11.18 完成九组 44 波，无缓存。历史 v18 按 §11.17 完成九组 44 波，无缓存。历史 v17 按 §11.16 完成九组 44 波，五项缓存不派发。历史 v16 按 §11.15 完成九组 36 波，缓存不派发。历史 v15 按 §11.14 完成九组 44 波调度，无缓存执行格。历史 v14 按 §10、§11.13 执行 12 项 full，15 个缓存格不派发。v8使用同一九组组织，五项v7 late缓存不派发。组级冻结/complete独立路径，train/test波号各自全局递增，claim以全局task ID唯一，不覆盖wave-0或他组冻结记录。预定顺序不按成绩调整；技术失败停止后续调度、保留日志/staging/访问记录。复用owner PID/start、锁、STOP、receipt机制；后台不依赖持续SSH/代理，不反复联网Git。绑定代码/config/data/AUTH之后不在线修改。

每任务保留resolved结构和训练配置、源码/环境/数据/split/scaler/图身份、epoch/update/LR/beta1、best/last、strict-best证据、访问账、MSE/MAE两尺度、预测/真值/mask/时间/node ID及manifest/checksum/receipt/状态。原216汇总保留18模型×12任务；各新scope汇总包含其获批完整任务矩阵、完成和失败项，结果诊断按§10.1构成共同池及独立消融，不只导出赢家，不自动选择论文案例、裁曲线或宣布效果成立。

原216项的工程准备、实际closure与AUTH已完成，运行结果已封存。v2/v3开发及执行是已完成历史；v4实现与32-task执行也已完成，v5–v7的执行和已审诊断保持历史；v8已完成获批开发、审核、正式执行及文本对账；未来开发版本的AUTH仍须对应版本审核及实际closure身份，不预填commit或复用旧AUTH。项目根目录下的公共 docs 统一维护合同、唯一 M7 和 README 导航。M6 和第三章采用索引在公共版本中适配了路径与说明，采用结果、原生产文件及既有封存证据保持原身份。

# 17. 数据完整性、公平性、无泄漏与真实成本

现行通用原则：数据与来源身份真实、划分和评价范围明确、比较条件可核对、避免未来信息泄漏、保存负向结果与实际成本、不伪造结果或来源。具体数据处理、输入输出、指标、训练/选点/test政策应随批准方案明确；这些原则不预设图、状态接口、seed、loss或某种架构。

<details>
<summary>17.H 原第三章/旧规划的具体规则（历史原文；不授权第四章参数或架构）</summary>

以下保留原时点规则：

- scaler 只使用当前 fold 训练切片拟合；
- DTW、Pearson、cosine、需求聚类等统计关系只使用训练切片；
- 官方地理 adjacency/distance/coordinates 可固定跨 fold 使用，但要记录来源与哈希；
- 若所谓“官方图”实际由全期需求统计生成，仍按 train-only 图处理；
- node order 与图矩阵严格一致；
- 不输入未来真实天气、负荷、汇率或其他未来观测；
- 主预测loss、validation best及最终指标只覆盖指定目标，标准数据覆盖完整H步；多输出内部结构不能引入其他未来标签监督；
- 公平主表同一dataset/target/horizon/fold保持批准的lookback、信息集/ordered aux、划分、scaler、seed、mask、target单位与聚合口径。第三章实际原生marks及已审协议沿其生产身份；M7按本域获批协议区分原生输入适配与信息泄漏，不能把旧“无marks”描述机械套到所有baseline或修改已有M6结果。
- 模型原生结构与训练设置按实际批准来源记录，第三章既有原生batch等差异不倒填。M7公平baseline矩阵的精确训练协议与资源待一次锁定；原版HSTGCN论文复现单独使用可比论文协议，不以第三章统一表要求其原版数值。
- 第三/四章正式比较及消融固定 formal seed list=[2024]，不自动补 seed、不 seed 择优，模块已登记的内部初始化子流不变；
- 主表报告固定 seed 2024 的实际结果，seed std=N/A，不报伪造的均值±0；fold/horizon/city差异不是seed方差，不宣称随机初始化稳定性已验证；
- 既有 development artifact 不得升级为正式主表；未来按冻结正式协议新运行的 single-seed 结果可进入正式表，原 M5 三 seed 一致性暂缓且不标 Passed；
- TEB attention 只能称“注意力分配/关联权重”，不能直接解释为因果重要性；
- UrbanEV、EPF-PJM、ETTh1、Weather、ECL、Exchange 的测试集只在模型结构、变量和超参数冻结后运行；ETTm1 按迁移前原合同第 0.1 节的 development-only 例外治理。

图 cache key 至少包含：

```text
dataset
task_mode
target
horizon
fold
train_start/train_end
data_hash
node_order_hash
graph_method
graph_params
normalization
```

</details>

## 20. 论文展示与采用

## 20.1 第三章当前采用入口

采用口径固定为现有[实验资料索引](CH3_Experiments_and_Data_Index.md)的七实验map及封存集中包，不能用旧正文里的ETTh1/Weather等历史规划替换当前主表。当前主对比UrbanEV四H＋五EPF、模块/输入消融、四H＋NP敏感性、UrbanEV H6/PJM效率、全275四H区域及五市场位置数据均保留原来源/单位/成本；Goal1/2 Met、Goal3 Not met不改。

最终区域/曲线名单和论文叙事后置，不自动选区/排名或改原指标。完整内部CSV保留但不要求正文/附录列全表；图稿尚未定不等于数据未完成。

## 20.2 第四章结果与展示组织

论文不做版本演进实验、章节、表格或图形，也不换名展示开发流水账；内部各版结果保留诊断和真实来源。主对比统一一张主表：16外部baseline＋M7纯时间v10＋最终采用空间模型，跨页仍同一表号续表。未获最终采用的开发版本不预称论文最终模型。

论文最终在六城统一展示一个 CHARGED 数据版本，对应的 LOA 模块消融采用同一版本。另一版本的完整结果保留用于内部分析和研究决策。模块删除展示范围为 UrbanEV 四 H 等权与上述 LOA。[第四章各版本 Test 结果](../amd-execution-evidence/m7/CH4_Version_Test_Results.md)仅用于内部研究和溯源。

UrbanEV消融正文只展示四H等权macro_MAE=(MAE_H3+MAE_H6+MAE_H9+MAE_H12)/4，macro_MSE同理；每H原始结果、SAE/SSE/count与producer仍完整保存，不能合并SAE/SSE/count后冒称等权macro。当轮消融按该版真实结构解释，v4曾一次性追加的v1消融按v1历史结构解释，不把跨版本差异当单因素消融。只规划/生成已有合法结果支持的图表，不为展示追加搜索、重复训练或评价；独立matplotlib绘图环境不混入固定训练环境。


## 21. 科学授权、数值验收与技术失败

<a id="baseline-numeric-admission-defaults"></a>
### 常规数值准入默认政策

用户本次批准`baseline_numeric_admission_v1`为当前后续实验及以后获准同类baseline常规probe的项目工程准入约定；不再以先发生exact失败作为采用浮点容差的前置。统一实现表位于`utils/ch3_contract.py`，配置生成时显式物化，运行时按真实M/MS任务、数据类别、模型及已登记H核验；未知类别、缺失条目或None不能回退为exact或宽松默认。历史配置未启用此版本时，仍按原合同解析。

| 常规任务类别 | 浮点state_atol | metric_atol | 默认loss_atol / loss_rtol |
|---|---:|---:|---|
| baseline M | 2e-4 | 1e-6 | 1e-6 / 0 |
| UrbanEV-MS | 1e-4 | 1e-6 | 1e-6 / 0 |
| 五市场EPF-MS，除ModernTCN | 1e-4 | 1e-6 | 1e-6 / 0 |
| ModernTCN五市场EPF-MS | 5e-4 | 1e-6 | 1e-6 / 0 |

state及metric的rtol均0、equal_nan=false。唯一当前有效loss例外是TimeMixer–Weather M，在M_BASE/M_AMEND/M_ALL保持loss_atol=1e-6、loss_rtol=1e-5，其state同样为2e-4、metric仍1e-6，不传播至其他模型/数据。loss允许差为`loss_atol + loss_rtol * max(abs(serial_loss), abs(parallel_loss))`。M当前六域为ETTh1/ETTh2/ETTm1/ETTm2/Weather/Exchange；EPF为PJM/NP/BE/FR/DE。

常规浮点比较使用full_float_state，覆盖全部参数、buffer、gradient和Adam moments；MSE/MAE及同elements归一后的SSE/SAE使用metric界，不将其直接套给原始SSE/SAE。保留严格初始化/RNG/batch/order、optimizer step、scheduler配置/step/LR/beta1、非浮点状态、参数组、shape/dtype和任务/profile/source/data身份。NaN/Inf拒绝；窗口、通道顺序、elements、mask、schema及聚合正确性不靠容差掩盖。M0/冻结AMD等价、增强关闭等价、checkpoint保存恢复、文件checksum及数据接口等专门exact合同保持，不能全局替换equal断言。

这不是作者推荐阈值，也不表示全部模型/任务已证明长期数值稳定。原独立 serial reference 要求限于当时须实测的组。后续按适用范围优先复用证据，只有具体新风险缺少依据时才补必要检查，不同精度、设备/后端或计算形状检查适用性，不外推并发Passed。已在批准界内且身份/finite/资源等全部通过时可自动技术准入，无须额外算子根因实验；超界停止诊断，不自动加界、不把numeric改称resource失败、不反复重跑择优。只保留预登记resource-only降并发，不改batch/精度/模型。训练、best/early-stop、正式test和效果gate均不改变，原始指标不截断或四舍五入。

旧结果、政策、失败及Closed历史不倒改；旧采集和新评价身份分别绑定。相同科学/资源条件下，由完整旧exact或更严格浮点证据证明包含关系后可复用，不能仅凭bitwise_equal字段猜测完整覆盖；存在真实覆盖缺口才有界补查。详细本次五阶段范围、证据和未完成项见[M6统一政策候选](milestones/M6_formal_experiments.md#m6-baseline-numeric-admission-v1)。

<a id="experiment-authorization-and-technical-failures"></a>
### 实验授权、必要检查与技术失败处理

**用户最新委托（2026-10-20）**：既定任务内必要诊断、技术故障修复、复验及重试的合理额度，由ChatGPT/Codex判断；新增消耗须在执行前登记原因、预期额度和累计口径，执行后核账并保留全部失败成本。不将“应登记额度”解释为“必须由用户亲自批准每个次数或必要增量”。该委托不授予效果不佳时无规则重跑择优、扩大模型/数据/搜索或突破科学合同的许可；正常早停和效果Not met原样保留，新结构以新revision登记且不覆盖旧结果。当时的 r3 实施合同只授权实现与合成检查，不授权真实训练、AUTH或队列启动。

用户批准的是要完成的实验方案：模型、数据/任务、fold/H、seed、训练/评价设置、搜索范围和明确资源限制；不要求用户管理每份准入文件、每个SHA或每次参数更新计数。

方案批准后，必要代码/来源/环境/数据核验、定向测试、数值与并发检查、机器准入、调度、产物完整性检查及Git收口由Codex执行、ChatGPT审核。正常通过不将工程步骤分别变为新用户审批；检查不能省略，有效证据按适用范围复用，不机械重复完整probe。

实验额度与实际消耗分开：额度规定原方案允许完成哪些任务、每项最多训练到哪里；消耗记录成功、失败、中断及必要重复工作的真实成本。技术故障的一次失败不视为用掉一个原计划实验，不扣减修复后完成它所需的训练额度，不能仅因失败已跑过step要求用户补批同一任务额度。

例如允许最多20轮的任务在第4轮技术失败，经诊断、必要修复、复验和ChatGPT审核，确需fresh重训时仍按原合同最多20轮，不是只剩16轮，也不另批4轮；旧失败4轮成本照实记录，不清零、不隐藏。若从合法checkpoint继续，保留真实model/optimizer/scheduler/RNG/best和训练进度至原上限；不加载旧状态后清零多训。checkpoint后未保存而必须重做的计算记入实际成本，不提前削减合法训练进度。

技术故障先诊断，必要修复及复验经ChatGPT审核后恢复/重跑，只处理失败或受影响范围，未受影响结果保持。同一故障未解决或反复出现时停止自动重试并排查，不能无限重试。resume或独立retry能力按真实实现和审核；本规则不绕过fresh-only保护、不授权手工清零旧账。

正常早停、指标不好或效果gate失败不是技术故障，不借此反复训练择优。新增模型/任务/seed/搜索、科学设置、阈值或test边界变化、阶段推进及突破用户明确资源硬上限仍需用户决定。

只有用户明确规定所有尝试累计不得超过某费用、GPU小时、工时或step硬上限时，失败成本才同时占用该累计资源上限；不把按一次正常运行推算的更新次数自行解释成这种用户硬上限。每次失败、消耗、版本和test访问记录保留；不精确成本记未知或可证明下界，不伪造精确值。复用现有attempt/manifest/history/计数，不另建账本平台。

本规则自本次采用后适用，不倒写历史。现有运行包不为落实文字中途修改，实际恢复适配在安全边界审核与版本绑定；长训练仍默认由用户最后执行一次启动。

### 适用于第三章原范围的继续有效例外

用户决定：TimeXer在后续所有新建EPF实验中，与其它六个baseline永久统一默认4＋1，策略版本`epf_all_baselines_4_plus_1_v1`。通用`ch3_type1_tasks.probe_groups()`按PJM→NP→BE→FR→DE排序，每个baseline一个q4容量组：第一波PJM/NP/BE/FR实际四路，第二波DE实际单路。该尾波不是probe、OOM回退或新增任务；不跨baseline补位。当时第三章 B 批次没有局部分组特例，直接消费通用默认及新版本固定计划。

历史3＋2保持原身份和字节：真实旧MS worker的PJM/BE/FR为batch16/q4容量，NP/DE为batch4/q2；原工具、来源报告、Passed及负向记录只读保留。冻结旧type1 EPF协议有显式`historical_epf_probe_groups_v1()`只读兼容入口，按精确protocol digest识别，不能成为新任务默认。新协议或字段变更不能冒充该旧身份。未来明显不同的batch/模型形状会在通用分组中标记resource_review_required与风险，等待资源评估；不静默恢复3＋2。

用户正式修改M6并发执行政策：并发probe改为按需工程诊断，历史成功证据优先复用；ChatGPT训练前按模型实际结构、batch、T/pred_len/C/token/patch、dtype、GPU/driver、threads/workers、OOM与数值/RNG/order/吞吐证据评估固定q1/q2/q4。不仅因dataset/fold/H不同机械重测，不把缺少新probe等同于只能q1。相同或相近形状且历史依据充分时正常推荐q4；估计与实测分别记录，不伪造未测Passed、numeric equivalence或Measured。该批并发计划的审核以 M6 对应记录为准。第四章执行 q1/T2 的规定见 §15。

### 第三章原受限 worker 的执行绑定与历史验证

guard安装前和控制器仍完整验证配置、来源、许可与资源合同。安装后的worker仅通过`require_installed()`消费同一受保护配置，核对当前purpose、type1/successor scope、stage/task/protocol以及许可中的精确整卡模式/合同；不得再次调用全阶段`chain.configs()`扩大读取范围。当前配置重读仍受文件SHA与protocol digest约束，不能以任意配置副本或模式字符串继承授权。旧模式照其原合同解释，访问规则、bundle和模型计算不改。

材料集中于`whole-card-monitor-v1/worker-guard-binding-fix-v1/`。CPU夹具通过真实guard安装、worker入口和绑定函数，在`init_training`前停止；不把此检查称为六步轨迹或GPU准入。首次夹具隔离不完整写出的三份合成前缀记录保留为失败测试证据，不能采用为真实边界；当时计划为后续真实命名空间另用`r5-worker-guard`，不覆盖它们。真实短验收、后续成功收据采用和335项长链在该历史时点均待审核、closure 及新许可，后续实绩按 M6 记录核对。

<a id="weather20-patience10"></a>
### 第三章 Weather20 启动前的历史早停政策修订

用户明确调整第二轮M_AMEND和第三轮M_ALL中dataset=Weather且最大epochs=20的任务，七baseline各四H，两阶段各28项，共56项；仅将training.patience从None改为10。此项是科学协议调整，旧None并非已证明的bug或效果失败。独立新配置及来源映射保留旧配置与许可；已完成M_BASE Weather10仍为10/None，其他任务不改。

沿用BestState：validation MSE严格下降才改善，相等不改善且保留较早best；连续10轮未改善后不启动下一epoch，最终仅test validation-selected best一次，正常早停不重跑。OneCycle和type1仍按最大20轮计划，早停不重算总步数或4/9系数；合法恢复保留真实epoch、scheduler与best/bad状态，不清零增加长度。当前统一fresh-only启动保护保持，不由本段文字新增resume权限。合法不足20轮完成保留实际history轮数，仍属20轮上限协议；Weather20的28项全部技术完成后固定整批替换Weather10来源，不按test择优。

## 24. 历史合同与例外

历史 M、MS、native time mark、N/S 退休、v4 recovery、Weather20 patience10、TimeMixer–Weather M loss 例外、EPF 配对策略、固定来源和真实消耗依原批次执行；新版本不覆盖历史指标和签核。M6 在七类集中数据采用后暂停新增实验。PMCR/TEB/CCE 及旧双模块路线保留归档。原早期并发、G5/R4 选择与技术恢复资格不得移作新的模型、搜索、预算或启动授权。

历史原文按 AMD Git 对象 88937b3f42aa205b6582a8b99a96ba33363c0eef 的 docs/AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md §0.H、§9.6、§24.H；相关原始收据见 M4–M7 定位。

