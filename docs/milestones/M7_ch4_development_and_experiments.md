# 大论文 07｜M7 第四章开发与实验

状态：v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见canonical §11.8。 本轮工作见§19。

## 1. 权威分工、现场与保护

[canonical](../AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md)§0/§1.2/§4.2/§10–16规定研究合同；本文件是唯一M7执行/审核账；docs/README只导航，第三章实验索引CURRENT_ADOPTED_RESULTS保持原结果入口。本轮不会创建第二milestone或平行current_status。论文围绕城市EV充电需求，第三章时间建模→第四章空间扩展；六城CHARGED独立域和PEMS跨域比较不改变主研究对象。M8正文/图表/分析，M9终稿/复现/答辩。

hostname=b82673a648b4；原生产工作区`CH4-v10-spatial`/`M7-v10-spatial-v1`完成两文档closure `eddb068464b7364a1025a79ef7688b4413d77b05`，父节点为原生产commit `791ab775e808f3ed0c9a93136d26b37774f99fb3`，已实时核验origin与tracking、0/0和clean。M6与不可变tag保持。独立开发工作区`/public/home/yueweiting/大论文/CH4-v10-BD-v2`/`M7-v10-BD-v2`从实际文档closure创建，继承修正合同；不从旧生产commit恢复过期条款。原生产工作区之后不写入实现。

第三章工作区、v1/v3/v9/v10冻结实现、正式配置、models/tsAMD.py、M6和采用产物不修改。前后SHA/import绑定核验见外置初始身份和最终检查。集中包原producer、v9/P1/V3复用链、54缓存/235逻辑来源、Goal1/2 Met与Goal3 Not met以及test开发反馈限制保持，不因新会话失效。

## 2. 已封存216项的原批准结构与训练范围（后续开发见§6）

完整v10 U/V、G5/R4、D64单block，patch1/stride1、L12/K12、large7/small3、time dropout.1/head0、RevIN affine0。新模型与v10参照fresh联合训练，不读第三章权重。独立wrapper在最终target H之后空间交互，原head与U读取同一H*，单norm/denorm；U只修正输出，不回写H。geo/sem四头×16维、geo偏移0/1和sem0、接收端82→32→8条件低秩r8、e16及Wo零初始化等按canonical精确公式。

最新用户答疑取代首版228项和各模型专属训练配方。当前18模型：七时间baseline AMD/DLinear/ModernTCN/PatchTST/TimeMixer/TimeXer/iTransformer；九空间baseline PDFormer/HimNet/TESTAM/D2STGNN/MegaCRN/STDN/STAEformer/Graph WaveNet/AGCRN；完整v10和新模型。PatchSTG全局退出，已下载来源、早期adapter副本和CPU历史证据保留，不补其他模型。

18×12×seed2024=216fresh，Urban72×50+CHARGED108×50+PEMS36×200=16200 run-epochs上限。当前候选batch对应6667200 updates上限，容量准入后按冻结B重算；patience改变不会减少预登记最大预算。正式指标仅train-standardized MSE/MAE，同一strict validation MSE-best；原单位辅助单列，无RMSE。全部Adam/OneCycle统一，max_lr.001、pct_start.1、div25/finaldiv10000、momentum .85/.95，beta2.999，梯度clip5，FP32/AMP关闭，drop_last=False/accumulation1。每epoch完整validation，严格改善重置，连续达到20/40轮无改善停止，OneCycle总步数不随早停重算。

第一轮即完整批准目标，关闭horizon curriculum和未来真值回灌；保留TESTAM专家/路由、MegaCRN记忆及AMD选择器辅助项并分账。TESTAM保留12槽并同步选择预测/专家/门控，Urban选H-1、CHARGED0、PEMS全12，不额外监督其它槽；此前将历史索引+L误判为必须新建P1头的判断已纠正，不新增该头。Graph WaveNet使用README完整图配置，不使用裸默认关闭图模块的组合。

## 3. 数据身份与原前缀准备阶段（历史范围，正式test完成见§6）

原前缀准备阶段仅读取train/validation数值，没有解析原始test；此为当时读取边界，后续原216项已在正式授权下完成test，不代表整个项目从未访问test。UrbanEV原fold6端点3475/3909/4344、275区域、F4 C11/L12、H3/6/9/12；原loader/scaler及split-local窗口复用。CHARGED取得Zenodo正式v3 Hourly，268720500 bytes，官方MD5 `099a592653ca74fa1f1051e9c23d6456`通过；六城4392小时，端点3513/3952/4392，C4/L12/P1。AMS2449、JHB47、LOA229、MEL63、SPO47、SZH1445，完整站点/城市独立。MEL/SPO站点ID列实际为site，其余site_id，已核对volume/距离/坐标ID，不按全期统计筛站。上游IQR/零序列插值限制明确披露。

PEMS采用原基准发布者wanhuaiyu/ASTGCN commit `86efe627f8d7a1d461be9446a3c9d0960c301d0b`四数据文件及README/utils来源。NPZ键data，实际shape分别[16992,307,3]/[17856,170,3]，flow/occupancy/speed有README依据；当时前缀准备只解析至validation端点13593/14284。train端点10195/10713，5分钟L12/P12。distance.csv的from/to/cost整数索引与数组轴对应，仅称发布距离权重，未确认单位或真实道路长度，无GPS推造。

主模型geo/sem已按各域train及真实distance生成，原生baseline关系不能直接复用这些top-k/cosine缓存。该准备阶段的数据目录在原外置包data下；图和scaler身份见每域metadata.json。九域原生固定图与位置编码保持，PDFormer train-only DTW/模式缓存现已全部技术完成并获产物审核，按§5.K显式采用；缓存就绪本身不自动授予资源冻结或正式训练许可；后续原216项的资源/授权/完成事实见§6。

## 4. 来源与实现

| 模型 | 固定来源commit |
|---|---|
| PDFormer | f8c8f6ad007a04fad3baee958b89504711852ce9 |
| HimNet | 2a9aa44d1864f6fb60bdf9d14bafd6c1681e81a5 |
| TESTAM | 20ee7815a053c4a7b64dca676581d88a68ae5078 |
| D2STGNN | 82c2d38ba098a6aa87e8099c1ee8da58480692ec |
| MegaCRN | 5158190948de7e8628f84780a429eb9189f5908f |
| STDN | e24a60fa9485fb9805df9c171d67ab60840d757d |
| STAEformer | fc49d39b2f1a8e3cf37b6289d7240680e1690f3f |
| Graph WaveNet | 6b162e80c59a1d494809252eca055cff93dc66b1 |
| AGCRN | 7fbbf2aeb099242098a3cf482b55cd45d7295c28 |
| DLinear | 0c113668a3b88c4c4ee586b8c5ec3e539c4de5a6 |
| ModernTCN | 56a9a2c018385cd5acef015378cae7f084d1b11c |
| PatchTST | 204c21efe0b39603ad6e2ca640ef5896646ab1a9 |
| TimeMixer | e24610583b36fdd8c76cc17a8df4e65759a5f460 |
| TimeXer | 76011909357972bd55a27adba2e1be994d81b327 |
| iTransformer | c2426e68ca13f74aaec08045c5c724d8ad328124 |

AMD及七时间profile实际生产身份来自CURRENT_ADOPTED_RESULTS来源账；ch4/temporal_sources.json保留当前采用的第二轮UrbanEV MS结构，历史训练字段不作为本轮训练参数。最新裁决明确七时间baseline跨全部第四章数据域沿用该结构，不适用作者默认回退；PatchTST e_layers=2，ModernTCN保持B_cfg。只有九个新增空间baseline按作者当前数据集结构→推荐完整默认入口→构造器默认解析，结构与training字段分开；HimNet EV默认METRLA，D2 EV默认METR-LA，STAEformer EV默认入口PEMS08，PDFormer EV模型默认config，MegaCRN/AGCRN/STDN按实际默认入口。完整v10及新模型不适用回退。保留原生机制，不读取作者逐epoch test训练入口。

代码范围ch4/及本轮tests。source固定原件在外置sources，必要适配放ch4/vendor：字段/日历频率/P输出、Graph WaveNet旧Conv1d四维输入兼容为Conv2d、CPU设备跟随输入、STDN P1在原calendar decoder之前作12→1输出长度适配；这些差异须送审，未宣称作者原配方复现。完整来源config/核心SHA/适配入口在comparison-plan.json及外置vendor diff。独立环境amd-execution-envs/m7-v10-spatial-r1继承已验证数值库，仅本环境新增来源依赖，未升级第三章环境或驱动/CUDA。

## 5. 验收、队列及尚未闭合事项

主模型7组CPU检查通过（P1/P12/P24 exact、真实空间执行ΔH0、一次head/U/RevIN、非target、稀疏dense、mask/边界、置换、两读出梯度与时间参数冻结）。新版协议4组通过（20/40 patience、同域一致、OneCycle固定总步及恢复、TESTAM跨午夜/时间槽/专家路由与监督范围）。CPU fixture worker已跑通训练/validation保存→完整best冻结→一次合成评价和重复claim拒绝；使用临时合成数据，不是真实训练/test或第三章权重。具体逐baseline结果及失败保留在checks；不能把先前源配置的通过自动套成修订后配置全部通过。

总启动器ch4.queue/worker/reporting组织全部train/validation→freeze→test-once→seal，复用owner PID/start、锁、STOP和receipt；真实启动前要求工程缺口清零、资源冻结、clean实际commit/tracking/远端、正式AUTH。现有源码尚未closure，无正式AUTH，不能启动。恢复helper保存optimizer/OneCycle/RNG/best/patience/epoch/update，不自动技术重试。失败日志/staging保留。

资源探针候选5准备+20计时更新/配置、必要计时最多重复一次、总4GPU小时上限；实现先审再执行。并发仅以实测显存/安全余量/OOM风险、单步及端到端吞吐、GPU忙碌与资源争用选择，q8须足够余量和实际总吞吐收益；选择后冻结batch/q/设备/线程/任务顺序。串并行参数、梯度、Adam、逐步loss及预测张量的exact/allclose/最大误差等价门禁取消，选择前后不执行，不改名为smoke/暖机/稳定性检查。资源准备更新只服务计时。资源准入和正式训练不默认保存numeric-full-step-*.bin或等价逐步完整状态转储；finite/OOM/进程归属/恢复身份/数据/test/产物校验及正常best/last保持。并发数值等价登记“本轮按用户批准不执行；基于任务独立执行机制、既有证据及差异风险评估接受”，不得登记新版实测Passed。候选B：Urban32、AMS4、SZH8、小城32、PEMS16。同域独占OOM按预登记减半序列统一降B；仅并发OOM先降q；B1仍失败阻断，不删站/缩结构/AMP。q从1比较2/4，8需实测余量与吞吐；本轮没有容量/并发实测。资源差异报告显示AMS B4时PDFormer单层geo/sem logits约6.91GB，非完整峰值。历史第三轮成本仅用户转交ChatGPT核验记录，不冒称本轮重新读取1484文件或获得新GPU实测。

七时间结构适用范围和CHARGED固定图迁移已获明确裁决，不再列为待用户决定。实际落实：逐城市float64完整D总体std（含对角零）→exp(-(D/sigma)^2)→严格<0.1置零→float32共享基础A；核对原始行列ID后显式重排，A自然含self。GWN缓存[R(A),R(A.T)]，D2缓存两者各自转置；STDN非PEMS二值图排除self；PDFormer不重复高斯化。Urban原adj保持，PEMS发布有向连接与cost分离，PDFormer来源bidir仅作用于其副本。主模型geo/sem及其它不需固定图的模型保持原机制。图身份/每模型缓存SHA和排除自环后的诊断在data/native-*-r1/identity.json。

九域固定图及8/32维位置编码已生成，维度和finite检查通过。新增graph-contract-r1四项CPU验收通过，覆盖阈值边界/合法零距离、ID与非法距离、非对称/对称不均匀度图方向、零度行、self、hop不可达、PD不重复高斯化及七时间profile保留。graph-consumers-r1中D2/GWN各P1/P12的实际support方向、前向/反向/mask验收通过。MEL有1个孤立节点、Urban有4个；这些事实未触发补边/调阈值/删站。

上轮历史：曾启动PDFormer训练期DTW/KShape的CPU预处理：仅UrbanEV train前缀，DTW完成，KShape未完成；为遵守本次固定图修订后送审停止点，核验自有PID/start及日志后SIGINT停止，未继续后续域。发出停止信号时记录进程墙钟261.84秒、user CPU278.26秒、system CPU128.77秒；拟合函数最终退出记录305.58秒。CPU读数仅截至信号时，不冒称最终总量，并行CPU秒不称GPU小时。日志、DTW、pattern-start及停止回执原样保留，没有pattern-identity完成凭据，未把该缓存写成就绪。后续需在明确准备范围中完成该缺项，不用主模型cosine替代、不减聚类数或按结果重选。独立环境增加Cython并编译同版fastdtw以支持原生预处理，依赖身份见environment-r2.json；未修改第三章环境。

当前未闭合：九域模式已按用户批准采用，12项PDFormer模式缺项已解除，本次接线增量已Review Passed；整包工程审核收口、资源探针/冻结、Git closure及正式AUTH仍待完成，没有正式训练启动命令。旧UrbanEV前缀模式及旧AMS失败、后续未执行队列继续保留历史身份；不修改旧results、启动计划或报告来制造成功。当前采用来源仅为native-cache-launch-r1的四域和five-domain-cache-launch-r1的五域，详见§5.K。

外置证据：`/public/home/yueweiting/大论文/amd-execution-evidence/m7/M7-v10-spatial-implementation-r1`，本次送审回执`REPORT.md`及`review-files.json`给出实际修改、SHA、验收和缺项。源码获取超时/API限流、CHARGED首次部分下载及分段恢复、数据列名/依赖/适配/测试工具失败均保留，不能把最终通过写成无失败。SIGINT停止模式拟合时Numba表现为SystemError，原pattern-failure及traceback保留，不冒称缓存完成。资源与效果未验，不宣布M7 Closed。

## 5.R 送审后定向工程修复（本轮，未作审核通过宣告）

新证据目录：`amd-execution-evidence/m7/M7-v10-spatial-engineering-repair-r2`；保留上轮REPORT SHA `636916e89f92a2ed67ca3e20ffc3a3c66bbf8dae49317fb5d5eff7fa83547970`及全部失败材料。分支HEAD仍ee8ea3f32e87ed48608d21991a4fc60d06891c23，无upstream，index空；本轮没有重新联网查询远端。

依赖修复：M7本地runtime_io承接小型proc_start/JSON辅助，去掉单函数导入旧launcher执行链。静态局部import闭包含包初始化及函数/条件内导入，177个Python文件是保守覆盖而非全部实际执行；另43项运行资产，实际import-only观察101个项目/来源文件均被覆盖，无跨第三章worktree混载。运行绑定、作者来源快照和退休PatchSTG历史参考分列；临时副本漏绑/篡改负例拒绝，未改真实冻结文件。

最终封存：完整任务/收据/claim/best/指标/文件集合核对，新增汇总表和来源账纳入manifest；Python完整身份验证→系统sha256sum -c→最后原子发布complete。manifest不含自身/checksums/complete，checksums含manifest但不含自身/complete，complete绑定两控制文件SHA，无循环自哈希。合成监督器实跑少量子进程，覆盖全部train→freeze→一次评价→seal、技术失败停后续、重复/不明确claim拒绝、缺失/篡改/实际checksum失败不发布成功；生产216断言保留。测试夹具首轮缺environment失败及修复后日志均保存。

定向CPU验证：repair 4项（含P1/P12同优化器与时间主干/V3/U/空间梯度及参数更新）；supervisor原4项通过，新增真实checksum负例1项通过；pattern identity/reuse 2项通过；CPU准备守护2项通过。未机械重跑原时间等价、图方向、稀疏/dense或历史回归。P1/P12受控非零Wo用于验证联合训练，未要求零初始化首步全部内部梯度非零。

UrbanEV新attempt `patterns/UrbanEV-r1`：train-only KShape16/长度3/max_iter5/seed2024，336合法历史×275节点=92400候选，实际n_iter3，16簇均非空，中心[16,3,1]有限；墙钟836.248804秒，user CPU878.344663秒，system CPU436.299158秒。未新增GPU小时或真实test访问。旧DTW仅引用，旧中断不改写为算法失败；其余AMS/JHB/LOA/MEL/SPO/SZH/PEMS04/PEMS08均未执行本轮拟合。

依赖差异披露：来源requirements指定tslearn0.5.2，原M7环境实际0.6.3。核验KShape主类源码SHA相同；底层相关计算由Cython变为Numba（精度/并行实现不同），不宣称位级复现作者环境。保留当前既有环境和KShape方法，未安装/升级依赖；environment-r3增加实际实现字节绑定，审计源码与差异见library-audit。该差异提交工程审阅，不以缓存生成成功代替审核通过。

comparison-plan显式引用固定图与模式两个identity；只解除UrbanEV四项PDFormer的模式缺项，其余八项保持阻塞。216/16200及20/40 patience不变；72原固定图、9原identity和70冻结时间依赖最终按SHA复核，详见本轮REPORT。CPU长任务命令、日志、PID/start、状态/完成及仅本scope STOP见本轮CPU_PREPARATION.md；未自行启动该八域队列。

## 5.S 并发资源准入政策修订（2026-11-14，本轮）

用户取消第四章串并行数值等价验收；§5资源段及canonical §15为有效协议。ch4/protocol.py和comparison-plan将资源选择与“不执行”结论机器登记，冻结的资源计划必须保持该结论及禁止逐步状态转储；旧第三章容差/探针不再形成第四章并发门禁。现有队列原本没有串并行等价探针入口，本次未删除模型正确性测试或放宽容差。资源差异计划以新resource-difference-r2.json承接原形状估计，仍executed=false，历史r1不改。

外置修订证据：`amd-execution-evidence/m7/M7-concurrency-resource-policy-r1`。本轮只做JSON/源码静态及协议拒绝检查，不运行模型/数值探针/GPU/训练/test。18模型、216项、16200 run-epochs、Adam/OneCycle、50/200及patience20/40不变。无stage/commit/push或正式AUTH，M7不Closed。

附带现场事实：CPU缓存监督器PID64476已退出，AMS失败为“source KShape exhausted its native initialization attempts without a successful fit”。AMS墙钟12140.760329秒、user CPU12786.245508秒、system CPU6242.498447秒；后续七域未执行。仅登记现状，不将本并发政策授权扩大为缓存修复或重跑。旧CPU计划不更新、不自动重用。

## 5.D PDFormer方案B：训练期候选覆盖适配（前轮送审历史；候选规则继续有效）

用户选择方案B；现行精确定义见canonical §16。L_legal按完整L12历史和目标都位于train计算，K=min(原天数×每日步数,L_legal)，i_k=k×(L_legal−1)//(K−1)，K1取0。固定数量覆盖共同合法范围，不按非零率/聚类质量/validation选择。Urban四H采用H12交集3452个合法起点中336个；六城各3501中336个；PEMS04为10172中4032个，PEMS08为10690中6048个。保留固定node order、真实零、原KShape16/长度3/max_iter5/seed2024和随机初始化；无额外归一化、方案A或搜索。

新证据目录：`amd-execution-evidence/m7/M7-PDFormer-train-coverage-adaptation-r1`。候选identity分别绑定索引/规则/源码、元数据和输入文件SHA；fit实际使用同一整数索引构造，模式采用校验拒绝旧前缀身份。新CPU计划按UrbanEV→AMS→JHB→LOA→MEL→SPO→SZH→PEMS04→PEMS08固定顺序，首失败停止，无自动重试，不改变216项训练预算。旧成功/失败attempt不覆盖，固定图仍引用原九域72文件。AMS及UrbanEV旧DTW来源核验后复用，不重新计算。

AMS先前失败诊断见`M7-AMS-PDFormer-KShape-diagnosis-r1/REPORT.md`（SHA `99b62ce017caeb43d8a1cc7badf8d16de47fa48efe3145de55ae9dc0d2e1044e`）：原822864候选中795545个全零三点；固定seed的10次原生初始化各16个中心均取到相同全零向量，按tslearn执行条件可推出首次分配空簇。这是保留现场加静态/确定性索引分析所得，不冒称日志逐次记录了内部状态。旧AMS墙钟12140.760329秒、user CPU12786.245508秒、system CPU6242.498447秒完整保留，DTW阶段包含在其中，CPU秒不算GPU小时。旧Urban成功墙钟836.248804秒不抹除。

本轮8项定向CPU检查通过：公式边界/确定性、共同合法范围/时间频率、真实fit入口的候选张量与顺序（mock fit，未聚类）、节点置换/真实零保留、候选篡改/旧前缀拒绝、完整模式采用、DTW来源拒绝、队列候选参数传递及首失败停止。未重跑与本改动无关的模型/GPU验收。AMS新候选仅做一次不拟合聚合检查，结果及实际成本在本轮诊断JSON，不依据统计调整规则、不保证后续KShape成功。九域新模式均未执行；本轮停在送审，无GPU/正式训练/test/commit/AUTH。

## 5.E PDFormer确定性初始化适配（本轮送审）

用户批准唯一新增适配为初始中心选择。现行规则`native-sbd-farthest-first-v1`见canonical §16：原顺序最早合格候选起始，随后最大化到已选集合的最小原生SBD，tau=1e-12并列按最小展平索引；中心必须来自原池且非零/非常量，形状等价不能重复选入。数值判定只控制中心资格，不过滤fit候选、不额外归一化。通过tslearn原生init=array接入，保留16簇/长度3/max_iter5/random_state2024、原更新和空簇检查，不进行其他初始化方案或次数搜索。

证据目录`amd-execution-evidence/m7/M7-PDFormer-deterministic-init-r1`：九域候选仍引用前轮完整身份，方案B源码/索引/数量不变；每域只执行两次初始化用于精确复现核验及16点原生归属，KShape.fit被测试护栏禁止。中心索引、[16,3,1]实际值、库/代码SHA、原生距离矩阵/归属见证和CPU成本分别保留。初始化身份不作为pattern fit成功身份；真正fit前保存initialization-identity，最终采用验证还要求真实fit成功及最终pattern keys。

旧AMS重复常量中心用原生_assign的小型16点检查保留精确EmptyClusterError证据，新的16点见证检查确保首次分配每簇至少一池内样本。后续更新仍可能空簇；显式中心下原生内部重试重复相同起点，不能写成可消除所有确定性失败。原AMS wall12140.760329秒、user12786.245508秒、system6242.498447秒和旧Urban成功成本全部保持；DTW不重算。前轮方案B仅禁止初始化变更的条款已被本次批准取代，其历史回执不倒改。

实际九域均为initialization_passed_only：两次选点结果逐元素及索引相同；16见证样本原生归属计数全部为[1]×16，AMS最小归属余量0.1489674408794509，九域最小值为SPO的0.13947276198680414。九域检查墙钟36.206158秒、user CPU33.514743秒、system CPU6.663725秒，峰值RSS1103312 KiB，2线程；真实fit/DTW/GPU调用均0。10项定向合成检查通过；最终门禁增加错规则、越界及非池内中心身份的拒绝检查，日志和最终配置核验另存新scope。初始化通过不解除12项PDFormer模式缺项，也不等于整包审核通过。

仍阻塞真实九域拟合、资源准入、工程审核、Git closure和正式AUTH。前轮CPU启动计划的源码绑定已过时，不执行旧命令；审核后另绑定本版并交付用户最后启动。18模型/216项/16200 run-epochs、50/20与200/40、Adam/OneCycle及test边界不变，本轮不运行GPU/训练/test、不提交Git。

## 5.F 九域CPU缓存启动准备（初始化审核已通过，尚未启动）

用户明确转交`M7-PDFormer-deterministic-init-r1`的ChatGPT服务器工程审核：确定性初始化实现与九域初始化验收Review Passed，审核HEAD ee8ea3f32e87ed48608d21991a4fc60d06891c23，初始化源码SHA `4c1251ae8c11d540777f1f30a4a933808005b366e37beb90324f699641670c5f`。实际78份审核文件及291项比较计划绑定核对一致，没有未审核源码或科学配置变化。本轮不修改候选、初始化算法、KShape参数、第三章/主模型/baseline或216项训练合同。

新scope：`amd-execution-evidence/m7/M7-PDFormer-native-cache-launch-r1`。计划`cpu-pattern-plan-r1.json` SHA `6b152f0d4f3fd2ebd3ed003f0c4798e4bb5971087f302c8b22df5f36ce5a9c0e`，绑定280项实际依赖/输入/固定图/方案B候选/初始化审核证据及独立环境身份。UrbanEV→AMS→JHB→LOA→MEL→SPO→SZH→PEMS04→PEMS08串行，每进程2线程、CUDA不可见；首技术失败停止、无自动重试。UrbanEV与AMS沿原身份链复用DTW，其余七域按原合同生成DTW和模式；新输出分别为本scope的patterns/<domain>-r1，队列queue-r1，日志supervisor.log及queue-r1/logs/<domain>.log。旧成功、失败与送审产物均不覆盖。

轻量准入实际通过：源码/配置/环境SHA、九域候选及训练时间身份、DTW引用/生产快照、固定图身份、当前分支/HEAD、目标目录/日志不存在；未发现同用户缓存执行冲突进程，目标tmux session不存在，启动脚本bash -n通过。没有重跑九域初始化、真实fit、DTW重算或任何GPU/训练/test。实际执行前启动脚本再次校验计划SHA和同样的只读准入，复用已审核pattern_batch守护/owner PID-start/STOP/receipt；无需持续SSH或代理。

用户最后启动前停住。本轮只交付完整启动/状态/日志/安全停止命令；新计划不是正式训练AUTH，不预设Git closure。九域技术完成须all_attempted/all_caches_valid均true、九域completed和完整身份核验；随后仍提交ChatGPT审计，通过后才显式采用新缓存。后台不更新工作区注册或自动开训；前轮旧CPU命令继续作废，不重启旧r2队列。

## 5.G MEL模式失败：低成本诊断与最小观测提案

实际队列`M7-PDFormer-native-cache-launch-r1/queue-r1`已结束：UrbanEV/AMS/JHB/LOA为completed，MEL为failed，其余SPO/SZH/PEMS04/PEMS08为not_executed；all_attempted=false、all_caches_valid=false。四域模式身份、fit成功/n_iter/16簇占用、文件SHA及来源链已独立核验，不重新拟合或覆盖；技术完成后仍待缓存采用审核。四域n_iter分别2/2/5/4，墙钟分别737.352459/7840.758839/180.682501/884.499807秒。

MEL候选21168×3×1，有限、float32，沿用336起点×63节点和3513行train；保存的16个显式中心与已审核初始化身份及池内样本相同，复用原生16点见证（最小归属余量0.15218452633332213），本轮不再计算九域初始化。日志显示DTW在0.725809秒完成、initial_centers在8.939586秒保存；最终是native_graphs.validate_pattern_fit本地成功门禁抛出ValueError，日志没有原生迭代、空簇编号或返回模型内部状态。原KShape.fit已返回，而不是日志直接抛出未捕获EmptyClusterError或eigh异常。

静态控制流支持：匹配输入与已有见证排除“重复初始中心导致首次空簇”；若原生EmptyClusterError在fit内部被捕获，应定位更新后或回滚归属路径。fit只捕获EmptyClusterError；也存在未接受finite inertia/best导致_post_fit清空_X_fit的门禁路径。现有统一文案不能唯一确定真实迭代、空簇编号或数值状态，不能把合成失败当作MEL根因。暂不裁决需修改聚类方法。

MEL原成本完整保留：wall818.402638秒、user CPU863.772010秒、system CPU425.886139秒、max RSS582536 KiB；DTW包含于其中，不重复加算。MEL DTW文件SHA `55829997ffc2bce2044dc14b51134f2559c03516d8e48b0c03b4b248394be759`由本轮失败诊断首次登记，63×63 finite/非负/对称/零对角检查通过，不伪称旧失败attempt已有最终pattern manifest。原DTW、中心、失败、日志和receipt保持原字节。整队列wall10485.494330秒不作为单域或GPU小时。

新证据：`amd-execution-evidence/m7/M7-PDFormer-MEL-failure-diagnosis-r1`。现场核验墙钟2.033087秒，3项小型合成观测器检查14.387787秒；仅32条合成序列、4次原生内部尝试，用于验证只读追踪不改变原方法输出/异常，并确认可分辨首次归属与更新后空簇。真实KShape.fit/真实MEL尝试/DTW计算均0。合成例在第一次更新后出现空簇，仅证明机制可发生，不归因MEL。

待ChatGPT审核的最小观测：仅MEL原21168候选与保存中心、2 CPU线程，调用原生_fit_one_init一次（max_iter仍5），不调用完整fit的10次内部尝试循环；只读sys.settrace记录初始/更新后/回滚/post-fit阶段、迭代、空簇编号、簇计数、finite/inertia和小型中心/eigen状态。原更新、空簇检查及计算值不改；结果不是模式缓存，不采用为训练输入。提案脚本与计划已准备并通过语法/合成检查，真实观测未启动，须审核后用户最后启动。后续完成准备优先复用已成功四域和MEL现有DTW，仅处理受影响MEL及未执行四域；不将失败作为重跑择优或新增科学额度。

## 5.I 更新后空簇回滚与提前终止（本轮新增，待ChatGPT工程审核）

用户批准在方案B与native-sbd-farthest-first-v1之上新增`post-update-empty-rollback-stop-v1`，不改变候选/零值/节点、16簇、长度3、max_iter5、seed2024、原生距离及中心更新公式。唯一新增处理位于更新后的_assign空簇异常：先恢复中心、范数、标签、inertia和迭代属性完整前态，再验证16簇非空与finite；至少完成一次合法更新才提前成功返回，首次更新即空簇仍失败。初始化失败、更新函数异常、原生inertia回滚归属异常、非finite及其他异常均不转换为成功；正常原生收敛/inertia回滚保持。未被策略接受的EmptyClusterError沿用原生失败尝试上限，不搜索新中心。源码为M7局部子类，第三方安装未改。

MEL观测事件SHA `d981446aefd6b5c1301c0fd17278bdcc8e3d3f924b7073424c7e85e41cfa0ff4`：簇7初始478、第一次更新后508、第二次更新后0，原生_assign在空簇检查处抛EmptyClusterError，相关距离finite。用户审核指出第二次更新后簇7/5的SBD约1.98e-10，支持中心趋同。其触发阶段适用本策略，但本轮未实际运行新MEL fit，不预先宣布成功。原失败wall818.402638秒与单次观测wall86.642033秒分别保留，均为CPU技术成本；原DTW SHA `55829997ffc2bce2044dc14b51134f2559c03516d8e48b0c03b4b248394be759`、中心/日志/失败回执不变。前节“观测尚未执行”是当时提案记录，由本节新增实际结果承接，不倒改历史。

策略sidecar记录版本/源码、每次尝试、触发迭代与空簇、更新前/失败后/恢复后摘要、完成合法更新和最终保留更新数、最终占用/inertia/中心shape与finite、提前终止及原因。原生inertia回滚完成次数与保留次数分列、n_iter原语义保持；新空簇提前终止n_iter只计合法完成次数。采用门禁验证sidecar与fit及实际pattern_keys一致；旧四域按精确pattern-identity SHA识别为历史原生更新来源，不补写新策略、不重新拟合、不自动采用。比较计划补入新依赖，216项任务定义/来源/训练字段保持逐项一致。

新证据scope为`amd-execution-evidence/m7/M7-PDFormer-empty-cluster-rollback-r1`。18个定向测试用例最终覆盖通过：11项回滚状态机（含真实原生公式的小型2簇对照、16簇受控更新/实际原生归属、首次失败、正常max_iter/inertia回滚、非finite及其他异常、重复确定性），4项方案B合成范围/接线，3项身份/历史来源/DTW复用门禁。累计19次用例执行，曾因合成负例文件与policy侧车重名出现1次FileExistsError；只修复fixture路径后定向复验，没有删除断言、skip或放宽容差。测试累计wall43.747808秒、user CPU46.092560秒、system CPU3.491554秒，峰值RSS546820 KiB；2线程、CUDA不可见。只读审计脚本另有工作区导入路径和annotated tag对象/commit区分两处工具错误，已修正工具并保留记录，失败审计的完整CPU计时未采集，不伪造成本。正常/故障fixture通过不等于真实九域fit成功。

冻结文件、九域72份固定图、方案B九域候选、初始化源码及旧成功/失败/观测按SHA保护核验；未执行模型forward/backward、真实fit、DTW、GPU或test。18模型/216项/16200 run-epochs、候选batch预算6667200 updates、Adam＋OneCycle及20/40 patience不变。源码变更使旧CPU队列计划绑定过时；不能原路径重启。待本轮工程审核后，仅为MEL及后续四域另建新attempt/队列和实际绑定，复用MEL DTW，用户最后启动，首技术失败停止；完成后仍须审计再显式采用。资源准入、Git closure及正式AUTH继续阻塞。

## 5.J 回滚审核通过后的五域CPU补做启动准备

用户明确转交上一scope Engineering Review Passed；审核HEAD仍为ee8ea3f32e87ed48608d21991a4fc60d06891c23，canonical审核SHA `7f04b78bb575cf412bbd0fc622ab61dd0523e8a53f36e39643ffcd507a199bc1`，本M7审核前版SHA `a1fd4ce67683d3ffa028f57c6a5bc7cedf5c975746cf08e56dfc5bfc68f3c3c6`。执行前审核包字节、全部292项比较依赖及实际Git一致；没有未审核源码/科学配置变化。本轮工作区只更新本执行记录，canonical和已审核源码保持原字节，不改聚类或216项训练合同。

新scope：`amd-execution-evidence/m7/M7-PDFormer-five-domain-cache-launch-r1`。`cpu-pattern-plan-r1.json` SHA `6daa1a8b48099bdb116edcf5b9ef6a86e6bd95fd8854bdf20de01f7690dad918`，284项绑定覆盖实际执行/准入/完成检查依赖、环境、五域输入/候选/固定图、确定性初始化、回滚策略、DTW来源、旧四域成功及审核证据。MEL→SPO→SZH→PEMS04→PEMS08串行，每进程2 CPU线程，CUDA不可见；首技术失败停止，无自动重试。MEL复用原DTW `55829997ffc2bce2044dc14b51134f2559c03516d8e48b0c03b4b248394be759`，原输入/节点/参数/生产快照核对一致；其余四域按原批准范围生成DTW和模式。旧四域只按原pattern-identity核验，不重新选中心、拟合或补写策略身份。

轻量准入通过：环境/依赖SHA、五域候选及train时间身份、固定图节点、MEL DTW链、旧四域不可变身份一致；无冲突同用户CPU缓存/观测进程，目标tmux `m7-pdcache-rollback-r1`不存在，新queue-r1、supervisor.log与patterns/<domain>-r1均不存在；启动脚本bash -n通过。复用既有监督器和owner PID/start/STOP机制，没有重跑18项测试、九域初始化或增加资源探针。启动脚本先验证固定plan，再重复只读准入，后台移除代理环境变量，无需持续SSH连接。

停止点为用户最后启动。每域保存独立日志、PID/start、初始化身份、kshape-policy、实际fit与CPU成本、pattern-identity或failure及receipt；只读完成检查要求五域全部completed、结束记录/results/receipt/SHA一致、完整新模式门禁及回滚记录有效，并再次核验旧四域。仅有preparation-finished.json不等于成功；合并九域来源时分列历史四域与新五域。技术完成后仍送ChatGPT产物审计再显式采用，不自动更新注册、启动GPU资源准入或正式训练。旧失败和观测成本、全部历史目录保持。

## 5.K 九域模式缓存审核通过与正式采用接线

用户明确转交ChatGPT服务器直读审核：九域技术完成，Engineering / Artifact Review Passed。本轮在HEAD ee8ea3f32e87ed48608d21991a4fc60d06891c23的现有M7工作区采用，不变更算法或科学设置。新证据scope：`amd-execution-evidence/m7/M7-PDFormer-cache-adoption-r1`；九域精确身份、CPU成本和允许差异验收见strict-completion.json、adoption-validation.json及REPORT.md。canonical现行合同允许审计后显式采用，未重复改动。

后续状态同步（2026-11-15）：用户明确转交ChatGPT直读审核结论，`M7-PDFormer-cache-adoption-r1` **Review Passed**；已独立核验九域身份9/9、12项PDFormer接入、36项共享身份元数据变化、其余168项不变，以及216项/16200 run-epochs/342项绑定。审核版本：HEAD `ee8ea3f32e87ed48608d21991a4fc60d06891c23`；REPORT SHA `ccd37a2c996e12effa1b9b2977b9ec9f9afc9954d3e800a8375d1441baa5473d`；本M7审核前版SHA `5ec55ef3420f68cd7126abdf23a692b1c08ee077c9175bf97e8c5a628209d0b6`；comparison-plan SHA `317466dd7f40aa490b2fdef59c4bc91b12ede36e5b89f2b6e94ebf308ae03460`；pattern_registry SHA `7e032bf6a94cce5a947a1cc0a6e1d07ded56d627d6390ea781b4d0526f812ac9`。本轮仅更新唯一M7状态，不改canonical、计划、注册或绑定，不运行任何测试或模型。

全局`preparation_blockers`中的`engineering review`保留：ch4/prepare_plan.py:189在任务缺项之外无条件附加该项，canonical现行整包审核条款及本M7§5/§5.R未记录整包工程审核最终收口。其剩余范围是M7主模型及18模型适配、数据/训练评估执行链、依赖绑定、监督器→freeze→test-once→seal和已有修复验收证据的整体审核确认；不再包含已经通过的PDFormer缓存或本次采用接线增量审核。此为审核范围澄清，不认定上述组件测试失败，不要求重跑有效证据、不新增测试或科学门槛。GPU容量/吞吐及最终batch/concurrency审核、finite resource probe/review、Git closure及实际AUTH三项阻塞保持，resource_frozen=false、execution_authorized=false；comparison-plan完整字节不变。

现有ch4/pattern_registry.json仅将九个pattern_identity从null替换为已审核路径/SHA，candidate_identity及fixed_graph_identity完全不变。comparison-plan的12项PDFormer新增各域dtw_matrix/pattern_keys引用并删除模式未完成阻塞。既有生成器为D2STGNN/STDN/GraphWaveNet的36项任务复制同域完整native_identities，因此这些任务仅同步共享元数据中的pattern_identity；实际native_artifacts、模型输入/结构及训练均未改变，未向这些模型接入PDFormer模式。其余168项任务完全相同。216项所有科学字段、结构、训练配置、seed2024、窗口/节点、20/40 patience和test边界逐项相等；16200 run-epochs、候选batch的6667200 updates上限保持。

采用轮绑定292→342，仅原registry文件SHA更新，新增50项经审核的模式/DTW/初始化中心/策略文件绑定；执行Python源码未修改。采用增量审核现已通过；整包工程审核收口、GPU容量/吞吐和最终batch/concurrency审核、资源探针/冻结、Git closure及实际AUTH阻塞保留，resource_frozen=false、execution_authorized=false。采用轮仅执行必要身份/完整性/接线验收，包括严格完成工具和生成器保留的小型16中心身份见证；本次状态同步不重跑这些检查。

原四域来自`M7-PDFormer-native-cache-launch-r1`，保留原生产源码及无新增回滚策略的identity；新五域来自`M7-PDFormer-five-domain-cache-launch-r1`，统一绑定post-update-empty-rollback-stop-v1。MEL触发第2次更新空簇（簇7），恢复第1次合法更新，n_iter=1、簇7占用508、最终16簇非空，inertia=0.22457809428071107，停止原因post_update_empty_rollback。SPO/SZH/PEMS04/PEMS08未触发新空簇回滚，停止原因均native_inertia_rollback；不得将两类停止原因混称正常收敛。

当前九份成功producer自身记录的成本如下，单位均为秒；复用的历史DTW成本不再次分摊，不作为整个开发历史总成本或GPU小时：

|域|wall|user CPU|system CPU|
|---|---:|---:|---:|
|UrbanEV|737.352459|773.706163|375.319940|
|AMS|7840.758839|8212.480881|4113.369167|
|JHB|180.682501|190.496688|89.929395|
|LOA|884.499807|936.922433|455.979782|
|MEL|76.443721|81.416961|33.839253|
|SPO|104.438800|110.233166|46.440267|
|SZH|4626.109228|4827.248424|2372.788885|
|PEMS04|9845.275198|10274.727045|5070.123770|
|PEMS08|7217.253527|7513.666989|3873.378578|
|成功producer求和|31512.814081|32920.898750|16431.169037|

五域监督器实际wall21896.097165秒（约6.08小时），包含调度/验证等开销，与各producer计时口径分开。原MEL失败818.402638秒、单次观测86.642033秒、旧AMS失败和所有此前成本继续保留，不从训练额度扣减或抹除。新五域results和preparation-finished均完整有效；旧结束记录scientific_or_engineering_review_passed=false保留其生成时事实，本轮用户转交的后续审核结论在本节承接，不改历史收据。

采用轮停止在接线送审，其后审核通过由本节状态同步承接；仍不进行GPU资源探针或216项正式训练/test，不stage/commit/push、不生成正式AUTH。采用后旧CPU计划的registry绑定自然过时，旧队列不再用于启动或恢复；采用轮strict-completion保存修改前的严格验证结果及当前注册的独立接线验收，不倒改旧计划绑定。

## 5.L 整包工程审核E1/C1/C2定向补充（2026-11-15，待ChatGPT审核）

前轮`M7-whole-package-engineering-review-r1`为只读工程证据汇集，未判整包Passed。用户本轮批准三项最小处理，基点HEAD仍ee8ea3f32e87ed48608d21991a4fc60d06891c23、M7无upstream、index空，保留所有既有未提交实现。新证据`amd-execution-evidence/m7/M7-engineering-three-fixes-r1`独立保存改前字节、增量diff、SHA、定向验收及closure候选清单，不覆盖旧报告。

E1：M7局部lifecycle辅助由supervisor跟踪每个已启动worker，记录UTC/Unix起止、monotonic墙钟、PID/proc_start、启动时access/history偏移、退出码、日志SHA和config/runtime绑定。失败回执独立放failures，不污染成功receipt精确集合；成功worker无失败回执，原train-result及成功receipt结构保留。worker仅将optimizer_completed持久化移动至optimizer/scheduler完成后紧邻位置，随后才做累计统计，未改变训练计算及更新顺序。计账区分本次完整事件条数与累计update最大值；完整history才算完成epoch，不反序列化权重。损坏/截断日志标记accounting_complete=false；结构化异常、STOP和负signal退出码明确区分。supervisor自身失败等待已启动子进程退出，完成失败回执后再发布带自身成本及回执SHA的failure.json。墙钟含轮询观察延迟，不称GPU小时；SIGKILL、掉电、强制终止不保证最终落盘，未持久化事件不冒称确认更新。

本轮6项定向CPU测试通过，9.671秒：成功完整监督器→freeze→合成一次评价→seal且无失败回执；技术异常及后续停止；STOP、损坏日志、缺失成功receipt、SIGTERM负退出码；同wave失败使同伴STOP；监督器启动后异常；启动偏移及损坏history/截断负例。随后将“完整JSON但缺失事件类型”也明确判为损坏，新增该负例并仅复验对应日志解析用例通过，共6项独立用例、7次执行，无失败。仅少量合成子进程，无真实模型、数据或checkpoint。旧checksum/claim等既有验收复用，不机械重跑。生产216断言、原封存代码不变。

C1：根.gitattributes仅追加ch4/vendor/STDN/model.py -text -eol；STDN原SHA a9c63db994fdda47bdc3292b80b2f6b4638afd13a12e45569b16327bbe43a992、577行CRLF/0裸LF不变。属性均unset，filtered/no-filters Git对象同为7de2b59a124a25d95443901fbdee162271945f29；临时独立仓库clean/checkout过滤往返保持原SHA，未触碰当前index或修改全局Git配置。

C2：再次核对全部worktree后，仅当前M7存在两份退出PatchSTG文件；共享AMD/.git/info/exclude只追加/ch4/vendor/PatchSTG/LICENSE及/ch4/vendor/PatchSTG/models/model.py两条精确规则，原文件原路径/SHA保持。无整目录忽略，无.gitignore修改；已忽略的lib/utils.py保持原政策，不处理prunable worktree。exclude仅服务器本地，不入closure；.gitattributes和lifecycle纳入精确候选清单。

重新生成执行闭包和comparison-plan，仅同步worker/queue/lifecycle源码绑定及依赖元数据：342→343项绑定，仅两个既有SHA变化及新增lifecycle；Python闭包180→181，运行资产43不变。逐项核对216任务及训练字段完全相同，16200 run-epochs和候选6667200 updates不变，pattern_registry、九域模式/固定图、seed/预算/20与40 patience/test边界不变。资源、engineering review、Git closure及AUTH阻塞继续保留，resource_frozen=false、execution_authorized=false。B1证据仍仅恢复helper与worker接口，不宣称生产队列断点续跑已验收，不扩建resume。本轮实现完成不代表Review Passed，停在重新送审。

## 5.M E1失败计账最后两项边界修复（2026-11-16，待ChatGPT整包复审）

用户转交ChatGPT直读复审：`M7-engineering-three-fixes-r1`的C1（STDN CRLF）和C2（PatchSTG精确本地排除）Review Passed；E1主体及六项CPU用例通过，但需补receipt结构及序号缺口。本轮未修改.gitattributes、STDN、PatchSTG或共享info/exclude，不重做其已通过验收。工作区/分支/HEAD仍为CH4-v10-spatial / M7-v10-spatial-v1 / ee8ea3f32e87ed48608d21991a4fc60d06891c23；无upstream，index空。

`lifecycle.finish()`在遍历前明确要求receipt根对象和files均为dict；非法类型统一受控ValueError并归类invalid_success_receipt，保留真实returncode=0，正常生成独立失败回执和Supervisor failure.json，不重复finalize同一异常、不发布complete或调度后续。正常成功receipt及seal合同、queue/worker本体保持原字节。

`progress()`在重复/回退等既有校验之后检查相邻新updates或epoch恰好加1；遇到缺口仍计入两端已确认完整记录，并记录缺失的起止序号，使最终accounting_complete=false。不要求offset之后第一条从1开始，不跨启动偏移推断旧累计状态、不补算缺失操作、不读取checkpoint。updates101/103及epoch7/9分别保留2条、累计max103和最后epoch9，准确记缺102及8。已有canonical §16的损坏/不完整计账合同已覆盖本次工程校验，canonical保持原SHA不重复增写。

本轮仅运行两个定向CPU测试方法：receipt的files list/null及根对象list/null四个子场景均正常退出0后拒绝；序号缺口的失败回执与非1起点/非零offset合法连续记录核对通过。无真实模型/数据/权重/GPU；原成功、STOP、异常、checksum和恢复helper证据复用，不重跑无关验收。外置证据`amd-execution-evidence/m7/M7-E1-accounting-boundary-repair-r1`保留日志、定向diff、schema说明、改前/改后SHA及计划差异，不覆盖旧报告。

343项绑定只更新lifecycle源码及对应闭包身份；216任务逐项完全不变，模型/训练字段/seed/20与40 patience/16200 run-epochs/test边界不变。closure候选仍为原79路径，无新增路径，排除info/exclude及PatchSTG；所有工程/资源/Git/AUTH阻塞及resource_frozen=false、execution_authorized=false保持。B1继续仅指helper与worker接口证据，不宣称生产队列恢复已验收。本轮不stage/commit/push、不创建正式AUTH，停止于ChatGPT最终整包复审前。

### 5.M 后续最终审核裁决与状态同步（2026-11-16）

用户明确转交ChatGPT服务器只读最终结论：**M7 Whole-package Engineering Review：Passed**。通过范围为E1失败生命周期、receipt根对象/files结构与update/epoch缺口计账，C1 STDN原始CRLF保护、C2两份PatchSTG精确本地排除，完整v10空间扩展与18模型适配、数据/训练执行链、342→343绑定（181 Python/43资产/169来源快照）、九域PDFormer缓存与216项计划、Supervisor/test-once及最终seal。此前§5.L/§5.M的“待审核”保留对应送审时点，由本次最终裁决承接，不倒改历史失败和成本。

审核版本：HEAD ee8ea3f32e87ed48608d21991a4fc60d06891c23；canonical SHA `4d8d08e14e05bf7637315cfcf56b31890fb3d9d4206266ded6957bba4247109c`；本M7审核前SHA `943241b7ba66ac4f799f0306429f54907ac008e8e53ce871dce9bc276d6fd0aa`；comparison-plan SHA `616e6f85375033e02cdb14faf312f620a229127130fed5b73e32ada5b494766c`；lifecycle SHA `2e219601c83c6b307f1cfabc97563a1177a6fd89a3e31b4aaa979214d84dda03`。对应修订证据为M7-E1-accounting-boundary-repair-r1/review.json，SHA `940467444229959de339eb9e4cfb40397d42e38cc72ed0f29f59300a0433852d`。以上为本次状态同步之前已审核字节，不把同步后的新文档/计划字节冒称已完成closure复核。

本轮只将canonical §16和本文件当前状态同步为整包Passed，从comparison-plan全局preparation_blockers仅移除engineering review。其余三项阻塞（GPU capacity/throughput and final batch/concurrency not yet reviewed、finite resource probe/review、Git closure and actual AUTH）及两个false标志保持；216任务、训练字段、343绑定和科学输入完全不变。刷新原79路径allowlist的实际SHA，集合与当前Git status逐路径相等，不纳入info/exclude或PatchSTG历史文件。外置同步证据：amd-execution-evidence/m7/M7-whole-package-review-passed-sync-r1。

下一步是精确Git closure，仍待最终字节复核及实际执行；GPU资源审核/冻结、正式AUTH、训练/test未获准。本轮不运行测试或模型，不stage/commit/push，不创建AUTH。B1恢复证据边界及§15资源/失败成本合同均不变。

## 5.N 进程生命周期完整修复与最后配置准备（本轮待审）

本轮新增外置scope：`amd-execution-evidence/m7/M7-resource-probe-preparation-r4`，旧r1/r2/r3原字节保护，不补写旧complete、不修改失败收据。r2五项历史采用、r3十八项原completed，以及UrbanEV-AMD-q4原wave failed但四worker完整5+20更新、退出0、GO归属/资源及产物通过离线核验，形成独立history-adoption.json；合计24项引用，producer仍是旧commit。唯一未执行是`PEMS04-ch4_v10_pdformer_him_v1-q4`。原失败仍为failed，不将引用计为r4新测量。

r3旧错误将“PID/start变化或进程退出”合为同一文案，异常后即时poll=None即拒绝。已观察到四份完整结果、真实退出0和归属样本；源码确定缺少有界退出过渡。旧日志不足以证明具体内核分支为Z状态或PID替换，不为微时序重跑模型。占卡成本绑定原attempt收据：r1=6.6386255687102675秒，r2=101.2724538249895秒，r3 elapsed=289.0257544461638秒；沿用r3较保守的cumulative=396.9368384378031秒，原字段因不同monotonic采样与elapsed求和略有差异，cost-ledger.json分列。4小时剩余14003.063161562197秒，保留60秒收尾后有效deadline额度13943.063161562197秒；不再加wave/worker时间，不将整个r3记为无效失败成本。

外置probe拆分identity_conflict、exit_hint、identity_unavailable，保存实际/预期PID/start、state、读取阶段和异常、单调时间、前后poll。已登记Popen的明确退出迹象进入2秒固定窗口，受原wave/全局deadline限制；PID/start/namespace/boot矛盾不等待。逐slot推进，q4其余存活slot仍受实时核验；退出0验产物，非零拒绝，旧GPU PID刷新消失限2秒，未知/残留到限拒绝，GO仍要求全部q存活并匹配。正式队列只使用所属进程身份和独立session/group，不复制NVML监测器。

正式queue/lifecycle/runtime_io：异常、STOP、可处理SIGTERM/SIGINT统一合作停止10秒→TERM5秒→KILL5秒，各slot共同推进；身份不符拒绝发信号。未确认退出写明null退出码、有限日志快照及不完整计账，不能成功或继续调度。原始异常与清理/计账异常分列，SIGKILL/掉电/不可中断内核状态不能保证回收或落盘。test按独立日志/offset计before b与after b+1完整对，分列已开始/已完成/未确认batch及同步origin样本数，成功receipt总数须一致；claim及访问保留，不重测。worker.py计算及日志原定义未改。

CPU定向证据：cpu-probe-r2.log中14项Passed（含5项有效旧fixture复用，并补清理单slot身份错误不阻塞其它slot）；cpu-formal-r4.log中11项Passed（7项新增边界、4项受影响旧验收）。早期cpu-formal-r1.log保留旧STOP断言不适用的失败，r3日志保留两项测试类名拼写导致的加载错误；均不伪装Passed。没有真实GPU/模型/test。正式历史模型、初始化和数值一致性测试未重跑。全部证据及新增绑定、计算路径不变证明、精确closure候选见本scope REPORT和清单。

comparison-plan只刷新三份执行源码的SHA、相应依赖原因行号，并增加本次修复待审阻塞；216项完整任务对象及其余科学字段保持。343绑定路径集合不扩大，181 Python/43资产/169来源快照边界保持。外置续接草案commit=null，启动校验明确拒绝；须ChatGPT审核、一次精确closure后绑定实际commit和SHA，再交用户完整启动/日志/完成/停止命令。历史producer不改写，24+1覆盖和原计时重复政策不变，不自动进入正式训练。

## 5.P 上轮五文档基础合同的历史收口

此前五文档以完整v10必承接、空间及具体用法未定完成审核并closure至ee8ea3f32e87ed48608d21991a4fc60d06891c23；上游24c45c9c八路径与16e45afe等历史证据保留。本轮具体开发授权及2026-11-14协议修订取代上轮只读停止点，不倒改旧回执。

### 5.H 原closure之前的静态记录（历史时点，不是当前Git状态）

工作区仍为`/public/home/yueweiting/大论文/ModernTCN-U+V`，分支`M6-ModernTCN-UV-v1`。本轮起点HEAD/tracking/实际远端`16e45afe658bc5fdf0ec1ab2801fc893b7ed3866`、0/0；8路径unstaged/index空，不是clean，不能当作未来M7 parent。不可变baseline tag保持原目标。

以上旧时点由已完成的24c45c9c…closure承接，保留其事实，不重放其任务；本轮实际状态以前文和新外置回执为准。

Project injection维持项目级通用规则；本任务不复制injection到服务器，不修改Project设置，也不重写用户的会话首条消息。会话标题保持“大论文 07｜M7 第四章开发与实验”。


## 5.O 并发效率补充探针（2026-11-18，首版历史时点；现行修订见§5.O.1）

用户转交确认：原25配置完整覆盖，24历史引用＋r4最后一项，且r4退出待确认状态实际触发后成功清场；工程审核与9路径closure有效。旧r2/r3 failed波次、producer及失败成本不改。继而明确暂停“全q1、原216顺序”的资源冻结决定；旧`M7-resource-adoption-and-formal-preparation-r1`已有资源表、容量表和耗时估计全部保留，仅历史草案，不继续引用其User-approved q1作为现行依据。正式仓库尚未写入该冻结，comparison-plan和343绑定本轮原字节保留。

新scope：`amd-execution-evidence/m7/M7-concurrency-efficiency-probe-r1`。现行精确方法见canonical §15及resource-plan.json：162单元、486基础q1/q2/q4候选，q3/q6/q8条件登记且扩展最多12波；Urban H6形状映射其它H但不合并科学任务。先全单元q1基础覆盖，再按正式任务成本推进q2/q4；预算不足逐项标未覆盖，不冒称已优化。旧25项仅复用于容量/成本及历史参考，与新block协议吞吐分开。

新协议formal-overhead-block-timing-v1保留正式训练步日志、标量取值及计算顺序；5准备＋20校准，固定公式选20–100计时更新，同单元比较q不改变工作量或OneCycle。块边界同步，包含最慢slot与退出前排空尾部。最多18池、当前6个类别的确定性真实四任务组合，串行/两q2/单q4按同池工作量比较完整makespan；资源近优5%带、最多3独立波次，中位数和范围，无法稳定区分须明示。不得解释为论文数值容差，不做串并行数值一致性或完整状态转储。

CPU affinity/cpuset为8-11,40-43（8逻辑CPU）；本层quota=-1、period=100000，宿主父层被cgroup子树挂载遮蔽，未证明父层有效8核额度。q8和>4 CPU扩展因此保留条件缺口；不修改系统或以可见CPU数冒充完整quota证据。主搜索每worker1线程，现有loader workers0，不增线程全笛卡尔积。

旧成本保守415.89825103618205秒，剩余13984.101748963818秒；8400/1800/1800秒分配和至少60秒最终预留，均是硬预算下有限搜索，不是完成保证。原r4 cost与complete采样毫秒差分别保留，不相加为两次执行。所有实际技术失败停止后续；容量预判排除、预算未覆盖、技术失败与实测分列。

本轮仅CPU回调/静态绑定验收，实际数量与日志SHA以外置preparation-receipt/REPORT为准；不机械重跑旧14/11验收，不运行真实模型、优化更新或GPU。补充探针尚未启动，未生成正式AUTH；审批通过后用户一次启动，结束再审资源选择，未预填最终q。正式216任务及6667200更新/16200run-epochs上限、模型/数据/训练字段/seed/test边界保持。


## 5.O.1 补充探针选型逻辑修订（2026-11-18，待ChatGPT复审）

用户转交首版只读审核：暂不批准启动，保留正式步开销、块同步、逐slot任务/来源绑定、train-only与r4归属/退出/清理机制。本轮在原scope内保留`revisions/selection-r2/before`及改前SHA，再作明确增量；未覆盖历史运行证据、旧q1草案或r1–r4封存包。§5.O中的父quota缺口及原20–100计时描述是首版历史，不再作为永久拒绝扩展或充分确认的现行依据。

现行精确定义见canonical §15和新版resource-plan：同构按完整排空计时块总更新吞吐；混合按同池同工作量各实际波排空计时块耗时之和的中位数。初始化/校准/清理及完整墙钟另留作预算，不以短波启动摊销排名。新增`selection_rules.py`纯CPU规则，统一排名、5%候选带、确认对象和扩展收益；偶数重复先取耗时中位数再倒数表示排名，不能与倒数中位数混用。

初筛保留5准备/20校准/20–100计时；不足3秒或波动不能支持5%判断时仅粗筛。较长确认按3秒/最快初筛步时向上取整，至少原计时次数和20、最多4096且不超过原OneCycle余量；跨q同组工作量完全相同，独立seed2024初始化，source/组SHA绑定，不同协议/工作量不混合统计。所需时限超过600秒或预算不够则明确确认不足。每候选总计最多3波。至少两个充分计时重复及保守范围支持的具体对照才可标局部确认；初筛落后未复测不否定其它已确认对照，也不冒充全候选最优。

父quota不可见继续标未知，但在affinity和已知本层/平台限制内允许原登记q6/q8条件候选；不改系统配置。共享确认预算先给至多4个触发单元有限扩展机会（首次准入子预算900秒），再按扩展影响优先和正式成本排序联合安排同构/混合对照，保护首个非扩展机会450秒，第二轮交错反序；扩展首次及确认合计≤12实际波。q4池容量排除时保留serial/q2同任务同工作量比较。8400/1800/1800阶段、累计4小时、旧415.89825103618205秒和剩余13984.101748963818秒均不变，至少60秒最终收尾。

定向CPU新增15项通过（`revisions/selection-r2/cpu-final.log`），受影响既有7项通过（`affected-existing-r1.log`）；未重跑全部19项或r4保护测试。首次合成测试暴露排除记录函数的参数名与reason详情冲突，已窄修并保留失败日志`cpu-r1.log`，不写成真实GPU故障。全部检查使用纯CPU回调/合成身份；无真实模型导入、GPU查询、optimizer、训练/validation/test或checkpoint读取。原进程状态机、正式训练步计算顺序和train-only边界复用，变化仅选型/确认元数据及调度；实际diff/AST核对、SHA和绑定检查见本轮外置报告。

正式comparison-plan及343绑定、216项科学任务/原顺序、模型/数据/batch/seed/OneCycle、50/200 epoch与20/40 patience、16200 run-epochs/6667200 updates保持原字节。本轮仅canonical/M7两份仓库文档变化，index空，不stage/commit/push；未生成批准记录、正式AUTH、arm或运行attempt。资源仍未冻结，修订包完成仅表示准备送审，ChatGPT尚未审核本轮新字节；审核通过后用户最后启动，测量完成再裁决并发。


## 5.O.2 确认预算闭合修复（2026-11-18，待ChatGPT增量复审）

用户转交selection-r2复审：主排名/成本分列、长块确认/组SHA、分组统计与波动边界、父quota及扩展12波、混合部分可行比较、r4生命周期/数据保护通过，直接复用。唯一剩余阻塞为旧调度“全部组第一轮→第二轮”仅预留一轮，可能耗尽预算却无完整对照。本轮仅修订controller确认调度、对应计划条款及定向CPU证据；selection-r2历史和审核字节保存在`revisions/selection-r3/before`，不倒改§5.O.1的当时记录。

新准入先计所选对照所有尚缺的两次独立确认波次（含每波20秒清理裕量），通过后连续完成两轮、第二轮反向。全集合放不下则依次闭合赢家/相邻q、赢家/必要参照、赢家/其余；同组已完成候选结果可复用，不为另一对照重复执行，不混入初筛。混合三模式两轮最小1960秒不能进入1800秒预算，但q2/q4模式对最小840秒可进入；再补serial只预留其尚缺的1120秒。未覆盖模式保留，工作量完成不是自动确认通过，真实失败仍终止后续。

新增5项推进假时钟的controller CPU用例全部通过：48组×q1/q2/q4、每波120+20秒预留/实际模拟10秒，闭合21组共126确认波，阶段实际模拟1260秒（旧轮次优先算法在该fixture闭合0组）；混合先闭合具体模式对并复用已完成模式，实际模拟120秒/波的分支保留serial预算未覆盖；第二轮首波失败保留首轮3波和确认阶段40秒模拟成本、不封存/不继续；另验证全局截止、每候选3波及扩展总12波。受影响既有3项controller用例通过，未重跑其它已审测试。日志为`revisions/selection-r3/cpu-final.log`、`affected-existing.log`，这些秒数为合成假时钟，不是实测GPU成本。

正式comparison-plan、216任务、343绑定、模型/数据/训练字段及16200 run-epochs保持原字节；1800秒确认阶段、累计4小时、4096更新/600秒单波、原OneCycle及其它门禁不变。无GPU查询、真实模型/optimizer/训练/validation/test、运行attempt或approved=true记录；index空，无stage/commit/push。仅本增量待审核，不代称ChatGPT已审新字节。


## 5.O.3 补充探针r1 JSON控制发布失败及r2续接准备（2026-11-18，待ChatGPT审核）

selection-r3经用户转交ChatGPT Review Passed后，已仅外置exclusive-create批准资源探针，未授权正式训练/资源冻结。用户启动r1后完成162项q1和51项q2，另5项q2容量预判排除；在SZH-GraphWaveNet-q2-attempt1，worker1读取measurement-GO抛JSONDecodeError并退出1，worker0按原策略清理退出−15。failure SHA为361ce933e630ed1590e8076185fa30c9bed5993b244e6d09325db4850881ee23，wave receipt SHA为febb276624c469d62a44da03be0935320f6c2131f942138aeb065a38f81c205a。旧open('x')先创建最终路径后写JSON是确定的竞态窗口；日志没有捕获读取瞬间字节，不能把具体内核微时序写成已证明。

r1 attempt墙钟2999.2392212999985秒；原累计415.89825103618205秒；失败回执保守累计3415.1374728847295秒，剩余10984.86252711527秒。基础阶段已用2998.604080704972秒、剩余5401.395919295028秒；混合/确认各1800秒上限不变，最终至少60秒清理。累计字段与分项直接相加的微秒级采样差照实保留，成本不加各wave/worker求和。原r1全部4799文件、267个登记进程身份检查（无同start存活者）保留；失败波部分更新不得采用completed，r1不补写complete。

独立scope为amd-execution-evidence/m7/M7-concurrency-efficiency-probe-r2。new()只在同目录完整关闭fsync临时JSON后原子hardlink发布，不覆盖已有路径；仅清理自有inode临时文件并同步目录。GO增加阶段/slots/wave-spec SHA及精确calibration/measurement次数验证，ready身份相应检查；r4退出/归属/清理、模型step、CUDA块同步及统计选型保持。

213项历史成功逐项核验receipt、任务/工作量、原GO/归属、退出0及所有文件SHA；5排除核对原显存容量公式，仍为预判，不称实测Passed。r2引用真实r1结果路径，统一用于q2/q4固定次数、容量、混合成员和确认来源；不复制成fresh或重跑q1。原972候选保留，218历史已处理项不再初筛执行；基础待处理268项（106q2含失败任务＋162q4），首项SZH-GraphWaveNet-q2在新scope标attempt2，另486条件候选及原混合/确认仍按原触发与预算。失败实际波保留在每候选最多3波计数内，故该失败候选若再次初筛成功仅余一次确认机会；不能自动扩额或称已充分确认。

CPU定向验收、真实少量CPU子进程、历史采用、正式队列只读风险与完整SHA以本轮外置REPORT/receipt为准。正式comparison-plan、343绑定、216任务/训练字段及16200run-epochs不改；本轮仅工程条款/成本同步，index空，不stage/commit/push。无GPU查询/负载、真实模型/optimizer/训练/validation/test/checkpoint；不生成r2 approved=true或正式AUTH，不创建运行attempt。审核后用户最后启动，首失败停止，不自动恢复或进入216项正式训练。


## 5.O.4 补充r2资源审计、调度候选及正式JSON发布窄修复（2026-11-19，待复审）

用户转交ChatGPT确认r2正常完成，plan SHA为1431ea17f132b5418d019bc14cd4ab6e228c4f5218a0ed8d34b823a5c6b8d2d7，complete SHA为cf92ff5117029acb15db6e86b36268f3e8da3f1aded43d91cc27943da85bbaaa。本轮从真实producer重核11590 payload/11591 checksum、296新成功波＋213历史成功波、162单元/972候选及6真实混合池；保留r1失败部分更新、原producer/commit和技术成本。r1/r2共16443文件已建立保护清单。8单元有局部重复确认，不能推广q8或把62预算未覆盖等负向状态删掉。资源正式冻结仍未批准。

外置新scope：`amd-execution-evidence/m7/M7-concurrency-resource-audit-and-runtime-repair-r1`。逐单元CSV/JSON保留q1/q2/q4及条件q的原结果SHA、计时工作量分组、完整排空吞吐、显存、时长、CPU可见信息及覆盖状态；混合按同任务/同工作量分别重算，PEMS池确认q2/q4排序仍处边界，单次领先不称稳定确认。原r1失败与本轮审计脚本错误日志均保留，不把工具解包/结构映射断言错误归因于producer；TESTAM的H切片与PEMS P12按真实协议区别核对。

保守候选原序216个q1波；效率候选198波（184q1、12q2、2q4），仅采用有相应证据的精确混合池及Urban同模型四H形状复用，任务集合/模型/数据/batch/seed/训练/指标/test边界不变。按正式6667200最大更新逐项估算，训练块外推分别190.51与189.48小时；不是整轮实测，validation/checkpoint/I/O单列且未实测。50%/75%/100%轮数敏感性情景均提供，效率全上限宽区间165–397小时，不预设提前停止或宣称全局最优。候选明确新顺序与waves对应；正式配置尚未采用，不新增AUTH。

后续补测并非上述候选正确执行的必需门禁。若目标是显著缩短长任务，可供用户裁决一个AMS的HimNet/MegaCRN/AGCRN/STDN真实池serial/q2/q4对照：四项全上限串行训练约16.20小时，零干扰理论最优尾部5.55小时，0–10.65小时仅机会区间并非预测收益；现有同构副本不能证明该混合收益。建议仅最小一次筛查、原阶段与4小时余量内另行明确计划，不能本轮自动增池或重分配预算；确认预算不足时仍标初筛。

r2成本文件累计10439.124434339814秒，complete稍晚采样对应保守累计10439.34133428149秒，0.216899941675秒差是一次收尾采样差，不是第二次执行。全局余3960.6586657185107秒，阶段余base277.55403361003846/mixed1217.6791812898591/confirm484.95573597215116秒，仍留60秒；没有新增占卡成本。

正式修复仅runtime_io.write_new：同目录唯一临时文件完整写入、flush/fsync/关闭后原子hardlink，不覆盖已有文件，仅清理自有inode；owner/runtime/STOP字段及所有调用方保持。新增5项CPU原子发布测试通过（0.076秒），受影响既有成功监督/封存/claim及STOP/损坏日志/信号成本2项合成测试通过（3.926秒），未重跑模型/r4保护测试。comparison-plan仅source_binding及dependency_identity两处runtime_io SHA变更，仍343绑定、216任务、16200run-epochs、6667200updates。未查询GPU、未运行真实模型/optimizer/训练/validation/test、未读取checkpoint；正式源码修复尚未审核/closure，不stage/commit/push。


## 5.O.5 原子发布精确closure与q1/q2/q4缺项补测准备（2026-11-19，补测包待审核）

用户明确批准原子发布修复closure，不代表采用§5.O.4的189.48小时候选。allowlist SHA `d70256d4b2555842b7505d9e74579829d10c2488d11c6c6bb07be633f4f38ab3`的精确5路径已逐字节核验、stage、提交并正常推送：`3e387a9a3b52af4f0ab02763977ac399c475a6f9`，父`ee9110140a7cd2ee8c0cadbc766ea9d156ead8be`。提交blob与审核SHA一致；当时HEAD=tracking=实时origin、0/0、worktree/index clean，M6及不可变tag不变。外置closure-receipt保存完整证据；复用5项新增CPU与2项受影响队列测试，不重跑模型或探针。此后本节及canonical为任务二未提交的新修改，不夹带入已审closure。

用户最新范围固定162单元×q1/q2/q4=486条件，取消新增高q、混合和强制重复确认。重新核验q1 162、q2 156、q4 91项同工作量初筛，共409原生产者引用；余6q2＋71q4共77，其中15旧容量投影排除没有OOM实测，重新列待处理。保留旧高q/混合/确认历史，不用于三档选档。单元按既有顺序、内按q1→q2→q4，成功不重测。原协议5准备/20校准/20–100计时，跨q复用同单元q1准确次数与工作量，完整OneCycle/seed/batch/训练步开销不变。

新外置scope为`amd-execution-evidence/m7/M7-q124-coverage-completion-r1`。仅明确结构化CUDA OOM可使当前波失败、清理/退出/归属及空闲确认后局部淘汰并继续；原失败收据与部分进度保留，不将部分成功采用整波成功。其它技术错误、安全余量违规或清理未确认仍停止；不降batch、不重试、不以137或模糊字符串判OOM。最终表独立列实测最快档与5%内较小建议档，单次短测不称统计显著/全局最优，未重复不自动退q1。

按r2较晚complete采样，历史保守占卡10439.34133428149秒、余额3960.6586657185107秒，至少60秒收尾。旧阶段剩余额度明确撤销隔离，统一用于缺项；同一次cost/complete采样差0.216899941675秒不相加。逐项最近同单元实测q墙钟外推，77项低/中/高情景约1759.13/3973.16/6729.74秒（不是置信区间；并发争用/OOM/启动/身份哈希开销未知），中间情景已逼近余额，不能保证补齐。按波超时及清理准入，预算不足正常列未覆盖；本轮无新增GPU成本。

定向CPU测试与完整采用、绑定、SHA及保护结果见新scope REPORT和preparation-receipt；只测新增复用/局部OOM/预算逻辑，不重新运行模型、GPU或既有r4全回归。正式comparison-plan、216任务/343绑定/16200run-epochs/6667200updates及训练字段保持closure字节。本轮不创建approved=true、运行attempt或正式AUTH；仅为审核后用户一次启动准备命令草案。不stage/commit/push，不代称ChatGPT已审新补测实现。原§5.O.1–4为生产时点历史，不倒改。


## 5.O.6 真实任务组端到端三档对照及4线程补充（2026-11-19，待审）

用户撤换§5.O.5尚未启动的同构缺项路线，保留`M7-q124-coverage-completion-r1`原包与49项校验清单，不再用其启动命令。当前五路径closure不重做；入场HEAD 3e387a9a3b52af4f0ab02763977ac399c475a6f9、index空，仅canonical/M7原未提交两份修改；canonical入场SHA9b5e05f8f056cae65a0f0eb1c1da4951793f76c0693d77e3adf74c8100085359，M7入场SHA194297880797e1f2cda5e15e4aaaae4f3ff67f1925d186cfbce0b83037e84250。先保存改前文件再更新，不reset/stash/覆盖旧证据。

新scope `amd-execution-evidence/m7/M7-real-task-q124-probe-r1`。按当前216实际task固定54个四任务组，18组Urban同模型四H，36组非Urban跨域同模型；AMS/SZH分开，依据旧1线程q1显存与成本离线轻重搭配，q2两对预先确定。精确task ID/顺序/来源/评分与分组表保存在group-table-54.json，比较成员和任务配置在q1四波、q2两波、q4一波完全相同。满覆盖162组级条件、378波、648worker、25×648=16200探针更新，不是新增正式实验或旧162单元。

用户最新明确每worker PyTorch/OMP/MKL=4，覆盖上一指令的1；interop=1，OPENBLAS/NUMBA/NUMEXPR/VECLIB=1，loader=0。已核对第三章v10 training_config.py threads=4及worker实际设置、launcher继承环境；不假称其所有辅助库均显式设置。可见8逻辑CPU、父quota未知，q4最多16配置计算线程，允许超额订阅而不声称16独立核；所有q均保持单worker4线程。正式216配置线程尚不改，后续冻结再同步。旧1线程仅辅助，不充当新主对照。

协议real-task-e2e-25-t4-v1：fresh同seed/数据RNG/完整OneCycle，只5准备+20计时，删旧校准和自适应确认，step公式/辅助loss/clip/必要标量日志保持。整包核验只在controller准入一次且计总成本，worker核当前controller准入和逐slot任务/数据/GO身份；单task原loader及实际import身份检查仍保留。主量是四任务完整端到端T1/T2/T4及S2/S4，并列实际训练块/最慢尾部/CPU和GPU采样；不把短测加速比直接外推正式天数。新主对照直接复用0项。

组q内任一波明确CUDA OOM后拒绝整组该q成功，停止其剩余波，清场/身份/资源恢复通过才继续其它q；原失败、部分更新和成本保留。非OOM继续硬失败。单列待审差异：运行期8GiB由异常改为预警，启动及OOM清场后的空闲要求、外来进程/归属和预算硬门禁保持；批准文件必须显式认可此差异，不会在未审情况下运行。

旧保守累计10439.34133428149秒、余3960.6586657185107秒、最终60秒保留不变；新估算低/中/高约5269.22/7218.71/13365.60秒，均含一次准入情景30秒；4线程与并发争用未知，非统计保证。低情景也超余额；按高情景+清理建议另批9480秒（158分钟），建议累计23880秒，仅建议未授权。完整54组计划已准备，按组高情景+20秒准入，实际累计原14400秒硬线不变；预算不足不开始下一组，不能漏档伪装覆盖。没有为塞进余额删任务、改batch或改线程。

定向CPU验收、源码差异/前后SHA、历史保护、固定环境和完整操作草案以本scope REPORT和preparation-receipt为准。测试只用回调/假时钟及普通CPU子进程环境，不构造真实模型、不查询GPU、不执行optimizer/validation/test或读取checkpoint，不重跑既有r4回归。343正式绑定、216科学字段/16200run-epochs/6667200updates保持，comparison-plan SHA35587af552c39c6d5f5083f17335f426a8c4b6152d53159efa0b87d35e5a1771不变。无approved=true、正式AUTH、run attempt或新GPU成本；本轮不stage/commit/push，待ChatGPT审核及必要预算裁决。


## 5.O.7 双线程真实任务组联合准备（用户最新决定，待审）

用户明确批准增加每worker2线程，与4线程完整同工作量比较；不再询问加入范围，不代表增加预算或批准运行。新scope `amd-execution-evidence/m7/M7-real-task-thread24-q124-probe-r1`；§5.O.6及其未获批9480秒追加建议保留为历史。旧4线程包52文件原字节保护，原计划SHA `3ffc06e49dbb433082da0bbe2c5a49a8a4d45593efaa3a13c8fb3042ed83f52d`、harness SHA `97e02b4559a1287372910c3e41f90a08ef16ee43a7d28679c77ac923cb4cd08e`核对一致。本轮文档改前canonical SHA `05b60f0a768b36f577fb2cf62f5c4eae66867cfe53989b3da7c2691dd5b83910`，M7 SHA `26ffa13224d9598de0e48842a6227fe73cd8120decb95067e76553f9f333ff7a`，已另存before。

同一参数化harness，精确继承54组216真实task与q2配对；每组T2/T4各q1/q2/q4，奇数组T2先、偶数组T4先，同q相邻，条件串行。324条件/756波/1296短worker/32400更新（6480准备+25920计时）。每task六次均原task SHA/batch/seed/train窗口/RNG/full OneCycle/5+20更新，只线程override不同。torch/OMP/MKL=T，interop与辅助池1，loader0；真实环境/torch getter校验，线程贯穿GO/slot/目录/结果/OOM/成本身份，不能跨T混用。正式training.threads不改。T4/q4可配置16线程但可见8逻辑CPU、父quota未知；超额订阅与运行期8GiB预警仍待审，不宣称新实测。

汇总按同q配对R=T4/T2及共同成功组总时间比，再分别列全T2/全T4各组选最快成功q的完整任务集成本；缺组时总时间为null、明确覆盖不完整，胜负数仅辅助，不用均值比选线程。运行结束自动产生coverage与joint-summary；仅候选供ChatGPT资源采用审查，不能自动冻结线程/并发或开216训练。

历史占卡10439.34133428149秒只计一次，现余3960.6586657185107秒，60秒收尾不变。T2低/中/高5558.71/6826.01/14386.44秒，T4 5239.22/7188.71/13335.60秒，共享准入30秒后合计10827.92/14044.72/27752.04秒；均为基于旧1线程证据的情景，不是新实测或置信区间。T2可能较快或较慢；完整追加建议23880秒，累计建议38280秒，仅待裁决。实际代码硬限仍14400秒，组准入覆盖其全部六条件，不先跑完所有q1。任何预算/技术中止保留未覆盖，不称线程选择完成。

增量CPU使用stdlib回调、假时钟及普通CPU环境子进程；覆盖计数/顺序、task与25步一致、线程设置与实际环境、错线程GO/结果、局部OOM、非OOM停止、全组六条件预算和配对/完整覆盖汇总。本次15项增量CPU验收全部通过，最终源码对应日志用时1.291秒；结果、日志、源码对应及保护检查以本scope REPORT/preparation-receipt为准；不导入真实模型/torch、不查询GPU，不重跑不受影响的原15项及r4保护测试。训练step、两块同步、原子发布、进程身份/有界退出/所属清理/数据边界保留AST证据。正式comparison-plan SHA `35587af552c39c6d5f5083f17335f426a8c4b6152d53159efa0b87d35e5a1771`及343绑定不变；无approved=true/正式AUTH/运行attempt，不stage/commit/push。停止于ChatGPT工程审核和具体预算裁决；不代称修订字节已审核。


## 5.O.8 已批准资源合同与最终成本计账修订（待增量工程复审）

用户本次完整授权替代未发送的最小修订：原14400秒追加23880秒，累计38280秒；已用10439.34133428149秒，余额27840.65866571851秒，至少60秒最终收尾。旧T4单方案9480秒不叠加。独占归属核验后的运行期8GiB仅预警/记录、T4/q4可见8逻辑CPU上16线程对照均已批准；启动/清场8GiB及外来进程/归属/nonfinite/其它技术错误/总预算继续硬门禁。不再将资源决定写作待用户裁决；新代码整体工程审核仍Pending。

本轮起点plan SHA `954b304d1f299819f48b9cc89c61f9d4f8e9e4be3355c3f16ecc4ba7df810a05`、harness `aa4571c1a295afc02ba94834c8afdc6be914bde1618eac476a76f046dba3248b`、REPORT `12c1835d185e07c4ee708d7381c8b83a4b6dd0cd64a06f94f70c3136bf9b07d2`一致。已将原包55文件及两份当前文档共57份逐字节保存于本scope revisions/final-r2-before，原T4包及历史运行目录不改。旧plan SHA与旧启动命令作废，新的绝对路径命令仍只能增量工程审核后使用。

新增窄职责resource_accounting.py共享获批资源身份核对、deadline及终端成本校验。资源决定JSON只表用户批准，不是overall工程批准或正式AUTH；未来resource-review须精确绑定plan、harness、accounting、资源决定SHA及38280秒。运行期预警、原子发布、进程归属/退出/清理、线程身份和train边界计算机制保持；正式comparison-plan及343绑定不变，54组/324条件/756波/1296worker/32400更新、奇偶顺序、每task5+20与完整OneCycle均不变。

成功成本在payload封存、系统checksum及result-seal身份检查之后采样，最终complete.json内final_cost为唯一成功成本来源；原cumulative-cost改标非最终执行快照。失败路径保留原异常，计入部分汇总/失败记录耗时，最终final-cost.json绑定原失败；整理错误、退出未确认明确计账不完整，不覆盖原异常或制造成功。最后回执自身发布不递归计时，历史一次计入，不累计wave、不直接加预留、不裁剪真实超限。成功inspect读取新最终口径，不能再用封存前快照。

本轮只运行受修改影响的CPU假时钟/小文件/合成回执及必要普通CPU子进程检查；非零seal和失败整理耗时、新额度/批准身份/截止、原异常保护、低显存预警及硬归属/清场保持的结果记录于本scope cpu-final-r2日志与修订REPORT。原15项及r4证据按未变代码复用，不机械重跑历史模型/GPU验收。无GPU查询、模型/optimizer/validation/test或checkpoint解码；实际新增占卡0秒。预算和资源规则已批准，工程复审后用户一次启动，之后仍仅生成资源采用候选，不自动进入216正式训练。


## 5.P q1/T2正式资源采用与启动准备（2026-11-19，新字节待审）

用户明确结束资源选型，统一q1、torch intra-op/OMP/MKL=2，interop及辅助池1、loader0，各域已批batch/eval_batch不变。前§5.O系列是原时点历史；旧189.48小时候选未采用，本次不是倒改旧q1草案。原子发布五路径closure实际HEAD=tracking=实时origin=3e387a9a3b52af4f0ab02763977ac399c475a6f9、0/0，index空；入口仅canonical/M7 modified，两份改前SHA为0794629967d99cee78b0dd893010cb213445d43e4709de57daeda8de836bfdc6及14b75581e04c21b6d4f689417f001144152e44408dc8b29537193426a016b9c2，保存在新scope before。

r2导入修复经ChatGPT增量审核后用户启动：resource-plan SHA dd4adb2b99b865c700276f3eeb773723b8756fd728e9dd1318262dfdcc605b23；group-results SHA afa59ea9a7b8f342cdfc5ba1e9437ce4334f174f8c905732adc2de29b1e8b5ef；complete SHA 310b37128ed71066b0c14b02af900d8dbff7cb21d6ec590ecd16c4874bd4ceb3。封存完整性只读核验通过：54组216真实task、324条件756波1296worker、32400更新均完成，无OOM/技术失败/预算未覆盖。本次terminal-card-cost-v2为8271.264713955112秒、累计18718.58358510118秒，包含此前r1导入失败7.977536864578724秒一次；原失败、not_admitted、producer、日志和成本不改。独立资源采用记录在M7-q1-t2-resource-adoption-and-formal-preparation-r1；不将探针38280秒预算移植为正式运行截止。

216原task ID和原顺序精确保留，train波次每项一个；全训练/validation→全best冻结→原序test各一次→seal。逐task除training.threads=2和已解决readiness外科学字段零变化；16200最大run-epochs/6667200更新、50/20与200/40保持。resource_frozen=true、execution_authorized=false；本轮新工程审核、精确closure、实际AUTH未完成。已完成探针、生命周期及原子发布修复不再保留机械Pending。外置AUTH绑定未来实际commit，不预填，不通过修改已提交文件回填。

新增窄职责ch4/resources.py及formal_resources.json：启动环境、实际torch getter、q1顺序、batch/资源身份、合法单GPU分配/UUID-minor与启动空闲检查；queue在原-m ch4.queue/cwd工作区的独立进程中调用，train/test同线程入口，记录各phase线程身份。生成器使用T2并绑定采用证据。原worker训练计算、optimizer/scheduler、模型、数据、test claim和首失败停止逻辑不改；正式OOM不局部跳档。源绑定343→349：新增resources.py、formal_resources.json、独立adoption和原探针plan/group-results/complete共6项，不删旧项。资源接线/初始GPU身份查询的代码是新增待审字节；本轮未实际查询GPU。

定向CPU六项通过（7.249秒）：同task科学与预算/q1覆盖、负向资源/线程、train/test真实空载CPU子进程线程getter及包导入、缺少/未审核AUTH、合成GPU分配拒绝、真实supervisor少量合成任务全训练/冻结/test-once/seal及环境传递。不构造真实模型、不调用CUDA、optimizer或真实观测数组，不重跑无关模型与历史探针。旧恢复证据仍仅helper/worker接口。新日志、diff、SHA及closure候选清单以本scope材料为准，不代称新字节已审。

逐task同T2/q1的20步直接证据映射全部216任务，按6667200最大更新外推纯训练约192.995小时；50%/75%/100%更新量只是排期情景，不假定某固定epoch早停。validation训练量10–30%、checkpoint/I/O 5–20%、test全上限训练量1–3%均明确为未实测假设；加一次性初始化/收尾后最大情景约224–295小时，非保证区间或硬截止，不因此补探针。q1/T2是用户选择，不宣称baseline普遍无并发收益或GPU必满载。

启动草案使用固定环境和绝对路径tmux，queue.start仅初始联网准入一次，后台worker不逐task联网；返回前确认owner/runtime及首worker线程身份。未生成可启动正式AUTH，不创建运行attempt。下一步ChatGPT工程审核→精确closure→实际commit绑定及AUTH→轻量preflight/用户一次启动，不另加机械回填审批。

## 6. 216项正式完成后B/D诊断与逐版本开发协议（历史诊断与文档修复记录，当前实现见§7）

用户确认进入第四章模型开发。唯一结果入口为`amd-execution-evidence/m7/M7-q1-t2-resource-adoption-and-formal-preparation-r1/run-formal-r1`。complete SHA `02d4d77a40fbe7992d9a796203744ee84bf7b964c48465b8428499f0fd49430f`，manifest SHA `00dbe13cb395109029dcc011deafd0ea8ad9565d8a92e890fc0ec06a36b85a86`。生产commit为791ab775e808f3ed0c9a93136d26b37774f99fb3，comparison-plan仍为`f27aabb571e8324bb3ae1f8f24b7ef40f13e5ca3d7d79bd049c3e373d54b4abf`；run/config因排序格式化SHA为fe75234ddec3c40038a05fbf7eab79ba3efd5ad4d914e2b40e29afc4d3bff7ce，JSON内容精确相等，不是科学配置漂移。

前一诊断轮核验216 train-result/216 test-result/216 resolved、432收据、216 claims与13477条history；原6388 payload及manifest/checksum覆盖一致，4564文本文件新鲜SHA通过，1824 checkpoint/数组未打开，其二进制SHA仅复用封存及交叉引用，不冒称本轮全二进制重验。432生命周期均确认退出0、216test计账完整，432线程身份符合q1/T2，原序全训练后全test且无worker生命周期重叠。test共12780批/202590窗口呈现，逐任务范围完整无重复；该诊断轮没有新增模型评价或test访问。349执行绑定/169来源快照中，388份去重非二进制来源新鲜SHA通过，83二进制缓存引用不打开。图邻居按允许范围只读geo/sem并核SHA；不解码原始test、prediction/truth或checkpoint。

实际13477 run-epochs、5521911 updates；train-result计时和668470.0578685198秒（185.686127小时），不是GPU忙碌小时。完整子进程/观察区间另见诊断成本表，不把worker累计秒冒充总墙钟。历史探针、技术失败和原结果保持原字节。分析脚本初次把test receipt返回值与新增task/best字段的test-result作同schema比较而失败；另有缓存二进制读取边界保护和成功train生命周期不含失败计账字段的工具schema错误；均核源码后更正分析工具、保留失败日志，不是模型/封存故障，不改生产门禁。

诊断证据在`amd-execution-evidence/m7/M7-spatial-BD-postrun-diagnosis-r1`：REPORT、216全表/名次、六城等权macro、PEMS逐位置、训练曲线、图/数据/来源核验。主模型Urban四H MAE/MSE均1/18；CHARGED等权平均名次2.833/4.333，六城逐项并非全胜；MEL为3/9、SPO为2/8，MAE与MSE分歧保留。PEMS04/08双9/18，相对v10 MSE改善21.41%/20.41%，但距STAEformer高35.20%/41.99%，差距主要在后段位置。best185/190、均到200，最后20轮best validation改善仅0.097902%/0.031372%，不据此自动加epoch。MEL/SPO训练损失下降而验证回升，须与PEMS平台问题分开。单seed，不称统计显著或目标已达成。

当前新增空间统一称B、D：B为一层geo/sem动态attention，固定支持、geo偏移0/1、sem0；D为接收状态/节点embedding条件低秩增量加完整W0路径。仅读写最终target H并共同进入原head/U，不是原生PDFormer/HimNet整体。B/D有明确改造空间，但该诊断无证据裁决必须更换；机制建议与因果未知分别列出。Codex只分析现有B/D，不搜索候选、不选择/引入新模块。若需新B/D，由ChatGPT完成多文献深读比较和最终选择；总新增模块2，不强制一backbone加一增强，可两者同类；嵌入/融合可灵活设计，但须机制依据，不靠普通残差或堆叠参数。U/V及第三章结构/源码/产物保持。

**用户已明确的每版本流程**：只训练本次开发的主模型revision，全9域12task（UrbanH3/6/9/12各P1；六城H1/P1；PEMS04/08 H1/P12），其余17基线按旧来源复用。fresh模型/优化器；原q1/T2、batch、seed2024、Adam/OneCycle/FP32、50/20及200/40、split/指标保持。全12train/validation→全best冻结→12次test各一次→标准化/物理辅助/PEMS位置/成本/来源汇总封存→用户判断。每版独立revision/task/config/attempt，最大900 run-epochs/370400 updates；旧216身份与结果不改、不warm-start、不混checkpoint。test跨版本用于开发反馈/模型选择，累计访问且不称blind test；validation仍选best epoch。没有目标一/二/三或预设数值通过线，Codex只完整报告，结果后停止等待用户及下一结构决定，不自动迭代。

前一诊断轮未运行任何测试、GPU查询、真实模型/optimizer、train/validation/test或缓存拟合，未创建AUTH、运行attempt或开发worktree；只同步canonical/M7，源码/模型/config/正式349绑定保持。当时报告和文档为送审状态，原交付快照保留。未来实际改造仍须按具体方案另审。

**本次诊断审核接受与治理修正**：依据用户转交的ChatGPT审核裁决，接受diagnosis-r1的统计、实现事实和现有B/D可改造性结论，审核对象REPORT SHA为`ebe4a3ad38b018942fc40afb9af886478f132ac38ab74ba4a54ea22f366d1517`。这不代表效果达标、新结构已批准或新版本获执行许可；“有限跨历史关系＋显式多变量状态共同条件化B/D”仅为研究建议，不登记为获批结构。每版12-task流程保持，不能直接据此启动。

本次仅修正canonical §16旧缓存/工程准备的时点表述、§18/§19/§20.2/§24的过期现行状态及本M7前缀数据准备历史范围；原结果入口仍为run-formal-r1，诊断包不是新训练/评价producer。原diagnosis-r1的documents.diff、manifest/交付清单和before均保持原交付快照，不重封；本次新增量及文档SHA单独报告。修后两文档字节待ChatGPT增量审核，不代称已审，不自行closure。未改模型/config/349绑定或任何旧结果/AUTH，未运行统计工具、测试、模型/GPU或新实验，未stage/commit/push。


## 7. histstate-v2固定规格实现与12-task准备（历史送审时点；后续closure和完成见§8）

用户已同意保留现有B/D来源，固定实施有限跨历史关系＋显式多变量状态共同条件化，不再把该明确规格称为待选择建议；具体公式/shape/初始化见canonical §11.1。本轮授权只包括实现、合成CPU验收和准备，不授权真实train/validation/test、AUTH或新增代码closure。新revision=`ch4_v10_bd_histstate_v2`，新scope=`m7-bd-histstate-v2-12-v1`。

前置两文档closure实际为`eddb068464b7364a1025a79ef7688b4413d77b05`，仅提交已审canonical/M7；五份/tmp修复证据原样保全于`M7-spatial-BD-document-state-closure-r1`，源路径保留，closure回执记录映射。原diagnosis-r1的diff、manifest、before及正式216结果均未改写/重封。生产来源仍是791ab775，不把文档commit冒称模型producer。

实现分离为bd_spec（显式域/字段/固定规格）、spatial_v2（共享c与独立偏移bias）、model_v2（原wrapper的两个窄扩展点）。geo=(0,1,2,4)、sem=(0,1)，16个独立可学习偏移bias，offset0无参数。Q/K输入84/75/73，condition输入100/91/89；source状态随节点和历史位置一起gather，receiver状态共同进入Q与D。c维度20/11/9，均值/总体logvar保留原次序；连续值差分、历史日历不差分、首位置boundary=0。全非法消息零增量、非target H不回写、原head/U/norm/denorm单次、时间初始化RNG和Wo零exact合同保持。

v1及纯v10仍走原分派。新配置严格由原生产计划主模型12task作允许的固定变换，保留顺序、科学字段和训练协议；新增明确12项scope与原216项断言并存，不放宽任意数量。原comparison-plan及349绑定不改，新独立计划有自己的依赖闭包。全12train/validation→全12best冻结→12次test各一次→汇总封存；17参照与v1沿旧producer比较，不重跑。每版最大900 run-epochs/370400 updates，q1/T2、原batch、seed2024、EV50/20和PEMS200/40保持。累计test在完成记录标为开发反馈（原第四章216次＋本版实际12次），不是blind test；用户依据全量结果判断，不自动继续版本迭代。

CPU证据：10项新状态/数学参考/参数/初始化/梯度/分派/12task/门禁/冻结claim用例首轮通过（1.198秒）；另补真实监督器的12task合成子进程与封存检查，并定向复验受影响的既有成功/失败路径（3项、12.708秒均通过）；12项scope强化计账声明后定向复验该门禁及既有v1 exact/RNG两项（3项、0.616秒均通过）。共15个不同用例、16次执行，unittest合计14.522秒，零失败；仅为合成CPU成本，不是GPU小时。所有输入均合成；普通浮点使用既有atol=1e-6/rtol=1e-5，专门exact保持，不删断言或加skip。不读取真实checkpoint或原始test/预测truth数组，不运行真实训练或GPU检查。完整实际日志及最终结果见外置实现包，不将合成结果称新版CUDA或生产恢复实测。

资源分析使用graph-statistics、旧主模型T2/q1组结果及resource-adoption的指定SHA。参数增量实际核对5772/2892/2252；E_new=2E_old仅表示gather/logits主项。独立资源评估列旧12任务峰值、正式成功来源及新增激活/反向/临时量情景，最大额外情景约19.472GiB；扣除此情景和8GiB余量后最低历史采样余额约33.418GiB。这不是新版峰值或严格allocator上界。结论：基于既有证据复用与差异评估接受；本轮未重新实测。不新增GPU探针，未来启动仍核验合法分配/当前空闲，真实OOM等停止整队，不自动降batch。

实现证据位于`amd-execution-evidence/m7/M7-BD-histstate-v2-implementation-r1`。未创建正式AUTH或真实运行attempt，未启动GPU、optimizer更新或真实train/validation/test；本开发分支未stage/commit/push。后续仍需ChatGPT实现审核→精确代码closure→实际commit/AUTH绑定→轻量preflight→用户最后启动。原诊断接受和原工程Passed不代称本版已审。


## 8. histstate-v2完整结果、B/D可行性复审与方法沉淀（2026-11-28，北京时间；新增诊断待审）

用户确认本版结果仍不够好。本节记录完整事实与研究边界，不将工程complete等同效果达标，也不批准v3。此前实现及单句canonical修正已获ChatGPT审核，按修后14路径清单closure到`01e6abb04fc937b165298650b9f7d612842b0845`（父`eddb068464b7364a1025a79ef7688b4413d77b05`），外置AUTH绑定后由用户启动。原§7的待审/尚未启动是当时快照，不是现行状态；原实现与文档修正、closure/交接包均不改写。

唯一v2结果producer为`amd-execution-evidence/m7/M7-BD-histstate-v2-implementation-r1/run-v2-r1`；plan SHA=`54ef0cd7299c4c65ce566e61e8bd018533f67e52adb18ab950d488f7614de83d`，complete SHA=`abb37b8fd74e3df6560ddd9cab31511dca3169c331862bca51c3e6641741ce75`，manifest SHA=`8079cd3668b15c235541a776c878da2c13a9e8c67bd148abe38d5066d703a8ed`，checksums SHA=`bd1d1ce1136a5511e802e831db4239fe6aec41f0c8e463613e7d3088afa17070`。12训练、12test、12best冻结、12claim及各12份访问记录，832 epochs/350692 updates；累计test228（216+12），development_feedback_not_blind。原complete scientific_review=Pending不回填。本轮280份v2文本payload重哈希、manifest/checksum引用与文件集合复核；ChatGPT原473全文件SHA核验按适用性复用，不打开checkpoint/预测truth/原始test数组。228条标准化/物理及456条位置CSV均与既有test-result核对，12对科学训练和数据身份一致。

独立19模型池结果：Urban四H v2 MAE/MSE macro rank1.25/1.50，v1=1.75/1.50；H6双退、H9 MAE几乎持平而MSE退，H12双改善。CHARGED v1 macro3.166667/4.50→v2 5.00/7.00；v2逐城AMS4/6、JHB7/5、LOA1/1、MEL7/12、SPO10/12、SZH1/6。LOA双改善；SZH MAE改善4.5328%但MSE退步2.5201%，不能称全面改善。PEMS04/08相对v1 MAE/MSE改善0.9275%/1.7928%和2.2116%/4.4759%，v2均9/19；相对STAEformer仍高19.8327%/32.7730%和18.9133%/35.6339%。P12仍有更大差距，逐位置完整保留；单seed不称显著。

AMS/MEL/SPO最佳validation分别改善0.08996%/1.79432%/1.79208%，test MSE却退步8.88845%/6.31024%/5.87839%；属已验证方向分歧，不能直接写成已证过拟合根因。MEL/SPO后段train/validation分离提供过拟合样迹象，但test使用best而非last。PEMS best185/190、都200轮；末20轮best validation新增改善仅0.126833%/0.006941%，末10轮均0，不自动加epoch。v2 worker累计elapsed71036.203478秒（19.732279小时），v1对应12项57350.398530秒；不同epoch/早停，非GPU小时。首train启动至末test退出可观察跨度71221.354334秒，不冒充含全部准入/封存的总墙钟。

源码确认v2的finite offsets与共享c进入Q/K和D，source状态随节点/历史位置gather；固定支持内attention已动态，rank8仅限制条件增量，W0仍完整。无权重/激活观察，不断言lag稀释、gamma饱和或rank瓶颈已发生。有限历史竞争分工、关系与接收响应条件分工、预测位置响应是本轮有限研究候选，不是v3已批准规格；现有B/D仍有研究价值，但组合收益/退步不能拆成独立因果，是否继续由ChatGPT审核及用户决定。若现有机制无法合理解除主要限制，返回ChatGPT做多文献深读比较并选恰好两个新嵌入模块；Codex不选模块、不搜索论文、不实现下一版。

通用方法正式写入canonical §10.1：身份/访问与完整性→分域双指标/等权macro/PEMS位置→训练曲线与val-test分歧→代码/shape/数据图/U-V溯源→事实/推导/假设/未知分层→现有B/D可行性或转回ChatGPT→精确下一步指令→获批版本完整12-task开发test反馈→用户评价与停止。原q1/T2、batch/seed/Adam/OneCycle/FP32/50-20/200-40及12-task流程不变；17参照复用，不新增seed/HPO/消融，不设目标一二三或自动数值达标线，不改第三章U/V。

本轮证据：`amd-execution-evidence/m7/M7-BD-histstate-v2-postrun-diagnosis-r1`。入口旧PEMS位置表SHA有单字符抄录差异，经用户确认以`a69b7f76aa453bdfa2942b62e2e32b5bb29c594be5d81ff522743941cd3d5ffa`继续，原manifest/checksums一致。统计脚本首轮误把test receipt返回对象与另加task/best字段的结果文件要求全等，按worker既定schema纠正并分别核验身份，失败脚本/日志保留；不是模型或封存故障。修后全部统计断言通过，无GPU、模型、训练/评价或测试套件执行，无AUTH/attempt/worktree/stage/commit/push。原源码、固定计划及356绑定、comparison-plan、资源、AUTH、旧216/v2结果包保持。报告及本次文档新增字节仍待ChatGPT审核。

### 8.1 既存优化轨迹与三个候选的数学补审（2026-11-28，北京时间；新增字节待审）

本轮只处理已授权的日志/源码/代数与文档补审。原diagnosis-r1的报告、CAUSE-MATRIX、manifest及before保持交付快照，新证据置`amd-execution-evidence/m7/M7-BD-histstate-v2-postrun-supplement-r1`；不是新的训练/test producer。复用原结果、访问、best/claim、协议及完整封存核验，不重算228条结果或456条位置表。

12对既存optimizer日志合计v1 364158、v2 350692条，对应843/832 epochs，1675条逐epoch摘要；共同update前缀lr/beta1精确一致，均与history及原OneCycle总长度的余弦公式一致，已记录范数/lr/beta1/loss均finite。grad_norm是裁剪前全模型L2范数，不是B/D分模块范数或Adam更新量；lr/beta1在optimizer前读取，optimizer及scheduler完成后flush事件。AMS超5为9/43800与7/29784；PEMS04均0/127200、PEMS08均0/133800。全部超5记录均在各自冻结best及之前，之后均0；Urban有有限尖峰，不能据此定位B/D或把后段行为归因于best的test。v2 AMS/JHB在原周期68%/80%正常早停，MEL/SPO在76%/68%停止；不重新归一周期、不认作技术失败，不改epoch/lr/clip/patience。

数学补审纠正原候选的解释力度：候选2的共享线性状态差在softmax中消去receiver常量，新增项成为source偏置，不取消原q_z/k_z的receiver依赖；MLP([z;e;c;m-z])与MLP([z;e;c;m])首层可逆重参数化，新增能力来自消息输入而非减法本身，latent同宽不等于物理同坐标。候选1联合softmax严格分解为同lag邻居softmax及logsumexp lag质量，独立receiver gate才改变能力取舍；固定采样间隔、lag和自由bias下线性时间标签可吸收，不证明跨尺度适配。候选3须区分历史K=12与U控制点3；PEMS K=P=12时满列秩lifting不必压缩，native Flatten_Head另有自由768→12线性输出，U的低秩增量不限制整个head为rank3；最后锚点减少直接位置边，不等于整窗历史信息全丢失。

原示例不能原样当作已论证v3规格；现有B/D仍可研究，但不为凑三方向保留无所称功能的解释，也不据此强制选择替代模块。canonical §10.1补明允许有机制依据的实质改造及原创轻量机制/架构，改造幅度不预设硬限、来源不以顶会/现成模块为必要条件；仍保护U/V、恰好两个新增模块及具体科学方案审批。仅新版本实现或实验指令受方案决定前置限制，已授权诊断/文档修正不受阻；增加优化轨迹、softmax不变性/重参数化/秩审查方法，修正§12旧送审时点。未选rho或A、未选新模块、未实现v3；最多两个未来证据缺口只记录、不运行。新统计脚本首次发现D未收录v1访问日志SHA而停止，改从原producer manifest核对新读取来源后完成，失败脚本/日志保留，不是生产身份漂移。无模型/GPU/optimizer/训练/评价/测试套件、权重或数组读取，无AUTH/attempt/worktree/stage/commit/push；修后字节待ChatGPT一次增量审核。

## 9. msgcond-v3消息条件化实现与独立12-task准备（历史送审快照；实际完成见§10）

用户已同意B保持histstate-v2、D加入本支实际聚合消息。v2诊断/优化日志/数学补审已获接受，两个已审文档closure为98644673ce3b222e82982a9b8a2c2c0765f718dd，父01e6abb04fc937b165298650b9f7d612842b0845；这只是文档closure，不改v2训练producer。核对来源HEAD/tracking/实时origin一致、0/0且clean后建立独立v3工作区；原v2工作区及历史实现/运行/诊断/补审包原字节保持。v2效果仍按用户“不够好”保留。

唯一revision ch4_v10_bd_msgcond_v3，scope m7-bd-msgcond-v3-12-v1，固定规格见canonical §11.2。B的所有投影/gather/mask/联合softmax/message、state和图不变；D两支各自a=condition[0]([z;e;c])+F.linear(m,Wm)，再沿原GELU/Linear/tanh及完整W0和rank8响应。两份零Wm[32,64]在全部v2初始化后注册，共4096参数，无bias、无随机数消耗、无detach；不改成m-z，不添其它机制。v2只提取默认原行为的工厂/condition方法，v3独立薄wrapper及显式分派；时间U/V、head、最终target H与一次norm/denorm保持。

定向CPU共11唯一用例/11实际执行，全部Passed，0失败/0skip，unittest耗时11.249秒；10项新增＋1项原v2稀疏/dense受影响参考。覆盖三profile共同参数/RNG/注册及optimizer收录、Wm零且Wo非零的D/完整输出exact、独立非零公式与自身message、两阶段梯度、P1/P12边界、旧分派、scope/身份/协议负例，以及一次12-task最小合成监督器（24普通CPU子进程，全训练→全best冻结→各test claim一次→封存）。仅合成fixture前向/反传和空载optimizer构造，真实模型输入/optimizer更新/GPU查询/真实checkpoint读取均0；合成完成240仅测试记账，不计真实test访问。失败记录为空是本轮实际结果，不拼接不同版本Passed。

独立计划由固定v2计划SHA 54ef0cd7299c4c65ce566e61e8bd018533f67e52adb18ab950d488f7614de83d逐task允许变换生成，原序12task及科学训练/数据/B/state保持；q1/T2、原batch、900最大run-epochs/370400 updates。依赖闭包363项（原356来源路径按新工作区归属重绑定，新增4个runtime文件、父计划、v3资源评估、v3资源配置共7）；旧356/349绑定和comparison-plan不改。实际test仍228，本版planned12；只有实际执行后才能累计240。17参照及v1/v2来源复用，不重训。

资源复用v2正式12-task成功、原q1/T2采用及历史图/峰值证据。新增FP32权重/梯度/Adam双动量64KiB；两支投影前向4096·B·12·N MAC，激活/反向/临时量情景最大271MiB，不扩大B的邻居/lag主张量。旧峰值仍为真实旧producer，情景不是新版实测或硬上界。结论：基于既有证据复用与差异评估接受；本轮未重新实测。未来启动仍查合法分配/空闲显存，技术故障停止，无追加GPU探针或自动降batch。

持续授权同步：ChatGPT可在既定章节与保护边界内完成机制分析后，将明确结构方案与实现、必要CPU验收和既定12-task准备指令一起给出，不再逐版等额外结构确认；用户可纠正、拒绝或不执行。新模块仍由ChatGPT多文献深读比较和选择，Codex不选型，允许有依据的原创改造、恰好两个新增模块及灵活插点/融合；不扩大训练超参数、seed、任务、额外实验额度、test边界、资源上限、破坏性操作或跨章保护范围。实现审核、精确closure、实际commit/AUTH及用户最后启动仍必须完成；每版交付后停止，等待ChatGPT下一明确方案或用户新指令。

外置证据`amd-execution-evidence/m7/M7-BD-msgcond-v3-implementation-r1`包含源码/文档diff、前后SHA、精确候选清单、资源评估、计划、测试日志和不可启动操作草案。新增实现字节尚未由ChatGPT审核；无正式AUTH/真实attempt、无stage/commit/push、无真实训练/validation/test或CUDA负载。旧§7–8时点不倒改，未实现或承诺v3效果、未关闭M7。


## 10. msgcond-v3完成后审计、完整比较及B/D可行性（2026-11-29历史交付快照；其后已接受并文档closure）

此前§9实现/CPU/计划/启动链已由ChatGPT接受，精确13路径closure及实际producer为`bbcc72dd85164e7ec874da35914e97abe9dc781c`，父`98644673ce3b222e82982a9b8a2c2c0765f718dd`。实际AUTH SHA=`864dba1d9b2f66352deec705c322dcece81aa6fc6de1931d39cb9b7103c4d25b`，计划/config SHA=`1ba756f36158b17848874af8958d89f609628006a9e64462ff66ca2e353a8a9a`。用户启动后结果唯一producer为`M7-BD-msgcond-v3-implementation-r1/run-v3-r1`，complete SHA=`84f1960ba991d389c00f9ee1c61da7f06fc4d1966c650723e2661adafcadee8e`。原送审包和complete科学Pending不回填，不倒改v2 producer或历史负向结果。

本轮仅消费既有文本和源码。12train/12test、12best冻结/claim、844 epochs、364276 updates与波次/生命周期/成本逐项一致；全训练结束后才进入原序test，训练访问中无test。原监督器和24worker的PID/start与命令关联均已退出、会话不存在，无所属running/staging/failure或重复任务。实际累计test从228至240，development_feedback_not_blind。生产473文件checksum成功声明复用；本轮逐份验证实际读文本SHA，192个二进制仅stat和封存引用，不打开/反序列化/重哈希。不是新增test评价或全包重新校验。

共同池为17固定参照＋v1/v2/v3＝20模型，240整体、480位置，所有rank重新计算，同值并列最小名次；既有标量SAE/SSE/count及位置合计核验通过。v3相对v2为AMS/SPO/PEMS04三项双改善、Urban四H/JHB/LOA/MEL/PEMS08八项双退、SZH MAE退/MSE改善。Urban macro rank2.75/2.75，v2为1.25/1.50；CHARGED v3为5.50/8.00，v2为5.333333/7.50、v1为3.50/4.666667，池变化引起旧rank变化不等于旧指标改变。v3六城等权MAE/MSE为0.05266291192/0.09299959003，MAE较v2改善而MSE略退；MEL MAE/MSE排名8/15，SPO8/11，双指标分歧不得省略。

PEMS04整体9/20，相对v2改善0.4247%/0.7219%，PEMS08整体10/20，相对v2退0.03765%/0.30959%；两域相对v1仍双改善且明显优于纯时间v10，但相对STAEformer仍高19.3238%/31.8144%及18.9580%/36.0538%。PEMS04长位置略改善，08 P1–P5双改善、P6–7分歧、P8–12双退；P12相对STAEformer仍高34.16%/57.13%与32.12%/58.59%。完整结果与物理辅助独立表保留，不将单seed称显著；用户尚未评价v3效果，v2不满意不扩张为v3裁决。

v3全部364276条optimizer事件finite，lr/beta1与原完整OneCycle公式及history相符，旧v1/v2的714850条沿已审摘要复用，未作新的逐点跨版exact声明。没有协议漂移证据。PEMS04/08超clip5均0，best185/173、200cap，末20轮best新增改善0.10165%/0%、末10轮均0；不因cap建议加epoch。Urban最佳验证改善但test退、SPO相反，后段train/validation分离只能标过拟合样迹象，不能直接归因于冻结best的test。worker elapsed合计77020.29242087249秒，首train到末test可观察跨度77224.56303024292秒（不含初始准入/最终封存），均非GPU小时或纯GPU步时。

源码确认v3只给D新增两份消息投影4096参数，B数学/state/最终H/head/U/V结构不变但共同参数仍联合训练。新增receiver与实际m共同条件化能力不等于已证Wm有效抑制或gamma饱和；聚合后不可识别源/lag分布、支持外/窗外信息和缺少显式未来位置条件仍是接口边界。报告仅保留聚合分布输入、显式状态相关lag先验两个有限研究模板，审查softmax常量、重参数化、固定时间标签bias和K/P秩条件，不确定下一版或选模块。若无可信机制依据，返回ChatGPT多文献研究，不能声称现B/D已被证明不可解决。

证据目录`amd-execution-evidence/m7/M7-BD-msgcond-v3-postrun-diagnosis-r1`。主统计首次通过；可选matplotlib绘图因环境缺库失败，保留日志，不安装依赖、不重跑模型，以完整逐epoch CSV/数值报告交付曲线证据，补充报告与身份检查通过。canonical §10.1保留方法并将共同池规则一般化；两文档新增字节及诊断待ChatGPT审核。源码、计划/363绑定、AUTH、旧结果及第三章来源保持；无模型/GPU/optimizer/训练/评价/测试套件、checkpoint/数组读取，无新AUTH/attempt/worktree/模块检索/下一版实现或stage/commit/push。完成后停在审核前，效果由用户判断。


## 11. forecastcond-v4预测条件化与固定消融32-task准备（2026-11-30历史交付；后续已审并完成执行）

本轮先仅提交v3已审两文档，实际closure为0e3ea7c646a588f8cb8a043f4d7ec1ffe2d3b112，父bbcc72dd85164e7ec874da35914e97abe9dc781c；提交内字节与审核SHA一致，三端0/0且clean。外置closure证据`M7-BD-msgcond-v3-diagnosis-document-closure-r1`保留实际回执。由此创建独立v4工作区/分支，原v3工作区不改，文档closure不是新的训练producer。§10原绘图缺库记录保留当时身份，后续经用户允许的独立matplotlib图形证据复用，不修改固定训练环境。

本轮唯一主模型ch4_v10_bd_forecastcond_v4及scope m7-bd-forecastcond-v4-with-v1-ablations-32-v1，精确公式见canonical §11.3。原时间H不写回空间增量；原native head+U形成q，不detach，在标准化目标预测加入delta后原多通道denorm一次。B原始消息接口明确与旧D响应分开；v2/v3默认forward仍原计算。预测条件进入D的32维前激活，P1不注册w_p，P12有规范位置u；Theta[P,12]共享但valid分支独立。标量收缩避免完整[B,P,K,N,64]，旧Wo彻底不注册，不串联两个零投影。时间/公共初始化与RNG保护，新增w_p隔离seed39026，参数相对v3 P1−7988、P12−7792。

仅四块获批消融：v4均匀合法关系、v4去新增预测条件；原v1均匀合法关系、原v1静态W0响应。后两者严格保持v1两维统计、旧offset及H融合，不混v2/v3。未参与forward的Q/K/offset或预测条件/低秩参数保留注册但单列有效参数，不将其算为生效容量。各任务fresh公共初值一致，不读旧checkpoint。

独立32-task从冻结v3和原M7 v1计划逐字段变换：完整v4 12项900epochs/370400updates，四消融各5项400/155500，总2500/992400。原数据、图、协议、seed、batch、q1/T2保持。九组Urban20→AMS→JHB→LOA→MEL→SPO→SZH→PEMS04→PEMS08五项；每组全训练→全best冻结→同序test→技术核验，单队列自动接续，不依test效果选择任务。组路径及全局波号/claim不碰撞；旧全批模式保持。原216项完整v1/17参照仅绑定引用，不计新评价。当前test240，planned32，未来实际全完成才为272，始终development feedback非blind。

定向CPU覆盖小合成三profile/两P、公共初始化/RNG、零输出/关闭exact、H/非target不改与原调用次数、原始B稀疏/dense、safe mask、显式T与收缩forward/gradient、q/u及消融、梯度启动、旧revision分派、精确32科学差异/预算及真实监督器合成子进程的九组冻结/test-once/封存和技术故障停止。普通浮点沿既定1e-6+1e-5尺度容差，exact不放宽。首轮模型9项通过；分组fixture初轮漏before_forward被原计账门禁拒绝，已补齐事件并保留失败日志及复验；不改生命周期门禁。计划首次误取同对象重序列化runtime config的文件SHA而拒绝，修正为父计划已绑定原冻结comparison-plan，历史字节未变。完整链第二次在seal重复claim核验处暴露新scope仍取全批冻结路径的问题；保留断言，将其绑定对应组冻结，并在汇总后再核验组完整性。第三次完整32链通过，旧全批监督器受影响路径亦通过。14个唯一CPU用例共17次执行，14次成功与3次历史失败保留；最终受影响用例均通过，不拼接不同实现Passed。

资源沿用原batch、q1/T2和v3正式12-task成功，评估B未变、P维32/8宽条件激活/反向/优化器及移除Wo，最大临时情景与历史余量在resource-assessment逐域列出。结论：基于既有证据复用与差异评估接受；本轮未重新实测。旧峰值不改称v4实测，参数减少不证明速度/显存更好；无新GPU探针或自动降batch。真实checkpoint、原始观测/test与预测数组未读，真实模型负载未执行。

论文不展示开发版本演进流水账；一张主对比表16外部baseline＋M7纯时间v10＋最终采用模型。Urban消融只展示四H等权macro，保留逐H标量和来源；两套版本消融不混称单因素。已有研究方法及持续结构方案授权不变，不新增seed/HPO/模块搜索，v4机制未证有效。

后续训练组织按用户已明确的持续决定执行：完整主模型与当版实际结构及融合方式对应的明确消融进入同一训练链，暂定消融数据范围为Urban四H与PEMS08；每个数据组训练完成并冻结本组全部best后立即执行该组test，再进入下一组。仅额外追加原v1消融是本次一次性安排，以后不自动追加旧版本消融。后续消融矩阵由ChatGPT随具体结构方案明确，Codex不得自行扩展；各版启动前单列主模型与消融任务数、整批预算和固定顺序。本次已审代码与32-task计划不因这项文档澄清变化。

外置`M7-BD-forecastcond-v4-implementation-r1`保存代码/文档diff、前后SHA、候选清单、32-task计划/实际依赖、资源分析、测试失败/通过证据及不可启动OPERATIONS。新工作区index空、未stage/commit/push，无正式AUTH/真实attempt。初始一次联网、合法GPU及来源检查由未来用户总启动器完成，后台不依持续SSH。停止于ChatGPT实现审核前；后续精确closure→实际commit/AUTH→轻量准备→用户最后启动，不为回填标记递归提交。


## 12. forecastcond-v4整轮完成后审计与同版消融（2026-12-02历史交付快照；其后已接受并文档closure）

**forecastcond-v4当前完成与诊断（2026-12-02，北京时间；本轮新增字节待ChatGPT审核）**：唯一producer为`M7-BD-forecastcond-v4-implementation-r1/run-v4-r1`，实际commit `7702237d043781f535f946cfe642331ba1dde1ca`；计划SHA `e440f52b2765e1da82ef9adaaa05ecb02961c390348c216299b3200756364cdd`，AUTH SHA `9196c9bf865fd17c4d373a710b06213be75660a315d7dc442cb747fa0805f168`，complete SHA `dc5173d8176e6647ec47c30e1a5e6da28ff54294ea0da08e5db965dc008218bd`，manifest SHA `f00c2ddba206a566085e4fecab6f72349912bb9772423191dc07b450bc9687fe`。32训练/32test、32best/claim、九组顺序和访问逐项对账；12 full实绩860epochs/366036updates、v4两消融770/307760、v1两追加788/309704，总2418/983500。worker训练elapsed合计173560.60475499462秒，首worker至末worker可观察跨度173982.52520799637秒，非GPU小时且不含初始准入/最终封存。原监督器及64worker身份均退出、会话不存在，无所属失败/运行/暂存任务；本批新增32、累计272开发test。

983500新optimizer事件finite且与原OneCycle公式/history一致，未重扫旧优化日志；352二进制仅stat并复用生产1071项校验声明，不读权重/原始观测/预测数组。21完整模型252条、20消融、552位置及固定18池独立复算，标量SAE/SSE/count与表对账。v4相对v3为5双改善、6双退、1分歧；Urban等权MAE/MSE为0.4001673388/0.3650064407，21池macro rank2.5/2.5、固定18池1/1。六城macro为0.0513907295/0.0887943518、21池rank4.5/6.833333；JHB/MEL/SPO改善、AMS/LOA/SZH退，MEL MAE第1/MSE第12的弱项保留。PEMS04相对v3双退0.20943%/0.30675%，PEMS08 MAE改善0.02621%而MSE退0.01937%；短位置损失抵消后段小收益，PEMS04后段也退，不能概括预测条件主要改善长位置。

同版PEMS08 uniform相对full：v1双改善1.19257%/2.94246%，v4双改善0.15602%/0.57430%；Urban v4 uniform双退0.57110%/0.77069%，v1为MAE退0.20910%而MSE改善0.33646%，不据此全域uniform或称B无用。v4 no_forecast在PEMS08使误差增加2.94110%/4.19833%、全部位置双退；支持新增条件在当前融合内的价值，不分离q/u，不证明新融合优于旧融合。v3→v4条件、读出与插点组合变化不可拆为已证独立贡献；Theta秩、native head能力和U增量边界按实际接口分析，不把K=P=12认定必然压缩。用户认为PEMS仍不满意、CHARGED部分城市改善，效果由用户裁决；不设置自动通过线或进入v5。独立诊断`M7-BD-forecastcond-v4-postrun-diagnosis-r1`及本轮文档待ChatGPT审核，原complete科学Pending/封存包保持。

本轮canonical §10.1原位替换为“每轮主模型与消融结果分析及下一步指令生成方法”：任务矩阵推导计数、全链/九组核验、完整共同池及固定17参照视图、同版消融独立分析、全任务训练优化/分块成本、信息流数学审查、事实/推导/假设/未知分类、改造与替换决策及持续授权反馈。保留原v2/v3历史应用，不另建方法论或状态副本。主比较一张论文表，Urban消融只展示四H等权，开发版本比较仅内部诊断；一次性v1消融不自动延续。

审计脚本首次整轮执行通过；全部32任务实绩与64receipt/128生命周期、32claim、9组freeze/complete对账，所有test都在所属组全部训练退出及绑定best冻结后发生，组序自动接续且无跨任务重叠。文本消费逐份SHA；历史优化摘要复用，不重扫旧更新日志；未重新哈希/解码真实二进制。后续单文件metadata检查曾误写PEMS08-prefix-r2路径，在打开前FileNotFoundError；正确路径由固定计划取PEMS08-prefix-r1，前述正式审计一直使用计划路径并通过。该工具路径失误保留日志，不误报生产损坏，不修改任何producer。

机制诊断保留空间消息、条件响应研究价值，同时指出关系选择与输出融合值得重新组织；现有证据不证明继续小改最优，也未证明现B/D不可改。v4 full PEMS均无clip>5，末20轮best改善仅0.10916%/0.07968%、末10轮0；不因cap加epoch。六城validation与test方向一致仍不等于D因果；没有城市消融不推广。具体下一结构交ChatGPT决定，Codex不选新B/D、公式、插点或超参数，不建立v5计划/AUTH/attempt，不运行模型/训练/test/资源探针，不读取权重或观测数组，不stage/commit/push。

## 13. lagreadout-v5固定实现与22-task准备（2026-12-02历史送审；其后已审核并完成运行）

任务一仅提交获审两文档，内容SHA未再改动；实际closure `9ba2543e09cfa669f781582fa9b0158547f2a312`，父`7702237d043781f535f946cfe642331ba1dde1ca`，三端一致0/0、index/worktree clean，回执在`M7-BD-forecastcond-v4-postrun-review-closure-r1`。§12诊断与方法论已被ChatGPT接受，原报告、封存数据及科学Pending快照未改；文档closure不替代v4训练producer。

从该closure建立独立v5工作区，固定revision `ch4_v10_bd_lagreadout_v5`、scope `m7-bd-lagreadout-v5-with-ablations-22-v1`。B保留原联合m0算术，再以per-lag mu/logZ和[z;c]/q/u的GELU条件校正lag质量；D保留原响应并增加Omega[2,P,12,64]的p/k专属读出。精确公式、参数shape、局部RNG39027、mask/guard及边界见canonical §11.4；不改原B同lag关系、图/窗/状态或U/V，不新增第三模块。参数增量Urban11392、CHARGED10816、PEMS27648；原w与Omega常量分量冗余如实记录，不把注册数当独立能力维度。

完整12项＋no_lag五项＋shared_readout五项=22fresh，上限1700epochs/681400updates。九组Urban12→六城各1→PEMS04一项→PEMS08三项，逐组全训练/冻结/test-once/核验自动接续；原q1/T2、各域batch、seed2024和统一科学字段不变。5项v4 full缓存（Urban四H、PEMS08）单列第四角，不产生新receipt/claim/test或成本；双关闭与v4有效梯度及短合成Adam等价不保证重训指标逐位相同。当前真实累计272，本版planned22，未完成不得写294。Urban四H等权、PEMS08完整位置，交互用同一误差尺度；不对无四角域作同样归因，不续加v1消融。

CPU唯一13用例，实际48次执行、46通过2失败；最终r4同一字节13/13通过。r1 FP32平方损失梯度超界，r3未归一化同cotangent仍1/4096元素超界（最大1.3532117e-6），不能将前者仅归因于两侧cotangent。最终保留FP32前向/归一化VJP，加FP64未归一化VJP数学核验；生产公式和atol1e-6/rtol1e-5未改。r3 FP32未归一化补强不宣称通过，数值适用边界明确提交ChatGPT审核。失败快照、修正diff、复验及22-task九组合成监督日志完整保留。合成成功22/22与294累计是fixture，不是真实实验；另验Urban组完成后技术失败停止后续，缓存不造claim。无真实模型/观测/预测/权重读取、GPU查询或启动器执行。旧v1/v2/v3/v4/v10分派、公共初值/时间RNG及冻结U/V保护通过；源码绑定381项，旧v4计划373项保持原字节。

资源结合已封存v4正式成功、q1/T2来源与本次lag统计/P维条件、反向/临时量评估，结论“基于既有证据复用与差异评估接受；本轮未重新实测”。不把旧峰值或估计当v5实测，不机械新增探针或改batch；未来启动仍核对合法GPU分配、当前空闲及进程。外置`M7-BD-lagreadout-v5-implementation-r1`含独立计划、缓存来源、参数与科学差异、完整diff/清单、CPU日志、资源评估、AUTH.draft及OPERATIONS。草案commit=null/两批准false，尚不可启动；新工作区index空、未stage/commit/push，无正式AUTH/attempt。等待ChatGPT实现审核，然后精确closure、实际commit/AUTH绑定、用户最后启动。新机制收益未评价，不宣称审核新字节或M7 Closed。现行§10.1方法逐字保持。

### 13.1 Omega FP32原条件恢复、等价修复与修后准备（历史送审快照；其后已通过增量审核）

ChatGPT本轮直读审查接受v5固定公式、任务科学合同、缓存来源、旧版本保护、方法论和执行接线；未授权代码closure或真实训练。§13原实施包48次执行、46通过2失败与各次中间精度检查是历史记录，E全包原字节保持。本轮唯一新证据及后续启动草案目录为`M7-BD-lagreadout-v5-numerical-repair-r1`，不把旧E计划或启动器混入新入口。

恢复原r1 A（分别square().mean()）及r3 B（共同linspace cotangent，不除numel），同fixture/seed/构造顺序/FP32及原atol1e-6/rtol1e-5。逐个m/gamma/Omega/W0/L/R梯度输出shape、超界数、最大差、索引、两侧值和逐元素容差。原A left.weight 2个超界；B w0.weight 1个、left.weight 3个。W0单项重排只解决W0差异，不能冒称A/B已闭合。实际最小修复在Omega路径将两项改为先W0(m)、R(low*gamma)投影再各自与Omega相乘求和，保留原共享w算序和全部B/gamma/q/u/Theta；不合并w/Omega，无自定义backward、FP64生产、hook、缩放、clamp、epsilon、detach或运行时回退。单p内两个向量不堆成完整T[B,P,K,N,64]；no_lag的W0(m0)每支复用一次，shared不做新增投影。

生产修后原A/B全部六组梯度通过，8个持久定向用例通过。两项外置诊断ID跨四阶段共8次，加持久8次，共10唯一ID/16执行、12通过4失败；失败来自修前原路径及W0单项定位，各次真实错误输出保留，5个具名gradient subTest超界不混为5个task。原48次历史不重跑/重记；归一化FP32与FP64只保留补充角色。邻近exact/空支持/有限反向/梯度启动/消融和投影计数通过；未受影响的B公式、初始化/旧分派及22-task合成监督按SHA复用。

R计划由原prepare重新生成，22个task对象与E完全相等，381绑定按实际修后源码与材料路径更新；22fresh＋5缓存、1700epochs/681400updates、九组原序及q1/T2原batch保持。缓存文件与E逐字节相同，真实累计test仍272。资源新增量计入全P两支autograd保存和前向/反向计算，参数/优化器状态增量0，未把单个临时张量当总峰值；资源结论“基于既有证据复用与差异评估接受；本轮未重新实测”。R启动/配置/AUTH草案/输出路径统一，Bash/AST和绑定静态检查通过；commit=null、两批准false，无正式AUTH/attempt、GPU查询或真实负载。仓库只在原14候选内修Omega、测试和两文档，其余10条原字节保持；index空，不stage/commit/push。旧v4工作区/closure及封存包不改，停止在ChatGPT增量审核前。

### 13.2 lagreadout-v5整轮完成后诊断（历史交付快照；其后已接受并完成文档澄清closure）

**当前lagreadout-v5完成后诊断（2026-12-04，北京时间；本轮新增字节待ChatGPT审核）**：实际producer commit为`34c6862b79a86e1e2c9b5660b68e5c806d9af381`，父为v4文档closure `9ba2543e09cfa669f781582fa9b0158547f2a312`。唯一结果为`M7-BD-lagreadout-v5-numerical-repair-r1/run-v5-r1`；计划SHA `9803e3a0d9765c3c15672ff3bbbfe12c8fe1aeb98e02ca10fe288e348616312d`，正式AUTH SHA `b96694b8288e946a569f804d6c4604ad93fda00d55f58b6c7c0e72e4818a8a9f`，complete SHA `2c68cf30f1a482def12a39fc6ec25dd88800111aad92f0fe020d2f2e69d60cd0`，manifest SHA `ba10db476f45276903fc08207826e4ce58e37a44f007ab545488ee68f8fc53c8`。原Omega A/B数值阻塞已闭合并获ChatGPT增量审核，14路径closure与实际AUTH已完成；本轮核验本地及实时origin三端一致0/0，入口clean，不将先前代理离线误称训练失败。

22fresh的唯一task ledger为full12、no_lag_correction5、shared_readout5；另5项v4 full缓存第四角无新增训练/test/成本。九组Urban12→AMS/JHB/LOA/MEL/SPO/SZH各1→PEMS04一项→PEMS08三项，组内全部train/validation完成、全best冻结、同序test及下一组顺序均对账。实绩full835epochs/363296updates、no_lag391/154528、shared382/153556，总1608/671380；22train/22test、22best/claim、44receipt、累计272+22=294。监督器及44worker按PID/start确认结束，会话不存在，无所属失败/运行/暂存或STOP。q1/T2、原batch/seed2024/Adam/完整OneCycle/FP32/clip5、EV50-20与PEMS200-40及数据/图/指标/best合同保持。

本轮全部671380优化记录finite，与原OneCycle公式和history一致；381来源中289文本SHA实核、92数值来源仅冻结身份/stat复用；272份运行二进制只核对封存引用与存在/大小，不读取或重哈希。生产781项完整checksum成功声明按原范围复用，不冒称本轮重做。旧v4优化摘要复用，不重扫旧日志；原complete scientific_review=Pending及全部封存包保持。独立诊断`M7-BD-lagreadout-v5-postrun-diagnosis-r1`含REPORT/RESULTS/ABLATION/POSITION/TRAINING/CAUSE-MATRIX、未舍入CSV、读取账、脚本、日志与内部诊断图，不是新的训练或评价producer。

当前固定17参照＋v5为18模型，历史完整版本共同池为22模型；264完整结果、10本轮消融，528完整模型PEMS位置＋24消融位置。标准化与物理辅助分离，并列最小名次。PEMS04/08相对v4 MAE/MSE改善0.16614%/0.43720%、0.43145%/1.36753%，固定18池均9/9；历史22池04为10/9、08为9/9，名次不变不等于误差不变。Urban四H等权MAE/MSE为0.40276721678764427/0.36916769309826764，较v4退；H3双改而H6/H9/H12双退。CHARGED六城等权为0.052057034998190595/0.08942016052376446，较v4退，固定18池平均名次为3.5/5（相对v4的3.0/5.166666666666667，MAE退步、MSE改善）；历史22共同池平均名次为4.666666666666667/6.666666666666667（相对v4的5.166666666666667/7.5，两项改善）。AMS/JHB/LOA/SZH双改、MEL/SPO双退，保留MSE弱项与尺度/名次口径差异；用户对PEMS排名仍不满意，效果由用户裁决，不设自动通过线。

四角E00=v4缓存、E10=shared_readout（仅新lag）、E01=no_lag（仅Omega）、E11=full。Urban两个单项test等权略优E00而组合退；PEMS08组合全部位置双指标最优，单项无稳定双改善。I_E用原误差尺度E11−E10−E01+E00：Urban为+0.0030872324491480474/+0.004820255440044663，PEMS08整体为−0.0011340587184602846/−0.0005763235609995213。PEMS08 I_MAE十二位置均负，I_MSE在P1为+0.000014061275068019685、其余负；full排序最优不等于交互处处同号。单seed、跨时段缓存和联合训练限制保留，不把验证/test分歧或组合效应冒称内部干扰/饱和/抵消的因果实测；CHARGED/PEMS04无完整四角。

训练worker elapsed合计167395.027371726秒；可观察首worker至末test退出跨度167681.80245113373秒，非GPU小时，不含初始准入/最终封存。PEMS04/08同更新数成本较v4增加42.43536%/45.88018%，不能只按参数量称轻量或全部归因Omega数值修复。full末20轮累计best收益仅0.0131982%/0.0560564%、末10为0；PEMS所有本版路径clip>5为0，不因best近cap加epoch。现有B/D相对纯时间仍有收益，但跨域退步与成本不支持默认继续小改；把现有机制实质改造、关系/消息/响应/融合接口重组和替代B/D多文献比较交ChatGPT作结构决定。本轮不选新模块/公式/插点、不建v6计划/AUTH/attempt，不模型计算、不新训练/test、不stage/commit/push；本轮诊断及两文档新增字节仍待审核，M7未Closed。

本轮沿用canonical §10.1，方法正文逐字保持。原v5实现与修复包、A/B及历史48/16次执行账、实际closure回执/AUTH/生产结果、v4缓存与已审诊断包均保持原字节。主审计与补充来源脚本首轮通过，未出现生产身份或技术完整性异常；671380更新日志本轮新增检查，旧优化摘要及二进制封存校验明确复用。内部图覆盖全部22任务训练/validation、PEMS所有位置及Urban等权/PEMS08四角，沿用隔离绘图依赖，不修改训练环境。文档补丁首次因同名历史组织行多匹配而在内存断言停止；改为现行§19完整行精确定位后通过，未写入错误字节，失败日志保留。仅两文档unstaged、index空；不自行closure、不新评价、不进入下一版。

## 14. globalroute-v6实现与准备的原送审记录（历史时点）

以下保留原交付快照与失败记录；其中未提交/无tracking/未启动/待审是当时状态。其后实现审核、代码closure、正式AUTH及运行已完成，现行记录见§14.1。

任务一在v5工作区精确复现两份预审文档SHA：canonical `5c1b569a22aed0ceadaf8b2defb11932201849fa21faadcdc05086482cc64719`、M7 `a898cf2d788c176ec7183fc22f0e3d021e3fc125bdf2ec30d415505afd3a51c5`。仅提交两路径取得实际closure `ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`，父为v5 producer；commit blobs、HEAD/tracking/实时origin一致0/0、worktree/index clean。证据在`M7-BD-lagreadout-v5-postrun-review-closure-r1`；原诊断D及所有历史包保持。v5诊断接受不代表PEMS达标或M7 Closed；原报告平均名次改善的省略口径指历史22池，固定18池MAE退/MSE进已澄清。

从实际closure建立v6工作区，完整revision `ch4_v10_bd_globalroute_v6`、scope `m7-bd-globalroute-v6-with-ablations-27-v1`。B/D固定公式、shape/初始化/能力边界见canonical §11.5；B全节点因子化关系取代旧geo/sem硬支持，D从原stem S/m/c/E_R响应并在时间block之前注入。原head/U/norm/denorm各一次，原flat/Z不变；非target只要求注入瞬间保护，后续FFN2允许变化。无旧lag校正、预测q/u、Theta/Omega或第三模块。全参数fresh联合训练；第三章受保护源码与旧模型默认分派保持。

完整12＋self_only5＋static_response5＋late_injection5=27fresh，2100epochs/836900updates上限；Urban16、六城各1、PEMS04一项、PEMS08四项九组原序train→组内全freeze→各test-once→技术核验，单总启动q1/T2及原科学字段。逐任务除id/revision/ablation/structure.space之外解析对象无差异；不再追加旧v1消融或缓存干预。旧比较只引用，不造新test；实际累计294，计划27，未真实完成不得写321。

唯一CPU用例13，实际执行23次、21通过2失败；最后同一生产字节9模型（含直接原生v10前向/BN补强）＋4监督通过。r1因子化/dense VJP的WV[38,3]超差；r2按k/head矩阵收缩未解决。固定fixture、cotangent、FP32、atol1e-6/rtol1e-5及原错误输出均保留。FP64辅助定位代数一致，WV投影长归约贡献约8.16e-7；将WV按k各算一次后r3原用例通过，r4完整受影响8项通过。注册/科学公式不变，无升精度生产、改门槛或自定义backward。合成27项/27claim/九组封存及Urban完成后故障停止均通过，合成累计321是fixture、不是真实访问；失败成本为合成CPU，真实技术失败成本0，未启动真实负载。

实际参数实例匹配空间总量49352+480ds+32N，B/D分项、相对v5净差与消融生效数见parameters.json。资源包括全12 beta/softmax、历史摘要、value/D、H副本及反向/优化器场景；沿用历史正式成功和余量，最低保守剩余约28073MiB（场景而非峰值保证）。结论“基于既有证据复用与差异评估接受；本轮未重新实测”，不预言加速、不新增GPU查询/探针或更改batch。源绑定389项，旧381和生产计划不改；草案commit=null、review/formal授权false。

外置`M7-BD-globalroute-v6-implementation-r1`包含精确源码/文档diff与候选清单、来源与失败快照、CPU原始日志、科学差异表、27-task计划、资源、AUTH.draft和OPERATIONS。来源只读状态逐份记录：Efficient Attention/D2STGNN官方摘要已读，全文及其它比较论文未新读，不冒称复现或Codex自行选型。canonical §10.1原字节保持；v6新代码及两文档未stage/commit/push、无正式AUTH/真实attempt、不执行真实训练/validation/test或GPU查询。后续由ChatGPT审核新增字节，再精确closure、实际commit/AUTH和用户最后启动；不为回填commit递归改文档。


## 14.1 globalroute-v6整轮完成后审计与诊断（已接受，以下保留原交付时点）

实际代码closure/producer `6f6780b3ca4b4500584873ccb06d0332af954ea8`，父为`ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`；唯一结果`M7-BD-globalroute-v6-implementation-r1/run-v6-r1`。计划SHA `77beb62a2ff7fb0abc57d8eaf68a6a29fadcca5007f6f0964ce33edd41fbb30c`，正式AUTH SHA `4da407e82dcdf9f28e82400edc9a0f15c0814e51c18eab81eaaf96448c22ee87`；complete SHA `59fc7cefc88330568c26b3b1c547dc5b49737f13b5834b827332c22ed7192e47`；从complete机器读取manifest/checksums并核验，原scientific_review=Pending不改。本轮入口HEAD/tracking一致0/0、worktree/index clean；未重复联网，用户报告17890代理不可用，不把离线诊断称为实时远端核验或生产失败。原closure/initial admission及运行身份一致。

**技术实核**：唯一ledger full12+self_only5+static_response5+late_injection5=27fresh，没有缓存或旧版追加；27 train/test、27冻结best、27 claims、54收据、1964 epochs、800661 updates独立对账一致。九组Urban16→AMS→JHB→LOA→MEL→SPO→SZH→PEMS04一项→PEMS08四项，组内全train完成→全best冻结→同序test→技术核验，组间顺序成立。训练期test_accesses为0，实际访问与任务origin/count一致，无重复或越界任务；294+27=321开发test。所属监督器与54 workers按PID/start核对原实例结束，所属tmux不存在，无STOP/failure/running/staging或额外v6 attempt，不影响无关进程。

389来源绑定按类型核验：297文本SHA，92数值来源只按冻结身份及存在/原记录大小；生产312份真实二进制只stat，复用complete所声明926文件全包校验，不重哈希/反序列化权重或读取观测/预测数组。实际消费文本逐份记录SHA；旧v5及历史统计沿已审source ledger回到producer，诊断副本不是新评价。27个task除获准模型/结构/消融身份外，科学字段与v5对应冻结任务精确相等；q1/T2/seed/完整OneCycle/FP32/clip/loss/best及数据合同没有漂移。

**主比较**：固定17参照+v6=18池，历史固定17+v1—v6=23池，按未舍入值与并列最小名次重算；276完整模型行、15新消融行，PEMS位置552+36=588。当前27份test-result的SAE/SSE/count及全位置独立复算，与整体/位置CSV及Urban四H等权macro一致；物理辅助单列。Urban各H双改善于v5，macro MAE/MSE 0.39989017309358077/0.3625577559023756，改善0.714319%/1.790497%；固定18池四H均1/1，历史23池平均2.5/1.75。CHARGED macro 0.05219266057775179/0.09225158595303079，较v5退0.260533%/3.166428%；固定18平均名次4.166666666666667/7.166666666666667、历史23为6.833333333333333/10.333333333333334。AMS/JHB/LOA/SPO双退，MEL MAE进/MSE退，SZH双进；MEL/SPO分别贡献MSE macro增量约0.00115304/0.00108244，AMS约0.0000014328，不能用相对退步百分比代替绝对贡献。

PEMS04 MAE/MSE 0.13709073614684358/0.04574747238139609、08为0.11745366231859704/0.033124557328338744；较v5改善5.72134%/9.50603%及6.29026%/10.92984%，两池名次分别7/7与8/8。较纯时间改善17.8623%/30.7556%及18.3100%/32.9883%，较STAEformer仍高12.5452%/19.1269%及10.9652%/19.5493%；04前一名PDFormer差2.48269%/3.23847%，08前一名MegaCRN差2.54268%/1.98004%。全12位置均较v5双改善、也均仍劣于STAEformer，后段差距缩小但仍大于短位置。用户仍不满意PEMS效果，不设置自动达标线。

**三个同版干预**：ΔE=100*(消融/full−1)，正值更差；Urban只展示四H等权MAE/MSE，self/static/late分别+0.108261%/+0.262025%、+0.423046%/+0.821885%、+0.187087%/−0.009315%。PEMS08分别+15.417145%/+29.720576%、+0.907784%/+1.583158%、−0.203197%/−0.882175%。self_only保留本地WV/D/ER，绕过显式跨节点路径但不删除全部注册B或原BN统计影响；12位置双退，后段差距更大；它仍优于纯时间，支持本地适配也贡献收益。static只去条件低秩通路，保留B/W0/Wo；PEMS08 MSE每位置变差，MAE短P1—P3略优、P4—P12更差，不能分离S/m/c/ER责任。late仍从stem计算增量，各自fresh联合训练；PEMS08 P1—P2双差、P3—P4 MAE差/MSE优、P5—P12双优，整体略优full，Urban指标分歧；前置注入未显示稳定优势。没有组合关闭角，不套v5四角公式或声称分离三者交互；城市及PEMS04未做这些消融，不能外推已验证因果。

**训练/优化/成本**：800661条optimizer_completed全finite，实际lr/beta1逐点等于冻结OneCycle公式并与history一致；clip>5为1511次，PEMS五任务均0；只代表裁剪前全模型L2范数。旧优化日志不重扫，复用已审摘要，不称逐点新旧exact。完整27任务history及按epoch/截至best/之后优化摘要均保存。full04/08 best190/191，末20轮新增best收益0.00868917%/0.02315779%，末10轮0/0.000267686%；不因近cap加epoch。Urban static最佳validation好于full而test差，不能确证过拟合；CHARGED除SZH外最佳validation较v5差，MEL仍有MAE/MSE分歧。

full/self/static/late实际epochs 816/381/391/376、updates 350446/153438/154528/142249、worker elapsed秒41917.52271935064/15870.017055555247/16501.854215162806/16273.366199516691；全批90562.76018958539秒，无失败训练成本。首train到末test观察跨度90849.56993460655秒，不含initial admission/最终封存，不等于GPU小时。PEMS04/08同更新数worker耗时较v5减少68.7392%/69.5841%；固定设备/环境/q1/T2/batch一致，跨时段含validation/IO等，不是纯模型benchmark。PEMS08 late早停181轮、121089 updates，其总成本降低不能当单步更快；秒/update略高于full。未以v5全22对v6全27作加速比较。

**机制判断与交付**：显式通信和条件响应有保留价值，前置插点优势未兑现为稳定结果。v5→v6同时改变支持、信息组织、D与融合，不能拆成独立贡献。优先将有效通路的接口重组及替代路线比较交ChatGPT，不默认小幅叠加，也不要求先证明现结构毫无潜力。rank≤16只是结构上界；路由塌缩、gamma饱和、Wo幅度、空间增量抵消、异常样本与城市责任均缺内部观测，未读取权重/激活/数组，不自行补实验或选择v7。

外置`/public/home/yueweiting/大论文/amd-execution-evidence/m7/M7-BD-globalroute-v6-postrun-diagnosis-r1`交付六份报告、未舍入CSV、完整逐epoch与优化摘要、27任务训练/validation图及PEMS/消融PNG+SVG、脚本/原日志/来源读取账/manifest/checksums和文档before/diff。只复用既有隔离绘图包，不修改训练环境；图为内部诊断，论文主比较仍一张表，不生成论文版本演进展示。§10.1方法正文原字节保持。原源码/测试/计划/AUTH及生产历史包不改，本轮无stage/commit/push，无新AUTH/attempt/模型负载；两文档和诊断新字节待ChatGPT审核，M7未Closed。

## 15. contextread-v7固定实现与准备（历史送审快照；其后已审核并完成运行）

contextread-v7按ChatGPT持续授权的唯一固定规格完成实现与定向合成CPU/执行准备，新增字节待ChatGPT实现审核；无正式AUTH或真实负载。v6诊断及两文档已获接受，并精确closure为`8d76ace6fb9ac6176b69667e6919b6f59c013732`（父为v6 producer `6f6780b3ca4b4500584873ccb06d0332af954ea8`），三端0/0及clean核验后据此创建`CH4-v10-BD-v7`/`M7-v10-BD-v7`；v7分支尚无tracking。累计真实开发test仍321，效果由用户判断，M7未Closed。

任务一仅提交已有两份获审文档字节，无润色/状态回填；v6实际训练producer不变。closure证据在`M7-BD-globalroute-v6-postrun-review-closure-r1`。新v7工作区从该真实commit继承，原v6保持clean。唯一固定公式见canonical §11.6：B新增零初始化Wc[64,64+ds]，用原ell+dot(Wc[S;c],C)/4分发实际collector内容C；不取log(alpha)、不detach C，不加入ER/预测P轴或新模块。v6 value逐k修复、guard、D和主模型前置注入全部复用，v6叶子未修改。

三域增参5376/4800/4672，各实例核账及注册/生效参数单列。v7公共初始化、顺序、BN及RNG保持；额外Wc构造在独立CPU39029子流，实验seed仍2024。缓存no_context显式原v6路径、Wc梯度None；非零Wo、train/eval、公共梯度/clip及短Adam/OneCycle具名状态与RNG exact验证通过；full零Wc数学退化使用原FP32普通容差，未冒称CUDA逐位重演。

12个唯一CPU用例、28次执行，26通过、2失败/错误；最后8模型＋4监督适用字节均通过。cache首轮对None梯度用torch.equal导致TypeError，第二轮对不同实例的调度器绑定方法作字面比较失败；修正为双方None/张量exact、绑定实现及非callable状态与实际lr/betas exact。fixture、seed、loss/cotangent、断言强度与容差不变，原错误输出和每轮源码快照保留；生产数学未因此改动。资源缓存准备曾按错误resolved wrapper键读取，独立绑定核验脚本曾误认旧清单键名，均为分析工具schema错误，原日志保留，未改producer或包。合成失败停止用例为预定注入CPU故障，不是真实训练失败；真实新增负载/成本/test为0。

22fresh=full12＋static5＋late5，上限1700epochs/681400updates；九组Urban12→六城各1→PEMS04一项→PEMS08三项，组内全train→全best冻结→test-once→技术核验。5项v6full缓存仅Urban四H/PEMS08，保留原producer/任务/SAE/SSE/count/best/claim/receipt，无新claim或调度。科学字段除模型/结构/获批矩阵与身份变化外精确相等，实际442来源绑定，其中350文本SHA、92数值只复用冻结身份及stat，不读取/重哈希数组。当前真实test321，计划22，完成后才343；合成fixture中的343不计真实访问。

资源沿v6正式成功与既有准入，覆盖全K query/score/softmax、C反向依赖、拼接/优化器及原模型激活，最小场景剩余约27099.88MiB，非新版实测峰值/速度。结论“基于既有证据复用与差异评估接受；本轮未重新实测”，q1/T2不变且T2不是两任务并发。官方Efficient Attention、Set Transformer、Agent Attention指定公式已定向读，源码/机制映射明确，不称整网复现或新增选型。

外置`M7-BD-contextread-v7-implementation-r1`保存REPORT、全diff、候选SHA、参数/科学差异、22-task计划与5缓存来源链、CPU逐ID及所有失败/修复快照、资源、AUTH.draft及OPERATIONS和manifest/checksums。§10.1方法正文保持原字节；论文主表仍一张、Urban消融只四H等权展示、历史消融不冒充本版。v7 index空且未commit/push，无正式AUTH/真实attempt/run目录，原包和环境不改。停在ChatGPT实现审核前，之后仍需精确closure、实际commit/AUTH与用户最后启动；不宣称v7效果或M7 Closed。

## 16. contextread-v7整轮完成后诊断与信息/接口审查（历史交付；其后已接受并closure）

以下保留原交付时点。ChatGPT已接受本轮诊断及单句确定性澄清；文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父producer为`7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`；两路径blob、三端0/0和clean已核验，原诊断包不重封。

contextread-v7实现、CPU/计划/缓存等价与资源差异已获审核，14路径代码closure及真实producer为`7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`（父为v6诊断文档closure `8d76ace6fb9ac6176b69667e6919b6f59c013732`）。正式AUTH绑定该commit和原计划，用户启动的22fresh已全部训练/test完成，另5项no_context仅引用v6 full；1562 epochs、666340 updates、22次新test及321→343逐项对账。当前分支已有tracking；本轮入口HEAD/tracking/实时origin一次查询一致0/0、clean。技术文本核验通过，本轮诊断和文档新增字节待ChatGPT审核，效果由用户判断，M7未Closed；不选择或实现v8。

实际producer为`M7-BD-contextread-v7-implementation-r1/run-v7-r1`，commit=`7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。原计划SHA=`ef76b2d450affcbd5a5fd6b159e6acbe0afdbdcfd591753f30532bafadd8c0d3`，正式AUTH SHA=`bb1d19a6fde0ac4b3c41a315f3ff18c0e674978e47b58b2bf328976fb1099273`，complete SHA=`772e263ba2d2daf83f719b57ec80994ce9095fc8293acecf8e1df7b3297d6264`。原封存scientific_review=Pending不翻写。22fresh（full12/static5/late5）及5cached来源分别核对；22train/22test、best/claim/receipt/access和九组train→freeze→test真实顺序一致，无所属运行/失败/额外attempt；1562 epochs、666340 updates、累计343。所有新增optimizer事件finite，原完整周期lr/beta1与history一致，旧优化证据复用。生产781文件全包校验声明复用，本轮只实核消费文本，272运行二进制及缓存best仅存在/大小，不读真实权重/观测/预测数组。

24完整模型×12=288主结果、固定17参照＋v7的18池，PEMS full位置576＋本版消融24=600。未舍入值、并列最小名次、标准化与物理辅助分开。相对v6：Urban四H等权MAE/MSE为0.40208691043289796/0.36625841913797946，综合双退，固定18池四H仍双第一；CHARGED六城为0.05121038377799339/0.09013510272058603，综合双进但MEL MSE、JHB/SZH MAE退，SPO贡献主要净改善。PEMS04/08整体改善0.430883%/0.954537%及0.242043%/0.704569%，两池均双7/双8；对STAEformer P12仍高20.481425%/30.897118%和17.092048%/28.504753%，不把排名不变写成误差不变或效果达标。

同版ΔE=(ablation/full−1)×100%：Urban static −0.497085%/−1.318685%、late −0.092337%/−0.406713%、缓存no_context −0.546334%/−1.010397%；PEMS08 static +1.209964%/+2.078768%、late −0.106171%/−0.047046%、缓存no_context +0.242631%/+0.709568%。不支持全域去D；late仍读stem，未验证post-time读取。额外历史v6 static依据未改父类路径、共同初始化/RNG、已有no_context exact与static验收及任务科学字段相等，作组合代码推导的描述性第四角：E11=v7 full、E10=v7 static、E01=v6 full、E00=v6 static。Urban I双正、PEMS08整体双负但位置符号不同；组合本身未另行实测CPU/CUDA，不称显著或已识别内部责任，不改变原22fresh＋5cached或累计test。

full12/static5/late5实绩为798/391/373 epochs、359232/154528/152580 updates，worker elapsed为44637.47503197566/16983.247264751233/15961.378338485956秒，总77582.10063521285秒；可观察跨度77848.30572533607秒，不是GPU小时。PEMS04/08同更新数较v6 full耗时+3.4361%/+7.2859%，末20轮新增best收益0.02061976%/0.00323650%，末10轮均0；不据cap加epoch，不把成本变化归给单算子。

信息消费实核：Urban x含5项日历；PEMS/CHARGED state无日历。GraphWindows提供history_calendar，但v6/v7 predict仅传x/available；实际绑定STAEformer、D2STGNN、PDFormer adapter/native消费历史TOD/DOW。PEMS冻结builder以2018-01-01/2016-07-01为起点、5分钟零基行轴；metadata边界一致，README支持月份/采样聚合，精确起点是冻结构造定义，不冒充原始逐行时间观测。消费差异不自动等于漂移、泄漏、不公平或性能根因，新增字段消费须登记科学接口变化。

读取源、关系算子与注入分开：full为T(S+Δ(S))，late为T(S)+Δ(S)，两者Δ均读原stem；H=T(S)、H+Δ(H)仅是ChatGPT指定研究接口。原block有H残差，不称BN必然洗掉增量；native head与U并存，不套U控制点限制整个输出。三研究轴为合法历史时间身份、完整时间表示读取、同输入接口的因式路由/直接节点关系；本轮只审softmax常量消去/等价性、shape/mask/梯度、计算与完整反向保存及最小判别逻辑，不选v8公式/rank/top-k/日历编码或实验矩阵。AMS N2449/batch4的直接窗口/逐k/全时空单score FP32为366.0645/4392.7742/52713.2900MiB，尚不含概率/梯度/原时间模型；分块不消除N²计算，未验证FP32 Flash可用。

外置`M7-BD-contextread-v7-postrun-diagnosis-r1`提供完整报告、未舍入表、全部22项训练图、PEMS/同版消融图、信息消费与接口成本、来源SHA及文档diff。绘图首轮默认Python ABI不匹配失败保留，后用历史固定解释器及独立包完成，训练环境不改。现有信息消费和读取源值得分轴比较，不默认继续小改；具体结构及是否替代交ChatGPT。本轮未做新模型计算/test/GPU查询或权重读取；新增诊断与文档待审，效果由用户判断，M7不自动Closed。

## 17. calread-v8固定方案、合成CPU验收与准备（原实现送审快照）

calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。本轮新工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8实现、定向合成CPU验收与22fresh＋5cached准备完成，新字节待ChatGPT实现审核；新分支无tracking，index空、未commit/push，无正式AUTH、真实attempt或模型负载。效果由用户判断，M7未Closed。

v7收口只按预审单句修改canonical，其余已审字节提交；修后canonical SHA bbad9f0e796fb6615ace691bc6c3bd5ebe87beb16124e79dda3d601b353b4b99、M7 SHA 022f4d1102f56b386d22f40964854ae3a8fd21e742b2c65e2459e4c54754211b。R7独立保存修前/PATCH_SPEC/diff/实际命令/closure回执，v7生产producer不改成文档closure。

本次ChatGPT固定两轴：full/no_calendar从完整时间block H读取B摘要/value/Wc及D接收状态；stem_read和双关闭从原stem读取且先delta后block。所有角在block后仅target注入，原norm/stem/block/head/U/denorm各一次。新显式history_calendar仅历史TOD/DOW，24/288槽验证，无future/y；E_tod/E_dow各8维，A_B(g_last)加原history Linear后GELU前，A_D(g_k)加原condition第一Linear后GELU前。日历可与节点/时刻状态非线性交互，不保证收益；Urban原五日历不删，no_calendar只关闭新增通路，PEMS/CHARGED消费合法既有历史字段不等于旧比较不公平。精确规格见canonical §11.7，§10.1获审方法正文逐字节保持。

新增参数在完整v7初始化后隔离CPU39031构造：表Normal(0,.02)、A_B/A_D零；外部RNG、公共参数及顺序不变。Urban/CHARGED+1272、PEMS+3384；27逻辑配置注册/生效参数逐项核算，不把关闭参数计为有效容量。11唯一CPU ID共19次执行：18通过、1失败。首轮训练态零日历exact用例没有对齐两次forward的原dropout RNG；保存原fixture/日志后补同入口RNG及出口一致断言，未变生产、输入/构造/seed/loss/容差。定向复验通过，最终同一候选字节7模型＋4监督11项全通过。双关闭非零Wo的输出/BN/公共梯度/clip/四步Adam-OneCycle/RNG exact，新增calendar参数grad=None；日历开启零投影同源exact、B/D独立公式VJP、合法槽/非法拒绝、mask/节点/读取/旧分派及九组监督覆盖。合成故障停止的预期失败不是生产训练成本；本轮无真实训练/新test/GPU查询。

22fresh=full12/no_calendar5/stem_read5，机械汇总1700epochs/681400updates；九组Urban12→六城各1→PEMS04一项→PEMS08三项，组内全train→冻结→同序test一次→核验接续。缓存5项仅v7 late Urban四H/PEMS08，完整producer/plan/AUTH/manifest/claim/receipt/best标量链与合同核验，不重读best内容、不重test。当前累计343，正常实际完成22后才365；2×2不拆B/D日历作用、CHARGED不做无消融因果归因。科学字段差异只允许模型/结构/接口/矩阵和来源，训练/data其余逐对象相等。

独立计划495实际绑定（403文本SHA、92数值冻结身份/stat），不是照搬旧442。资源计入H/融合及全K反向、日历投影与Adam，额外4倍激活场景最小剩余约26349.06MiB；不称峰值或benchmark。基于既有证据复用与差异评估接受；本轮未重新实测。q1/T2、原batch/精度不变；总启动器/状态/完成/停止操作草案仅shell/AST/身份静态检查，无正式AUTH或run目录。

外置M7-BD-calread-v8-implementation-r1保存实现diff/精确allowlist、参数/科学差异、缓存/资源/来源、CPU全部日志快照及交付manifest。v8源码与两权威文档未stage/commit/push、index空；旧v7工作区clean，第三章/旧叶子/旧包不改。所有新增字节待ChatGPT实现审核，不称效果达标或M7Closed；不自动开始下一版。

## 18. calread-v8生产完成与同版四角诊断（原送审记录；后续接受见§19）

实际producer为 M7-BD-calread-v8-implementation-r1/run-v8-r1，commit `893bbdaf108e93f00a9ac28a8ca4792e7325eacd`，父提交 `4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`。计划/config SHA-256 为 `ce81500d0e6bb966cc06e1119358663576583e7ec50f3f02dfd06eaea3a8fccd`，正式AUTH为 `5bf79cd13a351cf2bb175d70ed819be89c097c2448bc18692978893008e183a7`。22份train与22份test收据、22个claim和九组冻结顺序通过文本对账。共1591 epochs、659019 updates、77919.15 worker秒，5项v7 late缓存零新增成本与访问，343＋22＝365。

full/no_calendar/stem_read分别806/389/396 epochs、352444/153190/153385 updates、43485.70/16974.63/17458.83 worker秒。无技术失败成本，GPU时间无独立观测。

相对v7，PEMS04/08的MAE分别降低2.7954%/4.7796%，MSE降低4.7042%/8.3987%，固定18池双指标分别升至第6/7。两域全部位置双改善，P12仍比该位置最优参照高0.020319/0.011432 MAE。Urban四H等权MAE/MSE改善0.2506%/1.0352%；CHARGED六城等权MAE退步2.7656%、MSE改善0.6866%。SZH双改善、LOA/MEL双退步，AMS/JHB/SPO指标分歧。

同为block后注入时，PEMS08在两种读取源下均受益于新增日历，full去日历使MAE/MSE升4.8268%/8.5016%；关日历时H读取在P10–P12反而提高MAE。Urban开日历时H读取使四H综合MAE略升、MSE下降。不能拆分B/D各自日历贡献，CHARGED和PEMS04无四角。单seed开发反馈仅作条件描述。路线取舍应结合长位置领先差距、六城代价与可区分的接口假设，由ChatGPT决定。

外置 M7-BD-calread-v8-postrun-diagnosis-r1 保存技术核验、未舍入数据与图表。用户仍不满意效果，诊断待ChatGPT审核，M7未Closed。

## 19. slotroute-v9实现与执行准备（待ChatGPT审核）

v8真实producer为893bbdaf108e93f00a9ac28a8ca4792e7325eacd。实际文档closure为cc8ba82ba9070f75a64eae881f66373d0ac7fb13，其父为上述producer；仅两条路径，canonical §20.2执行一次获批句替换，M7提交原送审字节。HEAD/tracking/实时origin一致、0/0、W8 clean。原诊断及失败材料保留。W9分支M7-v10-BD-v9从该文档closure建立。用户仍不满意v8效果。v9方案保持不变，后续结构设计按当轮结果和分析决定；如需文献调研，应扩大新增文献的检索范围，允许实质性重构B/D，见canonical §10.1第9项。

slotroute-v9在v8 full的B内加入逐历史位置来源选择A和路由内中心化时间交互T。完整H读取、历史日历、D与block后target融合沿用v8 full。 规格与公式见canonical §11.8。full12、no_slot_key5、no_route_time5，共22 fresh；双关闭仅引用v8 full的Urban四H和PEMS08五项。九组按Urban12（full四H→no_slot_key四H→no_route_time四H）、AMS、JHB、LOA、MEL、SPO、SZH、PEMS04、PEMS08三项（full→no_slot_key→no_route_time）执行。每组全部train/validation→全组best冻结→同序test-once→技术核验，再进入下一组。每个fresh任务独立初始化；单worker、T2、原batch和统一训练字段保持。 full和每个消融块的上限分别为900/370400与400/155500；整批1700 epochs/681400 updates。此前365开发test，全部22个新test实际完成且无额外访问后才可记387。

新增2752个注册参数，A为1024，T为1728；关闭项无梯度及Adam状态。合成CPU 10个唯一ID，三轮共30例次，首轮9通过1报错，修正后10/10通过；将分发所用上下文写明确并重新绑定计划后，最终候选字节再次10/10通过。测试脚本另有一次解析错误，未执行用例。来源参考VJP首次重复释放共享图，修正图的保留方式，原fixture、cotangent与容差保持。原始日志与三轮快照均在实施包。非零Wo、四步Adam/OneCycle精确缓存准入、独立A/T参考、九组成功与失败停止均有记录。

实施包M7-BD-slotroute-v9-implementation-r1含独立计划、548项依赖（456文本SHA、92冻结身份及stat）、五缓存与原v8文本链、参数/科学字段对照、资源差异、操作和AUTH草案。沿用原q1/T2与batch；4倍反向/workspace静态场景最小余量约25795.52 MiB（SZH），基于既有证据复用与差异评估接受；本轮未重新实测。当前仅合成CPU证据；正式执行仍须实现审核、实际closure与AUTH绑定并由用户启动。本轮未创建正式AUTH、真实attempt或生产队列。
