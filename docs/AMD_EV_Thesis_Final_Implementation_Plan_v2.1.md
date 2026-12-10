---
title: "时间增强与时空预测研究实施方案（执行合同，非已定论文题目）"
author: "面向服务器 Codex 开发的唯一权威实施文档"
date: "2026-08-15"
version: "v2.1-R10（PDFormer更新后空簇回滚与提前终止适配）"
---

# 0. 文档定位

<a id="current-research-contract"></a>
## 当前研究合同：slotroute-v9固定结构、两项消融与缓存控制（实现待审）

研究对象以城市电动汽车充电需求预测为核心。第三章研究时间建模，第四章在完整ModernTCN-U+V v10基础上研究空间信息扩展；CHARGED六城是六个独立EV数据域，PEMS04/08为交通流跨域比较。论文正式名称和效果结论不由工程身份代替。

已完成v1采用完整v10 U/V、G5/R4；空间B/D分别来自PDFormer关系思想与HimNet接收端条件低秩思想，并非两个原生完整模型。用户此前批准有限跨历史关系与显式多变量状态共同条件化的`ch4_v10_bd_histstate_v2`，规格见§11.1；该版实现审核、代码closure、AUTH及12-task训练/test现已完成。最终target H插点、原head/U与第三章U/V结构保持。用户认为v2结果仍不够好；其诊断及优化日志/数学补审已获ChatGPT接受。用户现已同意§11.2唯一msgcond-v3规格：B保持v2，D新增本支实际聚合消息条件化。v3实现与CPU/计划/执行链接受后已完成精确closure、实际AUTH及12-task训练/test。该轮诊断、图形和两文档已获ChatGPT审核。随后§11.3 forecastcond-v4及四个消融块完成实现审核、精确closure与正式AUTH，由用户启动并完成32训练/32test；v4结果诊断及方法论更新已获ChatGPT接受，文档精确closure为`9ba2543e09cfa669f781582fa9b0158547f2a312`。用户本次明确授权§11.4 lagreadout-v5：B条件化lag校正与D的p/k专属读出，22项fresh与5项v4缓存控制；其后数值修复与执行材料已获增量审核，实际producer为`34c6862b79a86e1e2c9b5660b68e5c806d9af381`，22训练/test已完成；其诊断及本次确定性澄清已获接受，文档closure为`ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`。其后由该实际基点建立`CH4-v10-BD-v6`/`M7-v10-BD-v6`，按§11.5完成获审实现、精确代码closure和正式AUTH，由用户启动并完成27项训练/test。实际producer为`6f6780b3ca4b4500584873ccb06d0332af954ea8`；calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。

原v1生产commit为`791ab775e808f3ed0c9a93136d26b37774f99fb3`；文档修复closure为`eddb068464b7364a1025a79ef7688b4413d77b05`。v2在独立工作区`/public/home/yueweiting/大论文/CH4-v10-BD-v2`、分支`M7-v10-BD-v2`完成精确14路径closure，实际producer commit为`01e6abb04fc937b165298650b9f7d612842b0845`。v2诊断/补审两文档closure为`98644673ce3b222e82982a9b8a2c2c0765f718dd`，父节点为上述v2 producer；本轮核验该来源HEAD/tracking/实时origin一致、0/0且clean后，从实际文档closure建立`/public/home/yueweiting/大论文/CH4-v10-BD-v3`、分支`M7-v10-BD-v3`。其后v3精确13路径closure并建立tracking，实际训练producer为`bbcc72dd85164e7ec874da35914e97abe9dc781c`。v3诊断时点只核对本地tracking，未冒称实时远端；本轮精确文档closure实际取得`0e3ea7c646a588f8cb8a043f4d7ec1ffe2d3b112`（父为v3 producer），HEAD/tracking/实时origin一致、0/0、clean后建立`CH4-v10-BD-v4`/`M7-v10-BD-v4`。其后v4精确18路径closure实际取得`7702237d043781f535f946cfe642331ba1dde1ca`，父为上述v3文档closure；此commit是本轮v4生产身份，分支已有tracking。v4诊断入口时仅核对本地HEAD=tracking、0/0且clean，实时origin未成功属于当时事实。本轮两文档closure已实际核验三端一致、0/0和clean，取得`9ba2543e09cfa669f781582fa9b0158547f2a312`（父为v4 producer）；从该实际closure创建`CH4-v10-BD-v5`/`M7-v10-BD-v5`。该新分支建立时尚无tracking；其后14路径closure取得`34c6862b79a86e1e2c9b5660b68e5c806d9af381`（父为`9ba2543e09cfa669f781582fa9b0158547f2a312`）并建立tracking，该轮诊断入口HEAD/tracking/实时origin一致0/0、clean。本次v5文档closure实际取得`ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`（父为v5 producer），两份目标SHA、两路径commit blob及三端0/0/clean核验通过后建立v6；v6随后14路径代码closure取得`6f6780b3ca4b4500584873ccb06d0332af954ea8`并建立tracking，父节点为上述v5文档closure。v6完成后诊断当时仅核验本地HEAD=tracking、0/0且clean，未重新查询实时origin；后续本次两文档closure已实际核验三端0/0及clean，身份见§10。原v2工作区、216/v2结果、AUTH/绑定及历史包不改，文档closure不是v2训练producer。

最新审批取代首版19模型/228项、模型专属训练配方及固定N分段batch/并发规则：PatchSTG退出，18模型×12任务×seed2024=216项。最大16200 run-epochs；UrbanEV/CHARGED cap50、patience20，PEMS cap200、patience40。全部Adam、OneCycle、标准化MSE预测主损失；正式指标仅标准化MSE/MAE，同一strict validation MSE-best。真实零有效，方法固有辅助约束单列。联合资源探针及q1/T2接线工程审核、精确closure、外置AUTH和原216正式执行均已完成；资源选择沿用q1/T2及原batch，不再追加探针。原216项封存结果的诊断统计、实现事实和可改造性结论已获ChatGPT审核接受；诊断接受不代表效果达标或新版本执行许可；v2结构实现授权来自用户后续明确固定规格，不是从诊断接受推定。v2诊断及补审已获接受并完成两文档closure；v3实现已经接受并运行完成；该次完成后诊断已获接受；当前v4实现及执行链已审并完成32任务，技术文本核验通过；该轮诊断与方法论更新已接受并closure；v5的22任务结果诊断与两文档澄清已获ChatGPT接受并closure，当时累计294开发test。globalroute-v6完成27项训练/test、1964 epochs、800661 updates，累计321开发test；其诊断与两文档已获ChatGPT接受，用户仍不满意PEMS效果。calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。

第三章七类采用数据、CURRENT_ADOPTED_RESULTS、真实producer及v9/P1/V3引用链不变；M6暂停新增实验但非正式Closed，Goal1/2 Met、Goal3 Not met、单seed及test参与开发的历史保持。M8负责正文/图表/分析，M9负责终稿/复现/答辩。第四章原216项、v2/v3各12项、v4的32项、v5的22项、v6的27项、v7和v8各22项均已完成，累计365次开发test；v5所复用的5项v4缓存控制不重复计数。v4本批为完整主模型12、同版消融10、仅本次v1追加消融10；用户认为PEMS仍不满意、CHARGED部分城市改善，M7未Closed。第四章不沿用Goal1/2/3、不设预先数值达标线，用户对完整结果作效果判断。

此前各轮工程审核、closure及探针producer保持历史。联合探针`M7-real-task-thread24-q124-probe-r2`已完成，正式资源沿用q1/T2；旧189.48小时候选及撤销草案不改写为采用。原216项唯一producer为`M7-q1-t2-resource-adoption-and-formal-preparation-r1/run-formal-r1`；v2唯一producer为`M7-BD-histstate-v2-implementation-r1/run-v2-r1`。本次`M7-BD-histstate-v2-postrun-diagnosis-r1`只统计整理已有文本结果，不是新训练/评价producer；原实现报告、两轮诊断历史及全部封存包保持原字节。

## 0.H 已完成第三章轮次与旧规划的历史增量（不作为新M7任务许可）

以下历史正文保留原时点事实；其中“不进M7/不创建M7”等是对应旧轮次停止点，不限制现行M7组织范围，也不授权本轮正式负载。

**M6全覆盖采集已完成，离线汇总技术补做成功。** 原`all275-4h-epf5-sixmodels-first-r1`的P15/C24全部成功：39 receipt/39完成波/39 claim、273 payload SHA核验，10973 batch/1257300呈现/4866000元素，无新增训练。第40项O因来源记录已有`inherited`字段而重复关键字构造失败，原failure和474个原attempt文件均保留。用户本轮明确要求“修复并完成原来的流程”；仅修复本地引用标记与上游标记的区分、独立输出目录及已退出PID核验，未改模型/指标/预算或重新推理。此前合成汇总验收替换了来源解析函数而漏掉实际字段组合，缺口与原失败如实保留；新增3个定向CPU用例通过。

离线补做目录`/public/home/yueweiting/大论文/amd-execution-evidence/m6/moderntcn-uv-v10-fullcoverage-reporting-runs/all275-4h-epf5-sixmodels-offline-merge-r1`已生成O回执与`complete.json`：39原真实回执引用＋1新离线回执＝40逻辑任务，39原波＋1离线波＝40；无新model/test claim或GPU AUTH，原first-r1不伪改为无失败完成。`data/`现有54单元来源、6600区域长表、1100宽表、720位置行和五市场六模型JSON；15整组/5部分引用保留真实生产者及上游标记，H6无交无漏合并。全部P缓存按原FP32误差→FP64分批累计重建exact，四H及六模型共同truth/时间/节点/尺度检查通过。仅已有缓存CPU处理，新增模型/权重反序列化/原始test/训练/backward/optimizer/GPU均0；没有选区、排序或最终曲线裁减。修复证据`M6-ModernTCN-UV-v10-fullcoverage-offline-merge-repair-r1`与新数据待ChatGPT复核，不称新修复已由ChatGPT审核或CUDA恢复通过；Goal1/2 Met、Goal3 Not met及单seed/开发test限制不变。修复与文档尚未commit/push，旧许可和封存包未改。

**M6全覆盖采集包审核裁决：工程review Passed，进入精确closure及用户启动交接。** 用户确认ChatGPT通过Desktop Commander实际直读本包13项目路径、161依赖、206外置成员/207校验及文档；8独立CPU用例/8执行通过，合成1构造/3前向/5呈现，真实负载未执行。接受旧四H/NP批次41receipt/29波/24claim、198轮/1163164更新的封存/相关预测缓存/权重metadata核账范围，不升级为完整state/Adam/RNG审计或CUDA恢复。固定39冻结test评估＋O、40串行波、54逻辑单元/6600区域指标；旧15整组及5部分组保留真实来源，新旧均为test，不混validation。q1资源“基于既有证据复用与差异评估接受；本轮未重新实测”，不补探针、不预称新峰值/速度/GPU恢复/科学效果Passed。

此次只采集全量数据，不选区、不按指标增删曲线；逐位置展示组合由用户预先规划和可读性决定，具体名单尚未传入不表示结果驱动选择，也不阻塞数据采集。区域全量表仅内部产物，不要求正文/附录展示；最终区域、曲线与论文叙事后置，不冻结“八次优”配额。Goal1/2 Met、Goal3 Not met、单seed及开发test边界保持，新结果review在执行后进行。沿用[第三章实验说明与数据索引](CH3_Experiments_and_Data_Index.md)；原送审包/Pending字节封存，源配置false/preparation_head不改。实际commit及文档SHA由外置`M6-ModernTCN-UV-v10-fullcoverage-review-closure-r1`绑定；closure成功后另生成正式许可并轻量preflight，真实负载由用户最后启动，Codex不代启。

**M6最新增量：六模型、UrbanEV全275区域四H、五EPF的数据采集已接通，统一待ChatGPT审核，正式负载未启动。** 用户明确批准ModernTCN B_cfg、TimeMixer、TimeXer、AMD、PatchTST、完整默认UV；不新增训练/模型/seed，不按test重选配置或替换主表。独立scope `m6_ch3_fullcoverage_reporting_v10_v1`只计算缺失样本：UrbanEV F4/fold6 L12/P1、H3/6/9/12，目标周2023-02-13至02-19的168小时及原node_order全部275节点；H6五模型原十节点8400条预测按真实producer与完整样本键引用，只补其余265节点，PatchTST及其余H全量计算。EPF PJM/NP/BE/FR/DE各六模型P24，NP/BE/DE原五模型15组完整缓存引用，新补15组。PatchTST按当前MS来源保留UrbanEV e_layers2、EPF e_layers3，不将索引文件名enc2扩展到全部来源。

新39项冻结test评估＋1离线合并、40串行波/q1：P15→C24→O；新增10973 batch、1257300呈现、4866000目标元素，全部为后评估，无训练/backward/optimizer。完成数据覆盖54单元、6600区域指标单元，15整组与5部分组引用不计新增前向。四H各自计算dataset index与target-origin=H，固定node-major/target-time-minor和原eval batch/尾batch；原始test物理读取范围逐job另记。原模型/strict-best/marks/train-only scaler/FP32误差后FP64累计及既定比较容差不变。新scope有独立claim/receipt，旧validation-only权限不放宽，成功不能覆盖；真实checkpoint仅在后续审核授权和用户启动后strict恢复。

本轮不选区域或最终曲线数量，不执行排名/top-k/差距阈值/八次优配额。每H两例、共八图仅为后续呈现意向；原四图保留历史，不锁定新方案。最终区域主图意向为truth＋UV＋ModernTCN＋TimeXer，可选PatchTST/AMD以后确定；五市场十图的最终3/4模型名单同样后置。实现只接受显式H/node_ids/有序模型列表从缓存绘图；缺名单不阻止全数据完成，不按成绩隐藏baseline。内部全量CSV必须保留，论文无需展示全区域表，不写论文叙事或随机总体代表性结论。

旧四H/NP批次已实际完成：41 receipt/29波/24 claim，16fresh实际198轮/1163164更新、24 test实际17218 batch/1480760呈现/3886560元素。此次核对343非checkpoint payload、32权重stat/封存链及所需20份旧预测缓存身份，不反序列化权重，不升级为完整state/Adam/RNG审计或CUDA恢复。用户提供的ChatGPT独立复核记录保留：先转FP64再相减曾差最多1.1819294210013709e-8，按原FP32减法→FP64分批累计复算24项exact；不倒改前一次异序检查。UrbanEV四H平均test默认G5/R4五点内MSE/MAE最低（0.42970876852184436/0.4417005394048928）；NP默认MSE最低0.2623656241180711，G3/R4 MAE略低（0.29216226998993505对默认0.2933803950496397）。不称全局最优或跨seed稳定，不据此换模型；Goal1/2 Met、Goal3 Not met及旧失败/test开发反馈限制不变。

新包入口：`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-full-region-five-market-preparation-r1`；配置`configs/m6_ch3_fullcoverage_v10.json`、161项实际源码依赖。8独立CPU用例/8执行通过：合成1构造/3前向/5呈现，backward/optimizer0；旧缓存离线读取20份另计，真实模型/权重反序列化/原始test/GPU查询0。资源基于既有证据复用与差异评估接受，本轮未重新实测；源码和数据准备不等于新效果或GPU恢复Passed。仅false/null模板，无正式preflight/AUTH/runtime/attempt、无stage/commit/push；新字节待ChatGPT实质审核。下文旧未启动状态均保留各自历史时点。

**M6四H/NP与五模型扩展审核裁决：工程review Passed，进入closure及启动交接。** 用户确认ChatGPT实际直读本scope实现、来源、有限CPU验收及文档：152项依赖、14路径、323外置成员/324校验；12独立用例最终通过，13执行为12成功＋1历史fixture失败，另一次来源检查失败及typed检查/篡改拒绝证据保留。采用UrbanEV四H等权＋NP完整25格，旧H6四点及五中心按原来源引用、无新前向；PJM敏感性仅保留历史。原Goal1/2 Met、Goal3 Not met不变，新训练/test/真实GPU恢复及科学效果未执行。训练q4/评估q1基于既有证据复用与差异评估接受，本轮未重新实测。仅限定接受已核对的历史native_time_mark内嵌指针不参与当前执行；完整protocol、resolved profile、active data_ref及数据stat仍严格绑定，任何新差异仍阻断，不改旧protocol、不称旧SHA匹配或已修复。原送审包和Pending历史封存；本次实际commit/三文档SHA及记录层限定由外置closure回执绑定，不回填本文。本轮只准备正式AUTH/preflight与用户一次启动交接，Codex不代启。

**M6当前修订：UrbanEV四H等权＋NP敏感性及五模型对照，已实现准备、统一待ChatGPT审核。** 用户最新明确决定优先于下文历史H6/PJM主展示方案。新独立scope `m6_ch3_scope_amendment_v10_v1`复用原v10和已审G/R计算，不新增主模型：UrbanEV H3/6/9/12每点四H未舍入等权，NP原MS/fold1/L96/P24单独汇总；五点为G3R4/G5R4/G7R4/G5R2/G5R6，非3×3网格。16fresh训练（H3/H9/H12及NP各四点）＋9引用（H6非默认四点、四H中心、NP中心）覆盖25格；上限320轮/1804640更新。训练仅train/validation，封存strict MSE-best后由独立授权test任务各评估一次；不按test选参数、epoch或seed，不替换主表。

NP/BE/DE逐位置与UrbanEV H6区域对照增加AMD/TimeXer；旧9份逐位置及3份区域缓存直接引用。新增P6、C2与S-test16合计24次test，17218 batches/1480760呈现/3886560元素；训练/validation计算另记。41 jobs、29波固定为P6→C2（q1）→H3/H9/H12/NP四训练波（q4）→S-test16（q1）→离线O。原十节点/2023-02-13至02-19测试周不变，原展示四节点1162/1083/1120/969锁定，不因新增baseline重新排名；四图为真实值＋五模型，十区域全表保留，不称总体随机代表。PJM及旧H6单任务结果保留历史用途，不再代表本轮主敏感性结论。

原test续办complete与封存/缓存身份已按需核对；仅metadata/stat及已保存数组离线复用，未补完整状态或CUDA恢复审计。旧首批导入失败已发生test读取/权重加载，失败成本保留。新实现12独立CPU用例最终通过，13执行＝12成功＋1历史fixture错误；另一次新增通用递归引用检查暴露旧协议历史内嵌SHA，已按实际执行引用、完整封存protocol、resolved profile和数据stat分层校验并保留差异证据，不改旧文件。合成4构造/6前向/10呈现、1次合成state写读，backward/Adam0；真实checkpoint/原始test/真实模型/训练/GPU均0。资源基于既有证据复用与差异评估接受，本轮未重新实测。原Goal1/2 Met、Goal3 Not met、单seed/test开发反馈限制保持。

证据入口：`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-urbanev4h-np-baseline-extension-preparation-r1`；配置`configs/m6_ch3_scope_amendment_v10.json`，152项实际源码绑定。仅false/null模板及操作草案，未执行preflight、未创建正式AUTH/runtime/attempt，无commit/push。新字节不预称ChatGPT已审；审核后再精确closure、实际commit/AUTH/preflight和用户一次启动。下文旧未执行/启动状态均保留其历史时点。

**冻结test报告技术续办已实现；用户明确授权验收后由Codex启动。** 用户本轮答复“完成续办接线、验收并启动”，范围保持原20模型评估＋O，不新增科学任务。此前导入时序修复的3个CPU场景复用；本轮6独立控制/缓存用例最终通过，7次用例执行为6成功＋1测试异常类型写错，另一次定向调用在测试导入前因缩进错误失败，全部日志保留，未放宽保护。已接通原8份S-test真实receipt引用、剩余12模型评估/13波及两来源O汇总；旧99文件/失败/test访问成本保留，新attempt不伪造旧receipt，第一项固定PT-NP-ModernTCN。新配置为`configs/m6_ch3_test_reporting_v10_import_retry1.json`，规划attempt为`test-reporting-v10-import-retry1`；剩余780 batch/99180呈现/2264400元素，零训练/backward/optimizer。新控制验收只用CPU空回调和已存合成缓存，真实权重/模型计算/test/GPU均0；启动后真实评估消费另记。代码依赖142项，原模型/guard/数值政策、固定十节点/测试周/选后四图、Goal1/2 Met和Goal3 Not met不变。续办证据入口`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-test-reporting-import-continuation-r1`；新正式许可入口`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-test-reporting-import-retry1-launch-authorization-r1`，须绑定本次实际提交并通过preflight后启动。此段是提交前时点，实际启动/receipt在外置证据登记；不声称ChatGPT已读本次新实现字节，不在运行中改Git绑定文档。下文局部修复未接通/旧待启动文字保留各自历史时点。

**冻结test报告导入时序局部修复（尚未续跑）。** 首批S-test8已生成有效receipt，3924前向batch/501640呈现/1463960元素；原99个attempt文件核对保持。第9项PT-NP-ModernTCN已读取test10460窗口、恢复权重并加载CUDA，在首次前向前因作者baseline切换utils搜索路径后才导入项目batch_parts而失败，不能记为零test/GPU消费。本轮仅将evaluate.py的batch_parts导入提前至模块级，模型/数学/guard/旧配置及产物不改。独立CPU子进程3场景最终通过：旧序复现拒绝，ModernTCN与TimeMixer的有/无marks路径在utils切换前后输出/状态/BN/RNG exact；新合成模型3构造、12前向/20呈现，真实checkpoint/test/GPU及backward/Adam均0。首轮测试工具取错source.root的3次失败发生于模型构造前，修正为原protocol.sources路径并保留日志，未放宽断言。本轮修复证据位于`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-test-reporting-import-order-repair-r1`。现scope明确拒绝既有attempt且汇总只认同目录20份结果，安全续跑还需8项原结果引用＋剩余12评估/13波及两来源汇总接线，当前未实现或启动；旧AUTH不能消费修后源码。原Goal1/2 Met、Goal3 Not met不变，不自动重测8成功项、不覆盖原失败，不预称新修复字节已获ChatGPT审核。

**M6 v10冻结test报告scope审核裁决：工程review Passed，待用户启动。** 用户确认ChatGPT已通过Remote Desktop Commander实际直读本轮实现、来源、权限、CPU验收及控制逻辑；9独立用例/11执行全通过，工具错误及定向补强记录保留。旧47逻辑任务核账仅覆盖文本、非checkpoint payload及权重metadata，S8实际117轮/369113 updates、旧test0，不升级为完整state/Adam/RNG/CUDA审计。批准20项新test评估＋2中心原test引用，21串行波、q1，600820呈现/4704 batch/3728360元素；不新增训练/backward/optimizer，不重选G/R、seed或checkpoint、不替换主表。137候选→已固定随机10→十区域全表→选后恰4图，四图只作典型/优势展示子集，不称全部UrbanEV随机代表。Goal1/2 Met、Goal3 Not met保持。资源基于既有证据及差异评估接受，本轮未重新实测；真实GPU恢复、新test一致性与结果尚未执行。原E/Pending历史、旧test0许可和所有负向证据封存；本次仅精确closure后另绑定实际commit与正式AUTH/preflight，正式负载由用户启动，未预称新增结果已通过审核。

**M6 v10新增冻结test报告授权：实现及CPU验收完成，新字节统一待审。** 原补充包retry2已有真实complete：47逻辑job＝12继承＋35本次、41逻辑波＝12继承＋29本次，E32/C3/P3/S8/O1；本轮只读核对receipt、非checkpoint payload、history/update和来源。S8实际117轮、369113 updates、原test_calls=0；权重只定位stat及既有checksum，未反序列化，不将此核账称为完整状态审计或CUDA恢复。下文“尚未启动”保留原历史时点，当前完成以该实际产物为准。

用户本轮另行批准scope `m6_ch3_test_reporting_v10_v1`，purpose `posthoc_frozen_test_reporting`：S8原validation MSE-best首次完整test，两个默认中心只引用既有正式test；NP/BE/DE各B_cfg、TimeMixer、完整UV作9项完整test逐位置分析；UrbanEV同三模型作3项固定test周案例，共20模型评估＋1离线汇总，q1串行、零训练。原test=0许可不扩写；本批8首次test＋12新增后评估单独claim/receipt计账，不重选checkpoint、G/R、seed或替换主表。按原loader算术共4704 batch、600820样本呈现、3728360目标元素；其中案例每模型1680、总5040。正式负载留待审核、closure/实际commit/AUTH及用户启动，本轮真实test读取/模型/权重恢复/GPU均0。

案例资格纠正为旧封存train统计的137个节点，前文142为口头计数错误，旧case文件不改。PCG64(2024)无放回随机10节点，按node_order展示为208、330、333、570、969、1083、1113、1120、1162、1173。共同test首个合法周一00:00起168小时、否则最早连续168小时，正式预测前落盘；H6滚动P1不称一次168步预测。十区域全表保留，按四项严格胜数、有效相对改善均值、同单位绝对差额及node_order取4张优势/典型展示，不宣称四张是总体随机代表；零分母NA，不足四个全胜仍取固定排序前四。原105/408 validation图、PJM validation逐位置图及敏感性validation数据保留，不改标test。

新增独立包复用原模型与strict恢复，旧validation-only拒绝test断言不改；仅新正式授权worker可签发匹配原loader的底层读取capability，prepare/preflight不读取test。旧原数据/来源和实际producer保留，UrbanEV源v9→v10 P1链不改名。9独立CPU用例、11执行通过；含一次控制检查增强后的定向复验，无模型复跑、无容差放宽。合成消费1个小模型/3前向/5呈现、1次合成state写读、2次合成CSV loader调用，backward/Adam均0。外置入口为`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-test-reporting-preparation-r1`，提供audit/source/preselection、实现/测试/预算及false/null模板。Goal1/2已审Met、Goal3严格链Not met保持；单seed、test曾参与开发及选后四案例展示偏向均明确，不称新盲测。不进入M7，不commit/push，新实现及文档尚待ChatGPT实质审核。

**GPU可见性环境绑定修正（本轮新字节统一待审，未启动）。** 旧正式preflight确实退出1，原因是原身份采集隐藏GPU，而正式启动器使用`CUDA_VISIBLE_DEVICES=0`，使同一`torch.__config__.show()`从10行增加为14行，仅新增CUDA Runtime 11.8、完整NVCC架构flags、CuDNN 8.7、Magma 2.6.1四行。两文本SHA分别为`b384ae4b0a6c7e141a83e78638b2d557a7f3b843b4d63a9104672e65ee239205`和`8c454fd3f128eca1154bd540123adafcf6b7111ea3a165b5ec433d4baf937a93`；同一torch._C核心SHA为`1277e4be87e0b15987f796117a7422c7a445b4df9213ecf2ddc3de718b0d66fc`，CUDA均未初始化。本轮沿真实启动环境采集一次新身份，另用既有verify作新通过/旧拒绝检查；8项窄范围断言组通过，4项预期拒绝保留，未运行正式preflight。新外置`M6-ModernTCN-UV-v10-ch3-supplement-cuda-visibility-binding-r1/environment/target-visible-gpu0.json` SHA为`b29414000d07ee0fdc570fe3b513b0ebcaf3805473dfc3b642602998ae4ec41d`；除torch_build外所有身份字段及effective_settings/measurement_fields原样保持。项目仅更换retry2配置environment_ref并增补三文档，environment.verify全字段严格比较、启动器可见性、130源码、科学设置均未改。旧target、AUTH-r1及失败日志封存；旧AUTH blocked且拒绝新配置，新模板仍false/null。旧12成功/新35待执行、29新波、Goal1/2 Met、Goal3 Not met、单seed与开发test限制不变；retry2尚不存在，新增模型/权重读取/真实训练/test/GPU负载均0。本轮不commit/push、不生成正式AUTH；审核后另按实际新commit进行closure及正式AUTH-r2/preflight，不能将本轮CPU身份验收称为GPU恢复或性能实测通过。

**2026-11-11审核裁决：环境接线与部分成功续办工程review Passed。** 用户确认ChatGPT已通过Remote Desktop Commander实际直读本包11项目路径、737份外置证据、130项源码及12旧receipt/60payload，限已读范围批准。正式保留旧12项E测量及真实producer/runtime/venv身份；35项、29新波技术续办准备已审，不将不同环境声称为逐位等价。依据相同实际数值库路径/所查SHA、UUID、后端flags、原计时协议与差异评估接受复用，本轮不重复测12项或补GPU探针。原两次技术失败与成本、单seed/开发test限制、Goal1/2 Met和Goal3 Not met保持。修后TimeXer真实权重恢复、剩余GPU性能及S8训练尚未执行；retry2仅准备启动交接，正式负载由用户最后启动。原送审Pending字节封存，实际commit及正式AUTH由外置closure回执另行绑定，不回填本段自身SHA。

**2026-11-11增量：补充包环境修复与部分成功续办，统一待审。** retry1已实际完成UrbanEV的UV/AMD/DLinear/ModernTCN/PatchTST/TimeMixer各b1/b16，共12项E、12波、60份payload；6600调用、56100样本呈现。首TimeXer依赖导入失败，原CPU checkpoint读取已发生，未完成模型构造/迁移CUDA及该项预热/计时；不是用户命令错误或PID修复再次失败。原first-r1真实GPU加载消费、retry1成功数据及失败证据均保留。旧baseline生产venv有reformer-pytorch/einops等额外依赖，原补充脚本却固定amd；本轮将启动及worker解释器统一绑定既有`amd-execution-envs/m5-source-smoke-8sr2d3d_`，未安装/升级包。两环境核心数值库解析到相同路径和所查字节，保留12项数据基于实际计时设置、身份及差异评估；历史全量模块/瞬时频率负载未记录，不冒称GPU重演。

独立环境身份、精确继承索引和两来源解析已接通：原47job/41wave不变，新retry2只规划12项继承＋35项执行/29波，首项TimeXer b1；E剩余11000调用/93500呈现，S8仍最多160轮617120更新、C1008、P3、新test0。原case节点105/408、indices2/54及目标周/SHA保持。最终O按真实producer/runtime/environment和receipt/result SHA合并，不复制旧结果伪造新receipt；状态与complete区分继承和新执行。Goal1/2 Met、Goal3严格链Not met不变，不新增候选或进入M7。

12独立CPU控制用例通过，18次执行均通过；封包工具另保留1次返回码处理失败：git diff --no-index --check对新增文件返回1且诊断为空，工具原误要求0；已按实际差异返回码修正封包判定，不修改实现字节或放宽格式检查。保留首轮CSV句柄ResourceWarning及修正后定向复验、一次执行前静态补丁落点纠正快照。30个来源入口独立import-only子进程（15＋15）全部成功，另有amd依赖比对与目标环境CPU child身份检查；CUDA均未初始化。本轮真实checkpoint/模型构造/forward/backward/Adam/训练/test/GPU查询负载均0，合成JSON/数组图表及空控制流程不计模型前向。原模型、guard、PID解析、readonly/benchmark/sensitivity数学与旧配置原字节保持。E=`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v10-ch3-supplement-environment-repair-r1`；新config及false/null模板仅非执行准备，retry2真实目录未创建。新字节尚待ChatGPT实质审核，无commit/push、正式AUTH或启动；审核后才能closure和用户最后启动。

**PID修复工程审核裁决与retry1启动交接。** 用户确认ChatGPT已通过Remote Desktop Commander实际直读审核：固定3.10平台PID归属、拒绝与证据保存、技术retry1绑定工程review Passed；范围限已读源码/来源及11独立CPU用例最终通过、14执行12成功2历史失败，mtime取证选择修复及原失败保留。CPU验收未运行真实GPU；旧first-r1至少发生一次权重恢复/模型构造/CUDA加载，0预热/计时/训练/test，历史GPU PID列表缺失，仍不能排除当时外部负载。修复只白名单映射后的一个driver PID，未知/额外PID/缺自身仍拒绝，证据先保存，管理检查不进入计时区；修后真实GPU执行尚未验证。原Goal1/2 Met、Goal3严格链Not met不变，原送审E/Pending及旧失败产物封存不改。本次进入精确closure及用户启动交接，新技术attempt `ch3-supplement-v10-retry1`准备就绪、未启动；原47job/41wave、S8/160轮617120更新/test0及固定case-selection保持。规划路径为`/public/home/yueweiting/大论文/amd-execution-evidence/m6/moderntcn-uv-v10-ch3-supplement-runs/ch3-supplement-v10-retry1`，不能称已创建或已有新效果。配置execution_authorized=false及preparation_head保持，正式AUTH仅在closure成功后另绑定实际commit；真实负载由用户最后启动。运行期间不修改绑定工作区，完成后再登记实际结果。

**补充包首次启动技术失败及PID归属修复（待审）。** 原输入消融review Passed、Goal1/2 Met及Goal3严格链Not met不变。补充队列已由用户实际尝试启动，旧`ch3-supplement-v10-first-r1`完成0/47、S完成0/8；首E项已发生至少一次真实权重恢复、模型构造及CUDA加载，在预热/计时前被GPU归属保护拒绝，0预热/计时/训练/新test，显存与耗时未保存不补造，不能称旧尝试GPU消费0。旧runtime/failure/AUTH/config/日志/case-selection及空job目录保持。当前3.10.0-1127.el7.x86_64平台已实证local PID与/proc/self/sched首行p->pid不同；原事故GPU PID列表缺失，不能百分百排除事发外部负载。修复只针对新补充控制代码：同一存活leader的status Pid/Tgid、stat start、namespace和sched原文前后绑定，目标GPU仅白名单一个driver PID，未知/额外PID/缺自身均拒绝，原始管理查询与判定在抛错前落盘；启动前/模型加载前/计时前后有界检查不进入计时区。原模型/guard/benchmark科学算术不改。11独立CPU控制用例最终通过，14执行12成功2失败；两次失败来自测试mtime取证歧义，改为本次唯一新增文件定位并定向复验，原失败保留。仅CPU控制及本机自身/parent-child /proc，真实模型/权重加载/CUDA/真实GPU查询/forward/backward/Adam均0；550次成功计时控制空回调两次共1100次，不是模型前向。新技术attempt仅规划`ch3-supplement-v10-retry1`，47job/41wave及S8/160轮617120更新/test0完全不变，固定沿原case nodes=['105','408']/indices=[2,54]、2023-01-30至02-05目标周；不恢复checkpoint、不增加科学额度或择优重跑。新配置/不可执行模板commit=null、review_approved=false，未创建新runtime/attempt、未正式preflight或启动。修后证据在`M6-ModernTCN-UV-v10-ch3-supplement-gpu-pid-repair-r1`，统一待ChatGPT审核，旧Pending历史不倒改。

**本轮审核裁决与资料入口。** 用户确认ChatGPT已通过服务器直读审核：输入消融保存结果review Passed，16格覆盖完整但Goal3严格链Not met；补充实验包工程review Passed，限当前固定合同、实现、来源桥接、限定CPU验收与控制逻辑。12独立用例最终通过，19执行17成功2失败；原E报告/Pending历史及失败字节不改。旧baseline真实权重恢复、正式GPU执行、性能数字及敏感性效果尚未实测，不预称Passed。q4基于既有证据复用与差异评估接受，本轮未重新实测。

新增[第三章实验说明与数据索引](CH3_Experiments_and_Data_Index.md)，包含已完成实验的方法口径、数据/产物/图表地址及未执行补充实验的独立规划；这是派生资料指南，不替代canonical权威合同或唯一M6。未修改模型/config，不重复模型验收。

**2026-11-10增量：输入消融保存自检及v10第三章补充包统一待审。** 本轮起点HEAD/tracking为`ba9dbf8507cd3296b03637abadaae6f0dcf88f22`、本地0/0；实际远端查询超时，未声称网络端一致。输入消融已实际完成12fresh/3波＋4格批准F4引用；331原文件、276 payload、24份本批best/last各CPU读取一次，保存身份/双checksum/strict-best/patience/Adam/OneCycle/RNG/BN/finite及一次test边界自检通过。原成本154 run-epochs、1143574 updates、12原test；F4新增训练/test为0。不是CUDA恢复或训练重演，本轮结果review待ChatGPT审核。Goal3覆盖16格完成但严格排序**Not met**：四H等权MSE/MAE为F1 `0.43288138365171924/0.44228630852287454`、F2 `0.439043663848661/0.4452082782931685`、F3 `0.4387262288932062/0.4455918944178569`、F4 `0.42970876852184436/0.44170053940489284`；F4均值最佳，但F2/F3均未胜F1。保留旧准备/NE历史时点，不重跑或改变门槛。

用户冻结的补充合同已落实为独立`m6_ch3_supplement_v10`分析包，原v1–v10/guard/作者源不改。S仅UrbanEV F4 fold6 H6及PJM完整UV，G3/R4、G7/R4、G5/R2、G5/R6共8fresh，validation-only、两波q4、最多160轮/617120更新、test0；默认G5/R4直接原v10路径并引用原validation MSE-best，同轮MAE不另选。R上限6保持Urban Kv7的行正交初始化，未采用R8。E为8模型×2任务×batch1/16的32条件，50预热＋5×100计时，q1只读；C为训练统计选两节点、共同validation周、3模型×336窗口=1008呈现；P为PJM三模型各一次完整validation的24位置误差。所有真实负载留待审核后用户一次启动，固定E→C/P→S两波→O，不以效果取消或追加。无正式AUTH/runtime/attempt、无真实preflight。

最新统一第二轮入口筛得63格MS基线及27格模块来源，原producer/strict-best/数据/profile/SHA分列，M任务PatchTST enc2决定未套到MS。历史公共源码15项SHA差异及当前适配桥接单列：63个profile一致、所选marks K均4、29份作者文件校验；不把历史生产SHA写成当前执行SHA。已有主表、模块/输入消融、Urban四H及收敛图已由保存材料导出，S/E/C/P新成绩没有伪造。12个独立合成/控制用例最终通过，19次执行含17成功及2次保留失败（调度器绑定方法比较、worker保存设备身份缺失）；另保留绘图库缺失及元数据工具错误。实际合成20模型构造、30完整前向/60呈现、21 backward、13 Adam、8局部basis调用、4次合成state写/1次读。固定amd环境使用已有Pillow＋同源SVG，不安装框架；无容差放宽或skip。真实checkpoint读取仅获准审计24份，真实模型推理/训练/新test/GPU为0。q4依据既有记录及G7/R6的激活、反向、Adam/workspace差异评估复用，本轮未实测峰值/速度；效率q1是测量公平性而非训练降并发。统一证据在`M6-ModernTCN-UV-v10-ch3-supplement-preparation-r1`，新字节与结果待审，不进入M7、不替换主模型或主表，不称单seed显著稳定。

**当前M6：v10保存结果与同模型输入消融scope均review Passed，精确closure及正式启动交接。** 用户确认ChatGPT已通过Desktop Commander实际直读审核两包：v10已完成10fresh、130轮、37050 updates、10次原test，17引用不计新增成本；20份CPU状态由Codex审计、ChatGPT审核对应证据，不是ChatGPT重跑或CUDA恢复。Goal1 Met（Urban通过、EPF仅NP），Goal2 Met 7/10（MSE NP/BE/DE；MAE NP/BE/FR/DE），PJM双指标与FR MSE未胜B、单seed和开发test限制保留。输入scope工程review Passed，8组用例通过；计数漏记及模板路径修正原件保留，接受30前向/60呈现的控制流补账。

批准同candidate/revision、Urban/MS/fold6的F1/F2/F3各四H完整UV共12fresh，以及v9→v10 P1链的四格F4引用用于Goal3；F4不重训/重test，不授权checkpoint迁移。三波4/4/4、q4，最大240 run-epochs/1782120 updates、未来最多12次正式test；Goal3仍Not evaluated，按完整16格四H双指标未舍入等权F4<F2<F1且F4<F3<F1，不要求F2/F3或逐H排序。资源基于既有证据复用与差异评估接受，本轮未重新实测，不宣称GPU峰值、速度或CUDA恢复通过。17新增审核内容原字节及原v10模型/guard/训练合同不变，仅本次19路径精确closure；配置execution_authorized=false/preparation_head、ER/EI及goals/proof原Pending均保留历史时点。实际提交H_input由外置closure和正式AUTH绑定，不递归回填本文；三端0/0/clean后直接正式AUTH与轻量preflight交接，真实长训练由用户启动，未执行Goal3前不宣布第三章定稿或M7。新closure/AUTH字节不预称ChatGPT已读。

**当前M6：v10完成后保存审计＋同模型Goal3输入消融接线，统一送审（2026-10-29）。** 实际训练提交`ef38340a6fbe7a98cdc73270e4da121cf17ee70f`的10项EPF fresh已完成，四波4/1/4/1；另9格V3和8格v9 P1为批准引用。277原attempt文件/230 payload、46执行依赖、45份V3文本/48份P1文本/9B结果、receipt/claim/seal/registry、history/update/strict-best/patience和一次test边界核验通过。20份本批best/last各CPU读取一次，coef[6,1536,8]、M/knots、Adam活动/步数、OneCycle/LR/beta1、RNG/BN/finite及data/scaler身份通过；无模型构造或真实前向，不是CUDA恢复/训练重演。原成本130 run-epochs、37050 updates、10次原test，17引用新增成本0；末progress RUNNING保留历史快照，owner/末child退出、staging空、无STOP/failure，未保存逐波PID不补造。

完整27格独立复算：**Goal1数值Met，Urban通过、EPF仅NP同市场四比较成立；Goal2数值Met，7/10（MSE NP/BE/DE，MAE NP/BE/FR/DE）；Goal3 Not evaluated。** PJM双指标和FR MSE未胜B_cfg仍保留，不继承v9的BE合格市场，不拼接旧EPF成绩。v9完整成功候选及负向历史不变；单seed、窄幅收益和test用于开发反馈的限制保持。既有模型工程Passed、本轮Codex保存自检Passed、本轮ChatGPT结果review待审与数值Met分列。全量27格CSV/Markdown、各自MSE-best validation/轨迹、B_cfg百分比与整版v9/v10对照见`M6-ModernTCN-UV-v10-postrun-review-r1`。

用户本条明确授权同一v10/revision的Goal3准备：新增窄职责`moderntcn_input_ablation_v10`及独立配置/入口/脚本，实际调用原`moderntcn_dev_v10.adapter/model/spec`，旧v1–v10源码、配置、guard和已接受EOF字节不改。新scope只接受UrbanEV/MS/fold6、完整UV的F1/F2/F3×H3/6/9/12十二项fresh；F4四格只取已批准v9→v10 P1等价链的UV条目，本条明确允许用于Goal3，不迁移checkpoint、不重训/重test F4。schema严格沿`utils/feature_schema.py`，F1/F2/F3/F4 C=6/8/9/11；F1包含日历，F3不是F2扩充。相同H的节点/窗口/target和共同特征train-only预处理不变，除schema决定的C/features/aux/层形状与身份外原协议保持。

独立输入coverage16=12fresh＋4引用，不与模块coverage27混算。三波F1四H→F2四H→F3四H，q4，最大240 run-epochs/1782120 updates，未来最多12次新test，F4新增0；每H每轮7435/7429/7422/7416。Goal3按每指标四H未舍入等权均值F4<F2<F1且F4<F3<F1，不要求F2/F3排序或逐H全胜，缺项整体NE、平局不通过、重复/错F/H/arm/scope拒绝。新namespace/成功键/身份source/config与旧EPF隔离，旧AUTH不可启动新scope；Goal1/2只引用本次结果包。60项实际执行依赖覆盖新控制代码及完整原v10依赖，训练循环去除新增task_scope身份字段后AST与原版一致，三个guard安全边界不变。

8组定向CPU合成用例8次通过、0失败/skip、未放宽容差。覆盖四schema×四H的合成loader窗口/标签/共同特征/scaler exact、三F实际模型短链、F1一次epoch边界接续、test-once/封存、错scope/F/H/knots在live写入前拒绝、F4来源和Goal3完整/缺项/平局、非执行模板先于网络/GPU/模型拒绝。实际5模型构造、30完整forward/60呈现、12backward、12主Adam更新/10优化器构造（含验证shadow）、合成state写12/读6、合成test3；子Adam0。原前向计数钩子漏计及模板继承旧EPF说明/路径两项工具问题保留前件并修复，依据封存routes补账，不为计数重跑。保存审计另20次真实CPU state读取；真实数据模型前向、真实训练、新正式test、GPU查询/负载均0。

原v10已审参数核账复用：F1/F2/F3/F4完整UV总参数119045/141317/152837/176645，包含原unused注册项；每F的U6144/V572/增量6716保持。L/P/D/N与主要U/V计算保持，C更小；仍计basis各degree/载体/反向/BN/Adam/workspace。OOM与数值分别评估：**基于既有证据复用与差异评估接受；本轮未重新实测。** 无新GPU峰值/速度/恢复/probe，不承诺输入越多越好。证据与12任务/三波/policy/F4绑定/资源/不可执行模板/运维草案位于`M6-ModernTCN-UV-v10-input-ablation-preparation-r1`。配置execution_authorized=false、template commit=null/review_approved=false，无正式AUTH/runtime/真实attempt；未执行真实preflight/start/supervise/worker。新scope须首次实质审核，下一轮通过后连续closure→实际commit→正式AUTH/preflight→用户启动；本轮全部unstaged/index空，无commit/push，不宣布Goal3满足/第三章定稿/M7。下方历史时点原样保留。

**当前M6：v10工程review Passed，精确closure与正式启动交接（本轮）。** 用户确认ChatGPT已通过Desktop Commander实际直读审核v10固定实现、完整版本接线、两类等价引用及限定CPU验收，工程review Passed。批准8格v9 Urban P1 U/UV与9格原V3显式引用，保留真实producer/task/commit/profile/data/结果封存SHA，不计本批fresh/test，不授权checkpoint迁移；五EPF U/UV十项必须fresh。12独立用例最终通过，14执行=13成功＋1引用顺序Error，按dataset/H/fold/arm唯一键修复及前置工具故障原样保留，无skip或容差放宽。q4基于既有证据复用与差异评估接受；本轮未重新实测。Urban分项来自批准引用，但整体Goal1/Goal2仍Not evaluated，不能继承旧BE成功；Goal3 NE。固定时距共享/网格/共同训练风险仍存在，不宣称新版速度、GPU峰值、CUDA恢复或长轨迹重演已通过。

本轮仅精确提交已审25路径：23新增文件保持审核字节，两文档仅追加批准裁决；P1原路径、P24 K6/端点M、basis/tanh/1/I、V3、guard和科学合同不变。原E送审包/proof/patch/失败封存，v9合法审计增量、完整成功候选及旧历史时点保留。配置execution_authorized=false与preparation_head保持；实际提交后的H10由外置closure回执及正式AUTH绑定，不递归回填本文commit/SHA。三端一致0/0/clean后直接衔接正式AUTH和轻量元数据preflight，十fresh、17引用、完整27格、四波4/1/4/1、q4、200epochs/57000updates；真实长训练由用户启动。用户保持SSH/17890至匹配H10/AUTH的runtime、首波worker身份和日志正常，随后原本地核验自动推进。后续生成的closure/AUTH不预称ChatGPT已读，下方待审/未启动均保留原时点。

**当前M6：v10预测时距耦合样条读出已实现，定向CPU自检完成，统一待ChatGPT审核（2026-10-27）。** 用户已确认v9保存结果及限定机制review Passed（E9的156成员/157校验、40依赖、45V/9B及701非文档保护文件）；完整v9的18fresh/229轮/750880updates/18原test及Goal1 Met、Goal2 6/10 Not met、Goal3 NE保留。上一轮38次CPU读取/12构造/178前向/18977呈现由Codex执行，不是ChatGPT重跑或CUDA恢复。下方旧待审时点、v8九项异序FP32 Failed及全部历史不倒改。窄幅单seed和test已用于开发的限制不变。

本轮唯一方案由ChatGPT选择：保留v9激活样条、原head、V3及训练协议，仅将多步样条输出改为固定控制点共享。N-HiTS 2201.12886v6 §3式(3)(4)、Appendix G/H固定HTML与许可标识已核读/绑定；只借低维输出插值，不复制作者代码、不引入pooling/backcast/stacks或来源训练法。v9 KAN/KANMixer/TimeKAN来源及风险保留，TiDE更广decoder、BasisFormer学习基/额外loss不采用。跨样本变化较小不证明输出时距平滑，本版是新假设，非已定位过拟合修复；不声称消除共同训练或保证保住BE/六胜格。

实际v10：最终post-block-skip目标H按D-major/N-minor展平，原head一次；tanh、固定G5/degree3/12knots/8basis及1/I复用v9。K=max(1,(P+3)//4)，coef[K,I,8]全零，q=F.linear(flatten_basis,flatten_coef)/I；P>1用固定端点线性M[P,K]得到delta=F.linear(q,M)，只加normalized target后一次denorm。P1直接用v9原SplineTargetReadout和原forward/_block，无M/额外乘法或state键；P而非标签H决定分支。P24为K6，M非负行和1、相邻至多两点、不循环/外推，约束仅样条修正而非完整线性预测。固定M/knots在恢复live写入前检查；结果等价引用不授权v9 checkpoint迁移。

Urban F1–F4 U6144/V572/UV新增6716；EPF U73728/V2076/UV新增75804，U较v9少75%不是总模型少75%。knots48bytes，EPF M576bytes，P1无新M。basis及各degree/反向/native/V/副本/workspace仍纳入；最终basis3/6MiB非总峰值。q4、mandatory_probe=false，基于既有证据复用与差异评估接受；本轮未重新实测。未做GPU峰值/速度/恢复/训练数值probe，不以参数少论科学效果。

12独立用例最终通过，累计14执行（13成功＋1引用位置配对Error）；修复为dataset/H/fold/arm唯一键，不改公式、断言或容差，仅复验引用/配置。另保留工具执行前SyntaxError及来源缺bs4两项0模型失败，用标准库解析、未装框架。P1非零U/UV对v9、V-only非零对V3、同v10原/集中guard均通过输出/state/BN/RNG/梯度/两步Adam与OneCycle专门exact。插值C_eff异序前向最大1.862645149230957e-8、输入梯度7.450580596923828e-8，符合预登记2e-6/2e-5；局部double仅求导参照。新增消费24模型构造、58完整forward/116呈现、44backward、23主Adam/11优化器构造、局部forward1/basis37/autograd100、合成state写读2/2；子Adam及真实checkpoint/真实数据前向/训练/新test/GPU均0。

完整27格准备为10fresh五EPF U/UV＋9原V3引用＋8原v9 Urban U/UV引用，保留原producer/task/commit/revision/config/source/profile/data/scaler/结果及封存SHA。引用不计fresh或test；新EPF不得复用旧BE/挑市场。四波4/1/4/1，q4，200epochs/57000updates；46项实际执行依赖含v9原代码。summary区分两类引用与fresh，空fresh17格不能宣称Goal1/2 Met；v10新EPF未完成前Goal1整体/Goal2 Not evaluated，Goal3 NE，Urban分项引用及未来F4使用须相应审核/阶段合同。原严格Goal1/2、B_cfg、MS/fold6、数据/scaler/seed/训练/选点/test-once保持。

证据统一在`amd-execution-evidence/m6/M6-ModernTCN-UV-v10-horizon-coupled-spline-implementation-r1`，详细公式、引用和自检见唯一M6新增小节。配置execution_authorized=false，模板commit=null/review_approved=false/resume=false；未执行preflight/start/supervise/worker，未创建AUTH/runtime/attempt。仅两权威文档增量及必要v10新文件，全部unstaged/index空，无commit/push。停止实际实现和非执行材料统一送审，未声称ChatGPT已读取本轮新字节。

**当前M6：v9保存审计与限定样条读出诊断统一送审（2026-10-27）**。18fresh新U/UV、6波完成，另9V3等价引用；原229 run-epochs/750880 updates/18次test声明独立复算。493原attempt文件、414 payload双checksum、36份best/last CPU状态自检通过，40执行依赖、45V文本引用及9B结果匹配；coef/固定knots/target、strict-best/patience、Adam/scheduler/RNG/BN及data/scaler/test角色一致。原owner/末child退出，staging空，无STOP/failure；末波RUNNING保留为快照，未保存逐波PID和中间状态不补造。既有工程review Passed沿用；本轮Codex保存自检Passed，ChatGPT新结果/机制review待审，不是CUDA恢复或训练重演。下方未启动/待审均保留历史时点。

完整27格下**Goal1数值Met**：Urban四H等权U=0.4948510457679009/0.4619947012157113，V3=0.4318767256921122/0.4428699701890627，UV=0.4297087685218443/0.4417005394048928；双指标UV均胜两臂，EPF仅BE四比较成立。UV对V test改善0.501985%/0.264057%，validation改善0.313496%/0.191738%；不能沿用组合普遍弱于两臂叙事。H3/H6仍有代价，H9/H12贡献均值收益；保持四H等权、单seed窄幅/开发test非盲测限制，不称显著稳定。Goal2为6/10 Not met：MSE PJM/BE/FR，MAE PJM/BE/DE；四缺口DE MSE+0.428599%、NP MAE+0.598264%、FR MAE+1.430210%、NP MSE+2.888463%，DE MAE原优势仅0.196618%。Goal3未评价。保留完整v9，不跨版拼市场或回写成功，差一格不放宽门槛/换seed/重跑。

本轮新证据：固定eval权重p0=y0*sigma+mu、p=(y0+delta)*sigma+mu；小样本直接offU的H/head及重建exact，其余从缓存得d=p−p0，独立V比较另保留s=p0−pV及交互项。H9/H12样本即时样条在validation有益，但H9的p0较V弱、H12的p0已较V强，不是统一单一机制。NP/DE/FR UV各一次完整validation（各5219窗口），即时样条ΔMSE/ΔMAE分别−0.000198183/−0.000424592、−0.000961688/−0.001539772、−0.001799298/−0.001737356，均改善；DE/FR共同训练后的原路径劣势与NP验证→test反转不能统一归咎样条加回。BE test成功而validation对V弱；PJM虽胜B仍弱于V，均保留反证。没有历史梯度，不证明梯度冲突或唯一根因。

预登记abs(tanh(a))≥0.99下核心UV EPF观察无饱和，UrbanH9/H12 validation约0.01882%/0.06968%，目前无直接依据扩网格/去tanh。EPF按输出位置的delta样本变化小于均值但非纯常量；固定coef基均值分解不是唯一语义，normalized常量乘sigma后非评价单位固定bias。144批分解/partition-of-unity及23组sigma*delta在原容差内，最大分解/单位和残差8.94e−8/2.98e−7；三格CPU全validation与原GPU保存指标微差均在政策内，不替换科学成绩。4项样本/完整validation排序异号保留（DE UV MAE、FR U MAE、NP U MAE、H12 UV MAE），全量优先。历史均值/std的train四分位分组不呈现统一安全收益条件，空组无分母单列，不拟合门控或校准。

新增消费：38次CPU状态读取（36本版各一次＋缺缓存NP/DE的2份V3 best）、12构造、178完整forward/18977样本呈现，其中3格全validation123forward/15657呈现；164样条/basis调用、144批缓存统计/解析导数/常量分解。完整backward/局部autograd/optimizer构造更新/真实训练/新test/GPU/checkpoint写入均0，无last前向。2次登记旧包文件命名错误及1次只读摘要检查环境错误保留，均0模型/状态消费；修复不改模型/容差、未重复加载。原701非文档项目文件、493产物及旧数值Failed保持。

裁决待审：保留U已证明的局部读出用途、V独立正向能力及完整v9组合；Goal2小修公式依据不足。优先保护Urban/BE和原六胜格，再交ChatGPT比较能力需求；不自动改1/I/网格/幅度/常量项/训练协议，不强造v10或选新来源。本轮仅两权威文档unstaged/index空，无commit/push/新AUTH/runtime/attempt。统一REPORT、样本/预登记、保存审计/轨迹、缓存/失败/成本及逐份SHA在`amd-execution-evidence/m6/M6-ModernTCN-UV-v9-postrun-review-diagnosis-r1`；新字节尚未返回ChatGPT实读审核。

**当前M6：v9工程review Passed，精确closure与正式启动交接（本轮）**。用户确认ChatGPT已通过Desktop Commander实际直读审核v9固定实现、接线、版本隔离及限定CPU验收，工程review Passed。12个实际用例通过；另一次导入前SyntaxError及修复原样保留，该次0模型消费，不混称第13个通过用例；无skip或容差放宽。九格原V3显式等价引用批准，18项新U/UV必须fresh。q4基于既有证据复用与差异评估接受；本轮未重新GPU实测。v9三个效果目标仍Not evaluated，不继承旧版效果；固定tanh/网格、EPF容量、bias冗余与共同训练风险未解决，不宣称CUDA恢复/长轨迹重演、GPU峰值或速度已验证。

本轮只对已审25路径精确closure：23新增实现字节保持，两文档仅增加本条审核裁决；原head/最终H/tanh/节点/三次递推/1/I/初始化/V3/guard及科学合同不改。配置execution_authorized=false与preparation_head保持，实际提交后的H9由外置closure回执和正式AUTH绑定，不递归回填本文commit/SHA。旧v8审计增量、原E送审包/来源/失败/测试/patch及历史时点封存。18fresh＋9V、六波4/4/1/4/4/1、q4、360epochs/1245080updates及三项目标保持；正式AUTH和轻量元数据preflight仅在三端一致0/0/clean后执行，真实长训练仍由用户最后启动。用户保持SSH/17890至匹配AUTH/H9的runtime及首波worker身份/日志正常，再由原本地核验自动推进；无新等待链。随后生成的closure/AUTH不预称ChatGPT已读，下方待审/未启动均保留原时点。

**当前M6：v8结果/限定机制review Passed；v9原线性保留的有界三次B样条目标读出实现与CPU验收统一送审（本轮）**。用户确认ChatGPT服务器直读接受v8包声明范围：142证据成员/143校验、40依赖、45V引用、9B及678非文档保护文件；18fresh/195epochs/434012updates/18test及36状态CPU审计证据接受，不是ChatGPT重跑或CUDA恢复。目标一Not met（Urban失败、BE满足EPF部分）、目标二6/10 Not met、目标三NE；7个score及2个组合异序FP32 Failed原样保留，double定位不覆盖。原v8待审文字保留历史时点；UV优于U而弱于V、新U自身任务适配不足及局部lag反证不改写。

唯一新candidate `moderntcn-uv-dev-v9`：U=`native_linear_preserving_bounded_cubic_spline_target_readout_v9`，V保留原V3，fusion=`native_v3_block_then_mean_spline_target_head_before_denorm_v9`。原X单RevIN→stem/DW/BN/FFN1→V3(h,Z0,X)→原FFN2及H skip完整保持；从最终H的target取D-major/N-minor的a[B,DN]，原shared Linear head仅一次。u=tanh(a)，固定G5/degree3、12节点k_j=−1+(j−3)*(2/5)，三轮Cox–de Boor得到8基；仅coef[P,DN,8]可学且零初始化，delta=F.linear(flatten_basis,flatten_coef)/(DN)。只在normalized target加delta，再原denorm一次；关闭U不注册U且走原V3，双关作者B。无lag/QKV/多项式路径，无SiLU替代base、动态grid、额外gain/bias/loss/clip或来源训练策略。

KAN 2404.19756v5 §2.2、KANMixer 2508.01575v2 head消融/Methods(10)(11)、TimeKAN 2502.06910v1 (7)/附录B固定HTML已局部核对并保存SHA/许可标识，按冻结公式独立实现，不复制作者代码或安装框架。原KAN固定范围归一化弱于其动态网格的反证保留；KANMixer并非ModernTCN/Urban证据，其clip/搜索/发散换seed重启不采用；TimeKAN原为Chebyshev，本版只借鉴有界坐标。主干本已非线性，head不是已证唯一瓶颈，新U不增加输入信息；tanh饱和/分辨率、EPF容量、additive常量与原bias冗余、主干/V共训仍存在，不保证互补/可解释性/通用逼近或效果。

12项定向CPU用例最终通过，无skip/容差放宽；另1次测试装配SyntaxError发生在用例导入前、模型消费0，原快照/日志保留，修正重复def后执行10项模型/数学用例及2项元数据用例。原序/neutral/V-only/guard/RNG专门exact，异序FP32预登记atol2e−6/rtol2e−5；独立标量参照最大前向误差2.9802322387695312e−8、输入梯度7.147900760173798e−8，局部double gradcheck不改变生产float32。实际26模型构造、59完整合成forward/118呈现、36backward、18Adam、8optimizer构造、11外部局部U forward、52basis调用（含完整路径）、6局部autograd、合成state写/读1/1；真实checkpoint/真实数据模型前向/训练/新test/GPU均0。guard字节及worker三边界复用，旧GPU证据不冒称v9测速。

实测U：Urban F1–F4均6144、EPF294912；UV增量Urban6716、EPF296988；固定knots48bytes，完整原B含未执行注册参数保留。batch128最终basis3/6MiB、degree0约4.125/8.25MiB、EPF coef/grad/Adam两动量约4.5MiB仅静态分项，另计各degree/反向/输出副本/workspace，非总GPU峰值。结合既有正式q4建议资源复用、mandatory_probe=false，新实现及正式资源接受待审核，不承诺速度或稳定性。V-only对v3非零Urban/EPF train/eval、梯度/state/BN/RNG及两步Adam/OneCycle exact，支持准备9格原V3显式引用；18fresh新U/UV六波4/4/1/4/4/1、360epochs/1245080updates，目标一Urban双指标均胜两臂AND同一EPF市场四严格比较、目标二十格≥7及目标三合同不变。仅不可执行template commit=null/review_approved=false、配置execution_authorized=false；v9三个效果目标全部Not evaluated。23新增＋两文档增量、40实际依赖、index空；无commit/push/正式AUTH/runtime/attempt/preflight。统一证据在`amd-execution-evidence/m6/M6-ModernTCN-UV-v9-spline-readout-implementation-r1`，全部新字节待ChatGPT实质审核。

**当前M6：v8完成后保存审计与限定lag诊断统一送审（2026-10-27）**。实际18fresh新U/UV、6波完成，另9V3等价引用；原195 run-epochs/434012 updates/18次test。493原attempt文件、414 payload双checksum及36份best/last CPU状态自检通过，W_Q/W_K/W_V/W_O、valid/source_index/overlap、target/aux、strict-best/patience、Adam/scheduler/RNG/BN与数据/test身份匹配。原owner及末child退出，末波RUNNING只是保存快照；未保存逐波PID时间线不补造。既有工程review Passed沿用，本轮保存自检、ChatGPT结果/机制待审、科学门槛分别登记，不称CUDA恢复或训练重演；下方“未启动”等文字保留原时点。

完整27格：Urban四H等权U=0.5050652840749048/0.46958247201742187、V3=0.4318767256921122/0.4428699701890627、UV=0.44600312523535224/0.45476666176042935。UV对U test改善11.69397%/3.15510%，对V差3.27093%/2.68627%；新U比B差1.79283%/1.44842%，先有自身适配问题，不是“两强单臂都被组合拖累”。validation对U为MSE改善、MAE略差，对V双指标差。目标一Urban=false、EPF仅BE合格，整体Not met；目标二B_cfg口径6/10（MSE PJM/BE/FR；MAE NP/BE/DE）Not met；目标三未评价。H3/H6占净MSE/MAE差额86.4194%/80.5766%，H12完整validation/test小收益保留；BE test正例不等于validation对V双指标全胜，DE验证优势未延续test。8个Urban fresh best1/2已有数千次更新，正常早停不重跑。

有限CPU核心H3/H6、PJM、BE表明：同UV权重保持alpha、将Value[n−lag]改读Value[n]后，H3/H6 validation子样本双指标恶化，实际lag有局部作用；BE却改善，不能统一删lag或据图形判有效。score按合法重叠分解的时间均值项常大于中心化匹配项，D轴LN不是时间去均值，但不据此改LN/Pearson/温度。V同时改变U的alpha与Value，局部选择/内容/交互项不正交，不当因果份额或梯度冲突。H3/BE等子样本与完整validation存在异号，保留且全量优先。H3 U last在固定train/validation均较best差；BE U epoch5验证为epoch4的11.9577倍，训练loss均值0.790824→27.163848、max714.53882仍finite，LR/beta1/285步吻合；没有epoch5 checkpoint，不定位唯一根因或改训练协议。

8模型观察器及48批原序写入/score缓存重建exact；FP32 score异序7次、V→U异序2次Failed保留，缓存double定位不覆盖失败或改变生产精度。新增CPU状态读取37（36本版＋1缺缓存H3 V3）、构造9、完整forward160/呈现9280；project/transport各128含完整路径104与局部24，另缓存后处理两次的实际成本和1次NumPy bool JSON工具错误保留。完整backward、optimizer构造/更新、真实训练、新test、GPU、checkpoint写入均0。当前裁决待审：V保留独立正向能力参考；新U局部能力有反证，但当前任务适配/组合不足，改lag/LN/温度/rank/加门的小修依据不足，交ChatGPT重新比较辅助内容能力，不强造v9。原生产代码/许可/493产物保持，仅两文档unstaged/index空，不commit/push、不新AUTH/attempt；统一证据在`amd-execution-evidence/m6/M6-ModernTCN-UV-v8-postrun-review-diagnosis-r1`。

**当前M6：v8工程review Passed，精确closure与正式启动交接（2026-10-27）**。用户确认ChatGPT已通过Desktop Commander实际直读审核v8固定实现、接线、版本隔离和限定CPU验收，review Passed；12独立用例最终通过、14次执行（13成功＋1历史Error），漏os导入修复与等效lag断言整理后的定向复验原样保留，未改模型公式或放宽容差。包说明文字订正及摘要刷新不改变可执行AST，原快照保留。九格V3显式等价引用批准，十八项新U/UV必须fresh；q4按既有证据复用与差异评估接受，本轮未重新GPU实测。v8三个效果目标仍Not evaluated；时滞匹配不等于真实因果或已证明互补，不宣称正式训练、CUDA恢复/重演、GPU峰值或速度已验证。

本轮closure限已审25路径：23新增审核字节不变，两文档仅授权裁决增量；lag/mask/LN/投影/初始化/guard及科学合同不改，配置execution_authorized=false/preparation_head保持。原送审包、来源HTML、V等价proof、失败/日志/patch及合法v7审计增量保留。实际提交后的H8由外置`M6-ModernTCN-UV-v8-review-closure-r1`与正式AUTH绑定，不递归回填本文commit/SHA。固定18fresh＋9V、六波4/4/1/4/4/1、q4、360epochs/1245080updates及三项目标口径不变。Codex仅做closure/元数据preflight，长训练由用户最后启动；SSH/17890保持至匹配AUTH/H8的runtime及首波worker身份/日志正常，再由既有本地检查自动推进。不创建延迟等待链/离线准入平台；随后生成的closure/AUTH不预称ChatGPT已读，下方历史时点不回写。

**当前M6：v7结果/限定机制review Passed；v8非循环滞后辅助内容实现与CPU验收统一送审（2026-10-27）**。用户转达ChatGPT服务器直读核对107证据成员/108校验记录、40依赖、9B/45V引用及655个非文档保护文件；v7原259epochs/809312updates/18test、36状态CPU审计证据和声明范围机制接受，不是ChatGPT重跑、CUDA恢复或唯一根因证明。v7目标一Not met（Urban失败、BE/DE满足EPF部分）、目标二6/10 Not met、目标三未评价；UV略优新U、H6双路抵消与净益共存、P1 null仍受历史路径监督及PJM有限尖峰未知均保留，不回写下方旧待审时点。

唯一新candidate `moderntcn-uv-dev-v8`：U=`target_conditioned_noncircular_lagged_auxiliary_transport_v8`，V原v3，fusion=`post_ffn1_v_then_lagged_auxiliary_target_update_pre_native_ffn2_v8`。原X单次RevIN→Z0→原stem/DW/BN/FFN1/dropout得h；V3(h,Z0,X)后z进入U，target槽更新后原FFN2/残差/head/一次denorm。无v7扣除/加回。r8单头，Q来自target的逐位置D64非仿射LN(eps1e−5)，各有序aux独立K同LN、V用原z；四参数W_Q/W_K/W_V/W_O均无bias，依次Xavier Q、逐aux K、逐aux V、零O。lag0..floor((N−1)/2)，score按合法重叠和sqrt8平均；每位置仅lag≤n的(aux,lag)联合softmax，以n−lag读取投影Value。无循环/FFT/Top-k/batch平均/门/null，mask前finite，无aux严格零；原参数/BN/dropout/RNG/guard/训练协议不改。

来源为固定VCformer 2405.11470v1 §3.2–3.3/4.3.1和Autoformer 2106.13008v5 §3.2/G的延迟评分与对齐聚合思想，实际HTML/SHA外置。独立公式，不复制作者代码、完整模型或训练协议；论文learnable lag weights与用户已审公开main mean差异保留，未虚构main commit。当前并未证明真实缺口是时滞；原DW/head可隐式表达时移。短L12匹配不稳、lag冗余、较早Value限制、局部LN/专属投影信息损失或过拟合及BE/DE收益损失均未解决；latent lag不等于物理因果，EPF单位为stride4 patch位置，速度/权重图不作效果证据。

12独立用例最终覆盖通过，共14次执行：首轮9通过、1测试工具漏import os；单独修复IO复验通过，固定lag断言等效语法整理后局部复验1次，另2元数据用例通过。未改模型公式/容差，失败原文保留，无skip；非零接线/loop前向梯度/脉冲lag2及非法填充/target0和2/中性与V-only/guard exact、版本拒绝和目标政策连接均核对。FP32异序预登记atol2e−6/rtol2e−5，最大前向残差3.57628e−7、梯度1.16415e−10；专门exact不放宽。新增27完整构造、59forward/118呈现、36backward、18Adam/8optimizer，局部U构造7、局部forward11/autograd4、project46/transport42（含完整模型内调用），合成state读写各1。真实checkpoint/真实数据模型前向/真实训练/新test/GPU全部0。

U实测F1/F2/F3/F4/EPF=6144/8192/9216/11264/3072；V572/2076，F4/EPF UV11836/5148，固定buffer另计，原B注册参数不删。40实际执行依赖绑定，guard旧证据复用；q4“基于既有证据复用与差异评估接受；本轮未重新实测”，投影lag单张量2.8125/2.25MiB不是GPU峰值，另计LN/QKV/alpha/carrier/反向/Adam/workspace。V-only非零Urban/EPF两步Adam/OneCycle等价与profile/data/seed匹配，九格V3显式引用；十八项新U/UV必须fresh。六波4/4/1/4/4/1、360epochs/1245080updates；原三目标口径、fold6/MS与全部科学合同不变，v8效果全部Not evaluated。仅不可执行模板commit=null/review_approved=false，未执行preflight/start/supervise/worker、无正式AUTH/runtime/attempt。23新增＋两文档unstaged/index空，未commit/push；新字节待ChatGPT审核，材料在`M6-ModernTCN-UV-v8-lagged-auxiliary-implementation-r1`，旧v1–v7及合法文档增量保留。

**当前M6：v7完成后保存审计与历史扣除—未来加回限定诊断（2026-10-26，统一送审）**。实际18fresh新U/UV、6波完成，另9V3为等价引用；259 run-epochs/809312 updates/18次原test。493原attempt文件、414 payload的Python/系统checksum、任务/receipt/seal/registry/test-claim、strict-best/patience及36份best/last CPU状态自检通过；W_enc/b_enc/W_coef、Phi_b/Phi_f、真实H/P/target、Adam/scheduler/RNG/BN/finite匹配。原owner及末child已退出，末波progress RUNNING仅历史快照；未保存逐波PID时间线不补造。已有工程review Passed沿用，本轮Codex保存自检、ChatGPT结果review和科学门槛分开；新结果/机制仍待ChatGPT审核，不称CUDA恢复或训练重演。

完整27评价格：Urban四H均值U=0.4462475172849885/0.44748992886101946、V3=0.4318767256921122/0.4428699701890627、UV=0.4431111068667716/0.4474091256528668。UV对U test −0.70284%/−0.018057%，对V +2.60129%/+1.02494%；validation对U −0.54546%/−0.08498%、对V +0.89632%/+0.22088%。当前V的平均贡献数值支持、新U加入V未支持，不是UV弱于两个单臂；极小差距不称显著稳定。目标一Urban=false、EPF合格BE/DE，整体Not met；目标二B_cfg口径6/10（两指标均NP/BE/DE），Not met；目标三未评价。H6/H9占UV−V净MSE差额98.2362%，H12对V小幅双指标收益保留；H3抵消其他H代价，不改等权。H9 UV best1而validation MAE最小轮5，H6也有选点差异，不重选或补test。

限定CPU核心H6/H9、PJM、BE的8个U/UV best，仅normal/offU；同checkpoint原RevIN统计下缓存分解delta_hist=r_b−r_0、delta_fore=f，评价空间差值只乘原sigma。H6 UV validation两路余弦约−0.918，正常MSE0.40011优于history-only0.77729、forecast-only0.53392和offU0.55940；抵消不等于有害。H9 UV余弦约+0.292，缓存forecast-only略优normal，不能统一删除历史路径。Urban P1显式forecast不可见的系数分量产生较大backcast：UV validation的null-backcast/总backcast RMS约0.917(H6)、0.949(H9)，两分量非正交、比值非因果份额；它仍受历史主干路径监督，未做删除/正则干预，EPF不套用此二维零空间结论。24个UV配对batch的V route保持exact而carrier改变，不据此判原历史router错误。48batch原序重建、8模型观察器保全exact；192个预登记异序FP32比较全部通过（最大绝对残差1.37091e−6），不覆盖旧v6失败。

同样本独立对照：H6 UV train MSE几乎持平V而validation双指标更差；H9/PJM UV在train也存在劣势，BE train/validation联合正例保留，不统一归为泛化。H6/H9各144/256 validation样本平方误差改善但净MSE恶化，少数较大变化重要；d=UV−独立V包含共同训练/选点差异，不是U支路，不能据此判梯度冲突或单纯增益过大。H9 last相对best固定train −7.84%/−2.44%、validation +2.07%/+1.20%；PJM last两split均未恢复best。H9与PJM部分抽样排序和全量不同，保留且全量优先。PJM UV第4轮validation为第3轮40.670876倍，训练loss均值0.481→2.448、p99约1.627→46.222、max1.997→64.580，均finite、285步/轮及OneCycle记录一致；无epoch4 checkpoint，best3/last8不能定位该轮U/BN根因，不改LR/patience或允许重跑。

当前裁决待审：V保留正向能力参考；新U具有固定权重下有用响应及BE/DE正例，但跨任务增量不稳定，当前结构继续加阶数/幅度/门、删null、改router或解绑系数的小修依据不足。组合尚未形成合同要求的稳定互补，交ChatGPT比较新的局部纠错能力；本轮不选源、不定v8公式、不训练。新增36 CPU状态加载（每文件一次）、8构造、124完整forward/6976呈现；48缓存局部batch、32批次及8全样本P1缓存double定位。完整backward/optimizer构造更新/真实训练/新test/GPU/状态写入均0，旧B/U/V/C.1 checkpoint新增读取0。两次外置工具问题（系统Python无numpy、缓存脚本括号语法）修复并保留，未重跑模型或放宽容差。原源码/config/AUTH/runtime/493产物保持，仅两文档unstaged/index空，不commit/push。报告与逐份证据位于`amd-execution-evidence/m6/M6-ModernTCN-UV-v7-postrun-review-diagnosis-r1`；旧“未启动”和旧审查状态保留原时点。

**当前M6：v7工程review Passed，精确closure与正式启动交接（2026-10-26）**。用户确认ChatGPT已通过Desktop Commander实际直读审核v7固定实现、版本接线和限定CPU验收，工程review Passed；12用例12次执行，无失败/skip或容差放宽。批准九格原V3等价引用，十八项新U/UV必须fresh；本批q4基于既有证据复用与差异评估接受，本轮未重新GPU实测。v7三个效果目标仍Not evaluated，P1三系数不唯一、主干可能重新吸收分量等风险未解决；不宣称真实训练、CUDA恢复/重演、峰值或速度已验证。

本次仅25路径closure：23个新增文件保持审核字节，两文档追加本裁决；原平方统计、共享theta、真实H基、单RevIN、原Z0/X路由、guard及训练合同不改。原E来源/proof/patch/日志、合法v6审计增量与历史失败保留。配置execution_authorized=false/preparation_head不改；实际提交后的H7、正式AUTH、元数据preflight及运维交接置独立`M6-ModernTCN-UV-v7-review-closure-r1`和`M6-ModernTCN-UV-v7-launch-authorization-r1`，不递归回填文档commit/SHA。固定18fresh＋9V引用、六波4/4/1/4/4/1、q4、360epochs/1245080updates及三项目标合同不变。Codex不执行start/supervise/worker；用户保持SSH/17890至匹配AUTH/H7的真实runtime、首波worker身份及日志确认后再断开，之后沿既有本地检查自动推进。不新建延迟接续/联网平台，不把未来closure/AUTH字节预称ChatGPT已读取。下方待审/未启动文字保持历史时点。

**当前M6：v7共享二次基backcast/forecast实现与定向CPU验收统一送审（2026-10-26，新字节待ChatGPT审核）**。用户确认ChatGPT已直读审核v6保存结果及声明范围机制证据，review Passed：182证据成员/183校验条目、40依赖、9B/45V引用匹配，231epochs/765634updates/18次原test不变。36状态CPU审计由Codex执行、ChatGPT审核证据，不是ChatGPT重跑。v6目标一Not met（Urban失败、FR满足EPF部分），目标二3/10 Not met、目标三Not evaluated；原序/观察器exact与FP32内积异序7次、展开15次Failed分别保留，缓存double不覆盖失败。动态旋转在部分独立状态有用，组合未稳定继承；不判失活、几何故障或唯一根因。下方待审/未启动文字均保留历史时点。

唯一v7身份`moderntcn-uv-dev-v7`，U=`history_covariate_tied_quadratic_backcast_forecast_v7`，V保留原V3，fusion=`target_residual_history_to_native_v3_plus_tied_forecast_before_denorm_v7`。原X经唯一一次native RevIN得到Z0；新U读取原X/Z0，编码全部已授权历史和每变量均值/总体方差log1p，产生同一theta[B,3]。用户已明确纠正指令笔误：`var=((Xf-mu[:,None,:])**2).mean(dim=1)`，沿历史时间轴求总体方差，绝非乘2。r按C-major展平Z0与统计拼接，eta=ReLU(linear(r,W_enc,b_enc))，theta=linear(eta,W_coef)，宽32、degree2、无额外norm/dropout/门。backcast=theta Phi_b^T、forecast=theta Phi_f^T；历史tau=(i−(L−1))/(L−1)，Urban预测tau=H/(L−1)，EPF预测tau=1..24/(L−1)。P1仍绑定真实H，非tau0/1；原loader的label偏移已用合成索引核对。

仅Z0的target副本扣backcast，原stem/DW/BN/FFN1/dropout各一次生成h_res；V3读取h_res但router仍用原Z0/X。原FFN2/H skip/head之后，在denorm前target加forecast，再唯一一次原denorm；原X/Z0、aux及RevIN原统计不被改写。offU沿原V3路径，off/off沿作者B，关闭模块不注册参数。无旧U/Cayley/TFT、第二次norm、残差标签、backcast重构loss或预测后附加修正。B完整先构造，隔离CPU子流17011/17021；仅W_enc Xavier、b_enc/W_coef零，Phi_b/Phi_f为持久float32基；零出口仍执行计算图。

固定来源N-BEATS 1905.10437v4 §3.1–3.3/B.3与NBEATSx 2104.05522v6 §3.1–3.4，已保存实际HTML、局部核对及SHA，独立公式实现，未复制作者代码/声称浮动main commit绑定。只取基展开、历史扣除/预测加回：原分别back/forecast系数改为同3系数，历史不flip，统一最后观测tau0，未采用Naive1、未来协变量、MAE、每日重训/搜索/集成。不是完整NBEATSx复现或已定位根因修复；P1一个输出不足唯一识别3系数，主干可能重新吸收分量，不称真实趋势、可辨识/因果分解或保证互补。

12独立用例/12次执行全部通过，无失败/skip/容差放宽：非零实接线、共享两路导数、全历史次序响应、原生中性、V-only与v3非零train/eval及两步Adam/OneCycle/state/RNG exact、guard边界、版本/模板拒绝、任务来源/预算与gate连接。实际26模型构造、59完整forward/118呈现、36完整backward、18合成Adam、8optimizer构造；15局部模块forward、6局部autograd、41实际encode调用（另5个替换encode的合成spy调用不计编码算术）；合成state写/读各1。真实checkpoint、真实数据模型前向、真实训练、新test及GPU均0。原序/身份/RNG/guard/V-only exact与异序预登记FP32容差分开；局部double梯度参照不改变生产float32。

实测U参数F1/F2/F3/F4/EPF=2816/3712/4160/5056/9536；V572/2076，F4/EPF UV增量5628/11612，原B全部注册参数保留。9格原V3显式引用保持producer/task/config/source/封存SHA，18fresh新U/UV六波4/4/1/4/4/1，360epochs/1245080updates；科学profile/data/seed保持，目标一Urban_OK AND同EPF市场四比较、目标二十格七胜、目标三未执行不变。40执行依赖与35资源引用绑定；guard沿已审字节/边界，q4基于既有证据复用与差异评估接受，本轮未重新实测。输入/32宽激活/3系数/基/residual copy/反向/Adam/workspace纳入风险，静态估计非GPU峰值或速度保证。配置execution_authorized=false，模板commit=null/review_approved=false，无真实AUTH/runtime/attempt。v7效果全部Not evaluated；23新增文件＋两文档增量保持unstaged/index空，不commit/push。统一送审材料位于`amd-execution-evidence/m6/M6-ModernTCN-UV-v7-tied-component-implementation-r1/`；审核后才closure→实际commit→正式AUTH/preflight→用户启动。

**当前M6：v6完成后保存审计与正交条件混合定向诊断（2026-10-26，新结果/机制待ChatGPT审核）**。实际18fresh U/UV、6波完成，另9V3为批准引用；231 run-epochs/765634 updates/18次原test。493原attempt文件、414 payload双checksum及36份best/last CPU状态自检通过，Theta/I/upper_indices、严格选点/早停、Adam/scheduler/RNG/BN与身份匹配；不是CUDA恢复或训练重演。既有工程Passed沿用，Codex完成后自检、新结果review及科学门槛分开；下方旧“未启动”保留历史时点。

27评价格完整：Urban四H等权U6=0.4340996866135464/0.4437366996203843、V3=0.4318767256921122/0.4428699701890627、UV6=0.4466124589330017/0.4488127371859645。UV对U test +2.8825%/+1.1439%，对V +3.4120%/+1.3419%，完整validation也弱于两单臂；H6/H9占净MSE差额90.97355%。目标一Urban=false、EPF仅FR合格，整体Not met；目标二B_cfg口径3/10（MSE FR；MAE FR/DE），Not met；目标三未评价。U6比U5改善1.6931%/0.3066%，UV6仅改善0.0200%/0.2334%，不把正交约束解释为已解决组合。保留FR完整成绩正例、BE独立U收益、正常早停及开发test/单seed限制，不换B、不逐格拼版本。

有限CPU train/validation核心H6/H9、BE、FR显示：独立U换train校准常量R0后H6/H9/BE validation双指标恶化，但UV的条件增益不稳定；FR validation的R远离I而变化很小，R0影响约±0.23%以内。H9有h/v反向补偿，H6没有同型补偿，不能把v5抵消当通用根因。48局部batch正交/范数/固定W row-Gram预登记容差通过，原序与观察器exact；FP32内积异序7次、展开15次Failed保留，缓存double定位不覆盖失败或冒称生产double。H6 last固定train改善、validation恶化；BE及FR子样本存在与全量排序不同的情况，全部保留，不换样本。固定offU/R0不是独立训练消融，几何成立不等于预测有效，无历史梯度不判唯一共训根因。

裁决待审：U/V均保留独立正向能力证据；当前组合继续放开幅度/共享、加门/状态或换位的小修依据不足。返回ChatGPT比较能提供稳定增量纠错的局部能力，尚无依据提出新公式/插点，不实施v7或选新来源。新增37 CPU加载（36本批一次＋仅FR V3 best一次）、9构造、176完整forward/10304呈现；28局部controller/rotation调用、1612校准呈现、8个R0、48缓存分析batch、16局部double定位。完整backward/optimizer/真实训练/新test/GPU/状态写入均0。原源码/config/AUTH/runtime/artifact保持，文档unstaged/index空、不commit/push。统一材料见`amd-execution-evidence/m6/M6-ModernTCN-UV-v6-postrun-review-diagnosis-r1/REPORT.md`及逐文件manifest；新字节未预称ChatGPT已审。

**当前M6：v6工程review Passed，精确closure与正式启动交接（2026-10-26）**。用户确认ChatGPT已通过Desktop Commander实际直读审核v6固定实现、版本隔离、CPU定向验收及guard复用，工程review Passed；批准九格原V3等价引用，十八项新U/UV必须fresh。12独立用例通过、13次执行；打包工具失败及修复原样保留。原序/neutral/V-only/guard/RNG的exact与异序几何的预登记容差分别成立，不改成统一exact。Urban/EPF q4基于既有证据与差异评估接受，本轮未重新GPU实测；未实测本版速度、峰值或CUDA恢复，不由参数量承诺提速。v6三个效果目标仍Not evaluated，不继承v5的8/10。

本次仅25已审路径closure：23新增字节不变，两文档追加此裁决；旧v5审计增量、历史时点、失败及封存送审包保持。配置execution_authorized=false/preparation_head保留；提交后的实际H6、正式AUTH和元数据preflight绑定置独立`M6-ModernTCN-UV-v6-review-closure-r1`及`M6-ModernTCN-UV-v6-launch-authorization-r1`，不递归回填文档自身commit/SHA。六波18fresh U/UV＋9V引用、q4、360 run-epochs/1245080 updates及原科学合同不变。Codex不执行start/supervise/worker或模型/GPU探针，长训练由用户最后启动；立即启动时SSH/17890保持至匹配AUTH/H6的runtime、首波worker身份及日志确认，随后既有本地检查自动推进。新closure/AUTH字节不预称ChatGPT已读，下方待审文字保留原时点。

**当前M6：v6共享正交变量混合实现与定向CPU验收统一送审（2026-10-26，新字节待ChatGPT审核）**。用户转达ChatGPT已直读审核v5保存产物/结果及声明范围机制报告：166证据成员/167校验记录、40依赖、9B/45V引用及18原metrics匹配，原成本251 epochs/785644 updates/18 test保留。v5目标一Not met（Urban失败，BE/DE合格）、目标二8/10数值Met、目标三Not evaluated。原序/观察器exact、FP32展开/线性/四路径/去Dv比较Failed及缓存FP64定位分别保留；去Dv损害固定UV不证明fresh去交互必差，共适配/泛化竞争解释不构成自由增益唯一根因。下文旧待审文字保留历史时点。

唯一v6身份`moderntcn-uv-dev-v6`，U=`target_state_conditioned_shared_cayley_variable_rotation_v6`，保留V3；fusion=`post_ffn1_v_then_shared_variable_rotation_pre_native_ffn2pw1_v6`。原DW/BN/FFN1/dropout一次得h，V3仍读取原h/Z/X，z=h+V3；U在原ffn2pw1前对C轴做R_b z_b，同一R共享所有D/N。原FFN2 bias/dropout/GELU/pw2、H残差、head及denorm不变。q沿旧float32均值/总体方差log1p、target条件有序aux门与固定null权重1顺序产生；theta=q@Theta，Theta[8,C(C−1)/2]按行优先严格上三角生成S=T−Tᵀ；实际`R=torch.linalg.solve(I-S,I+S)`，一次`bmm(R,z.reshape(B,C,DN))`。无inverse/近似/jitter/自动double/失败换算法，无旧P/Q/Wh/Wo/Wb、动态bias或额外门。B先完整构造，U/V隔离CPU种子偏移17011/17021；U仅A逐变量Xavier，e/b/Theta零，I/索引为固定buffer，无零值旁路。

来源为用户指定OFT 2306.07280v3：固定HTML及数学文本已保存SHA，核对§3.2–3.5与附录C/D；恒等初始化见§3.2、零偏斜见§3.4。独立实现并非原OFT静态冻结预训练微调：native W从头共同训练，R由当前历史状态条件化，不能静态merge；不采用COFT半径、re-scaled幅度或BOFT结构。BOFT/CMamba/SOFTS/SAMformer/PatchTST仅先前比较背景，未引入执行模块。实数下保持单样本C向量范数及当前固定W的row-Gram，不保证W跨epoch不变、全模型Lipschitz、跨样本距离、无交互或泛化；WR(h+v)仍含W(R−I)v。正交限制与跨D共享同时改变；幅度受限、统计条件不足、损失BE/DE收益均为待验证风险，非唯一根因修复。

实测U参数F1/F2/F3/F4/EPF=269/423/512/714/98；V3保持572/2076，F4/EPF UV增量1286/2174，原B注册参数保留。R full rank，8为偏斜基系数数目，EPF偏斜空间维度3。复杂度O(BLC+B8C²+BC³+BDNC²)；B128单份C11/C3矩阵61952/4608 bytes不代表总峰值，还包含solve因子/workspace、反向保存、carrier/BN及Adam。q4按既有正式证据与差异评估接受，本轮未GPU实测，不承诺提速或效果。集中guard原v5字节复用，worker仅版本/合成目录身份变更，三个安全边界保持。

12项定向用例全部通过（10项CPU差异＋2项元数据），模板最终绑定后另复验1项元数据，共13次用例执行，无失败用例/skip/容差放宽。异序FP32预登记atol2e−6/rtol2e−5，最大RᵀR绝对残差5.960464477539062e−7；identity/原序控制器/V-only/guard/RNG专门exact保持，局部固定q double gradcheck不改变生产float32。两次打包工具元数据断言失败及修复保留（证据目录映射、proof SHA更新链），未改模型或重复模型验收。实际26完整模型构造、59完整forward/118呈现、36完整backward、18合成Adam更新、8optimizer构造；15局部模块forward、30局部autograd、73 controller调用，合成state保存/读取各1。局部函数调用按已完成确定控制流补充核账，不为计数重跑。真实checkpoint/真实数据前向/真实训练/新test/GPU均0。

新目标一完整27格后Urban_OK AND同一EPF市场四比较、目标二B_ref=B_cfg十格七胜、目标三同revision fold6输入消融保持。准备9格原V3等价引用＋18项fresh新U/UV，六波4/4/1/4/4/1，q4，360 run-epochs/1245080 updates；V-only非零train/eval、梯度、两步Adam/scheduler/BN/RNG exact及profile/data/seed来源匹配，不计引用为v6 fresh。配置execution_authorized=false，模板commit=null/review_approved=false，无可消费AUTH/runtime/attempt。v6效果全部Not evaluated；旧版本/证据未改、既有两文档增量保留、全部unstaged/index空，不commit/push。证据`amd-execution-evidence/m6/M6-ModernTCN-UV-v6-orthogonal-variable-implementation-r1/`；新字节实审通过后才连续closure→实际commit/SHA→AUTH/preflight→用户启动。

**当前M6：v5完成后审计与定向诊断统一送审（2026-10-26，新增结果/机制材料待ChatGPT审核）**。实际18项fresh U/UV、6波完成，另9格V3显式引用；251 run-epochs、785644 updates、18次原test。493个原attempt文件保持，414个封存payload的Python/系统checksum、任务/receipt/registry/test-once、strict-best/早停及36份best/last CPU状态自检通过；不包含CUDA恢复或训练重演。原工程review Passed沿用，本轮结果review不能预填Passed。证据外置`amd-execution-evidence/m6/M6-ModernTCN-UV-v5-postrun-review-diagnosis-r1/`；下方尚未训练/启动等记录保留历史。

完整27评价格复算：Urban四H等权U=0.4415758782645514/0.44510136860946803、V3=0.4318767256921122/0.4428699701890627、UV=0.4467016340118071/0.44986262091756435。UV对U test上升1.1608%/1.0697%，对V上升3.4327%/1.5789%，对B仍下降9.9700%/2.8118%；validation均值也弱于两单臂。Urban_OK=false，EPF同市场四比较BE/DE通过、EPF_OK=true，故新目标一Not met（覆盖完成）。目标二对B_cfg=8/10，MSE4/5、MAE4/5，PJM/NP/BE/DE双胜，数值Met；目标三Not evaluated。H6/H9占UV−V净test MSE差额77.3883%；H9三臂同best6/总11，H12 V/UV同best1/总6，不能统一归因选点不同。FR validation对U的MSE改善10.96%但test恶化15.00%，区别于Urban验证已落后。BE验证/test联合收益保留，单seed/test开发反馈限制不变。

核心固定train/validation观察仅H6/H9、PJM、BE。原生DW、FFN1、FFN2变量混合及head已有时间/变量能力，不以“缺少时间建模”立项。最强新证据：同一UV的Dh与Dv在Urban方向高度相反（validation余弦约−0.964/−0.942），去Dv后H6/H9 validation MSE上升119.87%/206.28%，削弱“交互项天然有害、删除即可”的解释；BE去Dv为MSE+1.84%/MAE−0.66%，保留不一致反证。offU使H6/PJM/BE变差，H9 validation则略改善，均非独立训练U/V/B。共同训练后的当前权重依赖补偿，不能据此证明梯度冲突、唯一根因或去Dv重训效果。

独立U/V相对B的Urban修正高度相关但各有独有改善窗口；相关不是冗余证明。H6/H9抽样UV train优于两单臂，而validation落后V，且last端点train继续改善、validation恶化，支持共同训练泛化/容量分配为竞争解释；H6抽样UV优于U与全量validation排序不同，明确不外推。历史mean/std/近期变化分组未提供已验证的通用纠错选择依据；不拟合融合器、不调系数、不改LR/patience。当前U：单臂价值保留，但继续现形式小修依据不足；V：保留正向能力参考；组合需要重新审视能力组织，具体机制仍交ChatGPT选择。本轮不强造v6公式、选新论文或实施下一模型。

数值边界：原序U/a重建和观察器input/output/持久state/RNG exact；预登记FP32展开在48个局部batch中15个展开/13个线性比较失败，四路径4项及去Dv算术3项失败原样保留（不放宽2e−6/2e−5）。缓存8组FP64分配律定位最大残差1.78e−14，符合重排/抵消解释，不替代原FP32验收；实际干预仍按固定原算子执行。累计CPU读取37（本批36一次＋缺H9缓存的V3 best1），9构造（8v5＋1V3），172完整forward/10048样本呈现；另48局部分解batch、8缓存定位batch/64局部float64卷积，H6/H9 last由已读RAM状态赋值，无额外checkpoint读。backward/optimizer/真实训练/新test/GPU查询负载均0，无性能probe。

用户新设计边界登记：未来可非残差、内部插入或替换ModernTCN局部模块，也可有依据的原创轻量设计；不授权换整个backbone/数据/任务/训练协议。新来源/新U/V由ChatGPT比较后选定，须说明来源/原创、能力差异、B/关闭语义及可解释删除对照。未来数学等价批量实现允许预登记的微小浮点误差，但须保持独立参数、loss/optimizer/scaler/BN/dropout/RNG及身份，不改精度/科学容差或倒改旧exact；本轮已审guard与v5源码未改。仅两文档unstaged、index空，不commit/push、无新AUTH/attempt，停止统一送审。

**当前M6：v5工程审核通过，办理精确closure与用户启动交接（2026-10-25）**。用户确认ChatGPT已通过Desktop Commander实际直读审核v5固定实现、集中guard集成、新目标一及定向CPU验收，工程review Passed；九格V3显式等价引用批准，十八项新U/UV必须fresh。12项用例最终覆盖通过，累计21次执行中的两类失败及修复完整保留，不写成21次均Passed；修复未改变科学公式或放宽容差。本批Urban/EPF q4按既有证据与差异评估接受，本轮未重新GPU实测；guard旧GPU exact与v5 CPU接线证据复用，不承诺v5整批12.1%提速。三个v5效果目标仍Not evaluated。

本次仅在已审25路径内完成工程closure：23新增字节不变，两文档追加裁决；实际提交及正式AUTH由独立外置`M6-ModernTCN-UV-v5-review-closure-r1`、`M6-ModernTCN-UV-v5-launch-authorization-r1`绑定。配置execution_authorized=false及preparation_head保留，实际训练许可以提交后真实H5和AUTH为准。六波18fresh＋9V引用、q4、最多360 run-epochs/1245080 updates；新目标一完整27格的Urban_OK AND同一EPF市场四比较、目标二十格七胜及目标三未执行均不变。Codex仅做元数据preflight，不运行模型/探针或代启。用户启动时保持SSH/17890至匹配AUTH/H5的runtime、首波worker及日志确认正常，后续按既有本地核验自动推进。旧v4审计增量、许可、结果、失败和下方“待审”历史时点原样保留；本次新closure/AUTH不宣称已被ChatGPT预先读取。

**当前M6：ModernTCN v5实现统一送审（2026-10-25）**。用户已转达ChatGPT对v4保存产物/结果、声明范围机制观察及集中读回guard限定CPU/GPU exact证据的review Passed；不包含CUDA恢复、训练重演或整批加速保证。v4的240 epochs/761159 updates/18次原test、目标二3/10及全部失败成本不变。下方此前“待审/未集成”文字保留历史时点。本轮v5新字节仅Codex工程自检通过，尚待ChatGPT实质审核，三个效果目标均Not evaluated。

当前目标一替代旧口径：完整27评价格覆盖后，`Goal1 = Urban_OK AND EPF_OK`。Urban_OK为fold6四H等权MSE、MAE各自UV<U且UV<V；EPF_OK为PJM/NP/BE/FR/DE中至少同一个市场同时满足双指标的两项删除比较（四个未舍入严格小于）。平局不胜，不允许跨市场拼接，无U<B/V<B或逐H全胜要求；缺项整体Not evaluated，重复身份拒绝。汇总完整显示Urban四比较、各市场四比较、合格市场及个数，并区分覆盖、数值贡献与结果review。新政策回看v3：Urban不满足、EPF合格4个；v4：Urban不满足、EPF合格0个，不回写历史AUTH/gate。目标二仍对B_ref=B_cfg=cfg_adapted_v1的10格至少7胜；目标三仍同revision单fold6输入消融，本轮未执行。C.1历史不采用；已接触test属于开发反馈。

唯一v5：`moderntcn-uv-dev-v5`，保留V3；原FFN1输出h经V成为z，再按D-major/C-minor进入原native ffn2pw1。只在该卷积输出a0之后、原dropout/GELU之前增加`Q_d diag(q_b) P_d x_d`，随后原FFN2、H skip、head/denorm保持。q按旧U的float32目标条件辅助状态公式独立重写，不加载旧权重或注册Wh/Wo/Wb。P/Q为groups=D的两个1×1卷积，宽度8，Q零初始化；原B先完整构造，隔离子流U17011/V17021，native权重不冻结。控制池排除target，但native变量算子包含全部C；EPF C3时宽度8不构成低秩压缩。不新增动态bias、归一化、门、loss或网络平台。

实际参数核账：U的F1/F2/F3/F4为6293/8391/9440/11538，EPF3146；V为572/2076，F4/EPF UV为12110/5222。主依据固定CondConv 1904.04971v3 §3/4.3.1、LoRA 2106.09685v2 §4.1–4.2，PDF/SHA与差异说明外置；独立公式实现，不是整模块复现。native W从头共同训练、条件q随样本变动，不能静态merge，无LoRA alpha或零推理开销承诺。未实现ODConv/FiLM/变量attention等比较方案，也未沿用TFT执行依赖。统计条件不足、已有变量混合能力、动态权重过拟合、失去旧Wb偏移及共训交互仍是风险，不承诺两轴互补或效果提升。

已将审核guard复制到独立v5组件，函数/异常类AST保持；loss在backward前、全部梯度在Adam前、全部参数在Adam后且scheduler前检查，保持首错顺序及grad=None规则。同一v5原guard/集中guard的两步CPU输出/梯度/参数/BN/Adam/scheduler/RNG exact及故障边界通过。原q1计时48.710527→42.816987ms、下降12.0991%仅属既有fixture，不外推本版或整批；本轮无GPU复测。

12项定向用例最终通过，含21次用例执行与保留的失败复验：首次8项初始化view限制错误，仅改no_grad初始化上下文；其后1项把不同batch形状归约要求exact的fixture失败，改为同形状跨样本独立性及各形状对旧公式exact，不放宽容差。累计34次完整模型构造进入（28完成、6失败），59完整forward/118样本呈现、36 backward、18 Adam、8 optimizer构造、6局部模块forward、62 controller调用、4局部autograd、1次合成state写/读。真实checkpoint/真实数据模型前向/真实训练/新增test/GPU查询及负载均0。

非执行准备为9格原v3等价V-only引用＋18项新U/UV fresh，六波4/4/1/4/4/1、q4、最多360 run-epochs/1245080 updates；原profile/data/seed/训练政策逐项保持。V-only非零路径及两步Adam/scheduler/BN/RNG等价证据保留，不重新test B/V。q4基于既有证据复用与差异评估接受，本轮未重新实测；新增factor激活约3/6MiB只是单张量，不是显存峰值。模板commit=null/review_approved=false、配置execution_authorized=false，无AUTH/runtime/attempt。本轮证据：`amd-execution-evidence/m6/M6-ModernTCN-UV-v5-conditional-variable-operator-implementation-r1/REPORT.md`；所有变更unstaged/index空，不commit/push。新字节审核通过后才办理closure、实际commit、正式AUTH/preflight及用户启动交接。

**当前ModernTCN v4完成后审计与独立性能原型（2026-10-25，新增材料待ChatGPT审核）**：18项fresh U/UV、6波技术完成，另9格V3为批准的等价引用。保存产物及36份best/last CPU状态自检通过：240 run-epochs、761159 updates、18次原test；不包含CUDA恢复或训练重演。原493个attempt文件及源码/config/AUTH/runtime保持，历史工程review Passed沿用，本轮结果review尚待ChatGPT。完整证据外置于`amd-execution-evidence/m6/M6-ModernTCN-UV-v4-postrun-review-diagnosis-r1/`。

单fold6四H等权test，新U MSE/MAE=0.4873333399443312/0.4584405083355131，UV=0.43402062615148995/0.4470054787572279，引用V3=0.4318767256921122/0.4428699701890627。UV对新U下降10.9397%/2.4943%，对V3上升0.4964%/0.9338%：目标一覆盖完成，V加入新U的平均正向贡献有数值支持，新U加入V的平均正向贡献未支持；保留H3双指标及H12 MSE局部收益。目标二对B_ref=B_cfg=cfg_adapted_v1仅3/10（MSE FR；MAE NP/FR），Not met；目标三Not evaluated。C.1不采用，不跨版本逐格择优，test已作为开发反馈，单seed不宣称显著。

限定CPU观察仅Urban H6/H12、PJM、BE的新U/UV best共8模型，复用固定train/validation样本：新U内容、选择及输出通路有实际响应；offU和独立train均值selection的收益依状态/指标而异，不能把即时依赖等同独立消融、把熵或非零参数当效果，也未证明LN或选择器是唯一根因。V保留正向证据；当前新U需要重新审视任务适配，继续去LN/加宽/换位的小修依据不足，返回ChatGPT综合比较机制；本轮未选新来源、未实施下一模型。科学审计/观察实际36次CPU状态读取、8构造、124完整forward/6976呈现，backward/optimizer/new test/GPU为0。

性能与科学独立裁决：仅外置原型集中读回原finite/nonzero布尔判据，保持三个拒绝边界、参数顺序、训练数学与检查频率。CPU12项边界fixture通过；q1合成Urban F4 UV batch128的3步成对更新及原路径自身重复中，输出/loss/全部梯度/参数/BN/Adam/scheduler/CPU-CUDA RNG exact通过。四步/方法短计时中位48.711ms→42.817ms（1.138倍，下降12.10%），不外推整批、EPF、q4或历史耗时。历史文件时间与进程tick时基冲突保留，不能还原精确epoch/step时长或历史负载。原型未接入生产worker，待本轮审核后在下一相关实现一次集成；速度不参与模块去留。

性能另计累计6个fresh合成模型、23forward/2944呈现、19backward/19Adam、6optimizer构造、4次GPU管理查询，无真实数据/test/checkpoint；包括首次日志字段冲突导致的3构造/1更新失败成本，原日志保留，修复复验未放宽exact。合计本轮14构造、147forward/9920呈现；真实训练/新test为0。GPU锁与本轮进程已释放，未干预其他任务。只修改本canonical和唯一M6，unstaged/index空，不commit/push、新AUTH或下一训练；以下均保留原历史时点。

**当前ModernTCN v4工程审核与启动交接（本轮新增裁决）**：按用户转达的ChatGPT通过Desktop Commander实际直读审核，v4固定实现、版本隔离及限定CPU验收工程review Passed。已审REPORT SHA-256=`f22c3f53eec66e74139de0c8038b777794026c425069330e9e8b55b9deab18e8`，file-manifest SHA-256=`08ce8d3ace77118e4c6855c7747e92c81cc94d0bbd925481f7d893f92e766e35`。九格v3 V-only等价单臂引用批准，保留原task/producer/config/source/identity及封存SHA，不计v4 fresh或新增test；旧U不能冒充新U，新U/UV十八项必须fresh，禁止旧权重warm-start。

本批Urban/EPF q4基于既有证据复用与差异评估接受；本轮未重新实测GPU峰值、CUDA恢复或训练数值轨迹，不补探针。v4仍为待验证科学方案，三个效果目标全部Not evaluated，不继承v3的8/10。原计数漏拦截、错误日志、按完成控制流补账及失败成本保留。B_ref=B_cfg=cfg_adapted_v1，C.1历史不采用；单fold6及五EPF、原训练/评价合同均不改。

本轮仅两文档增量，23个已审新增文件保持原字节，配置execution_authorized=false及preparation_head不改。25路径精确closure的实际commit和文档SHA由外置`M6-ModernTCN-UV-v4-review-closure-r1`记录；随后`M6-ModernTCN-UV-v4-launch-authorization-r1`绑定正式AUTH及轻量元数据preflight。十八项fresh U/UV按六波4/4/1/4/4/1、q_max=4，最多360 run-epochs、1,245,080 updates，另九格V显式引用；不执行额外任务或按效果取消后续波次。用户最后启动真实长训练，Codex本轮不执行start/supervise/worker、不创建真实runtime/attempt。前台preflight和监督器初始检查仍需Git网络；用户保持SSH/17890，确认匹配AUTH/实际commit的runtime、首波worker身份与正常日志后再断开，后续波次沿既有本地核验。以下待审文字保留原历史时点。

**当前ModernTCN v4辅助内容实现（本轮新字节统一待ChatGPT审核）**：用户转达的服务器直读裁决确认v3保存产物/结果及限定机制观察review Passed；范围不含CUDA恢复、训练重演或唯一根因证明。v3目标一覆盖完成但双删除对照平均正向贡献未支持，目标二对B_ref=B_cfg=cfg_adapted_v1为8/10数值条件满足，目标三未评价；原结果、失败成本和历史待审时点保留。

本轮只实施ChatGPT已选定的TFT历史变量选择核心改造：原FFN1一次产生h，先h_v=h+V3(h,Z,X)，再以h_v目标latent为context、pre-RevIN有序aux原生patch为Value输入新U，target-only写入后继续原FFN2/head/denorm。旧U不注册，V3公式/类及训练协议不变；这不是v3技术故障修复，也未证明新方案有效。新候选moderntcn-uv-dev-v4三个目标全部Not evaluated。

11项定向CPU用例通过。实测U参数Urban F1/F2/F3/F4为3557/4471/4928/5842、EPF为2298；V仍572/2076，F4/EPF联合增量6414/4374。V-only与v3非零路径train/eval、状态/BN/梯度、两步Adam/OneCycle及RNG exact；准备九格原v3 V显式等价引用＋十八项fresh U/UV，复用方向不再是旧U。六波4/4/1/4/4/1，360 run-epochs、1,245,080 updates仅为非执行上限，未生成真实AUTH/runtime/attempt。

实际合成消费24次完整模型构造、55次完整forward/110次样本呈现、42次完整backward、14次Adam（6次optimizer构造），另39次局部模块调用、4次局部autograd及1/1次合成state保存/读取。记录器漏拦截forward/backward的工具缺陷及原输出保留，依完成用例的固定控制流补账，无为计数重跑；11用例无数值失败/skip/容差放宽。真实checkpoint、真实数据模型前向、新test、真实训练、GPU查询/负载均0。证据在`M6-ModernTCN-UV-v4-auxiliary-content-implementation-r1/`；新代码与两文档增量全部unstaged、index空，不commit/push，等待新字节实质审核。

**当前ModernTCN v3完成后审计与增量机制诊断（2026-10-25，统一待ChatGPT审核）**：实际训练commit为`683d6725ee710c4d894ee0124c34cc0d434402ca`；18fresh、18回执、六波技术完成，228 run-epochs、700626 updates、18次原test，另9格U为获准v1等价引用。本轮493个attempt文件、414个封存payload及36份CPU best/last保存状态自检通过；不等于CUDA恢复或训练重演。工程review沿用Passed，新结果/机制review待ChatGPT审核。

目标一单fold6三臂覆盖完成，但v3 UV对U四H等权test MSE/MAE为+2.6599%/+1.2238%，对v3 V为+2.0247%/+0.6697%；完整validation均值也弱于两单臂，两删除对照均未支持完整模型的平均正向贡献。V对v2 V改善11.0619%/2.9763%，独立U/V正向证据保留。目标二对B_ref=B_cfg=cfg_adapted_v1为8/10（MSE4/5、MAE4/5）数值条件满足，NP/BE/FR/DE获益、PJM未胜；目标三Not evaluated。C.1仅保留已执行未采用历史。

固定train/validation诊断显示context作用分化：UV关闭context后抽样validation MSE在H6下降3.31%，H12上升18.96%、BE上升2.52%，PJM仅上升0.18%；不能认定目标状态普遍有害。H12同权重关U或V均变差，却仍存在独立UV弱于单臂的结果；没有证明历史梯度冲突或唯一训练根因。建议保留U/V独立有效能力，联合功能分工交ChatGPT重新评估；当前证据不足以冻结v4小修公式，未实施下一模型。实际新增36次CPU加载、10构造、276完整forward/15840次呈现，另96次缓存滤波重建与4次局部context校准；新test/backward/optimizer/训练/GPU均0，无模型/状态审计失败或复验重读。外置证据为`M6-ModernTCN-UV-v3-postrun-review-diagnosis-r1/`；仅本两文档增量、unstaged/index空，不commit/push。以下“未启动/待审”等保留旧时点。

**当前ModernTCN v3工程审核与启动交接（2026-10-24，本轮新增裁决）**：按用户转达的ChatGPT通过Desktop Commander实际直读审核，v3实现、版本隔离及定向CPU工程review Passed。审核包为`M6-ModernTCN-UV-v3-target-state-routing-implementation-r1`，REPORT SHA-256=`fa6f0b5d71efa1677cc38ac6d6b7655dd169300af9faf1497f285509b3ccbc63`，file-manifest SHA-256=`6c87611710f28189bc603fada9d8bb7e10f46707b0acd8bbb36e424cbbb51040`。九格v1 U-only显式等价单臂复用获准，保留原task/producer/config/source及封存结果SHA，不计为v3 fresh或新增test，不冒称CUDA轨迹重演。十八项V/UV必须fresh，六波4/4/1/4/4/1，q_max=4，最多360 run-epochs、1,245,080 updates；不重训或重新test B/U。

本批Urban/EPF q4基于既有证据复用与差异评估接受；本轮未重新实测GPU峰值、CUDA恢复或数值重演，不补探针。模型、训练和评价合同不改，B_ref=B_cfg=cfg_adapted_v1，C.1已执行未采用、历史保留。v3仍是增加V目标条件的待验证结构假设，不是已查明根因的技术修复；三个效果目标仍Not evaluated，不能继承v2结果。原历史、v2审计增量及失败成本保留；以下待审文字保留当时时点。

本轮只对两份权威文档增加裁决，22个新增文件保持审核字节；配置`execution_authorized=false`及`preparation_head`不变。24路径精确closure的实际commit和文档SHA由外置`M6-ModernTCN-UV-v3-review-closure-r1`记录；随后`M6-ModernTCN-UV-v3-launch-authorization-r1`绑定正式AUTH（review_approved=true、恢复关闭）与轻量元数据preflight，不递归回填本文自身commit。最后真实长训练由用户启动，Codex不执行start/supervise/worker、不创建真实attempt。本批为立即启动六波：前台preflight和监督器初始授权检查仍需Git网络，用户保持SSH/17890代理，确认匹配AUTH/commit的runtime、首波worker身份和日志正常后再断开；tmux返回或空日志不足以判启动成功。后续波次沿既有本地核验，不新增延迟等待链或离线准入平台。

**当前ModernTCN v3目标状态路由实现（2026-10-24，新字节统一待ChatGPT审核）**：用户确认唯一方案，仅在v2 V路由中加入本次pre-RevIN目标历史的`[mean,log1p(population variance)]`经`P_s[16,2]`投影，所有变量共享；`P_s=0`且不消耗初始化RNG。U、同层post-FFN1并联、原生主干和科学协议保持。13项定向CPU用例通过；29次完整模型构造、68次完整合成forward/135次呈现、46次backward、18次Adam，另11次局部模块forward、8次局部autograd、13次局部conv及1/1次合成checkpoint保存/读取。真实checkpoint、真实数据模型前向、新test、真实训练和GPU均0。非零条件响应与零P_s退化exact均验证；U-only与v1/v2非零输出/状态/梯度/两步Adam/RNG exact，准备九格原U显式等价引用＋十八格V/UV fresh，未生成正式AUTH或attempt。v3是待验证结构假设，不是已确认根因的技术修复；新效果全部Not evaluated。

本次据用户转达的服务器直读裁决，v2的18fresh/6波、9U引用、保存产物与结果review Passed；有限train/validation机制报告仅在声明范围Passed，不含CUDA恢复、训练重演或唯一根因证明。原244轮/812310更新/18test、诊断51读取/15构造/1121前向/28359呈现及全部失败成本保留。v2目标一覆盖完成但V平均正向贡献未支持；目标二对B_cfg为7/10（MSE3、MAE4）；目标三未评价。B_ref=B_cfg=cfg_adapted_v1，C.1已执行未采用。详细v3证据位于`M6-ModernTCN-UV-v3-target-state-routing-implementation-r1/`；仅新版本文件和本两文档增量，unstaged/index空，不commit/push。下列待审、未启动等为旧历史时点。

**当前ModernTCN v2完成后审计与机制诊断（2026-10-24，统一待ChatGPT审核）**：实际训练/closure commit为`170c27e685686ed1932849090b65c9c79de36e8c`；18项fresh V/UV、六波已技术完成，244 run-epochs、812310 updates、18次原test，另9格U为获准v1等价引用。493个attempt文件/414封存payload及36份CPU best/last保存状态审计自检通过；不等于CUDA恢复或训练重演。目标一单fold6消融覆盖完成，但v2 UV对U四H等权test MSE/MAE为+1.1447%/+0.8905%，V的平均正向贡献未获支持。目标二对B_ref=B_cfg=cfg_adapted_v1为7/10（MSE3/5、MAE4/5），数值条件满足、新结果review待审；目标三未评价。C.1已执行未采用，历史保留。

同权重观察确认两支路共享h、局部并联和q/直接分支不变；后续FFN2/head仍有任务相关交互，不能称完全解耦。H12/NP固定train均值route在所测validation上更好，BE动态route更好；不以动态性、秩或gate单独判有效。建议保留U，不再仅靠换位/加rank/调温度修补V；一条目标状态可见的路由重构假设仅交ChatGPT裁决，未实现/未冻结新候选。本轮实际51次CPU状态读取（36唯一＋工具失败后15必要重读）、15构造、1121前向/28359次呈现；5699条任务窗口、4498个不同物理历史区间；新test/backward/optimizer/训练/GPU均0。外置完整证据为`M6-ModernTCN-UV-v2-postrun-review-diagnosis-r1/`；仅两文档增量、unstaged/index空，不commit/push。以下未训练/待审等保留原历史时点。


**ModernTCN-U+V v2工程审核与启动交接（本轮新增裁决）**：按用户转达的ChatGPT服务器直读审核，同层并联实现、版本隔离和定向CPU验收工程review Passed；审核REPORT SHA-256为`0e9168352a02465f21dee55564e4ffef27726a8fdaea7d742fdc7123d79a5f15`，file-manifest为`854dabc9e12708495db443cd232edb6545367ac19fc5b170c9456db87df539a8`。九格v1 U-only的显式等价复用获准，保留原task/producer/config/source/结果SHA，不冒称CUDA轨迹重演、不记作v2 fresh完成。十八项V/UV必须fresh，六波4/4/1/4/4/1、q_max=4，最大360 run-epochs与1,245,080 updates；不重训或重新test U/B，不执行fold1/4、M、额外seed、搜索及F1/F2/F3输入消融。

本批Urban/EPF q4依据既有正式q4、工程验收与V反向依赖变化的差异评估接受，本轮不新增GPU/OOM/数值探针，不声称本版峰值或CUDA数值轨迹实测。B_ref=B_cfg=cfg_adapted_v1；C.1已执行但不采用、历史保留。v2效果与三个目标仍Not evaluated，不能继承v1效果。目标一继续单fold6独立模块消融，无U<B/V<B链；目标二十格至少七格严格胜配对B_cfg，缺项不缩分母。

本轮仅两文档追加裁决，其余22个新增文件保持审核字节；配置execution_authorized=false与preparation_head不改。按24路径普通closure后，由独立外置`M6-ModernTCN-UV-v2-review-closure-r1`记录实际commit/逐文件SHA，`M6-ModernTCN-UV-v2-launch-authorization-r1`绑定正式AUTH及元数据preflight；不递归回填本文自身commit。用户已授权review_approved=true，恢复字段关闭；实际commit从Git取得，Codex不执行start/supervise/真实worker、不创建真实attempt，最后长训练由用户启动。

这是用户立即启动六波的队列，不是延迟等待链。前台preflight与监督器初始授权检查仍需Git网络；用户应保持SSH/代理可用，确认匹配AUTH/commit的真实runtime及首波worker正常出现后再断开，不能只凭tmux命令返回判启动成功。六波启动后的worker、波次衔接及汇总沿本地身份保护；不新建联网凭证平台，不改源码绕过检查。下列历史待审/未授权文字保留其原时点。

**当前ModernTCN v2同层并联实现（2026-10-23，工程自检完成、新字节统一待审）**：用户批准唯一方案：原dw→block.norm→FFN1一次得到h，U(h,X)与V_filter(h,Z)读取同一未修改h，再相加进入原FFN2；原生RevIN/head及训练协议不变。13项定向CPU用例最终覆盖通过、14次执行，30次模型构造、90次完整合成forward/179次呈现、47次backward、27次Adam、6次局部autograd及6/6次合成checkpoint保存/读取；失败和计数补账保留。U-only非零路径输出/状态/梯度/Adam/RNG与v1 exact，准备显式引用九格原U；18项V/UV必须fresh，六波4/4/1/4/4/1，360轮/1245080更新上限，尚未执行。B_ref=B_cfg恢复cfg_adapted_v1，C.1为已执行未采用历史；单fold6合同与v1目标二7/10（MSE4、MAE3）沿用最新裁决。v2效果Not evaluated；无真实AUTH/attempt、无真实checkpoint/数据模型前向/test/训练/GPU。以下旧时点原样保留。

**当前ModernTCN v1单fold6＋EPF审计诊断（2026-10-23，统一待审）**：扩展27项/9波已完成，独立核账382 run-epochs、1,272,765更新、27次原test；736原文件/621封存payload及54份best/last CPU状态自检通过，不含CUDA恢复或训练重演。按用户最新决定，增强Urban模块/输入消融改为现有fold6单切分，旧fold1/4保留历史、旧未执行输入消融superseded。当前消融覆盖完成；UV相对U的四H test MSE/MAE为+1.1473%/+0.6637%，双指标额外收益未获支持。B_cfg保留适配原B；现场C.1已53/53封存，B_ref五EPF齐全，UV严格胜7/10格（MSE3/5、MAE4/5），新目标二数值满足、结果review仍待ChatGPT；目标三Not evaluated。只读有限CPU机制诊断支持保留U、重审V与U的直接接口，未实施下一结构。详情见同一ModernTCN专节；下列旧Pending/未完成/旧目标文字保留其当时时点。

**ModernTCN v1 首批完成审计与fold6＋EPF三臂扩展（2026-10-22，统一送审）**：原首批24项/6波技术完成，独立产物及CPU保存状态自检Passed（655文件、48份best/last只读反序列化）；核账370 run-epochs、1,038,487 updates、24次原正式test。目标一Not met，目标二/三Not evaluated；新结果与扩展实现仍待ChatGPT审核。用户批准新增批次27项：Urban F4 fold6四H×U/V/UV 12项＋EPF五市场三臂15项，9波q4，最多540 run-epochs/1,867,620 updates。22个新科学身份＋原5个EPF UV身份，原53项历史及24项输入消融保留，合并75个唯一身份；扩展批次完成0。模型/模块及原53项配置不改，仅新增精确scope与队列/汇总分派。17项CPU元数据/保存指标fixture通过，无模型前向、Adam或GPU。新字节统一待审，未commit、无可消费AUTH/新attempt，下一任务经实质审核后连续closure/实际commit绑定/AUTH/preflight/用户启动。

**ModernTCN v1 启动交接最新决定（2026-10-22）**：用户明确撤销未执行的q1/q4数值、OOM及性能探针，接受依据既有证据复用与差异评估准入Urban首批q4。历史ModernTCN-UrbanEV-F4准入concurrency=4/status=Passed及正式队列technical_complete，与本版已审CPU工程、相同L12/P1/C11/batch128/float32主干条件和U/V额外计算/反向/优化器开销共同支持本次接受；16.5MiB共享基中间量不是总峰值，不声称本版GPU峰值、串并行数值或加速比已实测。接受记录见外置 `M6-ModernTCN-UV-v1-launch-authorization-r1/resource-reuse-acceptance.json`；旧Pending及探针包保留历史，计划取消且执行0，不再作为许可阻塞。工程Passed沿用，三个效果目标仍Not evaluated。

同一用户决定已先通过原owned STOP停止TimeMixer v6 r4及后续派发，监督器/四worker退出、共享锁释放。保留12完成、4中止staging、8未启动；已保存195 epochs、journal确认554011 updates下限，未持久化尾部未知；保存12次test，无补跑/补test/恢复。原程序failure通用措辞不改，语义为用户主动停止，详见外置 `M6-Timemixer-v6-r4-user-stop-r1`。只在本ModernTCN工作区增量文档提交，21实现文件/配置及29运行依赖原字节保持。随后绑定实际文档commit生成首批24项真实AUTH与元数据preflight；六波q4/480 epochs/1485300更新、53MS与B_ref=B_cfg不变，其余29MS保留未启动。真实长训练最后由用户启动，本轮不代启，不生成正式attempt；原GPU UUID/空闲门槛、mutex/owned STOP等保护保持。

**ModernTCN-U+V v1 工程审核闭环（2026-10-22）**：按用户转达的 ChatGPT 服务器直读裁决，固定实现、来源绑定、15项CPU定向检查及训练/恢复/汇总/门禁的工程 review Passed；不包含 GPU 资源实测、CUDA恢复或真实效果。审核原包 `M6-ModernTCN-UV-v1-implementation-r1` 的 REPORT SHA-256 为 `8e3bbd0aa004c635d11e4c4a4b5738d88a2f970787516944f7ac506d5611088e`，file-manifest 为 `c21f44feee56e7767ea648d899905d89532c63d8c48ad2bd5cab195aae98598f`。本轮仅两文档增量及审核23路径普通提交，21个实现/配置/测试文件保持审核字节；原送审与失败成本不改。实际提交与逐文件SHA由独立 `M6-ModernTCN-UV-v1-review-closure-r1` 回执绑定，不递归回填本文。

保留53项MS、13格配对B和8格同版F4复用，B_ref=B_cfg=`cfg_adapted_v1`；`paper_C1_r8_v1`仍未执行。首批24项／六波q4、480 run-epochs／1,485,300更新仅为后续上限，其他29项保留，当前完成0、三个效果目标均Not evaluated。GPU资源review仍Pending；只允许既定空闲条件下的独立合成q1/q4探针，不能消费正式任务许可。本次只读核对发现TimeMixer所属监督器与四worker仍活跃，因此不执行探针、不查询GPU、不尝试取得锁、不等待或操作该训练；独立外置探针材料保留待执行。未生成真实训练AUTH/attempt，后续资源证据须交ChatGPT核验，长训练由用户最后启动。以下待审文字保留原时点。

方法来源澄清（沿用ChatGPT已核对原文，不新增模块或对照）：U基于条件特征调制与统计信息回注，加入目标条件辅助汇聚和低秩跨特征调制；[FiLM](https://arxiv.org/pdf/1709.07871)可直接适配，当前U尚未证明优于同条件直接FiLM。在同一q下，U三个投影比直接FiLM两个投影多512参数，不能声称更省参数。[Non-stationary Transformers](https://arxiv.org/pdf/2205.14415) Table 6已有DeFF统计回注对照。V属于[CondConv](https://arxiv.org/pdf/1904.04971)／[Dynamic Convolution](https://arxiv.org/pdf/1912.03458)这一条件卷积方向的受约束专家改造；参数减少伴随容量限制，不能据此宣称计算、显存或延迟已降低。以上定位不改变U/V公式、初始化、接入点或科学合同，不运行FiLM或完整专家对照。

**当前分支新增 ModernTCN-U+V v1（2026-10-22，工程统一送审）**：按用户冻结方案，从实际已提交 `0fe117517a3dff6bc4f3c66a9228a72dda06f525` 新建 `ModernTCN-U+V` worktree／`M6-ModernTCN-UV-v1` 分支。源 TimeMixer 工作区与其训练、队列、锁、产物不操作。新增独立 ModernTCN adapter、U/V、53项MS配置、训练/恢复/评价/封存接线及非执行材料；原生作者组件只读。15项定向CPU合成用例最终覆盖通过，17次用例执行，保留1次测试方法名错误及定向复验、元数据工具修正和计数器补账。累计主/子Adam 48/0、完整合成forward 130、259次呈现、backward 58，另6次局部autograd.grad；真实checkpoint/真实数据模型前向/真实训练/正式test/GPU均0。新字节待ChatGPT审核，三个效果目标Not evaluated，从0项完成开始，commit=null、review_approved=false，无真实AUTH/attempt。TimeMixer以下各历史状态原样保留；本分支详情见 [ModernTCN v1专节](#m6-moderntcn-uv-v1)。

**最新v6 r4工程审核闭环与首批启动交接（2026-10-21）**：用户确认ChatGPT已直接读取服务器实际源码、配置、测试及执行证据，r4实现与25项定向合成验收工程review Passed；原送审REPORT SHA为`99ae63eb0e4895a778469e0d9109b47eca85e09c24a6b82f8bb55b16e6d2f631`，file-manifest SHA为`5d30aec2d6d6435283b12869b26ff5d83d5a85471553de786f5f23bacbb91c14`。本轮保持20个新增实现文件的审核字节与科学合同，仅增量登记裁决并办理22路径普通commit/push、实际commit绑定、正式AUTH和元数据preflight；实际commit及结果由独立外置闭环/授权回执记录，不递归回填本文。r4仍0项完成，三个效果目标Not evaluated；53项MS及目标二10格至少7格严格胜配对B的合同不变。只授权UrbanEV F4首批24项、原顺序6波q4，最大480 run-epochs/1485300更新；其余29项MS保留待后续安排，原B只复用。真实训练由用户最后启动，本轮不运行start/supervise/worker、模型或GPU查询。以下待审/无AUTH等文字保留原历史时点；详见同一[r4专节](#m6-timemixer-v6-r4-revision)。

**当前v6 r4定向修订（2026-10-21，统一送审）**：ChatGPT已审核r3首批结果审计及限定CPU机制观察，review Passed，原REPORT SHA为`d5e7d4793ff2eb02fe2582fcc83ec7ffc00f75e99c478c0b45aa3ff349d9441b`；r3目标一Not met、目标二/三Not evaluated。按本轮唯一冻结方案新增独立`timemixer_dev_v6_r4`及入口/配置：U保留目标条件辅助控制器，只改为沿D范数保持的方向接口；V只改稳定真L轴MA3差分和逐token/head的Q/K RMS规范化。新增参数0，科学任务只保留53项MS，r4从0完成开始；r3的24完成/29保留未执行及全部历史成本不回写。25项定向合成用例最终覆盖通过，42次用例执行及初始化/夹具故障与复验保留；主/子Adam56/0、完整合成forward189/1473次呈现、反向68次、合成checkpoint反序列化16次；真实checkpoint反序列化/真实数据模型前向/真实训练/GPU均0。新字节待ChatGPT审核，r4三个效果目标均Not evaluated，无正式训练AUTH或attempt。详见同一[v6 r4增量](#m6-timemixer-v6-r4-revision)。

**当前v6 r3首批审计、机制诊断与MS范围修订（2026-10-21，统一待审）**：实际工程/训练commit为`d29cc0e63a3f741605a65db1d2208a0baa55b8d7`，正式AUTH已按用户授权物化并由用户启动；首批24项/6波完成，独立核账400 run-epochs、1207328 updates、24次原正式test，655文件/48份best-last CPU保存状态自检Passed。目标一Not met，目标二/三Not evaluated；本轮新结果/机制尚待ChatGPT审核。登记后新增CPU有限诊断560次完整前向/32960次样本呈现，复用4096条固定train/validation窗口记录及匹配原B缓存；新test/backward/optimizer/训练/GPU均0。U有完整收益但出现小门/大carrier的共适配，V注意力高度集中且独立收益不足；建议审查接口/关系几何，不自动实施或换源。用户最新决定仅保留53项MS（24完成、29未执行），24项M退出后续；新目标二只与同任务原B比，五EPF市场10指标格至少7格严格胜B，不附加每指标各70%门槛。目标一/三保留，模块形式与来源抽取限制放开，最终新机制仍由ChatGPT选择。原77项resolved、AUTH/runtime和历史时点文字不改，详见同一[r3专节](#m6-timemixer-v6-r3-submodules)。

**最新v6 r3工程裁决与精确closure（2026-10-20）**：ChatGPT已通过服务器直读审核当前r3送审字节，工程review Passed，范围为固定来源、冻结公式、完整接线、版本身份、定向合成检查、失败修复、消费核账及已声明的静态资源分析；不包含真实效果、CUDA恢复或GPU峰值实测。当前执行24路径工程closure及首批24项启动材料定版，实际新commit与逐文件SHA由外置`M6-Timemixer-v6-submodule-r3-closure-r1/`绑定，不回写旧训练身份或递归修改本文自身commit。r3真实结果尚无，目标一/二/三均Not evaluated；r2原工程/结果审核Passed、目标一Not met、目标二/三Not evaluated及历史成本原样保留。本轮不运行模型、checkpoint反序列化、GPU或真实训练；启动绑定仅为review_approved=false的待审草稿，未创建真实attempt。以下原送审/Pending文字保留历史时点，详见同一[r3专节](#m6-timemixer-v6-r3-submodules)。

**最新v6 r3固定子模块实现（2026-10-20，统一送审）**：已审核r2接口诊断文档以`007ea7ec7161c0ecdc597c9c9e4868efa5e1a811`闭环，原122文件诊断包保全。按ChatGPT选定的XLinear/TimeBridge来源与冻结合同，新增独立`timemixer_dev_v6_r3`、配置/入口/启动脚本/测试；candidate仍v6，revision为r3，r2资产不改。U是目标条件辅助混合基控制的native-head门，V是真L轴关系Q/K与原坐标Value时间加工；原TimeMixer完整路径/科学字段保留，不声称已解决r2异常。25项定向合成检查覆盖通过（首轮23/25、仅修两处错误断言并复验2项），主/子合成Adam44/0、初始工程额度120/0，逐step预记账并保留失败；真实checkpoint/数据模型前向/训练/GPU均0。21种登记张量形状验证，Urban B/U/V/UV参数70885/71838/74982/75935，V最大M单份注意力静态378 MiB而非峰值实测。29项目执行文件/固定作者依赖与两论文绑定齐全；见现有[v6 r3专节](#m6-timemixer-v6-r3-submodules)。r3效果Not evaluated、工程待ChatGPT审核，未生成真实AUTH或attempt；新实现/文档未暂存、index空，不做实现closure。

**最新v6 r2接口诊断裁决与文档closure（2026-10-20）**：用户通知ChatGPT已审核`interface-diagnostic-r1`并review Passed，范围为四份状态、登记样本、CPU eval及已实施开关干预：4次checkpoint加载/4次构造、32次完整前向/800次呈现，128条任务窗口记录/120个不同物理历史区间；test/backward/optimizer/训练/GPU均0，不包含CUDA恢复或训练重演。U消息/PDM配对差异增大已有直接证据，所测端点target gamma趋零的主因解释被削弱；offU/offBoth仍异常但不是独立B，尚未定位最初训练根因，不能推出冻结主干；V-last即时作用小不证明训练期间完全无影响。r2工程Passed、首批result review Passed、目标一Not met及目标二/三Not evaluated分别保留。既定任务内必要诊断/技术修复/复验/重试额度由ChatGPT/Codex合理安排，预先登记、实际核账并保留失败成本，不要求用户逐次批准数字；不授权效果择优重跑或本轮真实训练。以下Pending文字保留原时点，新结构按新revision独立登记。见[现有v6专节](#m6-timemixer-v6-implementation-r1)。

**最新v6 r2独立有限接口诊断（2026-10-20，新分析统一送审）**：已审核结果文档以`78ae3c3ad2fd11f84ca0d62e1de14e96fed3b319`普通commit/push闭环，原训练commit仍为`2825c690261c0c785ed401ec38c3bb1480351b8c`。随后独立读取指定4份best/last、构造4模型，完成32次CPU前向/800次呈现，固定128条train/validation窗口记录；观测器输出/持久状态/RNG exact，test/backward/optimizer/训练/GPU均0。实测last的U更新/原finest embedding RMS比约63.31和102.11，两层PDM配对差异累计倍率约7659.53和13565.77；目标gamma远离0，denorm并非所测极端放大的位置。关U/双支路仍有大输出，UV-last的V额外即时变化相对很小；不由此推断训练根因、主干损坏或freeze必要性。详见现有[v6专节](#m6-timemixer-v6-implementation-r1)及结果根`interface-diagnostic-r1/REPORT.md`。本次新诊断待ChatGPT审核；原结果review Passed范围、目标一Not met、目标二/三未评价及旧0前向账不改。新增文档保持unstaged/index空，无新结构、来源或训练许可。

**最新v6 r2首批结果裁决与文档closure（2026-10-20）**：用户通知ChatGPT已审核`first-batch-review-diagnosis-r1`，首批产物与结果review Passed，限身份、24项/6波、248 run-epochs/737045 updates/24次原正式test、封存核账及CPU保存状态审计；不包括CUDA恢复、训练重演或机制因果证明。既有r2工程Passed沿用，目标一Not met、目标二/三Not evaluated。本次只closure已审核结果文档；原训练commit仍为`2825c690261c0c785ed401ec38c3bb1480351b8c`，不改旧AUTH/runtime/checkpoint。当前r2配对不继续小修或原样重跑；保留U目标条件辅助交互需求并重审接口，V能力/位置/来源交回ChatGPT。随后授权的四状态有限接口诊断独立记账，新机制结果待审核，新来源/公式/组合尚未冻结；不回填旧审计的“0真实前向”。详见现有[v6专节](#m6-timemixer-v6-implementation-r1)。以下送审/Pending等均保留各自历史时点。

**最新v6 r2首批完成后审计与可行性分析（2026-10-20，统一送审）**：工程已closure到`2825c690261c0c785ed401ec38c3bb1480351b8c`，用户批准的r2首批24项/6波已完成，独立核账248 run-epochs、737045 updates、24次原正式test；655文件/552封存payload及48份best/last CPU状态自检Passed。目标一逐fold双指标Not met，目标二/三Not evaluated。新的关键证据是U8/8、UV8/8在best后均出现过≥100倍best validation MSE的恶化，B/V各0/8；U/V参数均确有学习，不能归因于零初始化失活。U有局部完整收益但需较大表示接口改造，当前V末端时间子算子的继续投入依据不足，建议交ChatGPT重新考虑分工/位置/来源，不机械小修。详见[现有v6专节](#m6-timemixer-v6-implementation-r1)本轮增量。当前新result/机制报告待ChatGPT审核；本轮无真实CSV读取、新前向/梯度/optimizer/GPU操作，无新候选、许可或训练。以下送审/未训练/Pending保留原时点。

**最新v6子模块边界修订（2026-10-20北京时间，r2统一送审）**：用户新增“来源block内部子模块”抽取边界后，同候选`timemixer-uv-dev-v6`收窄为目标条件化router聚合—分发核心U与串联非线性深度时间算子V；替代原完整TSA/Block送审版，不是原实现技术失败，不新建v7。新revision、执行来源/配置/模板同步；32项本轮定向CPU检查通过，新增合成Adam主87/子0（新上限120/0），旧39项/46次及主99/子8证据原字节保留。v5未恢复，仍4 completed/4 staging、79保存epochs/138120 journal更新且尾部未知；不重复STOP、不判中断批次Not met。v6效果Not evaluated，新字节待ChatGPT审核、真实训练未授权；全部unstaged/index空，无closure或真实许可。见[现有v6专节](#m6-timemixer-v6-implementation-r1)r2增量；以下旧时点文字保留历史。

**最新v5用户中止与v6联合实施（2026-10-19，M6-Timemixer）**：已先按本批PID/start/runtime归属调用原STOP，监督器及4worker退出、锁释放、未派下一波。原因是`USER_REQUESTED_STOP_FOR_DESIGN_REVISION`，不是技术故障或效果失败。v5保留4个completed和4个staging，已保存79 run-epochs/journal确认138120更新，未持久化尾部未知；正式test完成4次，批次未完成、目标一Not evaluated。详见[v6专节](#m6-timemixer-v6-implementation-r1)。新`timemixer-uv-dev-v6`已完成来源子模块抽取、两项内部改动、训练/恢复/封存/指标接线及39项定向CPU覆盖，主/子合成Adam99/8、上限200/8逐step前检查；首轮参照输入错误已单项修复复验，不放宽exact或公式容差。v6新字节待ChatGPT审核、效果Not evaluated、训练未授权；停止v5不授权恢复，旧来源/源码/配置/产物与负向记录保留。以下v5启动、未训练、Pending等保留原历史时点。

**最新v5原论文来源补齐（2026-10-19，M6-Timemixer）**：用户提供的`paper/crossformer.pdf`已按SHA/21页核验并完成定向方法对照，见下方现有[v5专节](#m6-timemixer-v5-implementation-r1)增量。用户通知ChatGPT已实际阅读并确认U无需结构返工，v5模型/训练接线及原工程证据review Passed；本轮仅来源绑定、resolved来源SHA、delivery测试及两份文档更新，新字节仍待审核。10项无模型来源/交付复验Passed；模型与科学字段不变，未重跑38项，v5效果Not evaluated、真实训练未授权。以下HTTP403/缺论文/Pending保留原时点，不代表当前原件仍缺失。

**最新v5内部接入联合送审（2026-10-19，M6-Timemixer）**：用户采用ChatGPT固定的Crossformer/ModernTCN来源与公式，`timemixer-uv-dev-v5`已完成分段目标条件化变量交互U、潜在时间细化V、完整训练/恢复/封存/汇总接线及38项定向CPU验收，见[v5专节](#m6-timemixer-v5-implementation-r1)。这不是v4 repair：U插入最细embedding后、首个PDM前，V插入最后PDM后、原future_multi_mixing前；off/off直接作者路径。Urban参数B/U/V/UV实算70885/80485/88229/97829。Crossformer固定源码/Apache-2.0已取得，但官方PDF返回403，论文阅读未齐，未声称论文审核Passed；按用户例外继续独立实现与CPU验收，真实训练入口保留来源阅读检查。ModernTCN复用43页正式PDF并对照3.1/3.2/附录G。主/子累计合成Adam251/24（含失败复验及已披露的初始主预算超2），真实训练/真实test新前向/GPU均0。v5效果Not evaluated，新字节ChatGPT review Pending；无真实grant或启动。v4结果/机制在原报告声明范围已获用户通知接受，不等于ChatGPT重载checkpoint或CUDA恢复；旧目标一Not met、目标二/三未评价和所有负向记录保留。

**最新v4完成后统一审计与完整诊断（2026-10-19，M6-Timemixer）**：合法训练commit `831f6192ff48ecd84edaf2302496f48edf941109`的24项已完成，独立复算310 run-epochs/963215 updates；655文件与48份best/last CPU状态自检Passed。详见[v4完成后专节](#m6-timemixer-v4-postrun-diagnosis-r1)。本轮只补v4完整validation/test各24次离线诊断，48项均通过限定scope；旧B/v3完整数组复用，原正式test_calls=1及全部产物不改。fold1 MSE组合排序成立而MAE不成立，目标一整体Not met、目标二/三Not evaluated。采用头真实动态，U减轻fold4低历史均值代价但削弱fold1收益，V/UV仍有状态内MAE代价及共训补偿；不据此冻结主干或自动再加门。本轮result/机制新包待ChatGPT综合审核。新模块不必残差或输出层，TimeMixer backbone不变；来源检索、选择、具体结构与插入点由ChatGPT裁决，Codex本轮未选新来源、实现v5或训练。以下未训练/Pending保留原时点。

**最新v4联合实现送审（2026-10-18，M6-Timemixer）**：依据用户采用的ChatGPT结构合同，`timemixer-uv-dev-v4`已完成独立模型、训练/恢复/封存/汇总接线及40项定向CPU合成验收。保留v3的SOFTS/APT修正提案，新增各自54/22维采用分数，与固定0分“不修正”选项竞争；没有近常数硬mask、新来源或训练政策变化。详见[v4统一专节](#m6-timemixer-v4-implementation-r1)。主/子合成Adam更新81/8，原B关闭与恢复exact保持；v4效果Not evaluated、新实施字节ChatGPT review Pending、未授权真实训练及Git closure。此前完整split方法与主要结论按用户交接在声明范围内已获接受，不宣称ChatGPT独立重算全包SHA或网络端；旧失败、诊断访问和各时点Pending原样保留。

**最新完整split续接与误差定位（2026-10-18，M6-Timemixer）**：用户在旧停止后明确批准仅本次使用`cpu_gpu_fullsplit_diagnostic_v2`，界为`abs(cpu-saved)<=1e-6+1e-5*abs(saved)`。旧1项数组复用、新增63项完成，64项均通过新政策；旧1e-6检查false、51份停止材料和常规数值表不改。累计validation32/test32、22584个CPU batch/2886400次呈现，33次best加载（首个B重载只做test），backward/Adam/GPU均0。见[续接与完整误差定位](#m6-timemixer-v3-full-split-error-continuation-r1)：fold4历史低均值/低波动占比增加，组内相对误差变化同时存在；test输出修正更正，near-constant组在两split均有直接残差MAE代价。正式成绩仍用原GPU，目标一Not met、目标二/三Not evaluated；新CPU分组不等于GPU逐样本等价。只提出待ChatGPT裁决的历史可见增量风险控制需求，未实施v4/选择新来源/训练或closure。以下停止和旧review快照保留原时点。

**最新完整split诊断停止边界（2026-10-18，M6-Timemixer）**：用户授权32份既有best各一次完整validation/test，计划64个过程；首个第二轮B fold1/H3 validation已导出，MSE相对原记录差`2.0188995366599016e-6`，超过预登记归一化metric绝对界`1e-6`，后续63个过程按合同停止。窗口/标签/scaler/marks精确核对通过；尚不能将差异直接认定为CPU/GPU舍入或原训练错误。不放宽容差、重推或据此作fold4归因。已执行125个CPU batch/15950次呈现、1次完整validation，完整test模型推理0；数据核对确已读取fold1/H3的test前缀，分账见[完整split专节](#m6-timemixer-v3-full-split-error-review-r1)。原24项训练与既有效果结论不变，本轮材料待ChatGPT审核，不实施v4或closure。

**最新v3首批审计与机制诊断（2026-10-18，M6-Timemixer）**：v3实现/39项CPU及固定q4方案已获ChatGPT审核并closure，用户批准的24项已在`33e92b150a439ad5dd3d3298e0244835afa9ccd5`完成；独立复算318 run-epochs、931047 updates。本轮655文件与48份best/last CPU审计自检Passed；目标一逐fold双指标Not met，目标二/三Not evaluated。固定旧样本的v3诊断及改造可行性见[统一专节](#m6-timemixer-v3-postrun-diagnosis-r1)：支路真实生效，存在主干共同适配/补偿与典型、大误差权衡；不支持直接按“失活/原型塌缩”再做单点小修。本轮结果及机制新材料待ChatGPT综合审核，不实现v4、不选替代来源、不训练、不单独closure文档。以下实现送审/未训练/Pending保留原时点，由本节说明当前现场。

**最新v3完整实现送审（2026-10-17，M6-Timemixer）**：用户已接受v2结果/机制报告的声明范围，并由ChatGPT选定SOFTS/APT新输出结构。`timemixer-uv-dev-v3`已实际完成来源审计、原B后并行输出支路、独立训练/恢复/汇总接线及39项CPU验收；主/子合成Adam更新80/8。见[v3统一专节](#m6-timemixer-v3-implementation-r1)。v1/v2目标一Not met保留；v3工程自检Passed、ChatGPT新字节review Pending、Git closure和真实训练未执行、效果Not evaluated。非执行启动模板不构成训练许可；以下“待选择来源/v2新结果Pending/未训练”等保留各自时点，最新状态由本节覆盖。

**最新v2首批完成审计与机制对照（2026-10-17，M6-Timemixer）**：同源v2实现/32项CPU审核及精确closure已完成，实际训练commit为`553332e5cf73a66a7859f4d51b26905667d21c63`。用户明确批准的24项已完成，318 run-epochs、915691 updates；本轮artifact及48份best/last的CPU审计自检Passed，目标一逐fold双指标数值Not met，目标二/三Not evaluated。固定旧样本的v1/v2对照及可行性报告见[统一审计诊断专节](#m6-timemixer-v2-postrun-diagnosis-r1)。U限幅有效、仍有趋势head放大；V已利用新增tau却未形成稳定联合收益。本轮首选保留U v2的正向信号，V交回ChatGPT综合重审，不冻结v3或替代来源。新结果/机制review Pending，不代表ChatGPT已读取新字节。以下“v2未训练/仅实现/Pending”等保留各历史时点；本轮只增量修改本分支两份文档及外置证据，不单独closure、不启动后续任务。

**现行同源v2实现送审（2026-10-16，M6-Timemixer）**：用户通知机制证据及最小建议已获ChatGPT审核，批准实施U实际残差限幅、V补充目标趋势上下文。独立候选`timemixer-uv-dev-v2`已完成模型及训练接线、32项同字节CPU验收，见[同源v2合同](#m6-timemixer-v2-implementation-r1)。v1源码/配置/结果/诊断保持原字节；此前两份文档增量与本轮v2统一送审，当前实现review Pending，不先单独closure。v2真实训练未执行、三个效果目标Not evaluated；v1原/新目标一Not met保留。以下“仅建议、未实现第二版”等文字是前轮时点。

**现行诊断边界（2026-10-16，替代指令）**：现有U/V的受限CPU机制诊断已完成，见[诊断职责与送审](#m6-timemixer-mechanism-diagnosis-r1)。本轮只提出一组最小改造建议，未实现第二版模型；由ChatGPT先综合决定是否值得改。若需U2/V2，新来源论文的检索、阅读、选择及组合设计必须回ChatGPT，Codex不自行选源或植入。首批原/新目标一仍Not met，目标二/三Not evaluated；诊断不替代完整split效果或最终结果审核。此前撤销的诊断指令不再授权，本轮以256窗口、9路径、无梯度的新合同为准。

**现行首批完成与结果后口径（2026-10-16，M6-Timemixer）**：首批24项已在`437b43b5ace68329ceb5a18cf75952baaa9103c4`完成，累计297 run-epochs、909136 optimizer updates。Codex完成只读artifact审计及48份best/last的CPU内容核查，自检Passed；本批ChatGPT result review Pending。目标一原八格平均与用户本轮新定的逐fold四H平均均为数值Not met；目标二/三Not evaluated。见[首批审计与结果后分析](#m6-timemixer-first-batch-review-r1)。以下“尚未启动/未closure/Pending”等旧定位保留其时点，不代表当前现场；不因效果差重跑，不自动启动其余53项或补fold。

**现行GPU查询修复（2026-10-16，M6-Timemixer）**：双指标12路径审核已Passed并closure至`f48c9104913ca9ab9f38bff605fc6cf3657126f9`。用户SSH、ChatGPT Desktop Commander及本轮Codex均已成功完成GPU管理查询，实际耗时分别为19.796秒、13.166773566秒、13.073184480秒，证明原10秒上限过短。本轮只将候选启动查询改为60秒，最多3次且仅超时重试不变；9项无模型复验通过，源码/绑定增量待审核，见[查询修复专节](#m6-timemixer-gpu-timeout-repair-r1)。不再将此前超时解释为硬件故障或要求先联系管理员，不恢复强制serial/q4 probe；旧记录保留。首批24及第二轮/双指标合同不变，长训练尚未启动、无可消费许可。

**现行用户合同（2026-10-15，M6-Timemixer双指标）**：MSE/MAE均为硬要求，目标二采用两个指标各自至少8/11改善的方案A；首批UrbanEV-F4的24任务已确认，见[现行专节](#m6-timemixer-dual-gate-r1)。第二轮完整训练协议不变。此前runner三项修复review已Passed，并已精确closure至`05d254341c9b5e63c3f5cd0499e6ffd7933d1440`、三端0/0且clean；本轮双指标接线待ChatGPT审核、未closure。q4资源准入尚未最终核准，GPU0 UUID/余量未知，无真实训练许可或启动。下列较早“单主指标未定/首批待确认/Needs repair/Pending/未提交”均为各自时点快照，由本专节覆盖当前合同。

**最新修复定位（2026-10-15，repair-r1）**：ChatGPT已直读上一轮18文件及21/13通过日志，runner review为Needs repair，不授权closure/真实训练；首对U/V模型review仍Passed。本轮仅修复监督器拒绝请求的所有权边界、完整恢复前校验、波次/整批精确任务核账，见[本节修复记录](#m6-timemixer-runner-repair-r1)。第二轮协议、科学模型、77项范围和三个效果目标不变；修后字节待ChatGPT复审，旧自检通过记录保留。

**最新定位（2026-10-15，M6-Timemixer训练接入）**：用户已选择第二轮完整协议，第三轮正式实验已完成；本分支已实际实现独立候选训练链路，见[最新接入合同](#m6-timemixer-runner-integration-r1)。首对U/V实现、迁移及此前6文件准备范围的审核结论沿用用户通知；本轮新增接线字节待ChatGPT审核。以下较早“协议未选/第三轮未完成/Pending”均为当时快照。真实开发训练未启动，效果目标Not evaluated；主判指标、实际启动批次、资源绑定及审核后Git closure仍待完成。

**最新定位（2026-10-11，隔离分支 M6-Timemixer）**：本轮用户决定及首对TimeMixer U/V实现合同见[§0.1新增专节](#m6-timemixer-uv-dev-v1)。第三轮生产仍独立推进，以下旧正文中的“当前/候选未提交/未启动”保留其历史时点，不用于推断生产现场状态。依据本次用户通知，首对U/V的ChatGPT implementation review Passed，281项CPU证据已审核；本轮工作区迁移自检通过、迁移增量review Pending，Git closure未执行、真实开发实验未执行、三个效果目标Not evaluated。

本文件替代此前的 `AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md`，作为后续实现、实验登记和论文写作的唯一权威方案。旧版及更早方案移入 `docs/archive/plans/`，它们只保留历史记录，不得参与当前实现决策。

读取协作渠道（用户本次确认，M4 §69）：ChatGPT 优先通过 Remote Desktop Commander 从服务器直读本 canonical 和当前唯一 milestone，默认无需上传 Project。Codex 继续报告相对路径、变更类型、完整 SHA-256 和摘要；未由 ChatGPT 实际读取的修后版本不得宣称已核验。连接失败时采用可核对至对应 SHA 的片段/diff 或临时上传 fallback，旧上传记录保留历史。直读不改变权威优先级，也不授予任意服务器写入、test/checkpoint 读取或模型/训练启动权限。

以下仓库与开发身份保留本方案初始定位时点；其中“当前”不代表本轮N的最新阶段或执行状态，真正当前总览见§0.1。

当前仓库与开发位置：

```text
仓库：https://github.com/tlxx22/AMD
可执行冻结基准：amd_reproduced_baseline_v1 -> fa9665627e6fcfb1d0c2bc22d943ca9666304fd6
论文语义审计锚点：AMD-paper-norm-wd-ddi-v1 @ 5a718d5
开发分支：AMD-paper-repro-custom-modules-v1
M3 工程候选时间 variant：el-amd-pmcr-teb-v1
M4 外生模块状态：TimeXer-inspired TEB 与 CrossLinear-inspired CCE 均已触发有限开发停止线；Sonnet / Multivariable Coherence Attention（MVCA）S2 target residual 的 production capability、implementation review 与 Git closure 均已完成，ETTm1/UrbanEV 16-run paired development 得到 positive development signal，S2 adequacy gate 已 Passed，现仅是 M4 leading development candidate
时空模型 variant：st-el-amd-hst-sadr-sc-simgca-v1
```

`5a718d5` 仅用于解释 paper-close 语义演变；所有数值等价测试、基准重跑、checkpoint 对照和后续实验，统一以不可变标签 `amd_reproduced_baseline_v1` 指向的 `fa96656...` 为唯一可执行基准。不得在实现阶段同时存在两个“基准真值”。

决策优先级：

```text
本 v2.1-R1 及用户后续明确确认
    > amd_reproduced_baseline_v1 上 models/tsAMD.py 的实际 forward
    > 六篇来源论文的模块边界
    > 归档旧方案
```

本方案遵循以下工程约束与用户选择的创新组织策略；其中近期来源模块的数量与组织方式是用户策略，不是已核实的学校或导师硬性要求：

1. 第三章以完整 AMD 为时间基准；
2. 在 AMD 上加入至少两个来自近三年正式论文、并经过明确修改的模块；
3. 第四章以 HSTGCN 类地理—需求异构空间结构为基准；
4. 在空间基准上加入至少两个来自近三年正式论文、并经过明确修改的模块；
5. 每个模块都有独立开关、独立消融、同输入基线和可追溯来源；
6. 第三、第四章均进行多数据集、多模型比较；
7. 除明确登记的 development-only 数据集外，结构和超参数只依据训练集与验证集；正式评价数据集的测试集只在方案冻结后使用；
8. 新增模块全部关闭时，增强入口必须与冻结 AMD 在相同权重、`eval()`、相同输入下数值等价；
9. “模块临时关闭”可用于排障，不能冒充两个来源模块已获验证；两个近期来源模块是用户当前创新组织目标。若有限开发失败，保留失败证据和真实来源，后续变体或来源调整须依用户决定，不因数量目标自动新增候选或实验。

## 0.1 现行阶段顺序与历史治理边界

| 新会话标题/阶段 | 当前职责 | 历史映射 |
|---|---|---|
| 大论文 07｜M7 第四章开发与实验 | 原216项、v2/v3各12项、v4 32项、v5 22项及v6 27项已封存，累计321开发test；v6实现/closure/AUTH及用户启动已完成，本轮27项技术文本核验通过；用户仍不满意PEMS效果，主比较/三项同版消融/训练成本及机制诊断与文档增量待ChatGPT审核，效果由用户判断，M7未Closed |
| 大论文 08｜M8 论文正文、图表与结果分析 | 跨章节正文、图表与论文结果叙事 | 旧M12职责归新M8 |
| 大论文 09｜M9 终稿审校、复现材料与答辩 | 全文审校、复现交付、答辩 | 旧M13职责归新M9 |

M0–M6历史编号/名称/产物保持。M7仅维护`docs/milestones/M7_ch4_development_and_experiments.md`，不建M7-A/B或逐模块milestone；实施/必要验收/准备/结果与匹配消融按同阶段轮次衔接，不能照旧编号再设多级人工门槛。正式负载仍须具体批准矩阵和实际版本绑定，由用户最后启动。

### 0.1.H 历史候选、阶段顺序与性能治理记录

以下含日期的“最新/当前”及旧M4–M13表述保留原时点，阶段组织以本节上表/§19为准；历史失败、科学阈值和已完成成本不重写。

<a id="m6-timemixer-runner-integration-r1"></a>
### M6-Timemixer最新合同：第二轮协议与实际训练接入（2026-10-15）

<a id="m6-timemixer-v4-implementation-r1"></a>
<a id="m6-timemixer-v6-implementation-r1"></a>
<a id="m6-timemixer-v6-r3-submodules"></a>

<a id="m6-timemixer-v6-r4-revision"></a>
**2026-10-21工程审核裁决、真实绑定与启动边界增量**：本轮用户传达ChatGPT对上述实际送审字节的工程review Passed，适用实现、完整接线、版本隔离、定向验收及保留的失败/消费证据，不包含真实效果、CUDA恢复或GPU峰值实测。沿用25项定向验收及原消费账，本轮不重新执行模型验收，不改变U沿D范数保持接口、V稳定MA3差分/逐token-head Q/K RMS及局部float64统计和float32点积/softmax；不改训练、数据、选best、早停或test-once政策。目标一逐fold四H等权双指标严格排序、目标二五EPF市场10指标格至少7格严格UV<B、目标三同r4八格双指标两条路径均沿用；r4效果仍Not evaluated，不借用r3成绩。

本次只提交已审核20个新增文件及两份权威文档增量。原实现包原字节保留；实际closure commit、逐路径SHA和三端/clean检查置`M6-Timemixer-v6-submodule-r4-review-closure-r1/`，正式AUTH、preflight及操作说明置`M6-Timemixer-v6-submodule-r4-launch-authorization-r1/`。用户已授权物化review_approved=true的首批真实许可：UrbanEV F4、fold1/4、H3/6/9/12、U/V/UV，按fold1 U、fold4 U、fold1 V、fold4 V、fold1 UV、fold4 UV六波，每波最多q4；最大480轮/1485300更新。fresh seed2024、L12/P1/batch128、原B配对不变，默认不恢复；29项其余MS仍保留但未纳入本批授权，24项M历史不删。正式元数据preflight仅核验Git/配置/来源/授权/任务/data stat，不能称GPU准入或真实训练；未来启动仍由原监督器检查UUID/余量/锁和STOP归属，GPU查询60秒、最多3次、仅TimeoutExpired重试。启动命令交由用户执行，本轮不创建真实attempt。后续若需换模块，仍回ChatGPT作结果分析、文献比较和选型。本条是新增裁决，以下原送审文字保留历史事实。

**2026-10-21：r3审核裁决与单一r4方向保持/关系规范化修订**

用户传达ChatGPT已实际读取r3统一REPORT（SHA `d5e7d4793ff2eb02fe2582fcc83ec7ffc00f75e99c478c0b45aa3ff349d9441b`），首批结果审计和限定状态/固定train-validation样本的机制观察review Passed；不包含CUDA恢复、训练重演、test逐样本或训练根因证明。原r3为400 run-epochs/1207328 updates/24次正式test，目标一Not met，目标二/三Not evaluated。以下旧待审文字保留当时事实。本次不单独closure文档；与r4完整接线共同送审，HEAD仍为原`d29cc0e63a3f741605a65db1d2208a0baa55b8d7`。

r4 candidate仍`timemixer-uv-dev-v6`，revision分别为`xlinear_vgm_direction_preserving_native_carrier_v6_r4`、`timebridge_stable_time_residual_head_rms_qk_v6_r4`，fusion仍`finest_post_pdm_v_then_native_head_u`。r3/r2源码、配置、AUTH/runtime、训练产物和证据保留；新包/入口/启动脚本/配置独立命名r4。U控制器初始化/aux basis的AST与r3一致，K8/有序aux/显式target/跨P共享不改；只在finest时间映射后、原native projection前计算`v=m*z; z_star=||z||2*v/||v||2`，零z恒等。范数仅沿D；bias、趋势和其他尺度不门控。用float64局部`logsigmoid`共同尺度抵消及缩放范数，原参数/主干仍float32；居中等价写法保留初始exact及门梯度，无gate==1旁路、无epsilon/门下界/额外增益/detach。非零z若出现数值零分母或不可表示输出明确异常。相对重标门与原m观测分别标明。它取消U整体调幅，不限制carrier绝对范数、不消除网络或门全部尺度自由度；可能删除有益幅度信息。

V保持原位置、4×8无bias Q/K、raw Value、`alpha=.5*tanh(a)`及初始化，只将关系输入改为`((G-Gprev1)+(G-Gprev2))/3`后detach，并在每token/head沿8维用`sqrt(mean(q²)+1e-6)`规范化。RMS统计局部float64避免平方溢出，点积/softmax及Value聚合在原训练float32；无可学习温度/affine/Value-output projection/FFN/BN。首行和常值残差exact零，首query均匀；L12/96的通用pmax界约0.962994/0.750818，仅数学性质。差分式改变浮点舍入，明确属于r4，不冒称与r3逐位等价；soft attention或熵增加不等于独立V有效。U范数保持是项目修订，V规范化仅借鉴机制依据，不称原QKNorm或完整Swin V2。固定XLinear/TimeBridge/TimeMixer来源与许可继续绑定，未选择替代模块。

外置`M6-Timemixer-v6-submodule-r4-implementation-r1/`保存来源分类diff、几何证据、测试/失败/消费和启动方案。16组旧U/UV validation数组独立复算平均cos(z,mz)范围0.608615–0.715824，g样本CV范围0.145529–0.252952，并保存cos/g/1g和W(mz)、gWz、差值分布及数组/weights SHA；只做数组运算，不加载旧模型，不证明g无用或导致泛化失败。25独立工程用例最终覆盖通过、42次执行、0 skip；预算主Adam96，实际56，子0；47次合成构造/189次完整前向/1473呈现、222次U/V模块调用、66次Tensor backward+2次autograd.grad、28个optimizer实例、16次合成checkpoint反序列化。首轮新夹具路径漏迁移在读取保护前拦截（已发生16更新保留），只将本轮误置新夹具移入r4失败证据，原r3文件未覆盖；float64初始恒等舍入用居中等价式修复；恢复fixture漏fold由身份保护拒绝，补齐后复用保存合成状态复验，未追加训练。失败日志、执行快照和实际消费保留，未放宽断言/容差或修改科学公式。

新resolved只保留53项MS：目标一24、Urban UV F1/F2/F3目标三24、五EPF目标二5；13格原B和8格同r4 F4复用；总规划上限按保留任务重算1060轮/2999100更新，顶层预算漂移明确拒绝，未改子任务参数。逐任务原profile/data/scaler/marks/L/P/H/seed/batch/Adam/OneCycle/MSE/strict-validation-best/patience/test政策不改，原77项r3配置不改；24项M退出后续但历史不删。新目标二仍10指标格中至少7格严格UV<B，平局不计、缺项不缩分母，分别报告MSE/MAE比例但无各自70%门槛；不与全部baseline比。目标一逐fold四H等权双指标`UV<U<B且UV<V<B`；目标三原八格双路径，不能拿r3 F4填r4。r3历史已完成24/保留29未执行与r4零完成分别核账，r4三个目标均Not evaluated。

参数与r3相同：Urban F4 B/U/V/UV为70885/71838/74982/75935；U953、V4097，新增加参数0。U接口额外O(BRPD)，不物化BRPDK；V注意力按真实MS B×4×L²核账，局部float64增加开销，静态张量量不称GPU峰值。仅准备首批24项/原6波q4/480轮/1485300更新的非执行模板（commit=null、review_approved=false、恢复false）；配置与29执行依赖绑定，未来GPU UUID/余量/全局锁/STOP和60秒最多3次仅超时重试不变。只做waves/语法/未授权拒绝等静态检查，不称正式授权或GPU preflight通过。新实现review后，后续同一工作任务完成精确closure、实际commit绑定、正式AUTH/preflight及用户最终启动，不再拆机械二次送审；本轮不实现其他方案、不长训练、不执行其余29项或M7。

**2026-10-21首批完成、独立审计与机制证据（新内容待ChatGPT审核）**

实际closure/训练commit为`d29cc0e63a3f741605a65db1d2208a0baa55b8d7`；真实授权`M6-Timemixer-v6-submodule-r3-launch-authorization-r1/AUTH.json` SHA为`e03eeb5bacaeef889c77dc995ec6a87b2fbb4d0aa5ca9eba67cb1fe7648797f3`，已由用户启动。结果根`timemixer-uv-v6-r3-development-runs/urbanev-f4-f1f4-uv-v6-r3-first-batch-v1`，attempt为`urbanev-f4-f1f4-v6-r3-first-r1`。本批24项/6波、400 run-epochs、1207328更新、24次原正式test已独立复算；655文件Python/系统checksum、552封存payload、48份best/last CPU状态与Adam/OneCycle/严格best/journal/RNG自检通过。owner及末波worker退出，staging空，无failure/STOP；progress末次RUNNING与77项summary Partial均保留历史语义。不是CUDA恢复或训练重演。既有工程review Passed沿用，本轮结果与机制review待ChatGPT；r2原结果/负向证据及248轮/737045更新等历史成本不变。

原GPU保存未舍入成绩按逐fold四H等权：fold1 B/U/V/UV MSE为0.8799985234060477/0.7206958863319872/0.8924394982140433/0.7119601142900644，MAE为0.6812829584677625/0.6287908757276733/0.6883908202425839/0.6214121662545837；fold4 MSE为0.44521339011192423/0.4349178033873237/0.4509637957904126/0.4295493141718626，MAE为0.4707588790697806/0.4790179365940449/0.47552954185157986/0.47754034993244965。UV平均两fold均优于U，但V均值未胜B，fold4增强臂MAE未胜B，故目标一Not met。UV在f1/H6、f4/H3存在双指标局部代价，不被均值掩盖。目标二/三未执行，仍Not evaluated。r3 U/V/UV在best之后保存的validation MSE最高/best仅1.119965/1.066015/1.075966，没有复现r2百倍恶化；不排除未保存中途瞬态。

新外置包为该结果根`first-batch-review-diagnosis-r1/`。预登记后只读反序列化审计48份状态，另诊断24份best，合计72次；模型构造48次。复用已核验旧固定16节点×16时间grid的train/validation缓存，共4096任务窗口记录、992不同物理历史区间；匹配原B16份trace复用，另8份B best仅SHA扫描、0反序列化/0前向。核心及观测一致性合计560完整CPU前向/32960呈现，非32960独立样本；新test/backward/optimizer/Adam/训练/GPU/真实CSV解析/scaler拟合均0。24模型观测器输出/输入/持久状态/RNG exact；原Normalize临时缓存与持久状态区分。7项工具检查、32组U/32组V保存张量原float32图exact及分组算术通过。首轮双精度重排式与float32输出之差的检查超界保留；修正比较对象为原运算顺序exact，没有提高容差、改模型或重推。另一次展示环境缺numpy成本0，改用既定amd环境，记录保留。

本批实际B已有C→D混合、历史marks、两层PDM、12/6/3多尺度及完整时间映射，不能说没有变量/时间建模；L12/P1/H偏移、target-only及节点样本轴不混淆。固定样本中U门很小但随样本/latent变化、辅助局部输出敏感性非零，同时carrier很大；关U后的路径异常说明共训状态依赖幅度补偿，不是独立B损坏的证明。目标gamma远离0，当前denorm不是奇异放大主因。V多数非首query近硬选择，Q/K/alpha确有学习和非零输出作用；UV有部分即时增益，但完整V单臂证据弱。大关系尺度也使首MA3数学零行的float32残余在部分UV产生非均匀注意力，保留现象，不判作已定位训练根因。没有测到梯度冲突或r3 test尾部；所测validation低历史状态多改善，不能照搬旧候选低需求正偏解释。U值得保留目标条件交互需求并重审幅度接口，V需重审关系几何/预测端作用；外置报告仅给一组未实施、未冻结、可反驳的机制建议，最终由ChatGPT选择。

**用户最新科学决定，替代较早范围和目标二/模块形式约束**：逐原ID映射77项为53项保留MS＝Urban F4目标一24＋Urban UV F1/F2/F3目标三24＋PJM/NP/BE/FR/DE MS H24五项；24已完成、29保留未执行。六M域×四H的24项退出后续执行，历史记录/成本不删、不转为新MS，已绑定77项resolved不原地改写。新目标二“除UrbanEV以外的数据集有70%以上的指标最优”，用户补充明确只与同任务原B比：dataset×H×metric为格，MSE/MAE各一格，当前10格至少7格严格UV<B；相等不计、缺项不从分母删除；分别报MSE/MAE比例但不追加两者各自≥70%的硬门槛。五格B采用身份已核对，不与全部baseline比赛、不跨轮择优；原11域/各8域目标二退休。目标一仍逐fold四H双指标UV<U<B且UV<V<B；目标三仍两fold八格双指标F4<F2<F1且F4<F3<F1，同版F4才可复用。未执行29项不自动获准。

新U/V不强制或禁止残差；取消魔改程度、必须顶会来源小改及必须抽取block内部子模块的普遍前提，允许有依据的原创轻量模块。每项仍须解释任务缺口、计算、输入输出/位置、复杂度与验证，不能以堆层/参数代替机制。TimeMixer增强主线及可追溯原B保留；不因此修改数据、loss/LR/seed/选best/评价或test开发反馈政策。新来源、原创机制及最终组合仍回ChatGPT；本轮没有选源、实施新结构、生成AUTH、训练剩余29项或进入M7。

以下2026-10-20送审/草稿/尚未训练等文字保留当时事实；本次只修改两份权威文档并保持unstaged/index空，原源码、配置、成功artifact与历史证据保持，完整报告/消费/样本/激活/范围映射及前后SHA/patch集中于上述唯一外置包。

**2026-10-20工程审核裁决与closure增量**：用户明确传达ChatGPT服务器直读统一裁决：v6 r3工程review Passed。已审核原包`M6-Timemixer-v6-submodule-r3-implementation-r1`的REPORT SHA为`f449ffb33f473960f9ce4a8f4e00df7f9740baf1f0b804c9f8303b4a2cca2837`，file-manifest SHA为`8441222cf7370da62d0feb034d92590209fcee4661e086e238e1d19247dc8461`，complete/incremental.patch SHA均为`8131829734c28e7a3c4e6a6e2639cb9a0756d73f75211ab9284a15fdbecd8819`，evidence-manifest SHA为`f1ef0d80ecb39d1c4c8a5cd688a1d656767008e7c406d3f551303a8e2e404921`。范围为固定来源/冻结公式/完整训练恢复评价接线/版本身份/定向合成检查/失败修复/消费核账/已声明静态资源；不是效果、CUDA恢复或GPU峰值验证。25独立用例最终覆盖通过、27次执行，首轮两处断言失败与对应修复/复验成本保持；主/子合成Adam44/0、完整合成forward193/backward44，真实checkpoint反序列化/真实数据模型前向/真实训练/GPU均0。本轮沿用上述证据，不重跑模型或旧套件。

资源字段说明：原封存资源表的`K`来自`time_mark.K`（历史native marks维数），不是U混合基数或V头数；本版明确`u_basis_count=8`、`v_heads=4`。这只是closure说明，不改原资源表、模型或测试，也不将最大M的batch1检查外推成batch128/q4峰值通过。已审核22个新增实现文件保持原字节，仅本文及唯一M6增量登记审核裁决。24路径普通提交/push后，实际H3、三端0/0/clean、逐文件SHA与本轮前后文档快照保存在独立closure根；原送审包封存不改。

首批启动准备限UrbanEV F4、fold1/4、H3/6/9/12、U/V/UV、seed2024，按fold1-U/fold4-U/fold1-V/fold4-V/fold1-UV/fold4-UV共6波q4，最多480 run-epochs/1485300更新，B只复用原8格。独立`M6-Timemixer-v6-submodule-r3-launch-preparation-r1/`仅存绑定实际H3的AUTH待审草稿（review_approved=false、恢复关闭/空列表）、任务/资源/操作材料；resolved.execution_authorized=false及历史preparation_head不改。真实启动仍须核验UUID/余量/全局锁、60秒最多3次且仅超时重试；本轮不查询GPU、不启动监督器/worker、不生成真实许可/runtime/owner/children或attempt。r3三目标Not evaluated，r2结果/负向证据保留，其余53项不执行。

#### v6 r3：XLinear辅助基门控与TimeBridge真时间关系子算子（2026-10-20，实施待审）

**身份与来源**：candidate=`timemixer-uv-dev-v6`；u=`xlinear_vgm_target_conditioned_aux_basis_v6_r3`，v=`timebridge_temporal_qk_raw_value_operator_v6_r3`，fusion=`finest_post_pdm_v_then_native_head_u`。来源由ChatGPT本轮选定，XLinear固定`8398e656e945da84a79e8b2f64af8f3f68842e19`（MIT），TimeBridge固定`0f9a83fbc3e1260c9ddd527c522dff0ce4b9554b`（MIT）；TimeMixer仍固定`e24610583b36fdd8c76cc17a8df4e65759a5f460`（Apache-2.0）。XLinear用户现有11页PDF SHA `0c092bda5acb441009bab8b62b091edd256a5ca8492df963378cd8ae3f69c9bb`，TimeBridge正式26页PDF SHA `4dc544641cd166346b8f1a26103612bb4f0d0d605d80c02244e74d71c16df94a`，pypdf实际提取并对照相关方法/源码。未换源、运行作者训练器或安装依赖。固定源码/论文/许可/29项目执行依赖及六作者执行文件的完整SHA见外置`M6-Timemixer-v6-submodule-r3-implementation-r1/`。

**U冻结计算与接口**：raw X是原loader预处理后的[B,L,C]，不改原X、不调用B Normalize或增加统计分支。shared Linear(L,D,bias)得E[B,C,D]，q=显式receiver。K=8个混合基，MS只登记ordered aux槽位，M登记C槽位且以exclusive prefix/suffix在聚合前排自身，不使用全量和减自身或C×C receiver-source张量。`S=sum_j(A_mix[k,j]*E_j)/n_r`；`kappa=2*sigmoid(a_k*q+b_kappa)`；`h=ReLU(kappa*S+c_k*q+b_h)`；`m=2*sigmoid(sum_k(w_k*h)+b_o)`，m[B,R,D]沿P共享。实质改造是`diag(kappa(q))*A_mix`有效辅助基条件化；原XLinear已有内生global token条件，不能声称其无目标条件。无合法aux时整controller跳过、门1，F1按实际日历aux判定。只取Gating_Block两层门控核心与历史Linear，不搬TGM、独立global token、完整模型或作者预测头；不宣称各profile都严格低秩。

U仅在finest原时间Linear(L,P)之后、native变量投影之前：CI0按`sum_d(W_native[r,d]*m[b,r,d]*z[b,p,d])+bias[r]`；MS只改目标行，其他行保留native投影语义。代码用等价`native(z)+W*((m-1)*z)`保留原投影调用和未缩放bias，以矩阵乘避免BRPDK/BRPD物化；不是完整Y0后追加自由aux Value或另建预测头，z不反馈给门控制器。CI1门按b-major/variable-minor对齐B*C，接原共享D→1与reshape。原trend和其他尺度原路径保留，MS仍target-only loss（含电价target2），M全C；V内部变化可影响原生非目标输出，不套旧输出残差模块的全模型非目标不变要求。

**V冻结计算与接口**：只处理最后PDM finest G[B_eff,L,D]（MS B_eff=B；M B*C）。真实L轴左复制首值2位、stride1 MA3，`R=(G-MA3_time(G)).detach()`；无bias Q/K各D→32，4头×8，沿L×L key_time softmax/√8。Value为原G，D按原坐标顺序分四组再拼回；`alpha=0.5*tanh(a)`，`G_new=G+alpha*(A*G-G)`。显式D%4检查，无Value/output projection、FFN、额外BN/Block LN/伪业务C轴/预测头。原TimeBridge PeriodNorm在该路径末轴D计算并处于no_grad；改真L轴是项目改造。detach只阻断关系内容到G，不冻结Q/K参数、Value或backbone。关系可利用全部L，MA3不代表整个算子只看3点。给定有限G的局部无穷范数≤2倍，负alpha不保证凸包，不能外推全模型/训练稳定。

**顺序、初始化与保护**：原全部PDM→V finest→原时间Linear→U门/native投影→原trend/其他尺度→原求和→单次denorm；off/off直接作者forecast。共同B初参/key/dropout RNG保留，新模块各自隔离CPU RNG/dropout0。U历史Linear、A_mix、kappa/目标项沿登记的常规Linear初始化，仅最终w/b_o置0使m初始1；V Q/K常规非零、单scalar a=0使初始恒等。首步部分上游零梯度合法，后续必要权重通路已测finite/有效。原CI1 marks排列/S1等限制不修B。新r3任务ID标记、结果命名空间和spec/config/source/runtime/grant/receipt/checkpoint完整身份隔离，旧r2即使同candidate/shape也在live写入前拒绝；不动r2源码包/配置/许可/产物。

**科学字段、资源与验收**：从SHA锁定的r2 resolved派生`configs/timemixer_uv_round2_resolved_v6_r3.json`，77项逐字段仅id/revision变动，训练/数据/profile/scaler/marks/L/P/H/seed/窗口完全不变；root仅结构/来源/派生与产物身份变更。保留24/24/29、37原B、8同r3 F4、1340最大epochs及逐fold双指标/目标二A/目标三八格严格政策，旧r2 F4不冒充r3。首批原顺序24/6波/480最大epochs/1485300更新只有不可执行计划，真实训练待授权，无AUTH/attempt，不执行其余53项。原B不重训/重测，r2原248 epochs/737045 updates/24次test及负向结果保留。

本轮25项定向合成检查当前全部覆盖通过、27次执行、skip0；首轮两错均为测试对象混淆（非零alpha/L7常值归约数学恒等误判bitwise、把应变化的denorm前q误判不变），只修测试并复验两项，未改模型/初始化/公式或关闭/恢复exact，未放宽预登记方程容差。原始日志/快照及44次主进程合成Adam成本全部保留，子0；120/0为委托下初始工程安排，不写成用户逐项批准数字，未需扩额。新r3合成worker四臂、合法epoch恢复/完整状态exact/test-once/封存/旧revision拒绝已测；21登记张量形状以batch1检查，max-M batch128仅静态资源核算。累计r3根模型构造40+原B合成参照3、完整模型forward193、backward44、autograd.grad6、新合成checkpoint读取18，真实checkpoint/数据前向/训练/GPU均0；冷CLI只测help/waves与bash语法，不称真实GPU preflight Passed，未重跑旧套件或双波。Urban参数B/U/V/UV=70885/71838/74982/75935；U新增953，V新增4097；M C21/L96/D16/P720/batch128的V分数或权重单份378 MiB，不是峰值，反向/临时量/backbone另计，未减batch或执行GPU probe。

r3工程自检完成但新字节待ChatGPT审核，效果Not evaluated，未实施实现closure、真实训练、v7或M7。用户已审核的r2接口报告与本次新工程材料分别保存，不把旧Passed扩成新结构效果或新实现review Passed。

#### v6 r2有限接口诊断已审核裁决（2026-10-20，文档closure）

用户明确通知`interface-diagnostic-r1`的ChatGPT review Passed，限所绑定四份best/last、固定train/validation样本、CPU eval模式与normal/offU/offV/offBoth既定干预。实际4次反序列化/4次构造、32次完整模型forward/800次呈现，128条task-window记录、120个不同原node/历史区间；test/backward/optimizer/训练/GPU为0，未验证CUDA恢复或训练重演。原REPORT SHA `276b9a71060e9ca6f8b0241462f3a0df298c5fd9095d43de15dbc4ac98892852`及122文件诊断包保持封存，closure回执另置同级`interface-diagnostic-closure-r1/`。本轮不追加真实诊断，不把新增审核写回原AUTH/runtime/checkpoint或旧0前向审计。

接受的证据是U消息及PDM有限配对差异显著增大、所测target gamma趋零主因解释被削弱、关U/双支路仍有大输出；共训后主干不等于独立B，未定位最初训练根因，不据此冻结主干。V-last即时作用小也不等于训练全程无影响。r2工程Passed、首批结果review Passed、目标一Not met分别保留，目标二/三Not evaluated，248 run-epochs/737045 updates/24次原正式test及所有历史成本不改。

用户已委托ChatGPT/Codex合理安排既定任务内必要诊断/技术修复/复验/重试额度，执行前登记、实际核账、保留失败成本，无需逐次向用户申请数字批准；不允许效果择优重跑，正常早停/Not met保留。后续新结构按独立revision，不覆盖r2。用户本轮选定XLinear/TimeBridge的v6 r3冻结合同，仅授权独立实现/接线/必要合成检查，未授权真实训练或新AUTH；新实施字节须另送审。

#### v6 r2有限接口诊断：独立授权、实际观察与限制（2026-10-20，待审）

第一段仅两份权威文档closure，实际commit `78ae3c3ad2fd11f84ca0d62e1de14e96fed3b319`，当时本地/tracking/network一致、0/0且clean；外置回执在结果根`first-batch-review-closure-r1/`。这是文档commit，不写回原训练AUTH/runtime/checkpoint。第二段新证据只在`interface-diagnostic-r1/`，先固定计划/绑定/样本，再逐份CPU读取f1/H3 U的best5/last10与f4/H12 UV的best1/last6。实际4次反序列化（旧48份审计外新增读取）、4次构造、24核心+8观测一致性=32完整forward、800次呈现，固定128条task/split/window记录；无失败或重试forward。原fold-train scaler直接复用、fit0，四载体每任务仅解析到validation末端（648/2634条），总8次前缀解析/13128条数值记录；共享文件缓冲与fold间日期重叠如实记录，未构建test或取test标签。CPU线程1/eval/inference_mode、原float32；test/backward/optimizer构造与step/训练/GPU均0。

四状态观测器均输出exact，参数/持久buffer/CPU及Python/NumPy RNG、输入/marks和开关恢复保全；Normalize临时mean/stdev缓存与持久状态区分。24核心路径finite，原float32 denorm重构与尺度求和exact。validation固定32条中，U更新/原embedding RMS比best为1.014/1.638、last为63.309/102.113；last消息RMS19.940/15.392、桥接更新83.360/106.236，两层PDM后normal-offU的finest差异RMS为638500.84/1441179.32。其累计有限差异倍率约7659.53/13565.77，支持实际增益链疑点，不能称Jacobian或梯度冲突。原趋势旁路同状态开关间exact不变，跨best/last共同训练后也变大，不能确定谁先改变。

目标Normalize gamma四状态约2.7144/4.6035/1.1153/4.4256，原eps=1e-5、分母gamma+eps²无零/非finite；配对恒等式`Δy=stdev/(gamma+eps²)*Δq`已按保存张量核对，float32舍入残差另存。validation normal-offU的最终/denorm前差异RMS比约0.1592/0.1474/0.3217/0.1668，削弱所测端点“目标gamma趋零导致极端逆放大”，不排除中途瞬态、其他通道或输入Normalize的间接作用。UV-best少数窗口gain略大于1，不宣称永不放大。U-last关U的validation MSE仍约228988.50，UV-last关双支路仍约64837.06；这是增强模型自己的共训主干，不是独立B，不能据此判主干损坏或自动freeze。UV-last V更新/输入RMS约1.30e-6，normal-offV目标最终差异RMS约0.1521；两组BN统计/affine/counter完整且eval冻结，离线批统计与running比较不构成train反事实，不证明BN因果。

新证据支持重审消息/bridge/PDM的表示坐标与增益链、同时区分共同训练路径，削弱“只改denorm或只关闭一次U就能解释全部”的说法；并未证明改吃normalized seasonal X就是修复，raw_x已被loader预处理且U已有DSW/pre_norm，可能包含有用辅助水平信息。当前r2配对仍不小修/原样重跑，U保留功能需求、V能力/位置/来源交回ChatGPT；新来源/公式/组合未冻结。7项纯数组/元数据自检及实际观察一致性通过，两处前置外置元数据格式错误保留、模型消费0；未重跑原32项或历史套件。全部小样本误差仅解释本次输入，不替代原成绩/gate，不宣称已测梯度冲突、变量因果、test尾部或全部24项根因。原655文件与执行来源保全另有SHA核验；本段新文档未提交，机制报告待ChatGPT审核。

#### v6 r2已审核结果裁决与独立诊断边界（2026-10-20）

用户明确传达ChatGPT裁决：既有r2工程Passed沿用；`first-batch-review-diagnosis-r1`首批产物与结果review Passed，范围为身份、24项/6波、248 run-epochs、737045 updates、24次原正式test、保存结果/封存完整性和CPU状态审计证据，不包含CUDA恢复、训练重演或机制因果证明。目标一Not met，目标二/三Not evaluated。原REPORT、清单、消费记录与文档快照不改，文档closure新回执置于结果根同级`first-batch-review-closure-r1/`；实际文档commit与原训练commit分开记录，不写回原训练身份。

当前r2配对不继续小修或原样重跑。保留U目标条件辅助交互需求，但需重新审视表示接口；V完整效果不支持继续沿当前配对调试，其能力/位置/来源交回ChatGPT。新U/V可非残差，仍须抽取来源block内部具体子模块并作实质改造；新来源、公式、接入与组合由ChatGPT综合决定，Codex不自行选源或实现下一候选。

本次另授权独立`interface-diagnostic-r1/`：仅f1/H3 U和f4/H12 UV的best/last四状态、固定train/validation各32窗口及规定开关矩阵，CPU读取≤4次、构造≤4次、完整forward≤32次/呈现≤800；test/backward/optimizer/训练/GPU均0。先完成本次文档closure，再固定计划与绑定后执行。新增诊断不属于旧“0真实前向”审计，不更改原test次数/训练成本；其新结果须另送ChatGPT审核，不生成AUTH或启动训练。

#### v6 r2首批完成后：审计、TimeMixer任务适配与模块可行性（2026-10-20，当前结果状态）

**实际身份与完成审计**：同W/M6-Timemixer，工程/训练commit `2825c690261c0c785ed401ec38c3bb1480351b8c`；u=`crossformer_router_core_target_conditioned_v6_r2`、v=`moderntcn_temporal_operator_only_serial_v6_r2`、fusion为两个既定内部表示位置。AUTH SHA `7532a7e7394d81659b37b16e1267634c6e27bc23f5f9f33ca8f43e46a11e8655`、实际runtime SHA `c615d2bed4e30396c0b1bb00e29613cf63f4c9f6e9652119c6a860527880a6f9`、resolved SHA `ff886f7a97b59f05259798a7f1d846aaa593e362fba8caa7c086fe303c2df210`匹配；旧同candidate完整block版未混入。24精确ID/6波、24 runs/receipts、registry与producer/profile/source/config/data/environment一致，staging空、无failure/STOP，owner/末波PID-start对应进程均退出。progress末波RUNNING和summary的77项Partial保持历史/全局含义，不改原文件、不补其余53项。

独立复算248保存run-epochs、737045成功Adam更新、24次完整正式test。实际655文件、552不同封存payload的Python/系统SHA一致；48份best/last只读CPU加载各一次，key/shape/dtype/finite、活动Adam/moments/step、scheduler LR/beta1/进度、strict validation-MSE best/早停/cap、BestState/journal/RNG格式通过；V两组BN running_mean/var/counter/affine完整、counter与steps相符。12个作者CI0未调用参数没有假moment，合法初始化不误判。test按validation-best、一次claim/封存、SSE/SAE/elements/目标0/尾batch/标准化空间一致。B复用原第二轮8格，核对保存result/history/profile/scaler/node/marks/边界/元素数；不读B权重或重测。B旧schema未保存单独test_data_sha，不补造字段；当前v6 test_metadata/test_data_sha与同任务已审v4记录一致。此为Codex保存状态/artifact自检，不等于CUDA恢复、数值轨迹重演或ChatGPT重新加载checkpoint。

**完整保存成绩，四H等权与严格双指标**：fold1 B MSE/MAE=0.8799985234060477/0.6812829584677625，U=0.7995004858105131/0.6726365681555820，V=0.8865957696406738/0.6838856602109945，UV=0.8122661206775458/0.6773886987433739；fold4 B=0.4452133901119242/0.4707588790697806，U=0.4339876186622237/0.4802907220886016，V=0.4542638871443666/0.4757689000633452，UV=0.4466555464397650/0.4897209345121413。未舍入数值与逐H/差值保存外置。U相对B：fold1 MSE−9.148%/MAE−1.269%，fold4 MSE−2.521%/MAE+2.025%；V两fold均值双指标未胜B，UV两fold均值双指标均未胜U。fold4 U仅H9双指标胜B，H12仅MSE；V仅H9双指标胜B，不把局部正向说成全无效。目标一每fold各要求UV<U<B且UV<V<B，两fold均Not met；不跨fold抵消、不增加逐H门槛或固定U/V顺序。目标二方案A、目标三原八格两路径本批Not evaluated。

**当前B能力与限制**：L12/P1、独立H3/6/9/12、CI0、实际12/6/3尺度、moving_avg3、两层PDM。原loader预处理X有目标/价格2/天气3/日历5，另有历史native marks4；每尺度Normalize→pre_enc season/trend→season的C11→D64 kernel3 TokenConv与marks→PDM的latent分解/非线性特征和时间尺度混合→原预测映射+原trend旁路→求和→一次denorm→MS target0监督。B已有变量/辅助利用与时间加工；D不是原变量轴，各尺度Y不是独立监督专家。只有12点实际历史、无未来辅助/node-ID/图；多分辨率不能补出周/月目标观测，不把单P输出判为设计错误。B八格validation最大/best比约≤1.162，七格best在LR下降段，fold4平均MAE胜全部增强臂，不能预设B很差。仍有U可改善的完整指标空间，但不能据此证明某个外生源的因果增量。

**最强的新诊断证据与边界**：U八项best为fold1[5,5,2,4]、fold4[2,2,2,3]，UV为[3,2,2,1]/[3,2,3,1]；含U的16项在best后全部出现过≥100倍best validation MSE，train epoch均值也恶化，B与独立V均无同类轨迹。U/UV bridge最大奇异值best约2.62–4.78、last约11.17–20.70；这支持原协议下表示/优化适配与增益链的具体疑点，不证明静态范数就是实际激活放大。UV八个best均在OneCycle上升段；高LR阶段有关联，但早best本身不等于训练不足，B fold4/H9也best2却不暴走。原严格选点与patience合法，不将效果差或合法早停改成技术失败，不自动延长/重跑/改LR。

U的23个参数tensor、V的6个参数tensor在各自8个best及UV best中均有初始化偏移与活动Adam，削弱“零初始化导致完全没学到”；不等于真实来源利用/因果证明。U本批L12无左pad，只在同patch完成目标条件路由，经bridge直接加共享season embedding；raw X与原Normalize/pre_enc坐标的关系、两个router压缩、后续CI0 PDM未使用定义中的LN，是需要实际激活区分的接口疑点。V只有最后finest的depthwise时间算子，不直接改原trend或其他尺度这层预测，可能与已有PDM时间加工重复；L12下4个位置有完整9点卷积支持、8个位置受零边界影响，但BN train沿batch×time统计，整个训练计算不只九点。两组BN静态gain有大值，但U-only无V BN也恶化、V-only有BN却平稳，削弱“BN是全部失败唯一原因”。未测量激活/attention/梯度、来源贡献、BN真实train/validation分布或同权重旁路，不能说已证明梯度冲突或路由饱和。

另一个可核验限制是：fold4 U四个H的validation MAE最小轮均与所选MSE-best轮相同。因此不能仅靠“按MSE选点而非MAE”解释这些任务的test MAE问题，更不能据此用test换checkpoint。

当前没有逐样本v6预测/残差。fold4 U平均best-validation双指标较B好但test MAE较差，不代表每H验证MAE都改善（H3原本较差，H6/H12出现相对反转，H9保持收益）。MSE/MAE分歧只能提示误差权衡，不能把旧v3/v4低状态偏差/尾部发现套成本版。当前增强模型own-backbone也不等于独立训练B，不由其差异自动推出freeze/stop-gradient或辅助loss。

**明确可行性与职责**：分析已完成，不将整个报告挂Pending。U保留“目标条件辅助交互”的需求，但当前结构需较大表示接口改造/改变接入方式，不支持原样重跑或无机制证据的小修；唯一优先方向是router-to-backbone坐标/条件与目标-来源分工对齐，具体公式与位置尚不足冻结。V本版末端时间/BN子算子两fold完整增益均未成立，当前证据不支持沿此机制继续投入，建议ChatGPT重新考虑能力、位置或来源；不等于证明任何同源改造不可能。组合不继续当前配对的小修，不能原样保留fold4 MAE失败的U、仅换V就保证目标一。新模块不必残差，但仍须抽取来源block内部具体子模块、实质改造、保持完整TimeMixer backbone和原MS/M/F1–F4/数据协议约束。具体新论文/可核验实现的检索、比较、入选/排除、来源选择与组合设计均回ChatGPT，本轮未选源、命名新候选、改源码或冻结新revision。

外置附一份**未执行**最小诊断建议：UV fold1/H3与fold4/H12各best/last、固定train/validation各32窗口，正常/offU/offV及观测一致性，最多32次CPU完整forward/800呈现，0test/梯度/Adam/GPU；仅用于区分消息增益与共训/BN/denorm变化，不生成许可、不自动执行。即使不批准，也已有充分证据支持“不继续当前r2配对小修”的判断。L/P/H、输入、loss/LR/batch/patience/seed/冻结/选点/test政策变化均是另行科学方案，不能混入纯模块收益。

**本轮工具/消费/停止点**：计划先存，外置日志解析器首轮因CuDNN warning前缀格式失败，24项均在checkpoint加载/模型构造前停止，首代码/日志/错误证据保留；仅修外置解析器并4项纯文本检查通过，再完成48份唯一CPU状态审计。系统checksum共48次run级核验（首轮24+复验24），不同payload552，不隐藏重复读取。分析另8项纯合成/保存指标fixture通过，无工程32项或历史套件重跑。CPU schema模型构造24、checkpoint反序列化48；真实CSV/旧版或B checkpoint读取、新真实train/validation/test前向、关分支干预、backward/optimizer构造/step、GPU/下载/安装均0。未因缺逐样本观测将全部分析写Pending；仅ChatGPT新result/机制review待审。

统一包在`timemixer-uv-v6-development-runs/urbanev-f4-f1f4-uv-v6-first-batch-v1/first-batch-review-diagnosis-r1`，含REPORT、完整结果/轨迹/48状态/BN静态证据、假设表、明确可行性和待决事项、工具/消费/来源/完整SHA及文档patch。原655文件、AUTH/runtime/claim/checkpoint/日志、v5中止记录、旧负向证据及共享来源/保护仓库/tag保持原字节。最后仅canonical/M6两份文档增量，unstaged/index空，不stage/commit/push/merge，不建current_status/平行milestone、不实现v7或训练/补其余53项/M7。工程自检Passed、效果Not met与ChatGPT review待审分别登记，返回综合判断。

以下为此前v6 r2实施与来源边界的历史时点，原文保留。

#### v6 r2增量：仅抽取router核心与深度时间子算子（2026-10-20北京时间，当前活动结构）

**合同与历史身份**：本次由用户新增抽取边界，收窄尚未提交、未真实训练的完整block版；不是前版实现错误、不是v7，也不批准旧版closure或训练。候选仍`timemixer-uv-dev-v6`，当前`structural_revision.u=crossformer_router_core_target_conditioned_v6_r2`、`.v=moderntcn_temporal_operator_only_serial_v6_r2`，fusion仍`two_internal_finest_representation_residuals`。旧同candidate完整block revision在checkpoint/config/grant/runtime/receipt/恢复前校验中不能冒充r2；测试使用相同张量shape、仅替换revision，确认拒绝且live参数/optimizer/scheduler/RNG不变，不依赖shape mismatch。

**改前保全与停止事实**：设备b82673a648b4，HEAD/local/tracking/network均`573177153c14b64e21594ad7a0527113a4c7d0fc`、0/0；原28路径unstaged/index空。已把原manifest中28文件完整字节、SHA/Git mode和当前diff保存到`M6-Timemixer-v6-implementation-r1/submodule-boundary-r2/before/`；原顶层送审包、39项/46次日志、合成产物、主99/子8成本与停止回执不覆盖。仅复核既有停止回执、191份v5原文件stat及所属PID未恢复，不再调用过期STOP、不读真实checkpoint/补test。v5的4 completed/4 staging、79已保存epochs、138120 journal确认updates和未知未持久化尾部保持原解释，主动中止不判完整目标一失败。

**来源与真实执行边界**：沿固定TimeMixer e2461058、Crossformer c10c8ead、ModernTCN 56a9a2c0/PDF/许可，未下载或改选来源。活动`author_components.py`仅留`DSW_embedding/FullAttention/AttentionLayer/get_conv1d/get_bn/conv_bn`，未改叶子源码AST；完整TSA、ModernTCN Block、ReparamLargeKernelConv、fuse_bn/merge实现已从活动执行包移除，没有通过继承、实例化或flag绕过。完整原实现可从改前快照及固定只读作者仓库恢复；许可和改编说明保留。已有axis_ops未扩建，当前DSW只使用两种字面轴变换。抽取范围收窄/降参数/桥接不是主要创新；主要变化仍为目标条件化合法来源router和非线性串联时间算子。

**U当前公式/接口**：p=stride3、32维、4heads×8、router2、dropout0。原预处理X左复制首值补3倍数，经来源DSW Linear3→32＋position[1,C,N,32]＋pre_norm得E[b,N,C,32]。每receiver r：`target=E[:,:,r,:]`，`R_cond=router[None]+target[:,:,None,:]`，`buffer=dim_sender(R_cond,E_A,E_A)`，`message=dim_receiver(target,buffer,buffer)`。MS合法来源为ordered aux、M为除自身的C；聚合前排自身，无源严格零且不调用空attention，无null/手工统计/时间attention。只输出message，不做target+message或任何norm1–4/MLP1–2/完整TSA残差链。接收者共享sender/receiver、固定顺序循环，不物化[b,N,R,C,32]；专属路由最坏二次C，不宣称原共享router线性复杂度。零bridge32→3D恢复[b,R,L,D]并裁左pad，只注入finest embedding/首PDM之前；MS唯一receiver，M按b-major/variable-minor，不按历史marks.repeat定义变量排列。

**V当前公式/接口**：直接G[B_eff,L,D]转[B_eff,D,L]，`Q=conv_bn(k3,d3,pad3)(GELU(conv_bn(k3,d1,pad1)(G.transpose(1,2))))`，`G_new=G+Q.transpose(1,2)`。两卷积in/out/groups=D、stride1/biasFalse、原零padding；两BN eps1e-5/momentum0.1/affine/track。不构造Block/SerialTemporalBlock、Block.norm、ConvFFN1/2、nvars伪轴、D→2D→D投影。仅第二BN weight/bias置0，两个conv/第一BN标准初始化、running统计原默认，初始Q严格0；不再ffn2零初始化。train更新/eval冻结，两组running_mean/var/counter完整保存恢复，B_eff*L=1 train按原BN限制拒绝；批统计依赖与卷积局部覆盖分开，不宣称整个train只依赖九个时间点。非线性串联不可merge，不新增特征通道混合。仍只更新最后PDM finest，再走原head/趋势旁路/求和/一次denorm，不在最终预测后校正。

**接线、独立身份与科学保护**：原model.py、adapter、worker、训练状态/队列/loader/调度/BestState/封存/指标逻辑保持改前字节；通过现有版本化接口接入，BN校验动态覆盖两组，无三组BN硬编码。off/off原作者路径、共同B初参/key/dropout RNG及模块独立CPU RNG、原X/pre_enc/趋势输入和两个插入点不变；内部MS原生非目标C输出允许变化，监督仍显式target-only，M仍原C。77项除structural_revision及source_binding技术身份外逐字段不变；原24/24/29、37B、8同r2 v6 F4、1340epochs、原数据stat/scaler/marks/L/P/H/fresh2024/Adam/OneCycle/MSE/validation严格best/patience及test政策保持。首批24 ID与顺序、6波q4、480epochs/1485300updates不变，其他53项不执行。三目标严格双指标口径和缺项/跨版本拒绝保持，不传播CPU/GPU诊断容差。所有权、成功不可覆盖、test一次/不明claim拒绝、STOP/child/wave保护不删除。

**本轮定向复验与消费**：14项模型/叶子边界与独立公式、8项选定实际合成worker/恢复保护、7项配置/指标元数据、3项来源/非执行交付/BN损坏检查，共32项32次，全部通过、0失败/0skip。验证实际Module树/key/调用路径没有父block，DSW/AttentionLayer/conv_bn对源，R+target确实影响sender buffer，聚合前排自身/MS非0target/M/左补短L/空源，V独立卷积BN公式/零第二BN/两组BN训练冻结及恢复、合法延迟梯度、关闭与少量更新/RNG exact。四臂与F1–F4/EPF/M合成CSV实际worker、合法epoch全状态/批序exact、test复用/未知claim拒绝/封存/重复身份与旧revision拒绝均通过。独立重排公式float64仅沿预登记rtol=atol=1e-12，关闭/恢复exact未放宽；无删安全断言/增skip。新合成Adam主87/子0，上限120/0逐step前检查；旧主99/子8单列不倒改。原双波fork/runpy及其8 child更新只读复用，未重跑旧39/38/40/281套件或双波，不冒称新冷exec/GPU链路通过。真实CSV/旧真实checkpoint读取、真实train/validation/test新预测、GPU/下载/安装/v5恢复均0。

**资源、不可执行材料与停止点**：实算U=`8640+64N+32CN+96D`，V=`10D`；Urban N4/C11/D64的B/U/V/UV为70885/87333/71525/87973。V持久buffer为256float32＋2int64（1040bytes）。已按77个完整profile实算参数和shape；U只计DSW/专属路由/桥接，不再计Cross-Time/MLP，V只计两层depthwise/BN而非Block/FFN。最大M Weather C21/L96/D16/P720单列，静态工作量不等于实测峰值或收益保证。沿既有A800/batch128 q4历史证据保留首批q4评估，不机械降q1/恢复强制probe；未来真实启动仍UUID/余量/锁/STOP和60秒/最多3次/仅超时重试。本轮`submodule-boundary-r2/launch-preparation`为新revision不可执行模板：commit=null、review_approved=false、resume=false，任务/policy与旧清单逐字节一致；无真实attempt/grant/训练。项目仍28路径unstaged/index空，无stage/commit/push/merge，旧v1–v5/共享来源/保护仓库/baseline不变。v6工程自检Passed、效果Not evaluated、新字节ChatGPT待审，交回统一审核；不自动closure、恢复v5或训练v6。

以下为原完整block版的历史送审时点，已由上述用户新合同取代，原日志和失败成本保持原身份。

#### v6：原DSW/完整TSA的目标条件化router与ModernTCN串联非线性时间算子（2026-10-19，统一送审）

- **先停止、再实施**：在设备b82673a648b4核对原owner PID/start、runtime SHA、子进程PPID/任务/root/attempt后，立即使用既有v5 STOP入口。所属监督器/4worker均退出，原监督器禁止下一波，全局锁可非阻塞取得后立即释放；无额外kill、GPU reset或无关进程操作。原STOP/failure的泛化措辞不改，外置回执明确`USER_REQUESTED_STOP_FOR_DESIGN_REVISION`。v5实际训练及停止后Git基点均为`573177153c14b64e21594ad7a0527113a4c7d0fc`，初始三端0/0、clean；baseline tag解引用`fa9665627e6fcfb1d0c2bc22d943ca9666304fd6`未动。
- **v5真实保留成本与边界**：4个fold1 U已封存，4个fold4 U留staging，79个保存epoch、updates journal确认138120次。当前epoch未持久化尾部不能猜精确值，不将确认数冒称实际总执行数。保存正式test完成4次，其余不补test/训练；完整批次未完成，不能判目标一Not met。owner/children、191个原文件stat及保存记录只读登记到`M6-Timemixer-v6-implementation-r1/stop-v5-r1`，原artifact/checkpoint/history/claim/许可不删除、覆盖、迁移或重新封装。后续已核对原文件不再变化。
- **来源与轻改合同**：固定TimeMixer e2461058、Crossformer c10c8ead、ModernTCN 56a9a2c0；复用用户Crossformer原件SHA `a5fcad16cd810492124af3efad2fa18f7c5f9556fb303bb88360cceaf396183a`及已核验ModernTCN PDF/许可，不下载、不选新来源、不执行作者训练器。Apache-2.0/MIT许可随抽取子模块保留。原DSW/完整AttentionLayer/TSA与ModernTCN Block/helper主体实际抽取，AST核对不改其方法体；主要科学变化仅为下面两项。段长、隐藏维度和接口桥接不是主要创新，不加统计支路/null/原型/kappa/额外loss/新数据。amd环境缺einops，6种固定轴表达式采用局部torch等价变换，独立核对布局；不安装环境或全局monkeypatch共享类。
- **U主要改动**：p=stride3、d_u32、4head×8、d_ff128、router2、单TSA/dropout0。原X左复制首值补齐后，原`DSW Linear3→32 + position[1,C,N,32] + pre_norm`，完整原Cross-Time attention/out projection、norm1/2、MLP1和残差保留，得到T[b,N,C,32]。每接收者`R_cond=R[N,2,32]+T_receiver`，sender在聚合前仅取合法A_r的K/V，MS显式ordered aux，M排自身；receiver用T_receiver query读取专属buffer，再保留norm3/4、MLP2及残差。无源直接零更新，不做全mask softmax/null。接收者共享权重、按原变量顺序循环，无[b,N,R,C,32]成对拼接；M不是原共享router的线性C复杂度。零初始化无bias bridge32→3D恢复完整L位置，仅加到finest embedding/首PDM前；MS目标、M b-major/variable-minor严格配对，不按marks.repeat推变量轴。无原HED/decoder/head是子模块抽取边界，非第三个改动。
- **V主要改动**：最后PDM的finest G以[B_eff,1,D,L]进入原ModernTCN Block的nvars1特例，原norm BN、ConvFFN1/2的reshape/permute/groups/残差保留，dff2D/drop0。仅把并行线性大小核self.dw替换成`conv_bn(k3,d1,pad1) → GELU → conv_bn(k3,d3,pad3)`；groups=D、无bias、原零填充，BN eps1e-5/momentum0.1/affine/track原样。只将末尾ffn2pw2 weight/bias置零，FFN1不另置零。新非线性串联不支持旧线性merge，不调用merge_kernel。nvars1下ConvFFN2退化为逐特征非线性，不是业务变量交互；不伪造C轴。BN train更新/eval冻结、B_eff*L=1 train按原限制报错，不换LN或规避批依赖。
- **主干与状态保护**：保留v5两个内部插入点，原forecast版本化副本仅命名迁移，off/off直接作者路径；B参数key、原趋势输入、多尺度/Normalize/head/求和/一次denorm不改。模块独立CPU RNG隔离、原标准初始化（位置/router randn、原Linear/Conv/BN/LN），无新dropout RNG，初始U/V恒等与B对应；合法延迟梯度和冗余bias零梯度不误判。MS保留原C、target-only loss且非目标原生输出允许随latent变化；M全C及原native marks/CI1限制保留。活动Adam/RNG/进度、BN running_mean/var/num_batches_tracked、身份先验、test一次/不明claim拒绝、成功不可覆盖、child/wave/STOP保护均接通；BN完整恢复exact及损坏缓冲区拒绝已验证。
- **科学范围与非执行准备**：从实际审核v5 resolved SHA `0bd254b0812d47bf9414e1a9b761c083f1b7fe2132583f7abcfc4699fdb8672d`派生，逐任务除id/model/candidate/revision外完全一致；来源、入口、产物独立v6，31项执行绑定包含抽取代码、轴兼容及许可。第二轮fresh2024、Adam/OneCycle/MSE、validation MSE严格best/原batch/patience、L/P/H/data/scaler/marks及测试政策不改。不freeze/stop-gradient/微调v5。77项24/24/29、37B、8同v6 F4、1340epoch；首批按真实v5许可顺序映射24ID/6波/480epochs/1485300updates，B复用8格，不执行其余53项。目标一逐fold双指标、目标二方案A、目标三八格原规则/严格未舍入/精确覆盖均保留。
- **验收、资源及风险**：39项覆盖14模型/来源公式、12真实合成worker/恢复保护、10指标配置、3交付/BN损坏保护；原B关闭/更新/RNG与合法恢复exact保留。首轮1项参照输入错用独立补算张量，改用同一实际输入后单项exact复验通过，原失败日志保留，未改模型/断言/skip/容差；缺einops首次导入失败也保留。主99/子8合成Adam在200/8预登记界内逐step前锁内检查；旧38/40/281套件不重跑，CPU双波仅fork/runpy范围、冷CLI仅元数据，不改45秒边界。没有新增真实模型前向/旧真实checkpoint读取/GPU查询；在途v5既有成本单独登记。

Urban参数B/U/V/UV实算70885/108517/88677/126309。U参数`29824+64N+32CN+96D`，V `4D²+22D`，Urban V持久BN buffer为384个float32＋3个int64，共1560 bytes。77完整profile已实算，U计入Cross-Time的b*C*N²和目标专属router的b*N*R*2*|A_r|；最大M输入Weather C21/L96/D16/N32、P720，各shape/BN/FFN单列，不以参数代替峰值。首批Urban N4的静态增量支持保留既有A800/batch128 q4候选，不称GPU峰值实测/当前余量，不强制probe或机械降q1；未来仍查UUID/余量/锁，查询60秒/最多3次/仅超时重试。

**统一停止点**：唯一外置`M6-Timemixer-v6-implementation-r1`含stop-v5-r1、来源抽取/核心diff、科学/资源证明、39项及单项失败复验/消费、不可执行template/commands、完整/增量patch和manifest。template commit=null/review_approved=false、默认不恢复、无v6真实attempt。原v1–v5/共享作者/保护仓库及tag保持，新项目字节仅v6与本两份文档，全部unstaged/index空，不commit/push/merge、不恢复v5、不启动v6/M7。v6工程自检Passed，新字节ChatGPT review Pending，效果Not evaluated，训练未授权；交回ChatGPT统一审核。

**最终字节窄复验补记**：抽取文件4处源尾空白清理后AST完全一致；v6 preparation_head已改为实际基点5731771，不沿用源v5继承的历史491ce98准备标记。更新仅影响技术来源/配置身份，任务科学字段不变。随后只复验来源轴变换、合法epoch恢复、BN损坏保护及配置/交付6项，全部通过，增加主10次合成更新至99/子8；未重跑双波或全套。首轮13个未受影响模型项、单项修复及其余已通过检查继续适用，39项不同用例累计46次执行，原失败日志保留。

<a id="m6-timemixer-v5-implementation-r1"></a>
#### v5：分段目标条件化变量交互与潜在时间细化（2026-10-19，联合待审）

**原论文来源补齐增量（同日，source-completion-r1）**：用户提供原件`/public/home/yueweiting/大论文/paper/crossformer.pdf`，SHA-256 `a5fcad16cd810492124af3efad2fa18f7c5f9556fb303bb88360cceaf396183a`、18,941,392 bytes、21页，版本标识“Published as a conference paper at ICLR 2023”。本轮不联网、不重下载、不修改原件；ChatGPT已实际阅读/对照的事实来自本轮用户明确交接，Codex也实际提取文本并核对目标章节。原HTTP403响应、acquisition_ref、paper-acquisition/source-material-status及失败日志原字节保留；当前Crossformer.paper状态单独更新为`verified_method_read`，原失败引用只代表历史下载。

**来源边界及无模型复验**：§3.1式1/2保留分段变量轴，删除原可学习位置嵌入；§3.2式3/4及图2原TSA先时间后变量，v5只做同段目标条件化变量交互，不继承时间阶段/router/完整残差归一化FFN，不声称router线性复杂度；§3.3原HED/head/trainer不继承。D.1式9支持左复制首值补齐；D.2式10/Table7明确已有协变量接法与ETTh1日历实验，不能写成原论文没有协变量实验，也不外推UrbanEV价格/天气结论。形态/统计、mask/null、32→3D恢复和TimeMixer embedding0接口是本项目改造，PDM/V继续时间加工不是原TSA数学等价替换。U无需修改公式/插入点，model/modules/source.py及材料检查函数保持原SHA，ModernTCN/TimeMixer不改。

只同步保存resolved的28项执行来源中source_binding.json一项SHA，77项tasks、结构/训练/数据字段、37格B、8格同版F4、指标政策和首批24项/6波顺序逐字段不变。10项定向检查（4项更新delivery＋6项来源/元数据）通过；真实论文通过，模拟Pending、缺path/sha、错误SHA仍拒绝，旧版本/未审核grant仍拒绝，无GPU/worker/supervise执行。旧38项计算证据在未变源码范围继续适用，不声称本轮重跑。旧主251/子24及初始超2成本不改；本轮模型forward/backward/optimizer/Adam/真实train-validation-test/GPU/checkpoint加载全部0。

新不可执行材料仅在`M6-Timemixer-v5-implementation-r1/source-completion-r1/launch-preparation/`；template只改变source_binding和config_sha256，task/policy逐字节沿用，commit=null、review_approved=false、默认不恢复。为严格只改这两项，template.notice保留旧缺论文草案措辞，其历史含义和当前来源已齐在新operations中明确；旧启动材料不覆盖，无真实attempt/grant。模型/接线原review已Passed不等于本轮最终来源字节已审核：最终联合24路径及本轮5路径增量待ChatGPT直读，v5效果Not evaluated、真实训练未授权，不先提交缺来源旧包或进入新开发轮次。

- **来源及真实材料状态**：TimeMixer原commit `e24610583b36fdd8c76cc17a8df4e65759a5f460`不变。Crossformer固定`c10c8eadb153d1dd9798250967747ca3ebb81383`（Apache-2.0），ModernTCN固定`56a9a2c018385cd5acef015378cae7f084d1b11c`（MIT），仓库置于外置`M6-Timemixer-v5-references-r1`、不执行作者训练器/安装依赖。Crossformer官方PDF一次HTTP403，响应保存为bin，不能声称已取得/读论文；按用户明确例外继续已冻结公式实现，实际训练前必须补齐阅读，v5真实准入显式拒绝缺口。ModernTCN正式PDF复用43页，SHA `2e1681606501b715185e9ffa78dbda9ba2e829799e1ed4cea29fa5c1f8f13944`，已对照正文3.1/3.2及附录G。SOFTS/APT/Pathformer仅历史，不是v5当前来源。
- **U合同**：p=stride=3个采样点、左复制首值补齐，分段原变量轴上的mu/sigma/z与`LN(Linear3→32(z))+Linear2→32(mu,log1p(sigma))`。4×8头同段目标query/辅助K/V，MS按ordered aux排除target，M每接收者排除自身，固定null score/value=0。context经零初始化无bias `32→3D`恢复完整L位置并裁左补，仅直接加到embedding0；MS为[b,L,D]，M按b-major/variable-minor展平[b*C,L,D]。不改输入、B Normalize/pre_enc/原趋势旁路；允许随后PDM向粗尺度传播。保留DSW分段/变量轴思想，删除TSA时间阶段、router、层级与原head/trainer；新增统计、mask/null、位置恢复和内部接口，不称完整Crossformer复现或router线性复杂度。
- **V合同**：最后PDM输出的finest G先LN(D)，转[B_eff,D,L]做replicate边界的depthwise7+3、groups=D，再转回并加`Linear2D→D(GELU(LinearD→2D(Q)))`，末层weight/bias全0；其余Xavier/零bias、LN1/0。仅直接替换finest后走原future_multi_mixing/head/尺度求和/一次denorm。保留ModernTCN时间DW/特征PW及大小核思想；删除stem/stages/ConvFFN2/BN/RevIN/head/重参数合并，latent D不是原变量C。V自然读取U影响后的真实PDM表示，不保留v4只读Y0约束。
- **初始化和接口边界**：B seed2024与参数key不变；模块独立CPU RNG上下文、恢复外部RNG，同模块单臂/UV初参相同，无新dropout。off/off直接super().forecast；开启复制仅加两处内部表示跳连，私有多尺度方法调用真实`_Model__multi_scale_process_inputs`。删除旧输出Delta/kappa/原型/采用softmax，不宣称新输出变化或误差有界。MS保留原C轴和target-only loss，但非目标原生输出可随共享latent改变；M全C监督。CI1旧marks repeat及S1 PDM限制照留，新U变量展开不采用旧marks错误排列。
- **协议、范围与独立身份**：从审核v4 resolved逐任务派生，仅变候选/结构/源码/入口/产物/task ID；data/profile/scaler/marks/L/P/H/seed/batch、fresh float32 Adam/OneCycle/MSE loss/validation MSE严格best/原patience不变。Urban H与P1、EPF96/24/target2、M长P均保留。77项仍24/24/29、37格原B复用、8格同v5 F4复用、1340最大run-epochs；首批按原v4实际清单映射24ID、6波、480run-epochs/1485300updates，非执行。目标一逐fold双指标、目标二方案A、目标三八格原合同与严格未舍入比较不变。旧v1–v4权重/grant/结果拒绝冒充，技术schema够用则不机械改号，完整身份先验再写live状态。
- **验收、成本与资源**：最终执行源码38项CPU自检通过，含独立公式/两处插入、off/init/output/gradient/Adam-OneCycle/RNG exact、四臂实际worker、原loader合成CSV、恢复/完整test一次/封存/重复与错误身份/所有权/波次保护及指标配置。fork/runpy双波与冷CLI元数据范围分别声明，45秒双波deadline未改；不重跑历史整套。累计合成更新主251/子24，包含失败复验；原主160预算因套件后检查曾超2次至162，日志保留，后续先登记工程复验增量主256/子24并改为每step前检查，未改科学预算、断言或数值容差。Urban参数70885/80485/88229/97829，U=3456+96D、V=4D²+15D；M为O(N*C²) attention及按B_eff/L/D计V资源。保留首批q4候选/既有A800 batch128证据，未作GPU峰值/当前余量声明，不恢复强制probe；60秒/最多3次/仅超时重试、UUID/余量/锁/STOP不降级。
- **送审与停止点**：`M6-Timemixer-v5-implementation-r1`包含完整源码/来源分类diff、保存resolved与28项source核对、科学/资源对照、失败复验/消费及不可执行操作模板。commit=null、review_approved=false、无真实attempt；本轮真实训练/真实validation/test新前向、旧真实checkpoint读取和GPU均0。v4报告在原范围被接受，目标一Not met/目标二三未评价及完整诊断访问保留；不否定TimeMixer既有变量/时间建模，不承诺内部接入解决fold4。旧两份文档增量与v5一并送审，全部unstaged/index空，不commit/push/merge/新候选或M7。新字节待ChatGPT审核、v5效果Not evaluated，真实训练未授权。

<a id="m6-timemixer-v4-postrun-diagnosis-r1"></a>
#### v4完成后审计、采用机制与完整split定位（2026-10-19，统一待审）

- **真实完成与审计范围**：原许可SHA `87efe60ac37b68aced753052f20ad62634c2af89e2e530724d8674712d364212`，原训练commit如文件头；24精确任务/6波、310 run-epochs/963215 updates、正式test24次。655文件Python/系统checksum及48份best/last的模型/活动Adam/scheduler/BestState/journal/RNG格式CPU检查通过，无optimizer创建、CUDA恢复或轨迹重演。owner及末波退出，最后RUNNING快照不改。原实现审核沿用用户通知，本轮结果及机制材料不是ChatGPT已审核。
- **额外访问及数值政策**：仅本批24 best/48 split采用`v4_cpu_gpu_fullsplit_diagnostic_r1`，归一化MSE/MAE/SSE/SAE满足`abs(cpu-saved)<=1e-6+1e-5*abs(saved)`、finite/equal_nan=false，48项全通过；身份/窗口/标签/scaler/marks及数量精确对应。只新增test/validation各24次诊断访问；16938 batch/2164800呈现，另11次/44样本验证观测与合法开关，backward/Adam/GPU为0。旧B/v3前向0。常规数值表、关闭/恢复exact和科学严格排序不改；总体接近不证明CPU/GPU逐样本或小组等价，正式成绩仍用原GPU。
- **主要发现**：fold1 MSE组合排序满足、MAE不满足；fold4 U/V/UV MAE均值仍高于B，目标一Not met。U最低历史mean组test条件ΔMAE由v3约+0.07430降到v4+0.00313，但fold1整体收益减弱，不能说全部低状态均坏或只是固定收缩。fold4 V/UV的最终bias约+0.10481/+0.10745；UV实际加权U/V均值约-0.18350/+0.33856，合法移除再归一化与固定权重删除明显不同，支持共训补偿而非独立互补收益。null锚定自己的Y0，不能当作历史独立B保护。mean组成变化与组内相对误差变化同时存在，不能称因果分解。
- **下一步职责边界**：本轮不冻结新的小修方案，也不自动继续调温度/kappa/门。保留目标条件化辅助选择和历史时间—状态信息需求，可以讨论原变量表示、联合embedding/PDM或预测映射之前的功能接口；不再将模块限定为输出残差。是否保留SOFTS/APT来源、改变接入或换源，由ChatGPT综合新证据决定。Codex不得自行选论文/仓库、实现新模块或训练。改变loss/LR/patience/seed/数据/冻结/选点属于另行科学取舍，不混入纯模块比较。
- **证据与停止点**：`/public/home/yueweiting/大论文/amd-execution-evidence/m6/timemixer-uv-v4-development-runs/urbanev-f4-f1f4-uv-v4-first-batch-v1/first-batch-review-diagnosis-r1/`保存完整结果、逐样本/状态分组、采用与几何诊断、计数及SHA。原artifact/runtime/config/gate_policy与旧诊断/失败保持；本轮仅canonical/M6增量和外置材料，unstaged/index空、不closure、不实施v5/新来源/其余53项。目标二方案A与目标三八格/F4复用合同不变，未评价。

#### v4：固定不修正选项竞争的输出采用（2026-10-18，联合送审）

**依据与边界。** 本轮基于`33e92b150a439ad5dd3d3298e0244835afa9ccd5`，当前工作区仍为`/public/home/yueweiting/大论文/TimeMixer-U+V-v1`、分支`M6-Timemixer`，起点仅两份已知文档unstaged/index空。用户确认ChatGPT已直接阅读完整split报告、方法、执行/保护记录和最新文档，接受声明范围内的方法与主要结论；未宣称本轮独立重算全部SHA或网络端。Codex核对实际引用的续接evidence-manifest SHA `bbe1a5af64fdf332248777e733c5680f393340076bb9798c8168e89c1546a6e3`及Git现场，不重跑64项诊断。旧CPU跨设备专用界、旧false、额外32次test诊断访问及v1/v2/v3目标一Not met均保留；该界不用于本轮关闭/恢复exact或科学排序。本轮是新结构实施，非v3故障repair；没有新选源、真实训练或旧权重微调授权。

**精确结构。** 绑定作者TimeMixer完整前向一次、一次原denorm得到`Y0[b,P,C]`；v3原U/V分别产生`u/v[b,R,P]`，提案公式、独立CPU RNG子流、8×16原型、kappa=1和最终提案投影零初始化均不变。新增每接收者/预测位置的`state=[mu,log1p(sigma),last-mu,mad,Y0-mu]`，L1的mad为0。U的`Linear(54,1)`输入为`[e_r32,core16,state5,u1]`；V的`Linear(22,1)`输入为`[context16,state5,v1]`，两个采用头weight/bias全零初始化。实现以同一Linear参数拆分静态52/20维投影和两个逐位置标量，再广播相加；不物化长P的54/22维拼接。没有detach、freeze、新loss、未来输入、温度/原型数/kappa搜索或第三个可学习融合模块。

`alpha=softmax([0,ell_U,ell_V])`，只包含启用且有效的提案；`Yhat_r=Y0_r+alpha_U*u+alpha_V*v`。关闭支路及无合法辅助来源U的选择质量严格为0，分母不被无效零提案稀释；F1仍保留日历来源。MS只改显式target，M逐接收变量排除自身辅助value；V提案/分数均只看X/M/原Y0，不看U，但竞争集合改变可改变最终alpha_V。off/off直接作者原路径。初始单臂权重1/2、双臂1/3，提案均0，公共B初参与RNG不变；首步采用头/部分上游零梯度合法。直接修正相对该模型自己的Y0满足绝对值不超过1，不保证相对历史独立B有界、梯度受控或误差改善；采用权重不解释为可靠性或因果概率。

**来源与身份。** SOFTS固定commit `f5d35fd7c3e716b6383ce6d3cc42c131e32c3c44`（MIT）、APT `98a4c9c017666207b02029f842eff92818f0eab8`（该固定版本仍无明确许可授权）、TimeMixer `e24610583b36fdd8c76cc17a8df4e65759a5f460`（Apache-2.0）及既有论文/审计只读复用，17项关键作者文件核对，无新下载或APT作者代码移植。采用分数/竞争融合明确为项目改造，不声称原APT机制或门控/凸组合本身原创。新包`timemixer_dev_v4/`、v4入口/脚本/resolved/永久测试独立；source覆盖28项实际执行依赖，旧包复用的loader/调度/BestState/状态保护按SHA绑定。candidate/revision/spec/task/runtime/checkpoint/receipt/registry一致，v1/v2/v3的checkpoint、grant和F4结果不得冒用v4。

**科学配置与完整接线。** 从SHA `c8428a04a4c31d13d73aa154ebb8f0beaff9e49be7e6301636516bf22a31c357`的实际v3 resolved派生并保存v4，仅改结构/候选/task ID/源码/派生来源/产物身份。77项逐任务科学字段完全一致，37格第二轮B引用、8格同v4 F4复用、24/24/29、1340最大run-epochs不变；15个真实数据路径只做stat，37个B result只核对文本SHA，不读真实CSV或旧真实checkpoint。原第二轮fresh seed2024、Adam/OneCycle、MSE loss、validation MSE严格best、patience、batch、marks和全部数据政策不变。训练协议历史版本字符串保留，不因候选改为v4而改科学协议。

v4配置→原loader→v4模型→train/validation-best/早停→best完整test→checksum/原子发布→精确汇总已通过真实worker合成CSV接通；恢复前完整身份/活动Adam/RNG/进度校验、所有权拒绝无副作用、不可覆盖成功、不明test claim拒绝重测、逐child/wave核账、STOP和失败停后续均保留。目标一仍每fold独立四H、双指标各`UV<U<B`且`UV<V<B`；目标二方案A各指标独立≥8/11；目标三两fold八格、双路径排序及同版F4复用不变。首批只准备24项/6个原顺序q4波次/480 run-epochs，最多1,485,300 updates，其余53项不启动；完整首批只能评价目标一。

**实际验收与资源。** 本轮40/40定向CPU测试通过、0 error/failure/skip、无非预期失败或复验；模型/公式14、worker/恢复12、指标/配置10、交付保护4。主进程81次成功Adam更新（其中class fixture建立2次）、fork子进程8次，低于预登记100/8；故障注入属于预定负例，日志与合成证据保留。没有真实数据模型评价、真实test新增预测、GPU查询/负载或CUDA初始化。原B off/off输出/loss/实际梯度/Adam/OneCycle/RNG与合法epoch恢复保持专门exact断言，不借诊断容差放宽。双波在已有CPU fork/runpy fixture上通过、45秒边界未改；冷CLI仅元数据waves，不冒称冷exec训练队列/GPU实测。没有重跑39/32/281等旧套餐。

Urban F4全profile实算参数B/U/V/UV为`70885/75773/71598/76486`，新增U55、V23个采用参数。77项所需23个不同完整结构实际构造核算，未增加资源核算模型前向；U的M模式保留O(C²)，最大登记接收/来源条件张量约7,225,344 bytes（float32），长P按[b,R,P]广播，V权重[b,R,8]。这不是GPU峰值实测。复用既有A800/Urban batch128 q4证据提出同6波q4，GPU管理查询仍60秒、最多3次、仅超时重试；实际启动须重新检查UUID/余量/全局锁，无强制新serial/q4或makespan probe。

**证据与停止点。** 唯一外置送审根`amd-execution-evidence/m6/M6-Timemixer-v4-implementation-r1/`保存来源分类diff、已存resolved与现场source比对、参数/科学对照、40项日志/真实消费、不可执行template/分开操作命令及全量/增量patch、精确manifest。template保持`commit=null`、`review_approved=false`、恢复默认不准，未创建真实attempt或许可。v4工程自检Passed；ChatGPT新字节review Pending；Git closure未执行；真实训练未执行；全部效果Not evaluated。此前两份诊断文档与本轮实质实现统一unstaged送审、index空，不先单独closure、不自动进入训练或M7；v1/v2/v3负向结果及旧产物保持原字节。

<a id="m6-timemixer-v3-full-split-error-continuation-r1"></a>
#### 完整split诊断专用政策v2、精确续接及完整定位（2026-10-18）

**明确的后续授权。** 用户确认ChatGPT已核验并接受旧停止包报告、48份证据、39份登记来源及Git/文档SHA的声明范围；这不代表原1e-6数值检查Passed或此前64项完成。本次用户在观察到超界后另行批准`cpu_gpu_fullsplit_diagnostic_v2`，仅用于固定32份best/64个model-split的CPU float32完整推理与原GPU指标比较：`abs(cpu_metric-saved_metric)<=1e-6+1e-5*abs(saved_metric)`，MSE/MAE及按相同elements归一后的SSE/SAE适用，finite/身份/数据精确要求保持。不修改本文件常规数值准入表、关闭/恢复exact、原训练/选点/早停/test政策或效果gate，不冒称训练前冻结或Weather例外外推。新政策引用旧diagnostic-plan SHA，单独保存在原完整split诊断根的`continuation-r1/`。

**范围与访问。** 旧B fold1/H3 validation的预测SHA `6fd478614d4cb52bcc2dfdaecd8da77efe7c0ce6bd0b0169d9fd7960faaccf09`、15950完整cursor、125batch/尾78及best/记录核对后，只从数组生成新复核，不重推。按旧64key求差得到63，新增31 validation+32 test、22459完整batch/2870450呈现；全部完成。累计64过程、validation32/test32、22584batch/2886400呈现，CPU best加载33=旧1+新32，首个B仅为test重载。数据loader累计18次、CSV前缀解析72次/122496时间记录，其中test时段12288条；与32次完整test模型评价分账。原正式test_calls/claim/metrics/seal/registry均不写回，本次额外test是已授权开发诊断，不是首次test或独立盲测。旧停止包51文件/旧false原字节保留。

**数值和完整结果。** 64项在新政策下通过、输入/输出/统计finite；最大MSE绝对差`6.079013415982715e-6`（B fold1/H9 test，该项允许`1.1644625553792394e-5`），最大MAE差`3.0288857740812247e-6`。全部24个每fold/split/臂/指标的相对B方向与保存GPU一致，差距超过实际总体数值差异量级。不能把总体容差用于逐样本/小组GPU等价；全部分组使用同批CPU B，正式效果仍取原GPU。fold4的相对收益反转并非绝对test MAE高于validation：B为`0.609781→0.470759`，U/V/UV分别`0.575326→0.504957`、`0.571123→0.484500`、`0.574737→0.497267`，B下降更多。原4H×3臂的test MAE均未胜B，目标一Not met保持。

**新机制证据。** 完整train历史阈值固定的mean最低四分位占比`20.74%→32.90%`，std最低组`23.35%→41.57%`，near-constant历史占比`2.57%→5.65%`。按mean组描述性分解，U/V/UV的val→test相对MAE变化中，组内项约`+0.04669/+0.03432/+0.04222`，组成项`+0.02197/+0.01808/+0.01933`；固定validation占比后test差分别`+0.01223/−0.00434/+0.00718`，不能说V也必然仍失败。小时/周末组成项小或有利，不能单靠日历占比解释；node组成不变是全节点等权设计结果。所有275节点/连续日期/组均报告，非只选最差位置。

test中独立B的平均有符号偏差约`−0.03238`，U/V/UV最终为`+0.15104/+0.08134/+0.11465`；残差仍改善各自own-Y0的整体MAE，但收益远小于validation。near-constant组中own-Y0与B的MAE贡献接近，而输出残差在validation/test均增加MAE；test对全体MAE的直接贡献为`+0.01011/+0.00482/+0.00644`。这是同权重算术作用，不证明重新训练删模块后的行为。按原每node scaler零点匹配的标签占比`4.43%→7.25%`，test零点组对净ΔMAE贡献`+0.02549/+0.01627/+0.02014`；它及B低误差组均属事后真值分组，不能转成推理条件。own-Y0较差支持共训分工，不等于主干损坏，不自动采用freeze/stop-gradient/辅助loss。

**交回裁决。** 唯一最小待审方向是预测时历史可见的增量风险控制，near-constant输出旁路保护有直接证据；未实现、未在test上产生一个新后处理成绩或冻结v4公式。该组仅占test5.65%，非近常数组仍有MAE代价，不能许诺小修足够满足两个单臂及组合门槛，也不能原样保留失败单臂后只更换另一支。若需更大接口/新U2/V2，论文检索、来源选择与结构设计仍回ChatGPT。新增6项续接/政策及4项统计工具测试通过，复用旧7项，无模型套件重跑；新输出与完整/增量patch统一送审，ChatGPT新字节review Pending。只两份权威文档unstaged、index空，不commit/push/merge、训练、补fold或执行其余53项。

<a id="m6-timemixer-v3-full-split-error-review-r1"></a>
#### v3完整validation/test逐样本定位：首个数值核验停止（2026-10-18）

用户本轮明确授权读取v3本批24个best及精确配对的第二轮8个B best，在CPU/eval/inference_mode/float32/线程1/batch128下各一次完整validation/test；额外test诊断应独立记账，不能改成原首次test或盲测。不训练、不选checkpoint、不改原产物或科学合同。本轮已核验训练commit `33e92b150a439ad5dd3d3298e0244835afa9ccd5`、三端0/0、既有两份文档modified且index空、resolved SHA及32份best的引用/文件SHA；未重做655文件或48份checkpoint全审。只在v3结果根`full-split-error-review-r1/`新增工具/证据。ChatGPT此前已读报告及相关文档内容，但其远程工具未完成独立SHA/Git复核，不记录为全部字节审核或closure批准。

预登记64个model-split、2886400次样本呈现、22584个完整batch forward，validation/test各32次。历史分组固定为forecast-origin小时/周末、完整train历史mean/std四分位、方差<=1e-8的近常数、全部原序节点和连续日期；阈值只取train。工具7项合成检查通过，不构造合成模型、不更新参数。第二轮原helper与现行helper存在已知resolved-profile/分钟marks支持的包装差异；保存原commit文件并核验，本次K4小时完整x/y/marks、窗口/节点/scaler及metadata精确相同，不把文件整体SHA不同误判为数据冲突。首次工具的过强整文件等同断言和随后外置脚本语法错误均已修正、保留日志，发生在任何模型前向之前。

实际只完成`B/fold1/H3/validation`：原best SHA `8078e0429edac5ca2e833de42a9663a0ac9e0f5fcd76cb97269dd80fc65302a6`，CPU严格加载1份best，15950元素、125个完整batch（含78尾样本）。原MSE/MAE `0.5888678177135626/0.5326005399124084`，CPU为`0.5888698366130992/0.532600610864883`；差分别为`2.0188995366599016e-6/7.095247456234688e-8`。事前采用现行归一化metric_atol=1e-6、rtol=0，MSE超界，入口停止；已导出预测保留，不扩大容差或重跑择优。该界源于常规工程政策，CPU/GPU适用性和差异来源仍需ChatGPT裁决，不能据此宣称原B技术失败或破坏科学可比性。剩余63过程未执行，fold4反转位置、组成/组内变化及完整误差归因尚未取得。

新增完整validation模型评价1、完整test模型评价0，backward/optimizer/Adam/CUDA/GPU查询均0。必须同时披露：来源对齐使用现行及原第二轮loader各一次，均读至fold1 test_end=720，包含test区间[648,720)；这是2次含test前缀的数据解析，不是test未接触，也不是2次完整test模型评价。共同validation/test记录键及历史统计已导出，test没有模型预测。原metrics/test_calls/claim/seal/registry和全部checkpoint保持原字节。

解释修订：own-Y0劣于独立B只支持共训分工/适配，不能直接证明主干损坏或据此推荐freeze/stop-gradient/辅助loss；此前按`abs(B(X)-y)`划分的“typical”应解释为事后B低误差组，成员依赖真值，即使阈值来自train也不是推理可识别状态，不能用作残差关闭规则。保留原统计，不倒改历史。后续先交ChatGPT判断CPU数值核验口径/必要的受限定位；不自动重推已完成split、训练、实施v4或选择新来源。本轮只两份权威文档unstaged、index空，新证据review Pending；原目标一Not met、目标二/三Not evaluated不变。

<a id="m6-timemixer-v3-postrun-diagnosis-r1"></a>
#### v3首批完成审计、B/v1/v2/v3对照及改造可行性（2026-10-18）

**实际完成与身份。** `timemixer-uv-dev-v3`首批UrbanEV-F4、fold1/4×H3/6/9/12×U/V/UV共24项已完成，6波；实际训练/当前commit为`33e92b150a439ad5dd3d3298e0244835afa9ccd5`。真实许可为`M6-Timemixer-v3-implementation-r1/launch-authorized-r1/launch-binding.json`，SHA `30132c7ebc5f9707d1b3db5b0fe839393d231f8963d0fc1865535e989bad1382`。本轮在clean训练版本先审计后诊断，再统一增量修改两份文档；不改变原runtime/config/gate_policy或成功、失败产物。旧v1/v2审计/机制接受范围沿用用户交接，不再重做或改名。唯一外置送审根为v3首批结果根下`first-batch-review-diagnosis-r1/`。

**审计自检范围。** 实际655个attempt文件Python/系统SHA一致，24个回执/run、6波精确任务与child输出、完成注册表、许可/source/producer/profile/data/scaler/marks一致；staging空、无failure/STOP，owner和末波4个进程已退出。48份本批best/last在CPU检查身份、key/shape/dtype/finite、活动Adam/moment/step、scheduler/LR/beta1、BestState、journal前缀及RNG格式通过。318 run-epochs、931047 updates、24次保存的完整best-test访问及SSE/SAE/元素数独立复算一致。没有实例化optimizer、没有CUDA恢复或训练轨迹重演；此前波次PID历史未保留，不补造逐PID退出记录。最后`progress.RUNNING`为历史快照，原字节保留。首次外置审计因无扩展名registry读取工具错误而失败，实际回执一致，修工具并完成复验，原失败日志保留；未修模型或产物。

**完整效果。** v3 fold1四H均值U/V/UV为MSE `0.6955358649384490/0.7210320927999367/0.7189510727369660`，MAE `0.6159710746769994/0.6315038607143635/0.6330696495845880`；fold4为MSE `0.4490491604843632/0.42669823023309217/0.44078735464061325`，MAE `0.5049574194262557/0.48449937176648356/0.49726755742833556`。B仍为第二轮8格正式来源。目标一逐fold、四H等权、未舍入的MSE/MAE各需`UV<U<B`且`UV<V<B`：Not met；fold4共12项test MAE均未胜B。目标二方案A、目标三八格平均及同版F4复用不变，均Not evaluated；不启动剩余53项、补fold或追加seed。

**新的机制证据。** 复用原4096条train/validation缓存及B/v1/v2 trace，只加载24份v3 best；280次完整forward、12640次呈现（含观测/真实开关一致性），局部干预768次/49152呈现。独立B与该增强模型自己的Y0明确分开，`Yhat-B=(Y0-B)+Delta_U+Delta_V`逐样本保存。固定validation六个fold/臂的own-Y0平均都比独立B差，UV漂移更明显；支路在补偿并改善自己的Y0。U的选择与V的动态原型真实生效，未发现普遍固定偏移/饱和或原型塌缩；固定train均值pi明显恶化，V/UV validation解析局部导数J约[-0.192,1.881]，6/4096为负、没有|J|>2，不能据此宣称全模型梯度已验证。v3输出残差位于原head/denorm之后，不能再用旧版趋势head放大残差解释本版。

**误差结构与边界。** 按旧B train残差边界分组，validation中B原本小误差组MAE上升、大误差组明显下降；其中own-Y0已发生偏移，不能全归因于最终残差。UV有重叠成本，但同权重合成仍优于任一旁路，单凭相消或2uv正值不能判组合失效。完整fold4的12项validation两指标均胜B却未保持到test MAE；best有7项在OneCycle上升、17项下降，不是单一过早停止解释。没有逐样本test预测保存，本轮test新前向0，不能声称已解释test尾部或分布原因。原第二轮训练、MSE loss/validation MSE严格best/早停、test开发反馈政策全部不变。

**可改造性与职责。** U辅助选择及V状态校准思路有价值，但两者现有单臂都不能原样冻结为已达标。现证据不足以冻结一个新的最小v4公式；不优先机械改kappa/温度/原型数、删日历、增第三融合门或据参数范数选源。交回ChatGPT重审增量信息、典型误差保护与共同适配职责；任何替代机制只登记能力/张量接口需求，不由Codex选论文/仓库/名称或实现。新接口仍须兼容MS/M、F1–F4及独立开关；冻结B、改loss/LR/patience/选点等另属需批准的科学政策，不能混为纯模块收益。后续结构和训练均待用户/ChatGPT明确合同，本轮不实现v4或产生新许可。

**状态。** 技术完成；artifact audit为Codex声明范围内自检Passed；本轮ChatGPT result review/机制审核Pending；目标一Not met、目标二/三Not evaluated。最终13项外置工具自检通过、24模型观测/真开关精确一致；CPU checkpoint读取72次=48审计+24诊断，旧B/v1/v2权重读取0；test新前向/backward/Adam/GPU均0。模型/训练器/loader/配置/共享来源和原产物不变，只有本分支canonical/M6两份文档unstaged、index空；统一送审，不单独closure文档。

<a id="m6-timemixer-v3-implementation-r1"></a>
#### v3：选择性辅助输出残差与时间—状态原型校准（2026-10-17，统一送审）

**授权及身份。** 用户已确认v2结果/机制报告在原声明范围内获ChatGPT接受；v1/v2目标一Not met、目标二/三Not evaluated及全部负向证据继续保留。本轮由ChatGPT完成新来源和设计选择，Codex只实施固定合同，不自行替换来源。新身份为`timemixer-uv-dev-v3`，是新结构而非v2小修；仍在M6及当前工作区/分支。基点为`553332e5cf73a66a7859f4d51b26905667d21c63`，本轮不commit/push、无真实训练授权。此前两份文档增量与本轮模型、训练接线、指标及启动材料统一送审，不先单独closure。

**唯一插入位置。** 直接继承SHA绑定的原作者TimeMixer Model，不继承v1/v2增强forecast。先完整执行一次`Y0=B_theta(X,M)`，保留多尺度/Normalize/embedding/PDM/原trend旁路/head/求和/native marks和一次denorm；随后在`post_author_denorm`处并行加`Delta_U`、`Delta_V`。Y0仍处于fold train-standardized评价坐标，并非kWh或B内部窗口归一化坐标。MS仅修改显式target_idx输出，M全部C接收；分支读原始变量轴X/M，V只读Y0，不读U core、U修正或Y0+U。无第三个融合模块、额外loss、再次denorm或非负裁剪；关闭两支直接返回作者路径，无新增参数。

**U（SOFTS-inspired）。** 无参数窗口统计`mu=mean_t(X)`、`sigma=sqrt(mean_t((X-mu)^2)+1e-5)`、`z=(X-mu)/sigma`，不调用B Normalize、不detach或拟合scaler。`e=LN32(Linear_z(z_c))+Linear_a([mu,log1p(sigma)])`；32→32→16 GELU value，32维无bias Aq/Ak及零b_cond生成接收条件logit，经32→16投影；每核心坐标沿来源softmax，附固定零logit/零value null。MS只允许显式aux，M屏蔽自身辅助value；目标仍作为query/gate条件。core与e_r拼接，经48→P sigmoid gate，乘无bias的16→P投影，得到`dU`；`Delta_U=tanh(dU)`，固定kappa_U=1个目标train-standardized单位。无来源直接旁路、core=0严格零。输出投影零初始化，其余线性Xavier/bias0、LN1/0；删除gamma、历史L位置改写和历史STD上界。参数量`32L+4384+65P`，Urban为4833。保留core聚合/接收融合思想，目标条件化/mask/null/水平统计、输出限幅和零初始化均是项目改造；不移植STAR随机池化或声称M具有线性通道复杂度。

**V（APT-inspired）。** 仅用登记native marks首尾`m=[M[:,0],M[:,-1]]`及接收自身`a_r=[mu_r,log1p(sigma_r),X_last,r,mean_t(abs(diff X_r))]`，L1差分0。`query=LN16(GELU(Linear_t(m)+Linear_s(a_r)))`；8×16可学习prototype经`softmax(query @ prototype.T / 4)`得到pi/context，16→16 GELU再16→2P投影，固定先P维aV、后P维bV。`dV=aV*(Y0_r-mu_r)+bV`，`Delta_V=tanh(dV)`，kappa_V=1；不detach Y0、mu或原型。Wt/Ws/Wh及prototype Xavier，其余bias0、LN1/0，最终Wf weight/bias全零。参数量`32K+528+34P`，Urban K4/P1为690。仅历史信息，不新增未来终点marks/Weather分钟/Exchange特征/节点或变量ID；缺失或错K明确拒绝。保留时间条件原型匹配与仿射动机；删除原APT双向变换/de-APT、top-k、预训练freeze、正交/均衡/仿射辅助loss。故是独立APT-inspired实现，不是APT复现，删去原训练机制可能损失其稳定性和收益。

**来源落地。** TimeMixer继续绑定`e24610583b36fdd8c76cc17a8df4e65759a5f460`及原文件SHA；SOFTS复用`f5d35fd7c3e716b6383ce6d3cc42c131e32c3c44`、原31页正式PDF及MIT记录。新APT实际checkout为`98a4c9c017666207b02029f842eff92818f0eab8`，关键APT/runner源码SHA匹配用户合同；AAAI正式PDF已验证PDF格式、pypdf解析9页并保存文本，另存`paper/APT-AAAI2026.pdf`同SHA副本。固定tree/README未找到明确代码许可，不按MIT/Apache处理，也未复制作者APT实现进执行代码。来源根为`amd-execution-evidence/m6/M6-Timemixer-v3-references-r1/`，论文公式/真实调用链及保留删除新增对照见source-audit；v3的V来源仅APT，Pathformer只保留历史身份。

**接线、协议与评价。** 独立`timemixer_dev_v3/`、v3入口/启动脚本和已保存v3 resolved一次接通原loader→模型→Adam/OneCycle→validation MSE严格best/早停→best完整test一次→checksum/原子发布→精确任务汇总。只读复用原loader、调度、BestState和活动Adam/RNG恢复保护；身份不符先拒绝再写live。v3 candidate/spec/source/task/runtime/checkpoint/receipt/registry独立；相同shape不接受v1/v2 checkpoint、grant或F4。底层launch/checkpoint/dual-gate技术schema可沿用，不能代替candidate/revision校验。所有权拒绝无副作用、逐child/wave核账、STOP、失败停队列、不明test claim不自动重测和已完成不可覆盖均保留。

从已审核v2 resolved逐任务派生v3，仅candidate/revision/源码/产物/任务ID等技术身份改变。77项仍为24/24/29、37格B不重训、8格同v3 UV F4精确复用、最大1340 run-epochs；profile/training/data/split/scaler/node/marks/L/P/H/seed/窗口算术未变。第二轮fresh2024/float32/Adam/OneCycle、MSE loss和validation MSE选点不变。目标一每fold四H独立，MSE/MAE各自`UV<U<B且UV<V<B`；目标二方案A两指标各至少8域、获胜集合可异；目标三仍两fold八格平均及F4复用。均使用未舍入严格小于与精确覆盖，不跨域原始误差平均；工程完成、数值条件和结果review分开。

**本轮自检与停止边界。** 39项定向CPU验收通过：原B关闭初参/key/输出/loss/梯度及Adam/OneCycle逐项精确等价，模块子RNG不影响B；两投影初始修正0，少量更新后新增参数组梯度接通；独立float64公式/null/mask/marks/轴、输出限幅、V与U独立；真实合成CSV worker四臂/F1–F4/H-P/EPF/M，合法epoch精确恢复、拒绝不明test/跨版本/损坏状态、封存/duplicate/STOP/所有权/双波及双指标覆盖保护通过。主进程80、fork子进程8次合成Adam更新；真实数据/旧checkpoint验收、真实test新前向、GPU查询/负载均0。原历史套件未重跑。fork/runpy验证范围与冷CLI纯元数据分开，不称冷exec双波或GPU恢复实测。

Urban全profile参数量B/U/V/UV为70885/75718/71575/76408。U的M模式为O(C²)，V原型权重[b,R,8]、校准[b,R,P]；静态量级不等于GPU峰值。按既有A800/Urban batch128 q4和结构准备固定6波，未恢复强制serial/q4或makespan probe；启动仍保留UUID、余量、全局锁及60秒/最多3次/仅超时重试。首批24 ID逐项映射v2实际顺序、最大480 epochs/1485300 updates，仅为非执行材料；commit=null、review_approved=false、默认不恢复，不创建真实attempt或许可。实现自检Passed；ChatGPT本轮implementation/runner/文档review Pending，Git closure未执行、v3真实训练未执行、三个效果目标Not evaluated。统一证据根为`amd-execution-evidence/m6/M6-Timemixer-v3-implementation-r1/`，停在统一送审。

<a id="m6-timemixer-v2-postrun-diagnosis-r1"></a>
#### 同源v2首批审计、机制对照及待裁决事项（2026-10-17）

用户已通知v2两项修订、独立身份/训练链路、逐fold目标一及32项CPU审核Passed；25路径已在`553332e5cf73a66a7859f4d51b26905667d21c63`精确closure。其后用户明确批准`timemixer-uv-dev-v2`首批UrbanEV-F4、fold1/4×H3/6/9/12×U/V/UV的24项fresh seed2024完整训练，真实grant SHA为`56d64e5cd3cff5389e1f09ad5b1a32d7cdba1178fedbc41602f4e3284089f076`，不是launch-ready-r1旧草案。第二轮完整协议、每run max20/patience5、6波q4及双硬指标不变，B复用第二轮8格；其余53项不在本批启动授权内。

本批结果位于`amd-execution-evidence/m6/timemixer-uv-v2-development-runs/urbanev-f4-f1f4-uv-v2-first-batch-v1/`，attempt为`urbanev-f4-f1f4-v2-first-r1`。唯一新增外置送审目录为该根下`first-batch-review-diagnosis-r1/`。先在clean训练版本完成只读审计，再做诊断及文档增量：24/24、24回执/成功registry、6波、staging空、无failure/STOP，owner与最后4子进程均退出；progress保留最后RUNNING快照。实际枚举655个attempt文件，Python/系统checksum一致；含552个run payload和48份best/last的CPU模型/活动Adam/OneCycle/BestState/RNG格式/进度核查。318 run-epochs、915691更新及每项一次best完整test记录自洽。v1/v2 profile/data/scaler/marks/test_data_sha/元素数相同；B结构化来源复核，未加载B checkpoint。此为Codex自检Passed，不是CUDA恢复或ChatGPT result review Passed。没有保存的逐样本test预测，本轮不补造。

完整保存指标逐fold四H等权：fold1 B/U/V/UV的MSE为0.879999/0.700376/0.874765/0.707976，MAE为0.681283/0.614660/0.677156/0.618337；fold4 MSE为0.445213/0.429769/0.450309/0.437302，MAE为0.470759/0.478436/0.473690/0.486024。展示值舍入，判断用原值。U v2较v1两个fold平均双指标均改善，但fold4 MAE仍比B差1.631%；V fold1平均改善、fold4较v1更差；UV两fold平均均不如同版U。因此目标一逐fold双硬Not met，目标二方案A/目标三既定八格平均和F4复用均Not evaluated，未跨fold抵消或修改旧运行policy。

机制诊断直接复用v1 SHA绑定的16组256窗口及B/v1 trace，4096条样本不重选。只加载本批24个v2 best，CPU/eval/no_grad/线程1/batch64；8条正常/同权重旁路主路径512次完整forward/32768次呈现，24组有无观测一致性48次/192次，总560次/32960次，预测逐位一致、参数/持久buffer/开关恢复正确。另32次固定train均值tau路由干预和32次原tau重构均为局部补算。8项合成工具及5项保存结果检查通过，合成完整forward12次/24次呈现，未超过20上限；实际与合成合计572次/32984次呈现。CPU checkpoint反序列化共72次（审计48、诊断24），新增test/B/v1 forward、optimizer实例、backward/Adam更新及GPU查询均0。绘图首次因amd缺matplotlib失败，日志保留，复用既有/usr/bin/python3绘图环境，不安装依赖或重跑模型。

新增机制证据：U实际改写/同模型历史RMS比由v1约0.91–2.86降为v2约0.27–0.65，限幅确实激活；近常量目标下修正受抑制，但诊断组没有稳定比v1更差。fold4/H6 U的共同评价空间Q旁路变化RMS仍由约0.768增至0.868，远大于PDM预测变化，说明历史限幅不约束后续head作用；不能仅凭affine变大宣称绕过限幅。V的tau投影/原PDM投影RMS比约0.68%–8.05%，固定train均值tau后的预测变化RMS约0.00030–0.02489、误差方向混合；它已被利用，尚未转化为稳定收益。UV H6第三尺度pi从v1近1变为v2约0.621，H9也缓解固定偏好；H12仍约0.951，但加权实际第一尺度贡献RMS15.829大于第三尺度2.191，pi不能当预测贡献。所有尺度Y由最终求和共同监督，V还在调节U主要作用的原trend路径。完整误差与采样误差分组严格区分，没有test逐样本证据便不解释其尾部因果。

本轮仅给一组首选可行性判断：保留U v2作为已有正向信号，fold4 MAE仍为硬失败，不再凭小窗口自动选一个U新结构；V优先回ChatGPT重审作用对象、目标相关条件化与共同校准，当前不自动再加统计/温度/rho或冻结v3。若需新U2/V2，论文检索、阅读、来源选择、改造及组合由ChatGPT完成，Codex只提供能力/现有张量接口/需避开的限制。没有搜索下载新来源、修改模型/训练器/loader/resolved或生成新许可，也不启动其余53项、补fold/seed或进入M7。本轮两份文档及外置材料统一待审，全部unstaged、index空，不commit/push/merge；v2技术完成、artifact自检、机制review、ChatGPT result review与效果gate分别登记。

<a id="m6-timemixer-v2-implementation-r1"></a>
#### 同源v2：两项已批准修订、独立身份与统一送审（2026-10-16）

本轮用户已批准实施上一轮同源最小建议，机制review Passed依据为用户交接；不等于ChatGPT已经读取本轮新实现。Codex完成实现、独立训练链路及CPU合成验收，停在统一送审，不commit/push、不真实训练。仍由ChatGPT决定是否需要替代机制；新U2/V2来源检索、阅读、选择及组合必须交回ChatGPT，Codex没有选择或下载新来源。

新增包`timemixer_dev_v2/`、入口`timemixer_train_v2_entry.py`、脚本`scripts/ch3/start_timemixer_uv_v2.sh`及`configs/timemixer_uv_round2_resolved_v2.json`，候选ID为`timemixer-uv-dev-v2`。v1的包、入口/脚本、配置/测试、24项产物及诊断保持原字节；稳定checkpoint验证/恢复和loader/OneCycle/BestState只读复用。候选与结构修订贯穿spec/task/checkpoint/runtime/receipt/registry，v2恢复在写入live状态前拒绝v1或错误趋势模式；v2 fresh不加载旧B/U/V/UV权重。只保留U/V两个独立开关，无混合旧新模块的额外臂。

U仅将原实际残差`r=gamma_U*delta`改为`s*tanh(r/s)`，其中`s=sqrt(mean_t((z_r-mean_t(z_r))^2)+1e-5)`、`z_r:[b,R,L]`取修改前Normalize后历史。s/z正常反向，无额外detach/clamp/温度；原核心、选择、null/gate/gamma初始化及插入点保留，新增参数0。这只限制历史直接改变量，不保证最终预测改变量有界。V在CI0读取同一次pre_enc送往原out_res的实际目标趋势，增加mean/last/mean-abs-diff三项，使h输入3D→3D+3、新增48权重；CI1没有原始趋势预测旁路，保持原3D计算。原rho=.5、求和、预测头、PDM、单次denorm、MS/M及marks语义不改。

第二轮完整训练、MSE loss、validation MSE严格best、OneCycle/早停均继承原resolved，不重新搜索参数。77项非执行覆盖保持24/24/29、37格B/0重训、8格同v2 F4复用和1340 run-epochs上限；首批只准备24个新ID/6波/480上限，没有真实启动许可。新政策`timemixer-uv-dual-gate-v2`在训练前明确：目标一每fold独立四H、MSE/MAE各需`UV<U<B`且`UV<V<B`，不得跨fold抵消；目标三仍两fold八格等权及同v2 F4复用；目标二仍方案A两个指标各至少8/11、集合可不同。旧原运行及结果后分析政策不倒改。

32项本轮定向CPU复验全部通过；原首轮失败、冷exec双波45秒超时及其8次子进程更新保留，复验准确范围为既有CPU fork/runpy实际v2双波入口与冷CLI元数据，不冒称冷exec双波通过。累计154次主进程、16次子进程合成Adam更新，真实CSV/checkpoint读取、真实test新增前向、GPU查询/负载均0。完整证据统一于`amd-execution-evidence/m6/M6-Timemixer-v2-implementation-r1/`。新实现及操作材料review Pending；q4沿既有简化政策准备，无强制probe，实时资源及最终许可留到审核closure后，用户最后启动。

<a id="m6-timemixer-mechanism-diagnosis-r1"></a>
#### 先诊断、最小改造建议待审与来源职责（2026-10-16）

Codex负责现有实现、已保存实验、受限诊断及可行性分析；ChatGPT收到回执后先综合分析，再决定现有U/V是否值得修改。如需新U2/V2，来源检索、阅读、选择、组合与最终结构由ChatGPT完成；Codex不得自行选择替代论文/模块，或自动串联换模块、实现、训练。本轮仅在外置`mechanism-diagnosis-r1/`生成证据与待审建议，模型/训练器/loader/resolved/原gate_policy保持原字节。

新合同固定fold1/4、四H、F4，每cell train/validation各256个确定性窗口、正常四臂及五种同权重推理旁路共9条路径；实际32份best严格CPU加载，4096条窗口记录、640次完整模型forward/37120次样本呈现，backward/optimizer/test新增预测均0。8项合成工具与4项保存证据核账通过；U有效改写及V实际路由/趋势修正等证据见唯一M6专节和外置报告。这里只建议U残差限幅、V补齐原始目标趋势路由上下文，未冻结新候选或授予实现/训练；旧24项负向结果和完整test反馈保留，诊断样本不替代效果判断。

用户已接受首批报告声明范围内的审计结果，不代表ChatGPT重新执行全部二进制核查；本轮机制分析review Pending，不自动升级为本批最终result review Passed。目标一每fold四H双指标合同、目标二方案A、目标三现行平均及F4复用不变。下一步由ChatGPT裁决，无论改现有模块还是换来源，均不自动启动其余53项、补fold或进入M7。以下历史Pending等保留当时事实。

<a id="m6-timemixer-first-batch-review-r1"></a>
#### 首批24项完成审计与结果后逐fold口径（2026-10-16）

60秒查询修复review及精确closure已完成，实际训练/当前HEAD为`437b43b5ace68329ceb5a18cf75952baaa9103c4`，分支`M6-Timemixer`、工作区`/public/home/yueweiting/大论文/TimeMixer-U+V-v1`不变。首批UrbanEV-F4、fold1/4×H3/6/9/12×U/V/UV共24项、6波已技术完成；B复用第二轮8格原始结果，不重训。原第二轮完整训练、seed2024、MSE loss、validation MSE严格best、OneCycle及早停均保留；累计297 run-epochs、909136次optimizer update，每run保存一次validation-best完整test。其余53项没有执行。

本轮先按原commit、resolved SHA `4839ccdaf2c2e67edcf2bfda86cf6786c96f2e7a64b17599bd7d3879aaf618a5`和实际launch/runtime完成只读审计，再更新本文。24个run/receipt精确覆盖、staging空、无failure；owner/最后一波子进程已退出。`progress.json`的最后RUNNING为历史快照，结合complete、日志及回执判断完成，未改写原产物。552个run payload及补充655个attempt文件经Python/系统checksum核对；实际CPU读取本批48份best/last，检查模型key/shape/dtype/finite、活动Adam状态/step、scheduler/LR/beta1、BestState/进度、journal与RNG格式。909136条更新记录逐条对照原OneCycle；validation严格best/早停、test一次记录及SSE/SAE/elements算术一致。只核对B保存result/history/manifest/config与split/scaler等元数据，不加载B checkpoint；真实数据仅stat、保存绑定比对，不重新拟合或test。该CPU审计不等于CUDA恢复或数值重演。

**本轮用户新决定是结果后分析口径**：目标一在每个fold内对四H等权平均，每fold的MSE、MAE均需`UV<U<B`且`UV<V<B`，不能跨fold抵消；不要求每H排序或U/V固定顺序。本批只评价fold1、4。原启动合同仍是`timemixer-uv-dual-gate-v1`两fold八格平均，原artifact/runtime/config不倒改；新规则单独保存为外置`timemixer-goal1-post-result-foldwise-v1`，明确是在结果后采用。目标二双指标方案A、目标三原八格平均及F4精确复用不变。拟展示fold1/2与fold3/4仍每fold独立，不启动fold2/3，不取消fold5/6既有范围。

独立复算：fold1的B/U/V/UV平均MSE分别为0.8799985234060477/0.7221074375925883/0.8857283813446492/0.7253898270369060，MAE为0.6812829584677624/0.6290863032376651/0.6846251659191515/0.6307765886190554；fold4对应MSE为0.4452133901119243/0.4479314834009702/0.4469254870560853/0.4407666137673125，MAE为0.47075887906978064/0.49591115391139867/0.47215586068961524/0.4907956106821219。原八格平均两指标均满足UV<U<B，但V<B不成立；新逐fold两fold均不满足完整链式要求，原/新目标一数值均Not met。目标二、三Not evaluated，不宣称整个候选效果Passed。

诊断边界：U在fold1改善，fold4未保持；V两fold平均均未优于B；UV在fold4的MSE下降约0.999%、MAE上升约4.256%。fold4 U/UV四H的best validation两指标均优于B，但test MAE均较差；V的fold4 H6拖累平均，其best epoch1、6轮正常早停，与B best epoch20不同。这些是保存history事实，不自动归因为技术失败。已核对身份、数据/选择/调度/聚合及封存路径；gamma_U、V权重有限统计不证明路由饱和、尾部误差变化或外生变量因果作用。缺少激活、尺度修正与逐样本残差分布；下一轮可建议另行授权的固定train/validation窗口诊断，本轮不补真实test forward、不新增候选/seed/搜索/训练。

证据集中于首批结果根下`first-batch-review-r1/`：只读审计、48份CPU二进制核查、来源与原产物SHA、可复算原/新口径、每H/每fold相对B和UV相对U/V、history/参数统计、图表及8项纯保存指标fixture测试。审计检查器命令日志格式假设、渲染器summary字段定位及amd环境缺绘图库的失败日志均保留；仅绘图使用既有系统Python，无安装，未修改训练产物或放宽数值判断。技术完成24/24；artifact audit自检Passed；本批ChatGPT result review Pending；本轮文档/外置分析待审核、全部unstaged，不commit/push，不进入正式补fold或M7。

<a id="m6-timemixer-gpu-timeout-repair-r1"></a>
#### GPU管理查询60秒窄修复与首批q4准备（2026-10-16）

用户最新证据分别来自用户SSH与ChatGPT Desktop Commander，Codex仅转录这两份交接观察，不冒称亲自执行。两者均返回NVML index0、UUID `GPU-3d365efd-300b-f527-e8fe-703fb0cfb738`、总显存81920MiB、余量81222MiB；耗时超过10秒。Codex本轮独立执行同一身份/显存查询一次，timeout=60，实际13.073184480秒、exit0、stderr空，得到相同输出；随后必要计算进程查询一次，timeout=60，实际12.781181385秒、exit0，未返回本设备计算占用记录；全局锁可取得且已释放。这些只是当时的管理可用性快照，启动时仍重新检查，不等于CUDA训练、GPU恢复数值或U/V显存峰值实测。

可执行源码唯一变化为`launcher.gpu_startup`中nvidia-smi timeout10→60；最大3次、仅TimeoutExpired重试、两次重试间隔、NVML index0/UUID匹配、max(8192MiB,10%总显存)余量门槛、资源锁、owner/start_ticks、失败停队列及STOP原样保留。物理minor2与本轮NVML index0不能混同，CUDA本地训练仍为cuda:0，不改cuda:2，不换卡或容器映射。9项定向mock测试验证成功解析和timeout60、UUID/显存拒绝、绝对及比例门槛、有限超时重试、非超时不重试、supervise拒绝不创建worker或改写既有attempt；无模型计算、Adam更新或GPU负载，原281/21/15/22套件不重跑。

用户已撤回“必须补serial/q4短轨迹、梯度/状态和makespan”前置；并发回归现行简化政策，复用第二轮UrbanEV/TimeMixer batch128正式q4历史、U/V实际结构的静态张量与当前显存/占用/锁快照评估首批6波q4，不因缺新probe阻塞，不把原B历史并发冒称U/V实测峰值。首批精确24 ID、6波顺序、480最大run-epochs、B复用8、余53保留，第二轮MSE loss/validation严格best/OneCycle及双指标方案A均不变。resolved只更新launcher这一项来源SHA，其余task/profile/data/optimizer/gate_policy/训练上限逐项相同，未重新derive科学配置。

新执行证据、来源区分、资源评估及现行60秒外置启动材料集中在`M6-Timemixer-first-batch-admission-r1/timeout-repair-r1/`；旧3×10秒、UUID定向10秒日志/脚本和旧送审包保持原字节。修后ChatGPT review Pending，变更全部unstaged、index空，不commit/push；实际修后commit待审核closure后填写，template保持review_approved=false，不生成可消费许可，不代用户启动长训练。此前双指标closure成功事实不因本次新改动而失效；真实实验未执行、效果Not evaluated。

<a id="m6-timemixer-dual-gate-r1"></a>
#### 现行双指标硬验收、目标二方案A与首批确认（2026-10-15）

用户已确认MSE、MAE分别为硬要求。全部使用未舍入值和严格小于，相等不计改善；训练仍用第二轮完整协议：fresh/seed2024、MSE loss、validation MSE严格best、原OneCycle和早停不变，MAE不参与checkpoint选择。两个指标是效果验收政策，不新增模型候选、seed、科学任务或训练协议。

目标一：UrbanEV-F4，fold1、4×H3/6/9/12的8格等权平均；MSE和MAE各自同时要求`UV<U<B`且`UV<V<B`。不要求U/V固定排序或每格均改善。目标三：同一完整UV的F1～F4，仍按同8格等权；两指标各自同时要求`F4<F2<F1`且`F4<F3<F1`，F2/F3不排序，F4精确引用目标一8个UV结果而不重复训练。

目标二采用方案A：ETTh1、ETTh2、ETTm1、ETTm2、Weather、Exchange各自按H96/192/336/720等权平均；PJM、NP、BE、FR、DE各用H24。11个独立数据集分别与第二轮同任务B比较，MSE胜出域数≥8且MAE胜出域数≥8；两集合可以不同，不要求交集≥8，不跨域平均原始误差。现有train-standardized评价空间、MS目标/M全通道SSE/SAE/元素数聚合及eval尾batch不丢保持不变。

首批已由用户确认：现存精确24 ID，UrbanEV-F4 fold1/4×四H×U/V/UV，B复用8格、不重训；顺序为U-f1、U-f4、V-f1、V-f4、UV-f1、UV-f4，每组H3/6/9/12形成候选q4波次，共6波。每run最多20 epochs，总上限480 run-epochs；其余53项保留在77项/1340最大run-epochs开发覆盖中，本轮不执行，也不增加后续96项正式补齐任务。前三开发目标达标后才按原条件补齐Urban全六fold。

工程改用`timemixer-uv-dual-gate-v1`完整政策对象，launch/run-identity/owned-runtime使用v2，配置、CLI、worker、回执及汇总一致拒绝旧单指标/字符串“both”或不匹配政策。checkpoint技术schema仍v2，完整恢复身份继续严格校验；原checkpoint/result/test记录不改写、不迁移。完整结构spec的历史非执行`main_metric=undecided`字段不承担训练合同，现行策略以resolved/启动合同中的gate_policy为准。成功训练保护键绑定task/profile/数据/模型核心实现，排除报告策略、报告封装源码及提交差异；报告政策变化不授予重复训练权，完整运行/恢复来源仍严格绑定全部源码。

汇总按精确task ID及B配对覆盖分目标判断，拒绝重复/外国ID、完整task不符、错B配对和非法指标；通过既有completed registry跨批汇总。首批24项齐全可输出目标一两指标条件及联合数值结论；目标二/三缺项保持Not evaluated，全77项完整前不输出三个目标总达标。工程完成、数值Met/Not met、result review Pending分开，自动数值达标不等于result review Passed。原21/13、修后15及281项证据继续有效，本轮仅做双指标及受影响CPU复验，详见外置`M6-Timemixer-runner-integration-r1/dual-gate-r1/acceptance.md`。

首对U/V及此前runner修复review Passed的依据为用户本轮审核通知；当前HEAD为上述真实closure提交，新双指标字节仍待ChatGPT审核、全部unstaged。本轮不GPU查询/模型负载、不访问真实train/validation/test或旧checkpoint、不stage/commit/push。资源继续参考第二轮UrbanEV batch128历史q4和U/V静态张量；上轮单次GPU0查询10秒超时，不伪造UUID/余量或q4实测。外置首批材料保持review_approved=false、后续审核commit和GPU身份未填，不可消费；资源准入、真实许可绑定和用户最后启动仍未完成。

<a id="m6-timemixer-runner-repair-r1"></a>
#### runner三项定向修复与复验（2026-10-15，repair-r1）

上一轮18文件SHA/mode及原9份模型文件均经ChatGPT直接核对，21项端到端/13项回归通过是真实历史，但未覆盖三条异常路径：supervise在未取得锁或恢复控制权时也写STOP/failure；Adam活动参数state可缺失且CUDA RNG设备/格式校验不完整；自洽artifact未与实际child分配及当前attempt精确绑定，完成清单直接沿用传入ids。因此原runner review Needs repair，不能以旧自检通过替代审核。

本轮先在自建CPU fixture复现上述问题，证据集中在原runner-integration-r1根下唯一repair-r1增量。修复后，所有恢复前置均先只读检查，合法owner/start_ticks/runtime转移后才允许失败记录与所属子进程清理；拒绝请求不改既有attempt，不发信号。checkpoint技术schema=v2，独立记录实际已建立Adam状态的参数名/step及训练设备RNG元数据，核对state/参数组/moment/步数；未参与计算的作者参数不伪造moment。全部检查在live写入前完成。GPU UUID来自已核验启动runtime（当前Torch2.0.1没有UUID属性），绑定CUDA_VISIBLE_DEVICES=0及完整可见设备RNG；CPU元数据测试不冒称GPU恢复数值实测。

child记录expected task ID；回执需同时匹配完整task/arm/F/fold/H/seed、config/source/producer、结构spec、runtime/device，且处于本root/attempt/runs合法发布位置。每波及整批完成基于实际核验的精确ID集合，无重复/缺项；恢复子集不把旧完成项当本次重训。resolved JSON只更新实现源绑定及必要checkpoint schema，训练/结构/数据/77项24/24/29、37 B、8 F4复用和1340上限严格不变。定向用例、失败修复、分进程消费、最新完整manifest/patch及操作说明见repair-r1/acceptance.md；旧包、原21/13记录与原769–781消费不改。全部变更unstaged；无GPU/真实train/validation/test或旧checkpoint读取，无真实许可或closure，修后ChatGPT review Pending。

最终同字节15/15定向用例通过（7项新增＋8项受影响原测试），42.506秒；最终main42/owned child13，共55次合成Adam update。本轮复现/失败复验/诊断全部另账main308/child70，共378；继承旧769–781后累计1147–1159，不倒改旧未知尾部。冷启动CPU backward等待触发的原45秒失败保留；最终双波CPU夹具用已预热CPU运行时fork真实监督器/worker并执行实际CLI，原batch16/两波12 updates/全部断言/45秒deadline保留，正式exec不变。三份冷CLI诊断实际完整worker产物保留；CPU interop限1仅作用于合成fixture。无原281/16或历史全量重跑，工程自检Passed不替代ChatGPT复审。

当前工作区`/public/home/yueweiting/大论文/TimeMixer-U+V-v1`，分支`M6-Timemixer`，本轮实际开发HEAD为`491ce9848575f744125def9950e994a9bc5a65e8`。已审核首对U/V与迁移的精确26文件已在该commit统一closure、单分支推送，三端0/0及当时clean证据沿用上一专节。本轮由已审核但未提交的6文件训练准备范围继续开发；旧准备包不覆盖，与本轮新增接线共同送审，全部保持unstaged，不自动再次closure。

用户明确选择**第二轮完整实验协议**；B只复用第二轮同任务本地原始TimeMixer结果，不重训有效B、不逐域/H择优。第三轮371/371技术完成、5083 epochs，历史成果保留。两轮原始review已获接受，范围为来源、执行、原始指标与封存完整性，不代表本轮重新加载审查checkpoint tensor/optimizer/RNG，不等于效果gate。绑定生产文档提交`2a910ba83ef560d9eaafb1087979dd38c080df90`及`m6-original-round2-round3-result-review-v1-20261015/`原始三份JSON，完整SHA见本轮证据；原artifact的pending字段保留历史。现场生产已进至`a6a373c96ec9ed553b6a4d47282fabe974936086`，额外提交仅为PatchTST文档来源政策，不引入本分支、不合并、不采用展示值。

新`configs/timemixer_uv_round2_resolved_v1.json`逐任务从已审核baseline-sources的second_round.profile/config引用派生，并核对最新原始审计37个TimeMixer配对单元。UrbanEV L12/P1/batch及eval128/20 epochs/patience5；EPF L96/P24/128/20/5；ETTh1/2、ETTm1/2、Exchange L96/128/10/None；Weather L96/128/20/10。Weather的B实际完成轮数不替代增强模型上限。fresh seed2024、Adam float32 accumulation1、wd1e-7、基础betas0.9/0.999、eps1e-8、真实OneCycle max_lr0.01/pct_start0.2/cos/动态beta1及其余参数完全继承原profile；初始化LR名义0.0004，成功optimizer update后推进一次，validation/test不推进，早停不重缩放。D/S/PDM/head、marks、shuffle/drop_last、eval尾batch、线程/worker等继承对应第二轮配置，不优化原B。

77任务为目标一F4 U/V/UV共24、目标三UV F1/F2/F3共24、目标二UV M24+EPF5共29，37个已有B配对键，B重训0。F1–F3仅派生schema及必需输入维度/数据身份，训练字段保持同fold/H的F4来源；F4精确引用目标一8个UV结果，不重复训练。全部范围最大1340 run-epochs，每项窗口/batch/OneCycle steps及optimizer-step上限在新配置中可核账。旧非执行计划及来源快照保留，不把旧round3选项当可执行方案；其余四Urban fold的96任务未创建。覆盖清单不等于启动批次，科学配置的execution_authorized始终false。

实际入口`timemixer_train_entry.py`连接解析、真实utils.ch3_data loader/scaler/windows/native marks、增强适配、Adam/OneCycle、train、validation MSE严格best/早停、best checkpoint、一次完整test、metrics/history/manifest/checksum和原子发布。构造/update/validation/test均走候选独立身份；仅对loader增加显式resolved_profile窄接口，默认baseline路径不变；未修改U/V数学或既有主干/预测适配文件。loss同形，M全通道/MS目标，SSE/SAE/元素计数含eval尾batch。train独占梯度，validation按第二轮MSE选best；test可用于开发分析但不逐epoch选best，不参与scaler拟合。效果gate主判指标仍未批准，不把训练MSE或同时报告MSE/MAE转为双硬门槛。

恢复只支持同完整身份的封存epoch边界：先校验task/arm/F/L/P/H/seed/全部训练参数/data/source/schema、checksum、key/shape/dtype、optimizer组/moment、scheduler LR/beta1/update、BestState、journal和RNG，再写live状态；恢复Python/NumPy/Torch/CUDA RNG及DataLoader generator、真实epoch/step，不支持任意batch级回滚补训。test claim不明则拒绝自动再测，已有合法test-result在封存恢复时复用。失败staging保留；Python与系统checksum一致后原子发布，完成结果不可覆盖，成功身份不能因文档commit或报告指标改变而重复训练。

固定显式task ID批次由单一守护总启动器按技术审计推进波次，q≤4、失败/STOP阻止后续波次，只处理本包owner/start_ticks匹配的进程。优先tmux、其次systemd-run --user、最后nohup+setsid；操作命令与非执行binding模板见外置证据。复用第二轮Urban/M真实TimeMixer q4重叠证据；所选EPF L96/b128历史记录仅单路，EPF q4/4+1属于结合小幅新增张量的待审核工程推断，不以第三轮L168/b32冒充实测依据。保留启动时GPU身份/余量、全局锁、clean三端commit、source/config/data、q计划及STOP检查，正常启动不进入强制probe链，运行期GPU轮询0。本轮无GPU查询/模型负载，无真实训练许可或真实结果根。

最终同字节CPU端到端21/21及有限loader回归13/13通过；最终suite精确190次Adam update。全部尝试已封账769，另有早期超时子进程0–12次未封账，故累计769–781，不能猜精确总数；该轮失败及最终完整证据均保留。失败修复、计数、回归及保护核验详见`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-Timemixer-runner-integration-r1/acceptance.md`；原281/16项证据复用、不机械重跑。CI=1 marks排列与S=1 PDM限制仍按绑定作者行为保留，不静默修B。当前工程自检Passed，ChatGPT本轮review Pending、真实开发实验未执行、三个效果目标Not evaluated。审核及Git closure后，用户仍须最后一次明确启动；主判指标、具体批次与资源计划绑定不能由本轮代码自动决定。多分支文档治理及三个目标原科学定义继续遵守下方合同，最新合同覆盖较早状态快照而不改写历史。

<a id="m6-timemixer-uv-dev-v1"></a>
### M6-Timemixer：首对U/V工程候选与最新用户合同（2026-10-11）

本节是本分支最新用户决定，优先于旧J路线和旧test/probe开发限制。仍在M6内部，不重新经历M0～M6、不进入M7、不实施空间模块；第四章如何接入新时间模型未定。J暂停新开发；旧J、AMD及全部baseline代码/配置/日志/checkpoint/结果/负向证据保留，旧证据不失效、不改名。新工程ID=`timemixer-uv-dev-v1`，不是最终论文名称或已验证效果；B专指绑定原TimeMixer，U为选择性变量交互，V为历史状态条件化尺度调节。`use_u/use_v`区分B、B+U、B+V、B+U+V，增强对象不登记为旧J/N/S/EL-AMD或原TimeMixer。

本分支当前隔离工作区：`/public/home/yueweiting/大论文/TimeMixer-U+V-v1`，branch=`M6-Timemixer`，基点/当前HEAD完整SHA=`5a1f34dbea9e906d3525f79b094b82efad2159b0`。取第三轮代码基点不等于选择第三轮训练协议；二轮/三轮协议、最终主指标、结果复用来源轮次仍待实质训练前统一决定，不逐数据集/H择优、不混用两套协议解释收益。原B优先复用选定轮次同任务的有效本地正式来源，不为新分支重训有效B；来源结果review可在训练准备时定向核验，未审核结果不得标Passed。

当前工作区已通过Git正式移动统一为新路径，迁移记录见外置证据`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-Timemixer-implementation-r1/worktree-rename-r1/`。分支、基点、候选ID不变；移动瞬间26个文件的相对路径/SHA/mode不变，随后只更新现行文档与验收索引，模型、测试及结构配置源码SHA不变。指定16项新路径CPU合成复验通过，不重跑281项，不修原B或读取真实数据/checkpoint。原始日志、失败证据及已审核patch/manifest保留真实字节；后续送审使用该增量目录的最新manifest/完整patch，不能混用原版SHA。

**多分支文档治理（用户补充）**：M6-Timemixer与第三轮生产分支独立推进，各自在自身工作区维护本canonical及唯一M6 milestone。这是同一逻辑文档的不同Git分支版本，不意味着允许长期保留互相冲突的最终权威文档。本轮只维护M6-Timemixer新增专节，保留共同基点及此前历史正文，不覆盖第三轮生产文档，不执行跨分支合并，不另建平行状态文档或第二份M6 milestone。

后续仅在用户决定整合研究成果时，先核验双方最新完整Git SHA、两份文档各自SHA、共同祖先，以及双方相对共同祖先的实际文档diff。整合必须同时保留第三轮生产后续新增的有效实验记录与M6-Timemixer的有效开发、实验记录；不得以任一分支完整文档覆盖另一分支，也不得以Git自动合并无文本冲突推定科学合同或状态无语义冲突。

授权、实验身份、结果采用或当前状态发生冲突时，先交ChatGPT审核和用户裁决，不擅自选择、删除或覆盖。是否合并Git分支、何时整合及最终采用哪个时间模型均为后续用户决策，本轮不提前执行。本分支保留文档修改前后完整SHA及Git diff作为未来整合依据；这些证据不代表已完成跨分支审核或整合。

**科学目标与开发/正式边界**：

- 目标一：UrbanEV-F4模块消融只用fold1、4和H3/6/9/12，四臂同F4/数据/训练/评价。`Ebar=(1/8)*sum_{f∈{1,4},H∈{3,6,9,12}} E[f,H]`。目标为`Ebar(UV)<Ebar(U)<Ebar(B)`且`Ebar(UV)<Ebar(V)<Ebar(B)`；不固定U/V排序，不要求每格严格成立。
- 目标二：六个M数据集ETTh1/ETTh2/ETTm1/ETTm2/Weather/Exchange各P96/192/336/720；五个MS EPF市场PJM/NP/BE/FR/DEP24。仅B与UV，共11独立数据集；六M域各自四P平均、五EPF各自P24，最多3域未优于B，即至少8/11改善。不跨域原始MSE平均，不把报告MSE/MAE升级为每域每指标双硬门槛；主指标未定。ECL/CHARGED/PEMS等范围外任务不加入。
- 目标三：固定完整UV的结构规则与训练协议，fold1、4全四H，保留全部F1/F2/F3/F4。沿既有FeatureSchema精确顺序：K=`[hour_sin,hour_cos,weekday_sin,weekday_cos,is_weekend]`，F1=`[volume]+K`/C6，F2=`[volume,e_price,s_price]+K`/C8，F3=`[volume,Ta,P,h]+K`/C9，F4=`[volume,e_price,s_price,Ta,P,h]+K`/C11；正式目标volume/idx0。目标`Ebar(F4)<Ebar(F2)<Ebar(F1)`及`Ebar(F4)<Ebar(F3)<Ebar(F1)`，F2/F3无固定排序；输入消融不与四臂做笛卡尔积。
- 三个开发目标满足后才补齐目标一/三其余四fold，正式六fold×四H=24格等权平均并重新判断全fold效果；开发fold1/4只有结构/协议/数据/身份相同且审核通过时才复用。77新增开发run、后续96、最终173只是工作量参考，不是自动执行授权，也不每次结构迭代重跑全包。

UrbanEV仍为275区域、累计月份六折，区域展开到样本维，C为特征数；L12，label_horizon与pred_len分离，P始终1。无跨区域空间交互。split、fold-train-only scaler、价格min-max、天气处理、节点顺序、窗口和historical native marks继承；F通道数不包含x_mark_enc，四臂同等提供marks。本分支允许未来使用完整train/validation/test实质开发：train梯度，validation按事先约定选checkpoint/早停；test可反馈/比较，但不参与梯度/scaler拟合/泄漏特征，并记录访问及开发影响，不称独立盲测。fold1/4效果实验须用各自完整split，不能替换成少量batch smoke。本轮只使用合成fixture，没有读取真实数据或旧checkpoint，未启动上述实验。

**U第一实现合同（d_u32、d_c16、eps1e-5）**：只在最细尺度既有`normalize_layers[0](x,'norm')`后、CI的`permute/reshape(b*C,L,1)`前插入；带/不带marks路径均覆盖。Z0为已norm的[b,L,C]，X0为同窗口norm前既有输入，不额外读数据、不二次norm、不覆盖缓存、不原地修改输入。MS receiver=[target_idx]，sources=显式ordered aux且排target；M全部C接收并diagonal mask排自身value，全部更新从同一Z0同时计算。

~~~text
mu=mean_t(X0); sigma=sqrt(var_t(X0,unbiased=False)+eps)
a=[mu,log1p(sigma)]
e=LN(Linear_z(Z0_channel_history))+Linear_a(a)             # [b,C,32]，LN只在第一项
v=V2(GELU(V1(e)))                                        # [b,C,16]
ell_rj=Ao(GELU(Aq(e_r)+Ak(e_j)+bA))                       # Aq/Ak无bias，bA初始0
alpha=masked_softmax_sources([ell,ell_null=0])             # [b,R,C+1,16]，v_null固定0
core_r=sum_allowed(alpha_rj*v_j)                          # [b,R,16]
gate_r=sigmoid(Linear_g(concat(e_r,core_r)))               # [b,R,L]
delta_r=gate_r*Linear_out(core_r)                          # Linear_out无bias
z'_r=z_r+gamma_U*delta_r                                  # gamma可学习共享标量，初始0.01，无clamp
~~~

MS仅改目标，其余通道逐元素不变；M同时改全通道。空aux/M-C1精确旁路；core0→delta0；支持非零target、非连续aux、常数/近零方差。U成对中间量[b,R,C,32]，M下不能宣传原STAR的通道线性复杂度。SOFTS只保留每变量表示→核心聚合→分发思想，不移植其backbone/head、多层STAR、训练随机池化/eval加权双路径。接收条件打分、掩码/null、历史水平/波动与门控历史残差为本项目改造，不宣称基础门控由本项目首次提出。

**V第一实现合同（d_v16、rho固定0.5、LN eps1e-5）**：取最后PDM输出、predict_layers前的enc_out_list；只加读取视图，不改原预测头输入、不detach/no_grad。MS/CI0的[b,Ls,D]视为[b,1,Ls,D]，D为latent不能用target_idx切片；M/CI1的[b*C,Ls,D]按原b再C展开恢复[b,C,Ls,D]。

~~~text
m_rs=mean_t(G_rs); last_rs=G_rs[:,:,-1,:]
q_rs=mean_t(abs(G_rs[:,:,1:,:]-G_rs[:,:,:-1,:]))             # Ls1则0
h_rs=LN(GELU(Linear_h(concat(m,last,q))))+eta_s             # 各尺度共享h，eta[S,16]初始0
hbar_r=mean_s(h_rs)
u_rs=GELU(Linear_f(concat(h_rs,hbar_r)))
a_rs=Linear_p(u_rs)                                       # 16→P，共享、无bias
pi=softmax(a,dim=scale)                                   # [b,R,S,P]
Y_s=original_future_multi_mixing(...)                      # [b,P,C]，含原CI0 out_res
Y_base=stack(Y_s,dim=-1).sum(-1)
correction_rp=0.5*sum_s((S*pi_rsp-1)*Y_s,r,p)
Y_norm,r,p=Y_base,r,p+correction_rp
w_rsp=0.5+0.5*S*pi_rsp; sum_s(w)=S
~~~

MS只给目标加修正，M全通道。均匀pi恢复原求和而非平均；S1修正0。之后原normalize_layers[0]反归一化一次再切任务目标，不能逐尺度denorm。V不依赖U core，不新增预测分支/dropout/辅助loss；不默认保存计算图诊断，显式诊断返回仅用于测试。V不输入label_horizon，无horizon embedding；P多位置logit由Linear_p生成。保留Pathformer的历史条件化尺度贡献选择思想，删除专家Transformer、额外Fourier/趋势分解、noisy top-k、Dispatcher和负载均衡；不是完整Pathformer移植。

**工程与初始化**：`timemixer_dev/`继承只读绑定作者Model，保留原key而非整体backbone前缀；关闭时无新增参数及额外RNG消耗，直接super.forecast。启用时仅上述两处插入，不改norm/downsample/PDM/head/原残差或native marks复制。B按seed2024先构造；U/V分别在恢复外部CPU RNG的独立seed2024上下文初始化，U-only/UV与V-only/UV参数一致；普通新Linear Xavier uniform/bias0，LN weight1/bias0，V Linear_p为Normal(0,1e-3)，U out与V p无bias。无冻结/旧权重/warm-start/整体重初始化。作者四参数预测签名保留C输出，薄适配MS明确target切[b,P,1]、M[b,P,C]，loss同形拒绝广播。profile和task元数据可实际接通；结构spec绑定candidate/switch/task/fold/target/aux/feature/L/P/label_horizon/native profile/来源及新增实现SHA，训练协议/主指标未定且execution_authorized=false，不是正式训练许可。合成checkpoint同结构strict往返，跨开关/结构/任务/来源在写参前拒绝，不用全局strict=False。

**实际自检与继承限制**：最新完整268项实现验收及13项相关合成回归通过；关闭初参/输出/loss/梯度/Adam更新/RNG bitwise一致，所有启用新增参数在非退化fixture有finite非零梯度；float32全任务形状和float64代数reference、norm缓存/单次denorm、strict合成checkpoint均覆盖。初次相关旧回归误选真实文件依赖入口，在新worktree缺文件检查失败，未读到真实文件；已保留失败并用显式生成CSV、原断言复验13/13。资源脚本括号错误也已修正并留记录。

原作者CI1的marks.repeat按C再b重复，与变量b再C展开有继承的排列限制；本轮原样保留、no-op插入对照零差异。原PDM在S1索引第二尺度会IndexError；当前profile S3/S4，V单独S1零修正与原B/增强相同主干限制分别验证。不静默修B，不将旧B结果冒充已修实现；任何未来修复须另审身份和基线。

来源首次审计实际获取两份正式PDF并复制到大论文paper，作者仓库专属外置只读clone。SOFTS@`f5d35fd7c3e716b6383ce6d3cc42c131e32c3c44`（MIT），Pathformer@`ea85d82932215e171357da47b3bc82d502344758`（未找到许可文件，独立公式实现、不复制源码）；TimeMixer@`e24610583b36fdd8c76cc17a8df4e65759a5f460`（Apache-2.0）。论文/代码差异及逐项保留/删除/改造、PDF/依赖SHA见[来源审计](evidence/M6/timemixer-v1/implementation-r1/source-audit.md)。实现、测试日志、参数与静态资源量级见[本轮验收证据](evidence/M6/timemixer-v1/implementation-r1/acceptance.md)。未GPU/probe/nvidia-smi/真实训练/真实validation/test/旧checkpoint读取；未修改生产启动许可、共享作者仓库、旧baseline/loader/runner。后续并发由ChatGPT结合适用历史证据评估，优先复用q4；缺少新probe不是自动阻塞条件。

**停止点**：implementation自检通过；依据本次用户通知，ChatGPT对上一轮绑定作者行为的首对U/V implementation review **Passed**、281项CPU验收证据已审核；这不表示原作者无缺陷。目录迁移及16项新路径复验为本轮自检通过，迁移后字节的ChatGPT review **Pending**。Git closure **未执行**；真实开发实验 **未执行**；三个效果目标 **Not evaluated**。本分支全部变更保持unstaged，无commit/push/merge。以下保留生产基点历史正文，其“当前候选未提交/未启动”不覆盖本节和实际运行状态。

**当前总览（M6，四H队列已停止；通用EPF默认4＋1、56组固定q4候选）**：N审核起点0a0049a8fbe3505c7f3ca719b8c392df071a0e2c。用户停止四H队列并撤销该attempt的全部准入/正式信用；owned进程及session退出。用户将probe由每批强制GPU门禁改为按需诊断，新独立候选按审核固定q计划直接执行Urban168→EPF35→M168，共371项/最大5670 run-epochs；Weather128及全部科学/数值配置不变。当前未提交、无新可执行许可/GPU/训练，待ChatGPT新字节审核。

### M6后续新EPF实验通用默认4＋1（本轮用户新决定）

用户决定：TimeXer在后续所有新建EPF实验中，与其它六个baseline永久统一默认4＋1，策略版本`epf_all_baselines_4_plus_1_v1`。通用`ch3_type1_tasks.probe_groups()`按PJM→NP→BE→FR→DE排序，每个baseline一个q4容量组：第一波PJM/NP/BE/FR实际四路，第二波DE实际单路。该尾波不是probe、OOM回退或新增任务；不跨baseline补位。当前B没有局部分组特例，直接消费通用默认及新版本固定计划。

历史3＋2保持原身份和字节：真实旧MS worker的PJM/BE/FR为batch16/q4容量，NP/DE为batch4/q2；原工具、来源报告、Passed及负向记录只读保留。冻结旧type1 EPF协议有显式`historical_epf_probe_groups_v1()`只读兼容入口，按精确protocol digest识别，不能成为新任务默认。新协议或字段变更不能冒充该旧身份。未来明显不同的batch/模型形状会在通用分组中标记resource_review_required与风险，等待资源评估；不静默恢复3＋2。

当前TimeXer五市场均T168、pred_len24、C3、train/eval batch32、float32且网络结构一致。统一四市场并发是用户批准、历史资源证据支持的工程推断，不登记新组合numerical Passed、Measured或GPU准入成功。当前计划Urban7＋EPF7＋M_ALL42＝56组，全部固定q4；EPF14个正式波次、35项。Urban与M_ALL执行分组保持，任务身份、三份科学配置SHA、Weather128/非Weather PatchTST dm4、seed/数值/test边界不变。

第三轮仍371项，最大3360＋350＋1960＝5670 run-epochs；已审核的5670启动合同修复与3990拒绝保护继续保留。正常队列直接FORMAL，不强制PROBE/AUTO_AUDIT；保留GPU0启动前身份和max(8GiB,10%)余量、TimeoutExpired最多3×10秒/间隔2秒、q≤4、全局锁、STOP/owned停止与正式失败停队列，运行期GPU遥测0。旧两H和四H STOP、678/679/905最后持久化实际成本及未知尾部保持，不供给新完成/准入信用。

本轮证据集中于`reviewed-concurrency-reuse-v1/timexer-epf-four-plus-one-v1/`。旧57组计划、5670修复包及纠正范围前的非执行版本不覆盖；新计划、科学/启动合同、producer证明、非执行许可模板与准备脚本逐份版本化。永久回归覆盖通用新协议默认、显式历史读取、TimeXer两波、56组/371项/5670、错误版本/顺序/q/SHA、真实permit/runtime/worker/manifest/group complete以及Python3.11/3.13的66项保护；结果与所有失败诊断见本轮acceptance/evidence-index。当前未stage/commit/push，无可执行新许可、GPU preflight或arm，新增字节待ChatGPT审核；technical_complete、result_review与效果gate分开。

补审确认：原25项最终执行清单遗漏`test_complete371_real_scheduler_permits_audits_boundaries_no_probe`，生产`completion_record()`因未定义`v`触发NameError；原25/25不代表完整COMPLETE链已验证。本轮局部修复从已验证`contract()`取得EPF分组版本，并在`validate_complete()`显式核对该版本、56组计划、371/371计数、两次停止队列信用0及result_review=pending。实际CPU合成`q.run()`已执行源采用→Urban168→EPF35→M_ALL168的permit/runtime、正式产物审计与三阶段封存，最终complete.json在独立夹具落盘且真实完成验证通过；版本/旧57组计划/SHA/旧信用/计数/review状态9类篡改拒绝。该夹具没有真实GPU、模型训练或test，不提供科学完成信用。Python3.11/3.13真实source-check与66项AST保护通过，新proof-v11、非执行template-v7与准备脚本版本化；旧proof、失败及送审字节保留。最终15文件完整patch必须独立包含13份tracked修改及两份新增文件；本次增量位于`timexer-epf-four-plus-one-v1/completion-chain-repair-v1/`，实际日志、SHA及审计边界以该包为准。仍未stage/commit/push、无新可执行许可/GPU preflight/arm，修后字节待ChatGPT审核。

### M6并发probe改为按需诊断与历史证据评估（2026-10-10，北京时间）

用户正式修改M6并发执行政策：并发probe改为按需工程诊断，历史成功证据优先复用；ChatGPT训练前按模型实际结构、batch、T/pred_len/C/token/patch、dtype、GPU/driver、threads/workers、OOM与数值/RNG/order/吞吐证据评估固定q1/q2/q4。不仅因dataset/fold/H不同机械重测，不把缺少新probe等同于只能q1。相同或相近形状且历史依据充分时正常推荐q4；估计与实测分别记录，不伪造未测Passed、numeric equivalence或Measured。最终并发计划仍待ChatGPT本轮字节审核。

按用户指令于北京时间2026-10-10 01:24:37（UTC2026-10-09 17:24:37，STOP落盘时间）停止四H attempt `THIRD-PatchTST-enc2-dm4-Urban6-four-H-r1`。核对scope、许可b3608cfcd276cff959eef7f16d97a64676fb8a7c7718aeb79e0b43b9fb92405d、controller22784/start_ticks220162060、probe child23072/start_ticks220163886及worker46233/start_ticks220765449后，既有safe-stop退出0并落盘STOP；上述进程和tmux均退出。原controller.failure保留InterruptedError('persistent unified STOP; no retry')。正式训练0，EPF/M未派发；本次四H的所有probe/validation/正式产物只作停止历史，不作为未来新队列的准入或completed信用，禁止恢复原attempt。更早被废止的两H B记录及原第二轮371、196项、层数48和宽度40合法来源保持。

停止时AMD与DLinear各完成24 serial及24 q4 worker，PatchTST完成17 serial、另1 worker中断；共113完成/114启动、2组完成/1组部分/4组未启动。波次总账持久化actual Adam678/backward678/forward904；逐worker预算另核实中断worker已有0/1/1，故全部worker最后持久化actual合计678/679/905。原波次总账不倒改，独立cost-reconciliation-v2补充差异；reservation684/684/912不是实际消耗。113个完整六步短轨迹中训练forward678、合成validation forward226；不是226次真实数据验证或正式test，正式test0。中断worker未落盘尾部的实际消耗仍未知，最后持久化数只作下界，不退款、不扣减科学任务完成额度。已完成波次elapsed为AMD serial1955.531512秒/q4 510.809978秒、DLinear serial1613.879306秒/q4 440.505540秒、PatchTST serial1281.616084秒；这是监控入口墙钟记录，不是GPU忙时，不能相加解释利用率。event-driven运行期GPU显存遥测本来不采集。独立停止/撤销、成本及1683份保留文件inventory存于`urban6-four-H-third-v1/reviewed-concurrency-reuse-v1/`；二进制数值payload与checkpoint只记录stat，不读取内容，SHA明确为null。

新政策身份为`reviewed_concurrency_reuse_without_mandatory_probe_v1`，新attempt `THIRD-PatchTST-dm4-Urban6-four-H-reviewed-q-r1`、session `ch3-m6-third-fourH-reviewed-q-r1`，结果根为同级`...third-selected-dm4-urban6-four-H-reviewed-q-r1`。独立合同、固定并发计划、producer证明、非执行许可模板和operations均在本增量目录。正常调度从采用已接受旧来源后直接进入Urban168正式→EPF35→M168正式及各自技术封存，不触发PROBE/AUTO_AUDIT，不创建probe permit、假admission-summary或probe manifest；正常启动模板probe预算为0，原手动诊断工具保留但须用户明确请求和适用独立授权，不暗中派发。新formal permit、当前owner/HMAC runtime、worker配置与manifest、波次/技术边界、summary/complete均绑定固定计划及真实科学来源；无条件True不能替代完成审计。

候选计划57组：56组推荐q4；TimeXer EPF NP/DE结构组按原范围推荐q2。历史原始来源82组，包含原MS203、M84/M_AMEND112、r6 Urban七组、enc2层数及dm4宽度实验的成功短波/正式收据。49组当前主要张量/结构形状在历史记录中有匹配，8组为相近形状推断；这里的“历史实测”只描述来源，不表示新队列已实测。Urban H6/H9在T12/pred_len1/C11/batch128下按同模型形状评估；第二轮M/宽度实验与第三轮type1的优化协议差异明确保留，所有57组均未在新attempt实测并发数值等价。历史显存峰值只按原采样范围解释，event-driven缺失值不补0，不声称持续余量或无人占用由工具证明。被停止四H及两H B均不供给新并发信用。真实正式OOM、finite/数值/业务失败按原技术失败协议停止，不自动降q、变batch、清空重训或增加test。

科学配置原字节不动：Urban六fold×H3/6/9/12×七模型168，EPF35，M_ALL168，总371/最大5670 run-epochs。非Weather PatchTST M20项dm4/encoder2；Weather4完整128/heads16/encoder2/ff256、20/10及其余全部科学字段保持；新371采用索引仍20替换/351保留。保留GPU0及启动前max(8GiB,10%)余量、TimeoutExpired最多3×10秒/间隔2秒、有界查询失败阻塞、全局GPU锁、q≤4、环境/CPU亲和性、来源/config/data SHA、真实初始化/RNG/order、预算/finite、validation-best/test-once、STOP和合法owned清理；运行期GPU查询0。原restricted guard和bundle不改，66项跨Python AST登记集合保留；必要的12项调度/许可控制函数差异明确登记，其余54项保持，模型训练数学及数据函数不变。

本轮仅代码/CPU合成与只读来源验收：当前政策39项、受影响科学/隔离回归24项、独立数值比较8项，共71项有效通过，全部在同一生产字节下完成。首次10项套件有3个error（group receipt漏传mandatory_probe=false及两处夹具问题），已修正并保留日志；后续47项混合套件为39项通过、8项历史数值夹具在比较前因全局lifecycle混用报错，不冒称47/47。8项原数值测试不改断言、不改容差，独立解释器复验8/8。真实371项CPU合成正式驱动未派发probe，实际permit/runtime、受限guard、正式结果审计、三阶段封存和complete均覆盖；真实只读source-check通过、66项跨Python校验通过、GPU查询0、未生成许可。详细通过数、源字节绑定和全部失败日志见本增量acceptance/evidence-index。CPU夹具的虚拟closure、独立路径、合成checkpoint占位与结果记录不可用作正式科学来源。未stage/commit/push，未生成新可执行许可、未GPU preflight、未arm或启动训练；新字节尚待ChatGPT审核。后续审核固定q计划和代码→精确closure→独立许可与启动前检查→用户一次arm，正常阶段自动衔接。technical_complete、result_review、效果gate分别审查。

### 旧B用户停止、正式资格废止与Urban六fold四H新合同（2026-10-09）

旧attempt=`THIRD-PatchTST-enc2-dm4-selected-startup-r2`当时处于URBAN_SUBSET_FORMAL，受保护safe-stop退出0，STOP持久化；controller43798/start_ticks219633778、group44176及四个owned worker均退出，tmux session消失，EPF/M和后续Urban模型未启动。停止时间北京时间22:33:31（UTC14:33:31），来源为用户撤销H3/H12第三轮有效实验资格的明确指令。旧H3/H12是此前批准的精简范围；本次用户新四H决定替代旧287项合同，不倒改历史为当时未获批准。

独立停止回执记录正式完成0、用户中断4、当前运行0、尚未派发283；四个staging与上述四个中断任务重叠，不是额外四次运行。history保存19个完整epoch/validation记录；最后持久化预算Adam33997/backward34000/forward37244，停止时未最终封账，尾部未落盘消耗未知，不冒称精确最终值。四worker启动至STOP请求的约1939–1941秒是墙钟估计，不能相加冒充GPU忙时；保留原RSS记录，运行期GPU峰值/利用率本就不采集。restricted audit仅有train/validation prefix解析，正式test记录0；中断中的validation调用数不能从完整history推断。全部日志、manifest、history、budget、metrics/process及负向记录原字节保留；8个best/last checkpoint本轮只保留路径、size、mtime/mode，不读取内容或计算新SHA（SHA记null并说明），不能声称已完成checkpoint checksum审计。旧B任何正式/probe结果不作为新第三轮准入、completed、result_review或效果gate来源，不能resume或重复arm；第二轮371、此前196、层数48和宽度40的合法来源不受影响。

父配置`configs/ch3_type1_urban6_h3_h12_v1.json`（SHA b962ca4557720d1223e14fd0decfe2be0660fb543f8049d767d315436a0ff459）只读。新`configs/ch3_type1_urban6_four_H_v1.json`具有168个唯一task/profile身份，按AMD→DLinear→PatchTST→iTransformer→TimeMixer→ModernTCN→TimeXer、fold1–6、H3/6/9/12固定顺序。原84项H3/H12科学profile完全继承；新增84项H6/H9由冻结`ch3_baseline_ms_u96_oc01_v3.json`对应真实fold/H的数据metadata、月份边界、窗口、train-only scaler与节点顺序唯一派生，再应用已批准第三轮type1合同，不读取真实test。Urban仍F4/T12/C11/MS、单点pred_len1，batch/eval128、epochs最多20/patience5、seed2024、Adam初始lr1e-4、type1_horizon_scaled_v1最大E20/coefficient4/9。数值表仅扩展适用H集合，容差和全部比较器不变；不把第二轮OneCycle带入第三轮。

新执行固定Urban168→EPF35→M_ALL168＝371正式任务，最大run-epochs3360+350+1960＝5670。EPF与选定dm4 M_ALL两个effective配置原字节不动；M_ALL非Weather20项dm4及其它148项（含Weather4完整128/heads16/encoder2/ff256、20/10）保持。新四H合同对应重新派生正式和probe保护上界，旧B实际消耗单列、不扣减科学completed也不退款，不把旧reservation计成actual。

独立attempt=`THIRD-PatchTST-enc2-dm4-Urban6-four-H-r1`、session=`ch3-m6-third-dm4-urban6-fourH-r1`，result为同级`...third-selected-dm4-urban6-four-H-r1`；新许可、log、launch/claimed、owner/MAC/STOP均隔离。增量包为原`ast-proof-repair-v1/urban6-four-H-third-v1/`，旧B及旧送审包不覆盖。七模型每组24个fold/H独立serial参照，覆盖全部168项后按原q4/q2/q1数值、finite、资源与同模式makespan门禁准入；不整体采用旧r6两H或被停止B的probe。新生命周期完成Urban AUTO_AUDIT后才派发168正式，封存后自动进入EPF35、M168；不因中途效果改计划。资源仍exclusive_gpu_event_driven_v1，仅启动前真实GPU0有界检查，运行期显存查询0，余量和明确CUDA OOM分类/STOP/预算/test-once不变。公开preflight与实际controller单一采样阶段分离、TimeoutExpired最多3×10秒/间隔2秒规则保留。

66函数的原AST登记集合及跨Python稳定算法不删：本次明确批准四H范围、独立来源与计数所需的9项控制函数AST差异逐项登记，其余57项与父版本完全一致；模型数学、guard、bundle和运行期资源/数值函数继续精确保护。summary仅增加完整168/168四H报告，独立before/after SHA登记。候选CPU/合成定向验收及所有失败日志保存于本增量acceptance/evidence-index，覆盖真实调度、受限guard、完整新Urban probe/AUTO_AUDIT、manifest、旧来源隔离、STOP、启动重试与66项证明；合成硬件/CPU短进程和数值payload不能冒充真实GPU准入或正式结果。当前未生成可执行许可、未创建新结果根/session、未运行真实GPU、模型、validation/test或checkpoint加载。后续ChatGPT审核→精确closure→新许可/source-check/公开preflight→用户一次arm；technical complete、result_review和效果gate分别审查。

本轮有效CPU验收合计80项通过，另有8项数值子测试通过：此前71项套件中70项成功记录在同一生产字节下沿用，失败的完整Urban合成夹具修正后单独通过，新增371项实际封存/完成判定1项通过，资源/数值定向8项通过；不把曾有error的71项套件写成全通过。完整Urban测试以336个CPU短worker覆盖168个serial与168个q4代表，真实执行run_configs、数值比较、资源审计、AUTO_AUDIT及紧凑formal准入；未运行真实模型或GPU。初次数据绑定误含冻结来源中5个无关EPF source_states，已只投影4个真实Urban源文件，168项metadata/scaler未变；TimeMixer夹具补足原门禁要求的七点诊断轨迹，371封存夹具补齐自有MAC secret，均未弱化生产保护。首次及中间失败日志原样保留；真实只读source-check通过、GPU查询0、未生成许可，Python3.11/3.13的66项AST验证一致。


### B候选protected_AST证明口径与生产验证器一致性补做（2026-10-09）

原证明使用`SHA256(ast.dump(node, include_attributes=False))`。正式Python3.11.15下66项匹配，真实verify_production_inheritance与verify_source能够返回；服务器默认Python3.13.5下66项失配，真实验证器拒绝。3.13的ast.dump默认省略空列表，FunctionDef/ClassDef还增加type_params字段；不是受保护训练函数被改写。两种解释器分别核对当前源码与Git父版本，66项AST均一致。

生产验证器和新证明生成器共享`full-field-ast-json-v1`：保留节点类型、全部语义字段（含空列表/None）、标量类型与值；仅将旧解析器缺失的type_params规范为显式空列表，非空参数仍参与指纹。原66项登记集合、精确源码/bundle/guard保护及全部科学/数值合同保持；篡改受保护函数、指纹或删除登记项均由真实生产验证器拒绝。生成器逐项比较Git父版本与当前源码，不以整函数mock或硬编码Passed代替。

新材料位于`startup-timeout-recovery-v1/ast-proof-repair-v1/`，精确链回原producer proof和旧启动proof；旧proof、四个送审锚点及旧索引全部不覆盖。当前B的未来模板、operations和日志改绑新目录；技术attempt仍为startup-r2，不新增科学运行或另一层恢复器。非执行source-check调用真实verify_source、verify_production_inheritance及配置/模板检查，不生成许可、不查询GPU、不授予启动资格。CPU定向验收覆盖两种Python的66项一致性、真实来源链、篡改拒绝与原启动去重/重试；最终同字节日志和首次测试断言失败均保留于新包。当前只完成候选，后续须ChatGPT审核及精确closure后才能生成新的B许可，由用户最终arm。

### 第三轮B启动前查询去重与有界超时恢复（2026-10-09）

旧B的同一次arm先由Shell完整preflight查询GPU，再创建launcher/launch并在tmux中由controller.start→readiness再次查询；后一次nvidia-smi超过10秒，属于启动前查询故障，不是显存不足、CUDA OOM或模型数值失败。原许可、日志、launch及准备证据完整保留，claimed/结果根/controller均不存在，新增probe/formal/validation/test为0。

公开preflight继续独立核验Git/live remote、许可、source、数据、环境和GPU身份/余量；其样本不能缓存为未来启动余量。B的Shell arm仅做绑定许可、实际HEAD/live remote、来源/科学scope、STOP、旧新attempt隔离及排他空间的无GPU检查；实际controller仍完整验证，并取得一个新的逻辑GPU准入采样阶段。固定GPU0的UUID/型号/容量/driver、有限非负会计及`max(8 GiB,10% total)`余量不变，成功样本继续由真实许可、closure及controller生命周期MAC保护。

仅本B绑定合同允许subprocess.TimeoutExpired重试：每次查询最多10秒，最多3次实际调用，失败间隔固定2秒，查询加等待最坏约34秒（不含CPU来源核验耗时）；任一合法结果立即结束重试。非零命令退出、设备/环境身份不符、会计异常、真实余量不足、许可/source/Git错误、STOP及运行后故障均不重试。subprocess超时负责终止并回收该查询子进程；记录各次单调时间/耗时/错误及最终裁决。失败清除_LAST/启动grant，已验证launch留下独立失败标记使原token不可复用；不把查询失败登记为resource-only或OOM。

技术增量集中于`dm4-selection-third-round-v1/startup-timeout-recovery-v1/`，attempt为`THIRD-PatchTST-enc2-dm4-selected-startup-r2`，session为`ch3-m6-third-selected-dm4-startup-r2`，未来许可及`B-startup-r2-launcher.log`位于此目录。原批准结果根因从未创建，保持原路径并完整排他核验；旧许可/token/owner/launch不消费。新producer差异证明链到8de112a...及旧证明，只允许启动监测/接线变化，原bundle/guard、科学配置、数值、模型数学和运行期执行函数继续精确保护。status只读区分当前Prepared与前次PRE_CONTROLLER_START_FAILED，包含失败时刻、错误和精确历史引用；不创建结果或查询GPU。

本轮仅CPU/合成验收，涵盖实际Shell→CLI→controller路径、真实超时子进程回收、失败/token隔离、Urban保存来源采用、287项调度及q1/q2/q4运行期零GPU查询。全部测试及失败夹具证据保留；测试Shell隔离失误产生的一份空日志明确标记合成负向证据，不是实际启动或许可，未来真实日志另用上述独立文件。旧196、层数48、宽度40及旧Urban证据不重算、不重训或retest；M_ALL非Weatherdm4与Weather128完整profile、type1 scheduler、早停、并发数值/收益门禁和test-once不变。审核closure后才准备新许可/独立公开preflight，由用户最后一次arm287项；当前不执行任何后段。

### 用户正式选择dm4、新371来源及独立第三轮B恢复

用户对作者邮件所述4/8不确定复现线索作出最终科学裁决：ETTh1、ETTh2、ETTm1、ETTm2、Exchange各四H统一d_model4、e_layers2、n_heads4、d_ff128。不得改选8/16、按域/H拼接或重训已完成40项。作者仍未确认唯一宽度；此选择身份不冒称作者确认或效果gate Passed。

本轮审计40项controller、probe与formal完成收据、manifest/result/history/runtime/budget及checkpoint文件引用；280份文件Python/system checksum一致，没有反序列化checkpoint、新模型计算或test访问。选定20项保留真实训练producer `7d9fec8c5f66e9f38dbf396bf8d1136276b8e78e`；未选dm8完整保留。source/identity/completion/metric provenance审查通过与全局result_review、科学效果结论分开。

独立`round2-main-results.patchtst-enc2-dm4-selected-v1`及只读来源boundary从r6固定enc2版派生：371=MS203+M168，20个非Weather PatchTST M格替换、351格逐字段保留，含Weather4及其他347。cell_id一一对应，新旧run ID、producer、profile/protocol、manifest/result/runtime与指标精确引用；旧索引和边界不覆盖。当前来源boundary非执行、无owner/MAC；正式采用HMAC仅在未来B受控生命周期产生。

第三轮父`configs/ch3_type1_m_all_patchtst_enc2_v1.json`保持原字节；新`configs/ch3_type1_m_all_patchtst_enc2_dm4_selected_v1.json`只派生20项d_model16→4与必要variant/task/profile/data引用，148项任务/profile保持。Weather4的d_model128、heads16、d_ff256、dropout/fc_dropout0.2、20/10及完整scheduler/data/监督/评价原样保留。第三轮type1_horizon_scaled_v1与第二轮OneCycle分离，全部numeric policy、batch/seed/optimizer/早停/test-once保持。

B沿现有受控框架、独立scope/attempt/result/log/session及许可恢复，物理入口为`scripts/ch3/start_third_round_after_selection.sh`。新生命周期先采用旧371/196、层数48及已完成宽度40来源，再采用保存Urban七组probe的精确文件引用；在原schema下审核数值、资源和完整性，生成新adoption complete/manifest/当前owner HMAC，不移植旧MAC、不改旧r6失败、不重跑有效Urban probe。Urban84→EPF35→M168共287，最大3990 run-epochs；原531/4550合同和独立新增40/400分别核账。M_ALL新宽度及第三轮协议仍须自己的serial/q4→必要q2→测得q1门禁，不外推A的q4。每阶段完整AUTO_AUDIT一次，formal消费紧凑收据；技术失败停止，正常阶段自动衔接。

资源仍为exclusive_gpu_event_driven_v1：仅合法启动前有界硬件/余量查询，运行期无GPU显存遥测；guard、资源余量、数值与生命周期/STOP/预算/安全停止保持。代码与CPU/合成验收、来源与配置差异、失败日志、未来许可模板和操作材料集中于`separate-entrypoints-v1/dm4-selection-third-round-v1/`。当前无实际B许可、未GPU preflight、未arm；候选新字节等待ChatGPT审核。下方旧40项待选择及B等待选择记录是此前时点事实，予以保留。


### Urban只读登记与五域PatchTST enc2宽度4/8的独立授权

作者线索仅为用户转述邮件：TimeMixer主表PatchTST可能使用d_model4或8，作者尚不能确定唯一值。不得把结果接近程度当作作者确认。已实际读取TimeMixer正式论文[Table 2](https://arxiv.org/pdf/2405.14616)：T96、H96/192/336/720四H均值，PatchTST ETTh1 MSE/MAE=0.516/0.484、ETTh2=0.391/0.411、ETTm1=0.406/0.407、ETTm2=0.290/0.334；该表没有Exchange。论文主实验三次重复与本队列单seed2024分别记录，不擅自加seed。

逐任务父配置为`configs/ch3_round2_patchtst_enc2_v1.json`真实resolved_profiles。五个非Weather域ETTh1/ETTh2/ETTm1/ETTm2/Exchange，H96/192/336/720，分别仅将d_model16改为4或8，e_layers2、n_heads4、d_ff128、dropout/fc_dropout0.3以及全部patch/stride/RevIN/输入监督保持。L96、batch/eval_batch128、seed2024、原Adam/OneCycle/max_lr0.01/pct_start0.2、epochs10/patienceNone、validation严格best与test-once不变。独立variant/task/config/manifest/输出与fresh权重，不跨候选resume。dm4每头维度1由真实CPU构造与前向验证，不改heads。

**Weather不新增任务、不重训、不改现有结果**：第二/第三轮PatchTST原本就是d_model128、n_heads16、e_layers2、d_ff256、dropout/fc_dropout0.2、epochs20/patience10；完整原profile及scheduler/数据/评价原字节保持。不能用Weather结构套五个非Weather域，也不能反向把Weather改为16/4/8。

独立dm4→dm8各20项，共40项、最大400 run-epochs，正式test最多一次/项，共40次。派生最大Adam/backward各55840、forward75292；probe两阶段合计nominal480/480/640、硬上限720/720/960。新形状按五域各四H的独立serial及q4→必要q2→q1数值/同模式makespan门禁，不能继承dm16并发。明确CUDA OOM才按原probe顺序回退；q1与formal OOM、混合/业务/finite/身份错误仍停止。`exclusive_gpu_event_driven_v1`的启动前有界硬件/余量、运行期无遥测、生命周期/STOP/预算/guard与全部数值政策保持。

原531计划与原4550 run-epochs合同保留；196项原前缀及r6新增48项层数结果分别按实际来源记录，40项是本次新增科学授权，不是旧失败补做。40项完成必须停止，不采用宽度、不修改371、不进入第三轮。只生成两候选五域四H MSE/MAE、域均值、对应论文差距和逐指标接近/冲突报告，Exchange无虚构参考。由用户选择一个统一非Weather宽度4或8后，再审核结果和采用合同；不得逐域/H挑选或按与EL-AMD的差距改选。

后续选择后的修改本轮不实现：另建371索引，相对r6固定enc2版只换20个非WeatherPatchTST格、351格保留（含原Weather4格）；第三轮M_ALL只改相同20项的d_model，Weather128及其余模型/Urban MS/EPF MS均不变。有效Urban probe由后续新attempt在修后正式来源审计中采用，旧r6AUTO_AUDIT失败永久保留，不重跑有效probe、不重复arm旧生命周期。

本轮只读登记限已接受AMD/fold1/H3的原process精确path/SHA，并联查原stage/task、producer许可、profile、finite/六步及资源成功记录；不扩大目录白名单、不放宽symlink/越界保护、不修改guard或历史manifest。增量位于`runtime-no-telemetry-v1/patchtst-width-urban-audit-v1/`；科学配置差异、CPU模型40构造/40前向、无模型生命周期/审计负例、失败日志和未来单启动方案分别保存。当前未stage/commit/push、无可执行许可、无GPU/probe/formal/test，新字节尚待ChatGPT审核。

两个入口互不调用：A为`scripts/ch3/start_patchtst_width_reproduction.sh`，一次arm固定dm4二十项→dm8二十项→技术完成后停止；其complete不会触发B。A经本轮字节审核及精确closure后才可物化真实许可和公开preflight，长队列由用户最后启动。B为`scripts/ch3/start_third_round_after_selection.sh`，本次只实现非执行计划/status和明确拒绝；没有选宽、结果/配置/采用审核、后续Git closure及独立B许可时，arm/start/prepare-launch/许可生成/GPU preflight全部拒绝，不读取A许可、不用旧dm16或默认4/8补全，不创建第三轮结果。未来B按已审核r6来源采用196与48项完成事实及Urban probe，在修后合法AUTO_AUDIT边界续接Urban84→EPF35→M168；不重复enc1/enc2的48项或有效Urban probe。新371仍20格替换/351格保持；第三轮M_ALL非Weather20项才采用用户选择，Weather原128完整保持。两入口的同包命令框架和隔离测试位于`patchtst-width-urban-audit-v1/separate-entrypoints-v1/`；本轮不预填closure或许可SHA、不执行任何入口的arm。

用户已明确纠正入口B中的Weather16笔误：Weather的d_model始终为128，本次不涉及Weather；第三轮PatchTST Weather的全部现有配置保持。该澄清不改变A的40项非Weather范围，也不解除B等待用户选定非Weather宽度及后续审核closure的停止条件。

以下运行期无遥测资源合同及旧候选成本段落保留原登记时点；新的科学授权和第三轮暂停以上述增量为准。

### 用户独占条件下的启动前检查与运行期任务/异常驱动资源合同

本条是用户明确修订资源门禁，不是修复Linux权限或nvidia-smi。当前及后续相同独占、单队列条件的M6执行，绑定`exclusive_gpu_event_driven_v1`及本版精确合同；独占来源是用户声明，工具未证明无人共享GPU。共享条件或设备/环境变化须重新评估。旧`exclusive_gpu_whole_card_v1`及namespace模式只按其原历史合同解释，不改旧收据。

公开准备与真实启动边界在本包worker尚未运行时，各做一次最多10秒的固定GPU0查询，核对UUID、型号、容量、driver/冻结环境、CPU亲和性、有限非负会计及启动前余量`max(8 GiB,10% total)`。真实启动把该证据与许可SHA、closure、控制器生命周期和MAC绑定。控制器和worker只消费这一受保护绑定；任意字符串、环境变量或未核验字典不能授权模式。原内存分配限制机制/公式保留，输入改为该启动前证据；不再在worker启动后查询free/total，也不改变精度、batch或训练数学。

q1/q2/q4的probe、formal、epoch/validation/test、完成审计、summary和status均不自动调用GPU查询或CUDA显存统计；不设置后台遥测，不要求fresh_post_exit_sample、显存归零或回到基线。峰值、采样间隔、持续余量、归属明示不采集/null/N/A，不填0或Measured，不宣称全过程余量已验证。CPU/RSS、计数/单项限额、Popen/poll/wait、任务ID、wave、日志、退出码、超时、STOP、单队列锁及安全停止保持。通过须有精确绑定、完整任务/产物、正常自有退出以及finite和原数值门禁，不能将取消遥测写成无条件准入。

仅明确CUDA OOM可按原probe候选顺序降并发；原始异常/traceback与随后自有worker清理分别记录，有独立非OOM故障不得掩盖。普通MemoryError、信号退出、查询/访问失败、其他CUDA错误或数值失败不算OOM；q1 OOM停止，formal OOM按原失败恢复合同处理，不自动fresh或重复test。同一候选不盲目重跑，batch/seed/模型/阈值不改。安全停止仅处理合法持有或可靠核验的自有实例。

本轮包为`worker-guard-binding-fix-v1/runtime-no-telemetry-v1/`。历史相关实际42/42/56分开记为负向18/18/24及成功serial24/24/32，r4与r5失败q4为0/0/0；reservation不当actual，不退款、不增加科学任务额度。PATCH_ENC1硬上限432/432/576保持，计时补测24/24/32纳入原上限；其他组不因此重新计时。原数值表、科学profile、4550 run-epochs及196＋335＝531均不变。无模型CPU/合成验收与未来真实GPU准入分开记录，新字节尚待审核。

### 受限worker只消费已验证的当前执行绑定

guard安装前和控制器仍完整验证配置、来源、许可与资源合同。安装后的worker仅通过`require_installed()`消费同一受保护配置，核对当前purpose、type1/successor scope、stage/task/protocol以及许可中的精确整卡模式/合同；不得再次调用全阶段`chain.configs()`扩大读取范围。当前配置重读仍受文件SHA与protocol digest约束，不能以任意配置副本或模式字符串继承授权。旧模式照其原合同解释，访问规则、bundle和模型计算不改。

材料集中于`whole-card-monitor-v1/worker-guard-binding-fix-v1/`。CPU夹具通过真实guard安装、worker入口和绑定函数，在`init_training`前停止；不把此检查称为六步轨迹或GPU准入。首次夹具隔离不完整写出的三份合成前缀记录保留为失败测试证据，不能采用为真实边界；未来真实命名空间另用`r5-worker-guard`，不覆盖它们。真实短验收、后续成功收据采用和335项长链均待审核closure及新许可就绪。

### 用户独占条件下的整卡资源合同（r4候选）

独占前提来自用户声明，不是工具证明整机没有其他使用者。当前及以后明确满足同样独占、单实验队列条件的M6执行包，绑定`resource_mode=exclusive_gpu_whole_card_v1`及精确资源合同引用；共享GPU或条件改变时须重新评估，不静默沿用此模式。

q1/q2/q4统一只采集固定cuda:0的整卡UUID、total/used/free/driver_reserved、单调采样时间和查询耗时；GPU查询仍最多10秒。有限、非负、内存会计一致性、固定UUID/设备和安全余量`max(8 GiB,10% total)`继续严格检查。取消容器/宿主GPU PID映射、namespace/sched读取、GPU进程表查询、逐worker显存峰值和归属状态机；新采样日志不含这些遥测。兼容字段明确null/N/A，不填零峰值、Measured或已核实无外部占用。整卡足够并不证明无其他进程。

启动器Popen/poll/wait、退出码、任务ID、日志、超时、STOP和安全停止保留；PID/start_ticks仅作为启动/退出/停止所需的最少控制身份，并严格配对任务。整波必须等自有worker正常退出，再取得新鲜安全整卡样本；不等宿主GPU PID消失，不要求显存归零或回到基线。安全停止只能处理合法持有或可靠核验的自有实例。查询/观测异常不伪装resource-only失败，明确资源不足和既有CUDA OOM分类按原规则处理。

新模式在许可、worker配置、单串行收据、probe审计、manifest、紧凑准入/runtime、formal完成收据、结果来源汇总及complete中绑定；错误模式、未绑定许可或不完整生命周期拒绝。新probe也不调用PyTorch逐worker allocated/reserved/peak统计，相应轨迹字段为null/N/A；CPU/RSS检查保留。历史Urban H3按其原模式/producer完整证据采用；r1–r3失败与旧bundle封印不改。初始化/RNG/order/scheduler、完整浮点state、finite、数值阈值、makespan收益、并发上限、单队列锁、科学profile和所有运行保护上限保持。

本次材料集中于原r4包的`whole-card-monitor-v1/`；保留父包13文件候选、85/85日志及旧失败。仍先在审核closure及新许可就绪后执行一次PatchTST enc1/ETTh1/H96、batch128、原六步真实串行验收。成功证据精确复用一次；未成功时主链阻塞，失败不循环重试。长链最后由用户arm一次，正常顺序和每阶段一次AUTO_AUDIT不变。本轮只做无模型CPU/合成复验，未生成可执行许可、未运行真实GPU验收，尚待ChatGPT审核新字节。

### PATCH_ENC1统一有界身份核实（此前r4未提交方向，已由上节替代）

身份分为可靠、待核实、冲突/超时拒绝。已有可靠Popen/PID/host PID/start_ticks/namespace绑定时，namespace阶段暂时PermissionError或符合退出的缺失可在查询前后、活跃或退出状态进入统一核实；当前可读字段必须无冲突。不将其他权限/解析/I/O错误忽略，也不要求只异常一次。首次不确定起60秒期限不因重复失读、poll变化、NVML残留或跨worker交接重置；同一待核实段完全解决后才结束该期限；单次GPU查询最多10秒，受剩余期限约束。独立新样本须证明原实例完整身份恢复，或确认受控子进程已终止且双重读取PID消失并完成GPU残留核验，才能解除不确定。整波仍需正常退出、完整资源和原数值gate。

待核实host PID单独登记为pending_owned_unverified，原unknown列表和原始读数保留，错误样本始终不准入、不是Measured，缺失显存不填0；其他未知进程仍拒绝，整卡余量实时检查。身份/host/namespace冲突、PID复用、无历史身份、不可靠查询、持续失读到期等拒绝，不按resource-only降并发。失败快照保留errno、阶段、单调时间、前后poll、可读proc状态与ticks及裁决。

增量集中`patchtst-enc2-adoption-v1/patch-enc1-identity-settle-repair-v1/`。正常顺序仍371来源采用→enc1 M24→enc2 M24→固定enc2新版371（24格替换、347格保持）→Urban84→EPF35→M168。最小验收通过不等于q4、整个阶段或效果通过；AUTO_AUDIT仍每阶段一次，formal只消费紧凑准入。工程复验、失败日志、精确保护和待审核字节见唯一M6与本包，尚未获本轮ChatGPT新字节审核。

### PATCH_ENC1退出窗口namespace窄修（r3候选）

只对有历史可信PID/host PID/start_ticks/namespace且查询前再次一致、同一受控worker在查询后poll已退出、仅namespace读取PermissionError并保留相同stat-before ticks的样本，记录为未解决过渡。错误读数仍为metadata_unavailable，不改写成进程已退出或Passed。下一独立采样必须在查询前后两次都确认/proc条目缺失，时间晚于错误样本，身份无复用，GPU UUID/进程表及资源状态可靠、无未知占用，才能完成退出判定；NVML短暂残留仍等待，不能提前准入。总等待仍60秒，单次NVML查询最多10秒；持续权限错误、解析/身份冲突、活跃权限失败、PID复用、未知占用、查询失败/超时均拒绝，不进入resource-only回退。

本轮增量集中在`patchtst-enc2-adoption-v1/patch-enc1-namespace-exit-repair-v1/`，新身份`PATCHTST-depth-Urban6-exit-r3`。新许可须在审核closure后绑定实际新commit、r1/r2负向来源、完成第二轮和新的监控bundle；本轮仅提供不可执行模板。原配置、数字政策、335项与最大4550 run-epochs均不改，PATCH_ENC1 caps仍432/432/576。只补缺失工程准入，保留Urban有效H3的既有复用范围；不重派196项已完成正式任务或新增test。

### PATCH_ENC1资源观测技术恢复（r2候选）

本次不是新增科学实验或数值阈值调整。监控器将采样前后poll结果与PID/start_ticks/namespace一起核对；只有有依据的退出中间态才能进入最长60秒的有界等待，之后仍需新鲜、完整、无未知占用的退出/GPU样本。权限/解析失败、身份冲突或复用、UUID变化、查询失败及超时均阻塞，不按resource-only降并发。失败快照记录读取阶段、采样前后状态、必要身份与状态转移，不打印环境或无关进程命令。

r2不采用失败资源收据为Passed。原enc1六步产物和成本完整保留，只补该缺失资源证明所需的测量并继续其余原定准入；Urban已有有效H3按原绑定复用，H12历史失败保持。M_BASE/M_AMEND及第二轮371不重做，后续仍为enc1 M24→enc2 M24→固定enc2新版371→Urban84→EPF35→M168，335项与原最大4550 run-epochs不变。所有配置/科学profile及numeric policy不变；正常早停和效果差不触发重跑。

### PatchTST固定层数补做与第三轮Urban扩展（当前候选）

PatchTST encoder1/2各六个M域（ETTh1/ETTh2/ETTm1/ETTm2/Weather/Exchange）×四H96/192/336/720，合计48项fresh、seed2024。逐项以第二轮封存有效profile为父配置，仅e_layers从3变为1/2；Weather使用20轮上限/patience10，其余10/None，batch/eval128和完整OneCycle保留。先enc1后enc2，不按中途效果取消。用户已在新增结果产生前冻结正式M主表为enc2：enc1完整保留但不参与主表，enc2全部24项技术完成后建立独立新版371格有效索引，统一切换24个PatchTST M来源，其余347格逐项保持；原371封存、enc3结果及新旧来源均留存。不得按test、MSE/MAE、相对排名或论文接近度改选或逐H拼接。第三轮M_ALL的PatchTST24项仅e_layers从3变为2，另绑variant/task-ID和新配置，原type1、Weather20/10及全部其他科学字段保持；M_ALL仍168项，所有MS的PatchTST配置不变。

三种层数的配置、结果、预先采用规则及enc1/2/3逐域四H/域内均值，完整保留在M6和服务器artifact；不要求新增论文实验设置或附录板块，正式主表只展示预先固定的enc2版本，MSE/MAE来自同一run的validation-selected checkpoint。本次未确认作者主表PatchTST逐任务配置：TimeMixer Table7的Layers不是PatchTST配置证据，通用run.py默认也不能证明，48项不能称精确复现。

第三轮Urban仅扩fold1–6，H仍3/12，七模型共84项，是六折两个预测偏移，不是六折四H全矩阵。原fold1/2的28项profile保持，新增56项绑定各自冻结fold的真实split、月份边界、train-only scaler、节点顺序及窗口计量；F4/T12/C11、target volume、pred_len1、batch128、20/5、Adam初始1e-4及固定20轮type1系数4/9保持。EPF35保持；M168除上述PatchTST24项层数和身份修订外保持（含Weather20/10）。第三轮287项最大3990 run-epochs；加独立层数48项最大560，本次335项最大4550，任务增加是用户明确科学授权，退出观测技术失败成本另记。

新链从第二轮371来源采用→enc1 M24→enc2 M24→Urban84→EPF35→M168自动衔接。不重派MS203/M84/M_AMEND112或已完成probe/test；当前两份Urban轨迹分别保留数值与资源证据状态。有完整资源证明的H3串行可复用，H12缺失退出证明不能靠自比较补齐，只补受影响测量。监测修订使用有界查询和尾部新鲜采样，仍拒绝身份冲突、未知占用及不可靠观测；不改变baseline_numeric_admission_v1或生产数学。每阶段完整AUTO_AUDIT一次，formal仅消费紧凑准入及完整性绑定；技术完成不代表result_review或效果Passed。

<a id="weather20-patience10"></a>
### 启动前Weather20早停政策修订

用户明确调整第二轮M_AMEND和第三轮M_ALL中dataset=Weather且最大epochs=20的任务，七baseline各四H，两阶段各28项，共56项；仅将training.patience从None改为10。此项是科学协议调整，旧None并非已证明的bug或效果失败。独立新配置及来源映射保留旧配置与许可；已完成M_BASE Weather10仍为10/None，其他任务不改。

沿用BestState：validation MSE严格下降才改善，相等不改善且保留较早best；连续10轮未改善后不启动下一epoch，最终仅test validation-selected best一次，正常早停不重跑。OneCycle和type1仍按最大20轮计划，早停不重算总步数或4/9系数；合法恢复保留真实epoch、scheduler与best/bad状态，不清零增加长度。当前统一fresh-only启动保护保持，不由本段文字新增resume权限。合法不足20轮完成保留实际history轮数，仍属20轮上限协议；Weather20的28项全部技术完成后固定整批替换Weather10来源，不按test择优。

任务数及最大run-epochs/计算上限均不增加；实际消耗可因早停减少，不能转成新run或搜索额度。准备增量见既有amend-ett-identity-repair-v1下weather20-patience10-v1；旧SOURCE_REF、prefix-verification及旧许可不倒改。本次须经ChatGPT实际字节审核、精确closure和新模板许可/preflight后，由用户最后一次arm。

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

这不是作者推荐阈值，也不表示全部模型/任务已证明长期数值稳定。未测组仍须独立serial reference及实际数值/资源准入；不同精度、设备/后端或计算形状检查适用性，不外推并发Passed。已在批准界内且身份/finite/资源等全部通过时可自动技术准入，无须额外算子根因实验；超界停止诊断，不自动加界、不把numeric改称resource失败、不反复重跑择优。只保留预登记resource-only降并发，不改batch/精度/模型。训练、best/early-stop、正式test和效果gate均不改变，原始指标不截断或四舍五入。

旧结果、政策、失败及Closed历史不倒改；旧采集和新评价身份分别绑定。相同科学/资源条件下，由完整旧exact或更严格浮点证据证明包含关系后可复用，不能仅凭bitwise_equal字段猜测完整覆盖；存在真实覆盖缺口才有界补查。详细本次五阶段范围、证据和未完成项见[M6统一政策候选](milestones/M6_formal_experiments.md#m6-baseline-numeric-admission-v1)。

<a id="experiment-authorization-and-technical-failures"></a>
### 实验授权、必要检查与技术失败处理

**用户最新委托（2026-10-20）**：既定任务内必要诊断、技术故障修复、复验及重试的合理额度，由ChatGPT/Codex判断；新增消耗须在执行前登记原因、预期额度和累计口径，执行后核账并保留全部失败成本。不将“应登记额度”解释为“必须由用户亲自批准每个次数或必要增量”。该委托不授予效果不佳时无规则重跑择优、扩大模型/数据/搜索或突破科学合同的许可；正常早停和效果Not met原样保留，新结构以新revision登记且不覆盖旧结果。当前r3实施合同只授权实现与合成检查，不授权真实训练、AUTH或队列启动。

用户批准的是要完成的实验方案：模型、数据/任务、fold/H、seed、训练/评价设置、搜索范围和明确资源限制；不要求用户管理每份准入文件、每个SHA或每次参数更新计数。

方案批准后，必要代码/来源/环境/数据核验、定向测试、数值与并发检查、机器准入、调度、产物完整性检查及Git收口由Codex执行、ChatGPT审核。正常通过不将工程步骤分别变为新用户审批；检查不能省略，有效证据按适用范围复用，不机械重复完整probe。

实验额度与实际消耗分开：额度规定原方案允许完成哪些任务、每项最多训练到哪里；消耗记录成功、失败、中断及必要重复工作的真实成本。技术故障的一次失败不视为用掉一个原计划实验，不扣减修复后完成它所需的训练额度，不能仅因失败已跑过step要求用户补批同一任务额度。

例如允许最多20轮的任务在第4轮技术失败，经诊断、必要修复、复验和ChatGPT审核，确需fresh重训时仍按原合同最多20轮，不是只剩16轮，也不另批4轮；旧失败4轮成本照实记录，不清零、不隐藏。若从合法checkpoint继续，保留真实model/optimizer/scheduler/RNG/best和训练进度至原上限；不加载旧状态后清零多训。checkpoint后未保存而必须重做的计算记入实际成本，不提前削减合法训练进度。

技术故障先诊断，必要修复及复验经ChatGPT审核后恢复/重跑，只处理失败或受影响范围，未受影响结果保持。同一故障未解决或反复出现时停止自动重试并排查，不能无限重试。resume或独立retry能力按真实实现和审核；本规则不绕过fresh-only保护、不授权手工清零旧账。

正常早停、指标不好或效果gate失败不是技术故障，不借此反复训练择优。新增模型/任务/seed/搜索、科学设置、阈值或test边界变化、阶段推进及突破用户明确资源硬上限仍需用户决定。

只有用户明确规定所有尝试累计不得超过某费用、GPU小时、工时或step硬上限时，失败成本才同时占用该累计资源上限；不把按一次正常运行推算的更新次数自行解释成这种用户硬上限。每次失败、消耗、版本和test访问记录保留；不精确成本记未知或可证明下界，不伪造精确值。复用现有attempt/manifest/history/计数，不另建账本平台。

本规则自本次采用后适用，不倒写历史。现有运行包不为落实文字中途修改，实际恢复适配在安全边界审核与版本绑定；长训练仍默认由用户最后执行一次启动。

**以下为既有阶段历史记录，其中“当前”“最新”“本次”“待审核”等只表示各自记录时点。其实验事实、原日期、版本和失败历史保留，不与本节最前面的当前总览竞争。**

2026-10-06 UTC当前M6：旧第三轮等待器已安全停止，W原unified-v3继续287项；N候选准备第二轮112项补齐/Weather20修订、371格统一来源，随后自动第三轮Weather20后的231项。仍仅三轮，旧版本/成本/test历史保留，固定来源不按test择优；用户批准科学范围，机器准入与step核账由工程层负责，审核后技术补做不扣减原任务完成额度，不盲重试。候选未stage/commit/push或启动，详见文末最新小节。

2026-09-30最新M6执行决定：正文主实验集为UrbanEV/PJM/Weather/Exchange，完整552任务矩阵及既有结果保留；剩余228任务以DLinear→iTransformer→ModernTCN→TimeXer→N→S六组总队列一次用户启动、组间自动技术交接。此为跨模型启动方式修订，不改变baseline、科学profile、消融或第四章路线。41-run在原绑定版本下本轮审计通过、结果待ChatGPT审核；总队列为未提交待审核工作区，尚未获实际启动许可。正文范围及启动例外详见§9.6与唯一M6 §5.14，旧时点快照不倒写。

**M6当前增量（用户本次批准，工作区待字节审核）**：TimeMixer/UrbanEV/F4的h3/6/9/12采用独立确认政策：初始化、RNG、batch、结构及非浮点/Adam step/参数组精确一致；六步浮点参数、buffer、梯度、Adam moments绝对差≤1e-4；逐步loss与第2/6步MSE、MAE、同元素数归一SSE/SAE差≤1e-6，均rtol=0。仅命中当前冻结T12/pred_len1/C11/B128/LR0.001/seed2024及既有线程/硬件；其他域和旧exact失败不改。四H串行后q4共8 worker，局部48 Adam/80前向/48反向；第6步后复用第2步两个CPU评价batch额外评价，不改变六步训练/RNG。A阶段零模型负载，B须实现字节审核和精确closure后另签实际许可；本轮不提交或执行。完整条款、87＋1来源合并与正式队列边界见唯一M6 §5.13。

2026-09-27 M6增量覆盖授权（外置候选，生产未切换）：用户在已见原正式结果后明确增加NP/BE/FR/DE四市场的八主表模型及TimeMixer的PJM/UrbanEV F4。原495个科学profile保持，新增57个run/最多900 run-epochs；扩展总数552/最多6240，TiDE继续Deferred。新增41个补做任务允许固定AMD→J→PatchTST→TimeMixer跨模型自动衔接，另外16个任务分别追加DLinear/iTransformer/ModernTCN/TimeXer原组尾；原模型组之间仍不自动衔接。此前TimeMixer仅四标准域及495总数是原批次事实，不限制本次获批新增批次；不得倒写新任务为原注册范围。新增EPF保持T168/H24、单fit、70/10/20取整、历史输入、train-only scaler及目标标准化指标，模型数学与原495任务不变。TimeMixer新增域参数按本次明确授权固定，不能迁移回原四域。详见唯一M6 §5。

2026-09-28 当前工程接入：用户授权将同包累计22文件候选精确接入AMD工作区，并补齐作用域与完成审计绑定。运行代码与code_binding来自R，不再由P/candidate执行；P保留数据、来源、计划、收据与历史候选证据。工作区尚未stage/commit/push，不是已发布版本。旧TimeMixer退役回执和目标缺失已轻量核验；不再读取已删旧complete/manifest/checkpoint，不补造完整性Passed，也未再维护Desktop Commander。

后续顺序固定为：共用工程审核/closure和必要准入→用户单独启动timemixer-fixedlr-v2/attempt2原四域16-run→完成并通过必要完成审计→用户另行启动41-run补做入口；两个入口不自动衔接。41入口内部才允许AMD→J→PatchTST→TimeMixer的既定跨模型顺序。DLinear/iTransformer/ModernTCN/TimeXer各4新增市场仍在各自原组尾部，共16追加，和41任务互斥。覆盖552/6240、含重复计划568/6440不变；12个原profile仅LR变化，其余483原profile及57新增配置保持。准入分区51不变原组＋26已接受q1转移依据＋8待新测＋3改LR待复验，完整88组且互斥；原扩展计量18/512、剩494保持，改LR三域144Adam/192前向/144反向仍为单列待审提案。

本次29次精确无模型方法调用全部通过（19＋7＋3），一次CLI发现待重跑索引缺少计划revision/attempt字段，已修复并保留首次失败。267项已接受行及来源完全保持；重跑16行明确attempt2/not-run，无旧指标回填；删除前Blocked仅保留历史。不可执行模板start均在硬件查询/业务前拒绝，源码/环境/硬件、PLAN SHA、退役回执和未来probe报告必须逐项绑定，未来41入口还需当前修订版16项完成审计及实际JSON来源SHA。0模型/前向/反向/Adam/GPU，未运行probe/训练或创建有效许可。详见唯一M6 §5.11与同包workspace-integration-v1；ChatGPT未被声称已审核这些新字节。

以下为此前外置候选时点的记录，当前来源与顺序以本段为准：
本次M6增量仍只修改外置准备包`../amd-execution-evidence/m6/m6-epf4-timemixer-y5k7elwc/candidate`，生产未部署。用户明确授权退役删除旧TimeMixer整组且不备份，并批准原16任务固定LR整组fresh重跑：ETTh1/Weather/ECL=0.001，Exchange=0.0003（T96保持），其余训练/模型/数据/指标合同不变。旧训练确已执行且已见test；这是post-hoc LR修订，不是首次盲测，旧消耗不退款。此前SSH权限和Desktop Commander目标句柄导致dry-run停止的事实保留。此次按新增服务维护授权，从独立Codex终端在desktop/%0发送一次C-c，原服务链及同管道tee退出后，未改删除脚本持项目锁完成精确删除198文件/1,009,496,210字节及103目录，三目标均不存在；随后原pane以缓存0.2.50入口恢复一个remote和一个MCP，本地连接日志已确认。回执为user_authorized_retirement/deletion_completed，不是checkpoint_integrity_passed；无备份、未退款旧成本。PID64747权限局限仍如实保留。新目录为原结果根下`revisions/timemixer-fixedlr-v2/formal-TimeMixer`，attempt2，16次fresh/最多200epoch；覆盖552/6240不变，计划尝试累计568/6440。只改变12个profile的LR，483原profile及57新增profile不变；TimeMixer新增UrbanEV=0.001、EPF/PJM=0.0001不变。统一索引保留其他267已接受身份，新16显示not-run且不从旧结果回填。三个改LR组排除旧数值继承，新数值准入仅提案、未获技术预算，不挪用57任务包剩494前向。26组q1转移依据已接受；计量累计18仍有效。此前23项工程和17项删除专项验收均保留，本次不重跑测试，0模型/前向/反向/Adam/GPU；仅服务维护和已授权退役完成，候选审核/部署closure、新许可及数值准入仍未完成，不自动训练。

2026-09-19当前有效阶段：用户明确授权将J冻结为第三章最终EL-AMD（AMD＋Sonnet/MVCA S2 target residual＋THLS），结构身份`el-amd-s2-thls-v1`；M5阶段结束并随本轮closure封存，当前唯一milestone转为`docs/milestones/M6_formal_experiments.md`。M6已有495个fresh正式run/最多5340 run-epochs获本次授权，按十个模型组各自用户启动，组内按既定dataset/input_variant/H/fold波次自动执行；不自动启动下一模型。源/形状不变的54/54 probe证据沿M5 §24继承，并发只在已验证范围使用。M4原18项总gate Not passed和H192 J/N +1.542951806%风险保持；结构冻结不等于模块正式效果已获证。正式模型数学、T/epoch、AMD家族batch/LR及外部baseline来源batch/LR均未变，std=N/A。此前带日期或§编号的状态是历史快照，不重新开放已经裁决的阶段/参数事项。

2026-09-19当前状态（M5 §24）：RSS复合判据与后端条件数值准入后的10组补测已完成并审核，54/54组技术准入全部Passed（44继承＋10本轮新通过）。本轮实际480 Adam/640前向/480反向，低于594硬上限；80条worker轨迹均finite、0 OOM、0资源归属失败、0受限审计deny。Passed并发为q4 44组、q2 3组、q1 7组。报告与当前protocol/code/environment/hardware/许可、kernel admission均匹配。该结论仅为资源/并发/短轨迹数值技术gate Passed，不是效果gate，不冻结J；M5仍未Closed，M6未开始。以下§23及更早为历史时点。

2026-09-19当前状态（M5 §23）：按用户本次RSS复合判据及条件性数值授权完成接入。RSS需连续增长且净增>32MiB、平均>1MiB/step，并经24步窗口（前6步warm-up）末8步无平台才作CPU持续增长阻塞；显著短窗增长先标NeedsLongWindow，不冒充泄漏。三组24步代表均平台。四个数值作用域的固定Conv1d输入/权重/上游梯度重放均实测默认梯度非逐位、仅诊断切换cuDNN确定性后重复exact；生产确定性设置未改。TimeMixer/Exchange、ModernTCN/Weather采用全浮点1e-4及指标1e-6；ModernTCN/ECL初始界失败保留，条件证据成立后前瞻性采用state1e-3、validation1e-6、loss abs1e-6+rel1e-5并经新轨迹通过；原RSS阻塞还掩盖TimeMixer/Weather数值差异，已在原10组范围内补2串行验证，state1e-4、validation1e-6、loss abs1e-6+rel1e-5通过，正式并发仍待probe。32次CPU方法通过；21诊断worker实际180 Adam/294前向/252反向，机械余108；原48次隔离grad漏计单列补账、钩子修复，旧记录不改。44组155代表继承核验，10组40代表补测只用594既有余额，核心<=480，资源性候选回退按固定顺序限余额，不增加预算。495/5340、全部正式profile与训练数学不变；尚未启动新probe/J冻结/M5关闭/M6。以下§22及更早为历史时点。

2026-09-19当前状态（M5 §22）：20组补测已完成并审核，54组终态44 Passed/10 Blocked（34继承＋10本轮新通过）。实际846 Adam/1128前向/846反向，低于1440上限，新增144额度未实际动用；0 OOM、0资源归属失败。剩余10组中7组由CPU RSS四点严格递增触发，GPU allocated均稳定；3组为数值准入失败：TimeMixer/Exchange超过原具名单张量1e-7或白名单外exact，ModernTCN/Weather与ModernTCN/ECL仍exact不一致。完整report与当前protocol/code/environment/hardware/许可均匹配。结果review Not passed；J未冻结、M5未Closed、M6未开始。以下§21及更早为历史时点。

2026-09-19当前状态（M5 §21）：用户明确确认三组限定数值等价及额外144次补测Adam。仅TimeMixer/ETTh1、TimeMixer/ECL、ModernTCN/ETTh1四H采用全浮点state/gradient/Adam moment atol=1e-4、rtol=0，loss与归一化validation atol=1e-6；初始身份/RNG/batch、optimizer step、非浮点状态和param-group结构继续exact，非finite拒绝。TimeMixer/Exchange原具名单张量1e-7规则保持。实现使用预分配CPU缓冲区写原始sidecar，正式训练数学/profile不变。CPU首验12 passed/1 error/3 unexecuted，唯一机械清理修复后16/16；三组H96串行参考＋两路并发＋独立串行重复共72 Adam/96前向/72反向均通过，最大state差分别1.91e-6、1.91e-6、4.32e-5，最大指标差2.38e-7，均在预注册界内；机械余额288。34组/115代表继承已核对，20组/80代表补测上限1440=原余额1296+新批144，尚未启动。J未冻结、M5未Closed、M6未开始。以下§20及更早为历史时点。

2026-09-19当前状态（M5 §20）：用户授权直接修复并准备补测；已审核第二轮54组终态34 Passed/20 Blocked（10继承＋24新通过），本轮原probe实际1740 Adam/2320前向/1740反向，无已尝试worker OOM或资源归属失败，不外推未执行H。新增固定CPU摘要缓冲区，三个原RSS失败代表复验通过且计算轨迹与原版exact相同；没有删除四点规则或放宽门槛。CPU16+16方法通过；15个合成诊断worker累计90 Adam/120前向/90反向，机械余额360。三组数值诊断初始/RNG/batch相同但串行重复也不exact，最大模型状态差约1.55e-6、7.08e-8、5.25e-5，不能直接套TimeMixer/Exchange单张量1e-7白名单，未新增容差。计划34组继承/20组80代表补测上限1440，原补测剩1296，额外144仅Proposed。工程repair可收口，完整补测仍Blocked；J未冻结，M5未Closed，M6未开始。以下§19及更早为历史时点。

2026-09-19当前状态（M5 §19）：用户明确选择数值等价并继续授权ChatGPT直接执行至工程closure。仅对TimeMixer/Exchange既定四H的enc_embedding.value_embedding.tokenConv.weight及其梯度/Adam两动量，预登记atol=1e-7、rtol=0、NaN/Inf拒绝；训练loss与归一化validation误差同绝对界，初始/随机/批身份、步数及白名单外模型/梯度/optimizer状态继续exact，其他模型/域不放宽。新JSON逐步数值证据与精确残余摘要已接实际probe比较及报告检查。CPU16/16首次通过；H192新六步串行参考、两路各六步及独立串行重复共24 Adam/32前向/24反向，全部在该固定界内，最大梯度差7.450580596923828e-08、动量差1.4901161193847656e-08、参数和loss差0，旧exact Not passed不倒改。机械余额450；3036补测额度未消耗，10组25代表继承已核对，44组170代表仍待用户一次启动。495/5340、全部profile/T/结构/训练/数据/确定性设置不变。技术阻塞已按新合同处理，本轮工程审核closure后可生成实际版本probe许可；不代启补测，不冻结J、不关闭M5、不进入M6。以下§18及更早为历史时点。

2026-09-19当前状态（M5 §18）：用户明确授权ChatGPT接手服务器执行上一轮确认方案及检查工程Git closure。本轮57个来源待决run全部落实，iTransformer/ECL明确采用本模型官方脚本B16；A/J/N/S的274个profile、495任务/5340 run-epochs、54组/195worker及统一T等不变。最终最大optimizer步数算术16,482,750；新增709次补测Adam获批，2327原余额＋709=3036，未消耗。双时点RSS测量保留四点严格增长规则和前序哈希影响说明；CPU16/16首次通过、无复验。限定5worker均正常完成，共30 Adam/40前向/30反向，机械余额474；AMD/ETTh1六步未触发旧增长检查。TimeMixer/Exchange H192初始/RNG/batch及loss一致，但重复串行也有Conv1d权重梯度/Adam微小非逐位差异，exact仍Not passed，不擅调容差或确定性设置。10组25代表继承profile核对通过，44组170代表补测计划保留但全队启动仍Blocked；本轮仅工程版本收口，不生成完整probe许可、不冻结J/关闭M5/进入M6。以下§17及更早为历史时点。

2026-09-19当前限定增量（M5 §17）：用户批准外部六baseline仅按对应论文/明确委托的本模型官方代码迁移batch、eval batch及初始LR；A/J及N/S原训练设置、全模型T/epoch/停止/优化器与信息合同保持。唯一profile覆盖层已接入，未决来源字段保持待审并前置拒绝；这是有限参数迁移，不是完整作者recipe复现、不声称各模型最优或纯结构差异完全隔离。原54组probe已完成：13 Passed、22 ResourceNotVerified、19 Blocked，206worker、1183 Adam调用/1580前向/1184反向，失败不退款。当前CPU24+24方法均通过；CUDA两个代表首次及唯一机械复验累计8 Adam/18前向/8反向，修后iTransformer小形状与TimeMixer ECL B32/T512/H96连通、自然退出监测通过，首次退出监测失败仍保留。九组RSS增长旧阻塞及TimeMixer/Exchange旧数值不一致不倒改。495/5340、54组/195worker不变；10组可提交有条件继承审核，44组170worker补测上限3036 Adam，原首验余额2327，额外709仅Proposed；机械512余额504。来源、内存判据及额度待决，修后review/closure和用户启动仍必需，本轮未启动完整补测/正式训练，J未冻结、M5未关闭、M6未开始。以下§16及更早均为历史时点。

2026-09-18当前准入收口（M5 §16）：用户已明确确认并授权四域数据政策及限定CPU/前缀验收，§14.4相关提案现由本次精确合同替代。继承§15五文件来源摘要，stat与其读后状态一致，本轮未完整扫描或重哈希数据。Weather仅允许非唯一但非递减时间，保留原记录按T/H建窗；ECL/Exchange采用已核验benchmark列槽位和train-standardized指标，原转换/单位及币种解释未知作为必须披露限制；PJM采用锁定TimeXer文件、n52416及36691/41933/52416端点，原EPF §4.1 d−1可得性为documented source assumption，不冒充逐记录vintage审计。CPU首验7 passed/1 error/8 unexecuted，经唯一机械夹具修复后16/16通过，累计24次调用；Weather/PJM各一次限定前缀连通通过，其他域复用旧有效证据。54组195worker的端点与尾批均具备，dry-run/preflight仅拒绝未审核许可及未closure/clean；资源/正式模型尚未实测，完整probe仍由用户在审核和统一closure后启动。495/5340、模型与训练、NVML门禁不变；J未冻结、M5未关闭、M6未开始。§14额外调用偏差与所有旧失败保留。以下§15及更早为历史时点。

2026-09-18当前来源事实（M5 §15）：本轮沿锁定作者README取得具体发布物并直接比对：Weather/ECL/Exchange与iTransformer明确分发包仅CRLF/LF不同（B类文本一致，非原始字节一致）；PJM与TimeXer固定Git blob、ETTh1与固定ETDataset对象为A类字节一致。作者Weather副本同样含零基19043/19044重复时间。PJM实测n=52416，既定端点36691/41933/52416，T168/H24/B128的validation尾批99；本轮只登记事实，生产endpoints及mandatory未变。EPF原论文已有d−1可得的day-ahead外生预测说明，但非逐记录vintage审计；原EPF Zenodo发布文件与TimeXer版本header/列序不同，转换链另列待核。UrbanEV复用Closed M1及Git对象，不重读数据。§14.4降级政策仍Proposed，不修改loader、数据、科学条款或准入；新证据待审核后决定可解除的具体事实项。495/5340、54组/195worker不变，§14额外test调用偏差保留。本轮8个合成审计方法首次通过，0模型/GPU/训练/checkpoint；完整字节比较遍历test字节，test数值解析/统计/评价为0。完整probe未启动、J未冻结、M5未关闭、M6未开始。以下§14及更早为历史时点。

2026-09-18当前工程状态（M5 §14）：§13的495任务/最多5340 run-epochs、54组/195worker与A/J F1–F4合同保持。NVML正常权限下的自有PID映射已实际解决：读取自有/proc sched的内核PID并核对生命周期，1→2→4个16MiB张量进程准入均通过，4实例/27.87秒、0模型/Adam/前向/反向；CPU首次16/16及一次机械测试/状态修正复验16/16；首验另有1次嵌套旧test断言调用（严格调用计数17，超首验上限1次），偏差保留待审核，修后无此调用。仅解除已获现场证据支持的监测归属缺口，不授予正式组并发、模型资源或训练许可。完整probe仍待修后整体审核、实际closure/clean及用户启动，PJM尾批等数据边界须明确；本轮未运行完整probe。四域数据mandatory不改；Weather按原记录建窗、ECL/Exchange匿名固定基准标准化指标及四文件窄字节核验均为§14.4集中待决稿，未批准/执行。J未冻结、M6未启动，以下§13及更早摘要保留历史时点。

2026-09-18最新决定（M5 §13）：用户重新决定恢复UrbanEV **A/J双方F1–F4输入消融**，只新增AMD/F1–F3的72个未执行计划，两者F4复用主表；不恢复任何F0、PJM TargetOnly或其他消融。当前495唯一runs/最多5340 run-epochs；TiDE25/最多260 Deferred，含暂缓为520/最多5600，**此520集合不等于§11旧520集合**。清单生成54组/195代表worker，仅新增三个AMD输入组。`input_variant`及schema v2不变，完整配置指纹更新，旧423/旧520许可、报告及恢复身份不兼容。当前NVML逐活动worker PID匹配缺口已列为probe全队启动前阻塞；必须先有已审核且可实际通过的准入路径，不先跑全队重复发现缺口。本轮不再读取数据前缀/查网站、不改数据mandatory或NVML策略，不启动完整probe/训练、不冻结J或进入M6。以下§12及更早摘要均保留历史时点，不倒写旧授权。

2026-09-18最新决定（M5 §12）：**所有消融仅UrbanEV；模块消融F4 A/N/S/J只新增N/S；输入消融仅J的F1/F2/F3/F4，F4引用主表同run。** 不做额外AMD输入消融或PJM TargetOnly；J/F0及空aux的J/S在声明阶段拒绝，不关S2改名、不造伪辅助。撤下97个未执行计划后，当前为423唯一runs/最多4620 run-epochs，含Deferred TiDE为448/最多4880；447/4860是含非法J/F0的错误建议，从未成为已批准合同。正式schema统一`input_variant`；F2价格和F3天气是并列方案。仍按模型分组，轻量probe从现清单生成51组/183代表worker，完整probe未启动，修后材料待整体审核/closure。Weather重复原始时间、PJM版本端点/单位/as-of、ECL转换单位/列对应、Exchange报价列对应继续mandatory blocked；不把匿名客户真实身份作为补证目标。空间规则、模型数学、统一训练表、M4 gate Not passed/H192/1%及单seed限制不改。J未冻结、M6未开始。下述§11及更早轮次均为历史时点，旧520/5600与545/5860不再是当前合计。

2026-09-18最新实施决定（M5 §11）：**按模型分组＋固定配置轻量资源准入**取代下述三个正式包和未执行的重型1/2/4全覆盖流程。唯一机器任务/结构配置为`configs/ch3_formal_profiles.json`：520唯一runs/最多5600 run-epochs，TiDE25/最多260继续Deferred；同run跨表引用，不新增候选。新正式声明、六域受限前缀路径、独立作者adapter、共享runner/恢复/汇总、模型入口和probe入口已实现，实际短验收与限制见M5 §11。ECL骨干LN=False在新声明下已通过限定CUDA验收，THLS内部feature-LN及旧M4 guard不改。数据连通不等于元数据闭环：Weather已读前缀有重复时间戳；PJM版本端点/单位/as-of、ECL处理链/客户映射和Exchange报价映射仍blocked。PJM **F=1及70/10/20取整政策已确认**，此前“PJM fit Unknown”措辞不再适用；Unknown的是版本数据事实、步骤与耗时。完整probe待修后整体审核、统一closure及用户启动；本轮不运行完整probe、不冻结J、不进入M6、不启动正式训练。以下§10及更早摘要保留历史时点，空间规则不在本轮变更范围。

2026-09-18本轮执行决定（M5 §10）：用户授权八个独立时间作者来源准备、受限合成训练链smoke及ETTh1固定13项loader验收；这不授权正式训练、M6或J冻结。TiDE **Deferred**，本轮不准备/运行、不永久删除或新增替代者；含TiDE完整规划545 runs/最多5860 run-epochs保留，当前推进520/最多5600、暂缓25/最多260。正式训练分为三个独立用户启动包，见§9.6.1。原生结构须各自作者源码绑定，不再从TimeXer附带baseline代取；smoke小配置不覆盖§5.5正式训练表或补作正式结构冻结。ECL骨干layernorm=False与旧J守卫冲突仍blocked，THLS自身feature-LN保持。空间本轮仅确认既定HSTGCN/ASTGRN/G-STAN三个期刊来源例外和原版复现优先顺序（§1.2/§10），没有任何空间准备或执行。以下旧轮次授权及工具Blocked是历史时点，最新实际结果见唯一M5 §10。

2026-09-18最新确认（M5 §9）：用户已确认“正式协议优先”的阶段职责和消融范围，并明确同一数据集所有baseline、AMD/J及实际消融统一epoch、LR、batch和停止规则，精确训练合同见§5.5。M5承担正式协议、必要工程接入/验收准备及提请用户最终结构冻结；M6承担六域主表、UrbanEV完整模块消融、保留的TargetOnly/输入消融与正式效果/成本评价。旧多域单模块效果筛选及新增practical-effect不再作为冻结前置，这是已确认的合同替代，不声称旧要求已满足。原M4总gate Not passed、H192退化1.542951806%及原1%线/科学序列停止不改；J仍未冻结，不按dataset/H切换模型。M5旧§4–8保留历史，旧筛选矩阵不执行；仅旧§6限定ETTh1 loader两文件设计按本次授权启用，正式训练、M6与其他接入包未获授权。以下此前审议/未确认摘要均为历史时点，最新执行状态见唯一M5 §9。

2026-09-18当前审议状态：用户要求M5转为“正式协议优先”的合同收敛，暂停沿M5旧§4筛选包及§6 loader首包推进；旧§4–6保持未批准提案。唯一修订稿见`docs/milestones/M5_model_selection_and_freeze.md` §8，推荐M5以正式协议、必要工程/验收及提请结构冻结为主，M6承担六数据集主表和以UrbanEV为核心的模块消融。精确范围与替代冻结条件均为Proposed，尚未确认，**本段只登记审议状态，不使§9.3/§9.5/§9.6/§19/§21等科学条款变更生效**，也不声称已满足旧多域效果前置。M4原总gate Not passed、H192失败/原1%线及单seed/development-test限制不变；不冻结J、不进入M6，不授权实现、动态验收或训练。

2026-09-16 M5启动登记：用户本次明确批准开始“大论文05｜M5 模型筛选与结构冻结”，本轮仅授权静态可执行性审计、筛选协议提案、首个实施包设计和唯一M5文档建立。A段实际统一closure commit为`3e43a55327eac641445ab5a43d06424d7fc5ed3f`；本轮写入前回核HEAD/tracking/live remote三端一致、ahead/behind=0/0、worktree/index clean，已封存M4 SHA-256=`3b29d43624de290ebdec6a1701066f6dded33f8e788d8b183cc1fa416df4c11e`与用户指定审核字节一致。M4已Closed，不再追加；原18项总gate仍Not passed，ETTm1 H192 J/N退化1.542951806%超过原1%安全线及已知风险保持，J仅为候选审查对象。当前唯一milestone切换为`docs/milestones/M5_model_selection_and_freeze.md`，M5 In Progress（静态审计/协议准备）；新结构、动态测试/训练预算、正式冻结均未获本次授权，M6未启动。下述§68/§69及旧摘要中的M4 In Progress、closure Pending、M5未开始均保留封存前历史时点，不覆盖本段最新状态；阶段职责、科学条款、旧门槛及既有来源不变。

§68结果登记：双数据集N/S/J incremental engineering、ChatGPT implementation review及统一closure已完成，closure/训练HEAD=4abb099d69db04532f066986fde0c43aedf2465a；25-file source=6a11d88f6d22861e49db0122bf685b642b197af2796ab8de4b7a424b4548a97a。已批S/J兼容通过，N证据按已核验前置复用，实际E-S→U-S→E-N→U-N→E-J→U-J六波24run完成：240 run-epochs、1017450 Adam步骤、墙钟39583.71105360985秒。ChatGPT接受完整性及本轮结果review Passed；UrbanEV J/S、J/N各5/5 Passed，ETTm1 J/S 4/4 Passed、J/N 3/4。原18项总gate Not passed，唯一失败是ETTm1 H192 J/N test MSE +1.542951806%超过1%。十二个ETTm1 run文本曲线未发现训练/选择异常，S/N同H也退化；只能确认局部性能取舍，原24-run科学序列停止，不改阈值、不重选best或重训。M4 In Progress，结构未冻结，单模块已接受结果与P2原Not passed保持；详见M4 §68。

§69最新决定（结果已知后的用户准入例外）：服务器直读等工作方式此前已确认；**用户于本次04-03会话明确确认**，在看到§68完整结果、接受ETTm1 H192 J/N development-test MSE退化1.542951806%超过原1%安全线后，允许当前J=AMD+Sonnet S2 target residual+THLS带已知局限保留为后续候选审查对象。此准入例外自本次消息明确确认起成立，不据原草案或§69原有自述认定此前已获批准，不追溯补证。保留N/S及历史比较，不按H或dataset切换模型。原24-run总gate仍Not passed、原科学序列停止，既有结果review Passed不变；不构成新性能验证或EL-AMD冻结，不改模型/阈值、不重选best、不择seed或重复24-run。此前修后版本已由ChatGPT服务器直读并匹配SHA，文档review=Passed。用户现明确批准“结束M4并办理统一收口，M5暂不启动”：M4已批准的诊断、候选开发和有限分析工作结束，无待追加的M4模型、测试或实验任务。本次仅形成最终结束登记待审版本，Git closure尚未执行，尚未完成Closed封存；完整封存以本次修后字节经审核并完成对应累计文件统一Git closure为准。不单独docs closure，M5/M6未开始，本次决定不授予M5启动或正式冻结权限。M5对应任务的正式数据/元数据/MS接口、公平多数据集与独立模块筛选、practical-effect/预算、代价收益及结构/协议冻结要求仍按§5.5、§9.1–9.5、§19、§21执行；M6承担冻结后的正式test、主表、原范围消融、效率与定稿，不升级旧development产物。上述后续任务不全部前置为M4关闭条件，详见M4 §69.3–69.4。

2026-09-13 用户治理澄清：小规模文档更新不单独安排closure，可与下一实质工作统一提交；这不免除审核、训练来源/版本核验或启动器要求的clean Git。§§58–60累计文档已随THLS代码/测试统一closure；§62结果登记与§63接入代码/测试/策略绑定及累计文档已由667a1b82bdf799a10a6ce7d813b424c0f223a5cf统一closure；§64–65组合提案/接入及失败修复保留；§66原提案保留；§67统一接入/工程验收与implementation review已通过，代码/tests/阶段policy及累计文档已由4abb099d69db04532f066986fde0c43aedf2465a统一closure；§68登记已接受24-run结果及有限文本分析，本轮两文档修改不单独docs closure。“两个近期论文来源模块”属于用户选择的创新组织策略，不是学校/导师硬性要求；真实来源与冻结历史不倒改，现有模型及阶段任务表不因此重排。

2026-08-28旧编号历史阶段表（已被本轮§0.1/§19的新M7–M9组织替代，不再是有效推进顺序）：

```text
M0-M3：已 Closed 的基准、数据管线、PMCR v1 与 Global TEB v1 工程闭环
M4：时间模块诊断与候选迭代
M5：模型筛选与结构冻结
M6：第三章正式实验与定稿
旧M7：时间状态接口与 Graph Mode
旧M8：HSTGCN-core 与双图构建
旧M9：SADR 状态需求残差图
旧M10：SC-SimGCA 状态条件图传播
旧M11：第四章正式实验与定稿
旧M12：论文正文、图表与结果分析
旧M13：终稿审校、复现材料与答辩
```

M2/M3 的 `Closed` 只表示对应工程实现、测试、文档和 Git 已闭环，不表示 PMCR 或 TEB 已通过最终性能验收。PMCR v1 与 Global TEB v1 均为可追溯工程候选；`el-amd-pmcr-teb-v1` 是 M3 时点的工程组合 variant，不是最终冻结模型。TimeXer-inspired Global/T2/T2G/T3 与 warm-start adapter rescue 的实现、artifact 和诊断继续作为失败路线及历史工程证据保留，不删除、不改写，也不得再称为当前领先外生候选。

M4 只处理第三章时间模块诊断与候选迭代。第十七轮已按预登记停止线确认 TimeXer-inspired TEB 路线在 M4 有限开发中失败；第十九轮 Early CCE 与第二十轮 Late CCE 又均未通过既定 development adequacy gate，因此 CrossLinear-inspired CCE 路线也已在 M4 有限开发中失败。两条来源路线的实现、永久测试、artifact 与诊断仅作为历史工程和负向 development 证据保留。用户已选择 Sonnet / Multivariable Coherence Attention（MVCA）作为当前下一来源，并在第二十二轮进一步确认第 1.1.1 节 S2 精确 development-candidate 合同；这不把 Sonnet/MVCA 称为最终外生模块、最终 EL-AMD 或 M5 冻结结构。最终时间结构与正式 variant 仍只能在 M5 依据训练/验证证据冻结。

M4 继续保持 In Progress。第二十二轮已由用户一次性确认 Sonnet/MVCA 的 S2 保留范围、RevIN 后/MDM 前插入点、target_exogenous-only 任务语义、matched standard from-scratch 协议、全部数值配置、development 数据边界与停止线；精确合同见第 1.1.1 节。Sonnet S2 production capability、永久测试和非训练单批探针已经完成，ChatGPT implementation review 已 Passed，Stage B implementation 已由 `bd1e0ab45f7329d3eb8c24eed106de19e21d9884` 完成 Git closure。第二十三轮又完整执行 ETTm1/UrbanEV 16-run paired development：UrbanEV 主门禁与 ETTm1 安全门禁均通过，登记 `positive development signal` 与 `Sonnet S2 development adequacy gate = Passed`。Sonnet S2 因而只是当前 M4 leading development candidate，仍不是最终外生模块、最终 EL-AMD 或 M5 冻结结构；既有单 seed、固定 S2 与 development-only ETTm1 证据不能替代 M5 按现行正式合同的筛选；随机初始化稳定性仍未验证，原三 seed 一致性要求依现行政策暂缓。XLinear 仍未选择。P2生产实现、implementation review与Git closure已完成；原24-run development序列已完成，ETTm1两个安全gate Passed，UrbanEV完整性Passed但两个主效果gate Not passed，ChatGPT已接受P2 development adequacy=Not passed。本配置序列停止；有限1路/2路短测及后续1/2/4路、4路×2线程对照均已完成并获接受；合并12组48个有效任务、24,960步，计入中断组后实际26,000步。S4T4仅为当前UrbanEV h3/AMD-Concat负载的优先执行配置候选，不是全局或完整训练冻结。本轮效率探索停止，转为P2既有24-run曲线与16份C权重的只读机制分析；用户随后批准原有限validation激活/旁路提案，本轮8份C权重、504次batch前向已完成，parity/状态与数据隔离检查通过；固定子集显示平均增益与时间变化并存，旁路结果不替代独立训练比较，ChatGPT已接受§58结果；用户已确认“目标历史局部形状残差支路”（THLS）的§59结构/身份、工程验收、UrbanEV 8-run合同及独立160步N并发兼容范围。当前独立模块、A/N入口、前缀分派、严格恢复/汇总和18项永久测试已写入。用户另行明确批准4项真实资产方法在本次THLS验收中暂不执行；当前精确策略区分历史16项真实资产＋1项旧CPU-only依据与这4项当前批准，后者历史证据仍Missing/Not verified，旧recovery_status=incomplete保留。§60.7历史序列中，重建工具v2通过无模型自检后进入业务：新增18项7 passed、1 failure、10 unexecuted；关闭支路A与冻结AMD在CPU T512的输入梯度逐位相等断言失败，按停止线未执行继承314项及真实probe。THLS engineering gate=Not passed（整套验收未完成），不能登记implementation complete。核账发现调用别名导致漏记4次前向，原v2日志保留，实际调用由89次在线记录＋4次静态控制流核对登记为93次前向/API尝试、16次反向、0次Adam.step；用户随后批准有限定位；v2.1在本轮4次CPU前向/4次反向中实际核对计数及包装边界。当前A/冻结AMD的T512输入梯度最大绝对差6.558927697368118e+34；AMS/DDI输出处的反传梯度相等，DDI参数及其上游累计梯度不同，不能判为舍入误差。HEAD版增强/冻结AMD对照又触发非finite检查，按停止线没有生产/测试repair或最终续验；该组详细数值未在断言前落盘，未补造，诊断记录工具修正后仅做无模型检查。§§60.8–60.9的失败、缺失记录与累计102/24/0保持历史事实。§60.10用户明确批准开发分支common.py的限定兼容例外：ddi_cpu_gelu_cotangent_contiguous_v1，仅在DDI所属原生GELU的CPU反向前把cotangent同值连续化；未改前向数学、初始化、state keys、CUDA路径或环境。M0/不可变tag及其源码原样保留；此兼容处理不是新增论文模块，不重定义历史source。§60.10局部布局回归Passed，两条安全路径梯度逐位相等，解析参考最大差3.779108439621844e-11。最终序列在原关闭等价CPU T512的rev_norm.affine_weight处再次停止：预测/MoE、输入梯度及其余50/51参数键逐位相等，但该参数1/7元素最大差7.450580596923828e-09，全部有限，仍不满足原torch.equal。333 ID中1 passed、1 failure、331 unexecuted，skip/error/fixture-blocked为0；必需CUDA、继承314和真实probe未执行。当前反向参考AMD也使用修后的common.py；另以未修复冻结Git源码仅作前向参照并通过两项CPU子case，不冒称整套执行依赖未变。§60.10累计114/30/0及当时预算缺口保持历史事实。§§60.11–60.12的固定参考失败、weight舍入参考核对通过、CUDA bias原逐位失败及当时累计141/44/0均保留历史。§60.13已完成CUDA bias完整参考及仿射组条件性比较，关闭等价四CPU/CUDA子case满足各自要求；当轮333 ID为11 passed、1 error、321 unexecuted，停止于THLS入口缺失常量导入，累计253/70/0。§60.14已补齐main.py的CANONICAL_FEATURE_NAMES单行导入并完成静态检查，当时未获96→128扩额而未运行动态验收，保留该历史事实。最新§60.20用户明确批准新增合成累计上限824/193/49，携入621/153/33，临时fixture修复后的唯一封存验收序列已完整通过：GELU1＋THLS18全部Passed；继承314为293 passed＋21原精确策略skip。共333 ID=312 passed＋21 skipped，failure/error/blocked/unexecuted均0，不能称333项全部通过。CPU/A800 CUDA实际覆盖原必需case；原36 forward/4 backward/0 Adam真实UrbanEV单批probe完成，四horizon A/N的train/validation前缀、CPU/CUDA batch2及h3/h12 CUDA batch128检查通过，test读取越界/解析/构造/迭代/评价哨兵均0。全文件读取仅为既定字节指纹，实际观测解析限原3909时间点前缀；无历史checkpoint读取、完整评价或development产物发布。三个业务阶段非预期受禁访问均0。新增本轮179/40/16、累计800/193/49，剩24/0/0；继承992/298/148及真实36/4/0另计，历史失败成本保留。未新增生产/测试repair；旧CCE可移植性断言在原字节下Passed。仅原指定float32 RevIN仿射参数组保留对称1e-7/1e-6数值规则，其他严格断言不变；报告整理的双方None字段错误从完整原记录修正，未重算模型。THLS implementation complete、engineering/implementation review Passed，统一代码closure=f13dd26dfa72e140c8e4c05b146ea39d6643f889；UrbanEV已提交文档/训练来源为e93f008f9f82546e13bf4c7f2522b1728d81cbdf，24-file source=16343e9298a9c4a1eb477c061f7b58552ab04b0706f751b8b83e42749b703a7f。§61独立N160步兼容和训练前方案已获审；随后按用户明确授权执行A四H→N四H两波，8/8、80 run-epochs、594040有效Adam步骤、墙钟22573.999078273773秒。最新ChatGPT接受完整性Passed、UrbanEV五项gate Passed及严格限本合同的positive development signal：N/A主MSE macro−0.873577%、MAE−0.715574%，四H及全部leave-one-out改善；旧中断A-h3成本与审计脚本修正保留（M4 §62.1–62.4）。ETTm1最小接入incremental engineering及ChatGPT implementation review均Passed，统一closure/训练HEAD=667a1b82bdf799a10a6ce7d813b424c0f223a5cf，24-file source=4d707b1d878d3490a55243e060a3d43258c60a70414edf23d2ff3fc4acedbc9a。已批336/320/320兼容检查完成后采用A四H→N四H两波；8/8、80 run-epochs、84260 Adam步骤、实际墙钟3142.443908929825秒。ChatGPT本轮接受完整性与§62.7四项安全线全部Passed：主validation MSE macro +0.112646595%、development-test MSE −0.032258338%、MAE −0.160544776%，最差H720 test MSE +0.466123118%；两种macro和逐H原值见M4 §64.2，不能称所有H均提升。结合UrbanEV五项gate Passed，THLS单模块本轮开发验证收口，ETTm1仍是development-only test；旧source和审计Pending快照不追写。§66–67双数据集N/S/J比较已完成统一接入、工程/review/closure及兼容，训练来源为4abb099d69db04532f066986fde0c43aedf2465a、25-file source=6a11d88f6d22861e49db0122bf685b642b197af2796ab8de4b7a424b4548a97a。24run按E-S→U-S→E-N→U-N→E-J→U-J六波完成，240epochs/1017450 Adam，墙钟10小时59分43.71秒。§68本轮结果review Passed；UrbanEV J/S与J/N各5/5、ETTm1 J/S 4/4，J/N因H192 test MSE +1.542951806%超过1%而3/4；原18项总gate Not passed、科学序列停止。ETTm1两组validation MSE macro安全项分别−0.049560234%和−0.133132443%，均Passed，不因摘要只列test而省略。有限十二run曲线未发现具体训练/选择异常，不自动重训、改模型或准入。以下§65失败/修复为已被§67续验取代的历史记录，不是当前工程状态：用户当时明确确认§64唯一结构/独立身份、8 fresh runs/80 run-epochs、五项效果gate及三笔独立额度；§65四文件组合接入和八项新增验收已执行至6 passed、1 summary负例failure、1 unexecuted。source负例参数传递错误已最小修复并静态检查；累计123/45/24、剩37/19/8，不足以按原要求在修后版本完整复验，当时engineering Not passed/未完成、implementation review/closure Pending，真实20/8/0未执行。当时25-file source=75458a103145f60b98314bd206330e45442ce65043c3161362208cecb10207e8；原工具/skip/模型数学及数值边界不改，当轮320步兼容和八run未启动。当前已完成新24-run且总gate Not passed；S2 Passed/leading、THLS单模块已接受结果、P2原Not passed、M4 In Progress保持，正式结构/variant未冻结，不启动M5/M6/M7。

2026-09-07 用户已确认“改进 PMCR”方向，并在正式 MS 对齐后确认精确字段目标、历史输入、指标/汇总与正式身份合同；当前工作状态为 **MS精确任务合同 User confirmed，文档审核与Git closure已完成**，**P2工程 Conditional authorization granted**。第二十八轮已实现ETTm1/UrbanEV非Sonnet A/B最小MS接口，并取得永久测试及有限单批工程证据；A/B最小接口 ChatGPT implementation review=Passed，Git closure已由`e62e3ddbe8be96f99fb1d77f010de94dd7546094`完成，完整回归受访问边界限制的skip仍按M4 §51登记。第二十九轮已完成P2候选C生产实现及本轮授权范围的工程验收；合成fixture路径修复后，CPU/CUDA定向、完整受限回归及有限真实单批探针通过，engineering gate=Passed，ChatGPT final implementation review=Passed，P2 Git closure=Completed（2f0bd489b7ebd408fba359811fe580984895fe10，parent=e62e3ddbe8be96f99fb1d77f010de94dd7546094）。原失败记录及续验分别保留于M4 §52.1–52.5、§52.6–52.9，受限项不升级为Passed；工程review/closure与Stage 1授权见M4 §53，Stage 2原执行合同见M4 §54，已接受性能结果见M4 §55，并发收口见M4 §57、已接受机制诊断见§58，新支路已确认合同见§59，完整工程验收见§60.20，已接受UrbanEV结果及ETTm1合同见§62，本次明确批准与接入工程实测见§63。未用于下一轮ETTm1/UrbanEV两项development任务的正式元数据缺口不再阻塞P2工程，但仍阻塞对应正式任务；这是对旧M4 §49.7依赖的有限调整，不改变Not verified事实，详见M4 §50。不以PMCR v1先独立通过target_exogenous/UrbanEV adequacy gate或旧U1/U3独立16-run为前置；v1小幅validation收益与P1扩容无一致收益的历史证据保留，不外推为当前任务有效，也不改写为v1失败。同期三臂方向保持A=AMD-Concat、B=A+PMCR v1、C=A+P2：C vs B检验改进，C vs A检验AMD实际收益，B不是先通过的门禁。三臂关闭Sonnet、CCE及全部TEB；S2 Passed/leading结论与组合guard不变，不进入M5/M7。

P2精确数学、工程身份与初始化合同保持：沿用M4 §§47.2–47.4、§50.6，implementation_variant=el-amd-m4-pmcr-local-change-p2-v1，initialization_policy=matched_amd_pmcr_body_and_isolated_gate_v1，run seed=2024、body_init_seed=2024、gate_init_seed=2025；2025仅为隔离gate子流，不是第二个实验seed。文档closure、A/B最小接口review/closure及C生产实现review/closure均已完成；P2 production implementation complete、engineering gate=Passed、ChatGPT final implementation review=Passed，有限工程证据及skip仍按M4 §52.6–52.9原范围解释。ETTm1 Stage 1已完成12/12 runs、120 run-epochs、串行墙钟约2.194 h，完整性及C vs B/C vs A安全gate均Passed并获ChatGPT接受；未显示P2优于v1，相对AMD的test改善主要由H720带动，移除H720后test MSE macro约退化0.035685%，不外推为跨H一致收益。用户已确认的M4 §§47.6–47.8总24-run、10 epochs及原门槛不变；UrbanEV后半12/12 runs、120 run-epochs现已完成，串行launcher墙钟45795.64994764328 s（约12.721 h）。ChatGPT接受完整性Passed及C vs B、C vs A主效果gate均Not passed：validation MSE macro相对变化分别为-0.088164%和-0.466125%，均未达到≤-0.5%；MAE、4/4 H改善、逐H安全和全部leave-one-out条件通过。精确未舍入值、两种macro及证据见M4 §55；gate仍只用100×(mean(C_h)/mean(R_h)−1)，不以逐H相对变化均值或舍入更换裁决。结合ETTm1两个安全gate Passed，原24-run协议下P2 development adequacy=Not passed，不登记positive development signal；这不撤销工程Passed/Completed，也不外推所有PMCR/P2结构无效。原序列在此停止，不自动追加seed、epoch、调参或组合。已完成独立run并发短测：最终有效轮496步、S₂ median=1.7420710448402421，6组保存短轨迹逐位一致；准备占比较高，不能外推完整训练速度或逐位一致。较长训练段四配置对照现已完成，有限合并证据与排除跨时段R3的描述性敏感性检查均支持本负载优先S4T4，S4T2无稳定额外收益（§9.6.4、M4 §57）。P2曲线/CPU参数分析已完成，不能代替激活贡献证据；四horizon固定validation子集的原504次batch前向及全部上限现已由用户批准并执行，8份权重各读一次，0优化/反向步骤；normal与生产路径逐位一致，参数/buffer/mode/RNG保护及test隔离通过。已训练C在该子集上依赖P2，时间均值化的效果并非四H一致，不能据此重裁原adequacy；ChatGPT已接受本次结果（M4 §58）；新“目标历史局部形状残差支路”以原RevIN目标历史的有符号形状特征直接生成DDI后目标hidden修正，§59结构与工程身份已获用户确认；生产代码及18项永久测试已写入；4项缺历史依据的方法现有用户明确的本次限制批准，历史缺口不改为Recovered。当前策略及重建工具无模型自检通过，CPU f32/f64、A800 CUDA f32的部分模块数学/梯度/部署及单次RevIN路由已实测通过；§60.7历史新增验收在关闭A与冻结AMD的CPU T512输入梯度逐位相等断言处停止，7项通过、1项失败、10项未执行，继承314项和真实probe未启动。§60.8的4/4/0次CPU诊断及HEAD版第二组非finite缺失记录保留。§60.9定位证据已获接受；本轮按用户明确例外实施共同DDI CPU GELU同值cotangent连续化（ddi_cpu_gelu_cotangent_contiguous_v1），局部永久回归Passed。未修复冻结源码的前向参照在CPU T12/T512均逐位相等；修后AMD与关闭A的输入梯度也均逐位相等，反向两侧共同依赖已修复common.py。但CPU T512仍有rev_norm.affine_weight的1/7元素差7.450580596923828e-09，原整模型torch.equal未通过；无NaN/Inf，不因此宣布差异无害。§60.10的1＋18＋314序列1 passed、1 failure、331 unexecuted及累计114/30/0保持历史事实。§§60.11–60.12的参考政策修订、weight通过及bias旧逐位失败保留历史。§60.13的CUDA bias前置、限定float32仿射组对称1e-7/1e-6及关闭等价结果已获ChatGPT接受；当轮生产入口NameError和未完成的后续验收保留历史。§60.14单行导入修复及当时静态-only停止保持历史。最新§60.20用户明确批准新增合成累计上限824/193/49，携入621/153/33，临时fixture修复后的唯一封存验收序列已完整通过：GELU1＋THLS18全部Passed；继承314为293 passed＋21原精确策略skip。共333 ID=312 passed＋21 skipped，failure/error/blocked/unexecuted均0，不能称333项全部通过。CPU/A800 CUDA实际覆盖原必需case；原36 forward/4 backward/0 Adam真实UrbanEV单批probe完成，四horizon A/N的train/validation前缀、CPU/CUDA batch2及h3/h12 CUDA batch128检查通过，test读取越界/解析/构造/迭代/评价哨兵均0。全文件读取仅为既定字节指纹，实际观测解析限原3909时间点前缀；无历史checkpoint读取、完整评价或development产物发布。三个业务阶段非预期受禁访问均0。新增本轮179/40/16、累计800/193/49，剩24/0/0；继承992/298/148及真实36/4/0另计，历史失败成本保留。未新增生产/测试repair；旧CCE可移植性断言在原字节下Passed。仅原指定float32 RevIN仿射参数组保留对称1e-7/1e-6数值规则，其他严格断言不变；报告整理的双方None字段错误从完整原记录修正，未重算模型。THLS implementation complete、engineering/implementation review Passed，统一代码closure=f13dd26dfa72e140c8e4c05b146ea39d6643f889；UrbanEV已提交文档/训练来源为e93f008f9f82546e13bf4c7f2522b1728d81cbdf，24-file source=16343e9298a9c4a1eb477c061f7b58552ab04b0706f751b8b83e42749b703a7f。§61独立N160步兼容和训练前方案已获审；随后按用户明确授权执行A四H→N四H两波，8/8、80 run-epochs、594040有效Adam步骤、墙钟22573.999078273773秒。最新ChatGPT接受完整性Passed、UrbanEV五项gate Passed及严格限本合同的positive development signal：N/A主MSE macro−0.873577%、MAE−0.715574%，四H及全部leave-one-out改善；旧中断A-h3成本与审计脚本修正保留（M4 §62.1–62.4）。ETTm1最小接入incremental engineering及ChatGPT implementation review均Passed，统一closure/训练HEAD=667a1b82bdf799a10a6ce7d813b424c0f223a5cf，24-file source=4d707b1d878d3490a55243e060a3d43258c60a70414edf23d2ff3fc4acedbc9a。已批336/320/320兼容检查完成后采用A四H→N四H两波；8/8、80 run-epochs、84260 Adam步骤、实际墙钟3142.443908929825秒。ChatGPT本轮接受完整性与§62.7四项安全线全部Passed：主validation MSE macro +0.112646595%、development-test MSE −0.032258338%、MAE −0.160544776%，最差H720 test MSE +0.466123118%；两种macro和逐H原值见M4 §64.2，不能称所有H均提升。结合UrbanEV五项gate Passed，THLS单模块本轮开发验证收口，ETTm1仍是development-only test；旧source和审计Pending快照不追写。§66–67双数据集N/S/J比较已完成统一接入、工程/review/closure及兼容，训练来源为4abb099d69db04532f066986fde0c43aedf2465a、25-file source=6a11d88f6d22861e49db0122bf685b642b197af2796ab8de4b7a424b4548a97a。24run按E-S→U-S→E-N→U-N→E-J→U-J六波完成，240epochs/1017450 Adam，墙钟10小时59分43.71秒。§68本轮结果review Passed；UrbanEV J/S与J/N各5/5、ETTm1 J/S 4/4，J/N因H192 test MSE +1.542951806%超过1%而3/4；原18项总gate Not passed、科学序列停止。ETTm1两组validation MSE macro安全项分别−0.049560234%和−0.133132443%，均Passed，不因摘要只列test而省略。有限十二run曲线未发现具体训练/选择异常，不自动重训、改模型或准入。以下§65失败/修复为已被§67续验取代的历史记录，不是当前工程状态：用户当时明确确认§64唯一结构/独立身份、8 fresh runs/80 run-epochs、五项效果gate及三笔独立额度；§65四文件组合接入和八项新增验收已执行至6 passed、1 summary负例failure、1 unexecuted。source负例参数传递错误已最小修复并静态检查；累计123/45/24、剩37/19/8，不足以按原要求在修后版本完整复验，当时engineering Not passed/未完成、implementation review/closure Pending，真实20/8/0未执行。当时25-file source=75458a103145f60b98314bd206330e45442ce65043c3161362208cecb10207e8；原工具/skip/模型数学及数值边界不改，当轮320步兼容和八run未启动。当前已完成新24-run且总gate Not passed；S2 Passed/leading、THLS单模块已接受结果、P2原Not passed、M4 In Progress保持，正式结构/variant未冻结，不启动M5/M6/M7。

ETTm1 自 M4 第五轮起固定登记为 **development-only diagnostic benchmark**。M4 允许使用 ETTm1 的 train、validation 和 test 进行候选结构、容量与超参数探索；现有 production runner 可以继续按 `train -> validation -> validation 选择 best checkpoint -> test` 运行并生成完整 schema-v2 artifact，不要求为 ETTm1 实现 validation-only runner、独立 schema 或独立 summarizer。

ETTm1 test 已被纳入模型开发反馈，因此不得作为 M6 正式未见测试集结果，不得进入第三章正式性能主表，也不得用于最终无偏泛化主张。pre-M4 ETTm1 test 已查看并触发 M4 的事实继续保留，但不再被解释为“永久禁止参与后续 M4 开发决策”。论文可将 ETTm1 记录为开发集、诊断集或结构搜索数据集。

“测试集只在 M5 冻结后使用”的限制仅适用于当前正式评价数据集：UrbanEV、EPF-PJM、ETTh1、Weather、ECL、Exchange。这些数据集的结构和超参数选择在 M4/M5 仍只依据 train/validation，其 test 只在 M5 结构冻结后于 M6 使用。ETTm1 当前不属于 M6 正式主表；ETTh1 按本轮决定继续保留在六个正式数据集中，论文必须披露 ETTm1 曾用于 M4 development；本轮不替换数据源或删减任务。ETTm1 的 development-only 例外不得扩展到任何正式评价数据集。

正式政策 **formal seed list=[2024]** 继续适用于第三/四章正式比较、消融及对应预算；不追加seed、不择优，不改变其他模块已登记的初始化子流。正式结果报固定seed 2024、seed std=N/A，三seed一致性暂缓、稳定性Not evaluated；第三章效果评价范围及冻结前置依本次修订的§9.3/§9.5/§21，不保留旧多域单模块效果或新practical-effect作为冻结前置。MS精确合同见§5、§9及M4 §50，字段选择已User confirmed；Weather/ECL/Exchange/PJM的元数据/接口缺口仍按任务blocked，不因合同批准核销事实。

旧“平均退化不超过0.5%”及筛选前锁定新practical-effect的冻结条件已由本次§9.5/§21替代，历史gate不倒改，不据此把旧失败记Passed。第三章两个近期来源模块、明确修改并接受消融评价仍是用户创新组织策略，并非学校或导师外部硬性要求；实际有效性由M6证据决定，负向结果须收缩论断，不能以结构冻结宣称两个模块均有效或为凑数量新增实验。

# 1. 总体来源路线与冻结边界

## 1.1 第三章：当前冻结时间来源与历史候选

当前采用ModernTCN-U+V v10默认G5/R4（`moderntcn-uv-dev-v10`），真实执行及返回值见§8.0；原B_cfg、U/V公式、生产身份/权重/已完成指标和等价链不改。M7沿该time-only来源建立自己的空间候选身份，不能覆盖v10代码或权重，也不能用敏感性优胜点替换当前主模型。

### 1.1.H AMD/EL-AMD及早期时间候选历史（非当前time-only合同）

以下“冻结AMD/当前候选/最终由M5冻结”等均保留早期合同的原时点；EL-AMD不是当前ModernTCN-U+V v10的别名。其失败、来源与审核事实继续追溯，不授权重新开发或重跑。

冻结 AMD 主干：

```text
RevIN -> MDM -> DDI -> AMS -> Forecast
```

历史 Early CCE v1 路由（失败工程候选）：

```text
RevIN
  -> x_ch
  -> CCE? -> x_cce
  -> MDM -> u_mdm
  -> DDI -> v_ddi
  -> PMCR? -> v_local
  -> AMS(experts=v_local, selector=u_mdm)
  -> Forecast
```

对应历史插入路径为：

```text
RevIN -> CCE -> MDM -> DDI -> PMCR? -> AMS
```

历史 Late CCE 路由（失败工程候选）：

```text
RevIN -> MDM -> DDI -> PMCR? -> Late CCE -> AMS
```

Early CCE 与 Late CCE 均未通过 M4 development adequacy gate；上述路由只保留为历史实现和负向 development 证据，不构成现行锁定方案。Sonnet/MVCA 的 S2 development-candidate 精确合同现已锁定，XLinear 尚未被选择；production implementation gate、ChatGPT implementation review 与 Git closure 均已完成，第二十三轮 paired development 得到 positive development signal 且 S2 adequacy gate 已 Passed。该结论只使 S2 成为当前 M4 leading development candidate，不能称为最终结构。

M3 时点工程组合：

```text
EL-AMD：Exogenous-and-Local Enhanced AMD
工程 variant：el-amd-pmcr-teb-v1
```

EL-AMD 名称继续作为第三章增强时间模型的项目名称（模型族名称）；`el-amd-pmcr-teb-v1` 只标识 M3 已闭环、可追溯的 PMCR v1 + Global TEB v1 历史工程候选。`el-amd-m4-crosslinear-cce-v1` 与 `el-amd-m4-crosslinear-late-cce-v1` 只标识已经停止的 Early/Late CCE production/development 历史候选。最终内部结构和正式 implementation variant 只能在 M5 冻结。

第三章固定来源目标：

- **PMCR：Peak-preserving Modern Convolution Refinement**
  - 来源：ModernTCN，ICLR 2024 Spotlight；
  - 借鉴可重参数化大核/小核 depthwise temporal convolution、ConvFFN1 和残差结构；
  - 删除与 AMD-DDI 重复的 ConvFFN2 跨变量分支；
  - 改成只补偿局部时间细节的单块轻量旁路。

- **外生模块当前来源候选：Sonnet / MVCA**
  - 来源：Sonnet，AAAI 2026；当前重点组件为 Multivariable Coherence Attention；
  - 用户已明确完成来源选择，但该候选尚不是最终外生模块或最终 EL-AMD；
  - 第二十一轮只读审计建议已经用户审核；第二十二轮锁定 S2、插入点 A、target_exogenous only、matched standard from-scratch 及第 1.1.1 节全部数值、来源裁决、evaluation 与 artifact 合同；
  - production capability、ChatGPT implementation review 与 Git closure 已完成；ETTm1/UrbanEV 16-run paired development 已按锁定合同完成并通过双数据 gate，当前只登记 S2 为 M4 leading development candidate，尚无最终结构结论；
  - XLinear 尚未被选择，本轮不得同时启动；
  - TimeXer 与 CrossLinear 继续作为失败历史路线保留，不删除、不覆盖、不重新定义。

TimeXer-inspired TEB 与 CrossLinear-inspired CCE 的来源边界、实现和失败证据保留在第 7、7A、7B 节与 M4 milestone 中，仅作历史工程及负向 development 证据，不占用当前外生模块候选身份。其中历史 CCE 仅借鉴 CrossLinear（KDD 2025）的单层一维跨变量卷积嵌入，并分别形成 RevIN 后、MDM 前的 Early identity-residual delta 与 post-PMCR/pre-AMS 的 Late hidden-state adaptation；均不复制 CrossLinear 的第二套 normalization、patch embedding、positional embedding 或 forecasting head。

### 1.1.1 历史Sonnet S2 精确 development-candidate 合同

候选身份固定为：

```text
implementation_variant = el-amd-m4-sonnet-mvca-wavelet-residual-v1
control ablation_id = M4_SONNET_MVCA_CONTROL
candidate ablation_id = M4_SONNET_MVCA
architecture_identity = sonnet_inspired_joint_wavelet_mvca_target_residual_v1
input_identity = amd_revin_normalized_target_exogenous
insertion_identity = after_revin_before_mdm
development_protocol_id = m4_sonnet_mvca_from_scratch_pair_v1
```

唯一结构为 `S2 + 插入点 A + target_exogenous only + matched standard from-scratch`：

```text
AMD RevIN
-> Sonnet-inspired Joint Embedding
-> Learnable Wavelet
-> paper-defined MVCA
-> no-Koopman atom reconstruction
-> Linear(d,1) minimal readout
-> target-only gated residual
-> MDM -> DDI -> AMS
```

令 AMD RevIN 后 `z=[B,T,C]`。必须按 `X_aux=z[:,:,ordered_aux_idx]`、`y=z[:,:,target_idx:target_idx+1]` gather，原始来源顺序为 `[ordered_aux_idx...,target_idx]`，目标位于最后。固定 `d=64`、`K=8`、`alpha=0.5`；`alpha` 是非参数超参数。`E_aux=Linear(C_aux,32,bias=True)(X_aux)`，`E_target=Linear(1,32,bias=True)(y)`，latent 拼接严格采用论文顺序 `E=concat([E_aux,E_target],dim=-1)`，不得采用官方代码相反顺序。joint embedding 后不增加 normalization 或 dropout；不增加第二套 RevIN、InstanceNorm、BatchNorm 或 LayerNorm。

Learnable wavelet 的 `freq_params` 固定为 `[64,8,3]`、standard-normal 初始化且无约束。每次 forward 使用包含端点的 `torch.linspace(0,1,T)`；每个 atom 为：

```text
M_k(t) = exp(-w_alpha,k * t^2)
         * cos(w_beta,k * t + w_gamma,k * t^2)
P = E 与 atoms 逐元素相乘 = [B,8,T,64]
```

不得对 `w_alpha` 使用 `abs`、`softplus`、`clamp` 或正值约束；不得 padding、crop、求和为传统小波系数或压缩时间。

paper-defined MVCA 只接受 `[B,8,T,64]`。`Q/K/V=Linear(64,192,bias=True)` 后沿 latent `d` 维执行 `torch.fft.rfft`。每个 atom/时间位置按频率 bin 求均值得到：

```text
P_qk = Q_f * conj(K_f)
P_qq = Q_f * conj(Q_f)
P_kk = K_f * conj(K_f)
coherence = abs(mean(P_qk))^2 /
            (real(mean(P_qq))*real(mean(P_kk)) + 1e-6)
attention = Dropout(Softmax(coherence/sqrt(64), dim=time), p=0.1)
```

禁止 hard clamp，禁止官方代码实际形成的乘 `sqrt(K)`；权重按时间位置广播乘 `V`，不形成 `T×T` attention、不跨时间求和。随后保留 `weighted_v + Linear(64,64,bias=True)->GELU->Linear(64,64,bias=True)`，再用 `Linear(64,64,bias=True)` output projection，输出仍为 `[B,8,T,64]`。删除论文未定义且官方实现只产生 scalar trace 的 `var_attn`，不得用其他 variable-mixing 参数替代。

重构复用同一组 atoms：`r=sum_k(mvca_output_k*atom_k)=[B,T,64]`，不使用 Koopman。`delta=Linear(64,1,bias=True)(r)=[B,T,1]`，readout weight 为 Xavier uniform、bias 为 0。`gamma_sonnet` 是全样本/全时间共享的无约束 scalar `nn.Parameter`，初始化 `1e-3`；只写回 `y + gamma_sonnet*delta`，全部非目标通道必须 bitwise 不变。模块关闭时不实例化、不计算、不产生 `sonnet_mvca.*` state key，并相对冻结 AMD exact identity；模块开启是 `1e-3`-gated near identity，不要求 exact identity。不得把 gamma 或 readout/MVCA output projection 置零。

明确排除 Sonnet 自有 RevIN、Koopman operator、decoder/forecasting head、multiblock/downsampling wrapper、horizon-dependent head、新 exogenous context pooling/head、paper-only D.8 feature-head-split 插件、官方 `var_attn` 和 parallel_multivariate Sonnet 路径。官方仓库缺少独立 LICENSE/COPYING/NOTICE；本项目只依据论文公式与已审计行为独立实现，不复制其源文件。
来源身份同时固定为：论文 `Sonnet: Spectral Operator Neural Network for Multivariable Time Series Forecasting`，Yuxuan Shu / Vasileios Lampos，AAAI 2026，DOI `10.1609/aaai.v40i30.39736`，PDF SHA-256 `b076e6fed68448d3c3382c96f6f6985a988ea019ef3c470353780385c4011079`；官方仓库 `https://github.com/ClaudiaShu/Sonnet.git` @ `bf3d4801d34c5e7261718490f287c6fb15cadfdb`。核心 SHA-256 为 `Sonnet.py=be4fd33b9d1eb4a4f09be0a325a8aa87d5efd5d754e184606fc8a5808769b684`、`RevIN.py=0139409a58e57aca7c7e5423346db3f9224c6e871fecead418797ec4977e756b`、`lightning_module.py=f25e2e9ee1d12444eabf4ad6616c14f4f77c9bdad9a6886091193c6eca744d62`、`sonnet.yaml=329463667b7bb4aa80cf1a7761c3ac6adc7091c8a2cfda63545e69fd2f756346`、`setup.py=85a9f7773200d374a04ad42006a78efbf580c5680602367150b09ebd9979dcc7`；许可状态登记为 `license_text_missing_classifier_only`。


AMD 路由固定为：

```text
x -> AMD RevIN -> z -> Sonnet adapter? -> z_new
  -> transpose -> MDM(u_mdm) -> DDI(v_ddi) -> PMCR?(本候选固定 off)
  -> AMS(experts=v_local, selector=u_mdm)
  -> full-channel AMD RevIN denorm -> target selection
```

该 development variant 强制 PMCR、全部 TimeXer TEB、Early/Late CCE 关闭；不得实现 Sonnet+PMCR。`state_source=concat(v_final[:,target_idx,:],u_mdm[:,target_idx,:],deterministic_zero_placeholder)`，第三段继续是现有固定宽度、dtype/device 正确的零占位；不得创建 Sonnet `exo_context` 或修改 M7 StateAdapter。

任务只支持 `target_exogenous`，明确拒绝 `parallel_multivariate`。必须校验 `target_idx` 合法；`ordered_aux_idx` 非空、无 bool、无重复、不含目标且全部范围合法；feature schema、名称和顺序完全匹配。F0/空 aux 不支持。

control 与 candidate 使用相同主 seed，先以完全相同顺序构造公共 AMD 主干；candidate 分支在隔离 RNG 上下文中以 `module_init_seed=run seed` 初始化，并恢复全局 CPU/CUDA RNG，不改变 train DataLoader generator 初态。永久门禁必须证明公共 AMD parameter/persistent buffer、全局 CPU/CUDA RNG、train generator state 与首个 train batch逐元素一致。control 与 candidate 均为 standard from-scratch、全部自身参数可训练、fresh Adam；source checkpoint 为 null，不使用 importer、warm-start 或 frozen adapter。非零 gamma/readout/output projection 用来保证非退化 batch 首次 backward 中 joint embedding、wavelet、Q/K/V、residual MLP、output projection、readout 与 gamma 均可获得 finite nonzero 任务梯度；负例必须证明 gamma=0 或 zero readout 会切断上游。

development 协议固定如下；第二十三轮已经从 Stage B clean closure commit 按此合同顺序完成全部 16 个 10-epoch paired runs：

| 数据 | 固定合同 |
|---|---|
| ETTm1 | `target_exogenous`；OT；target 6；aux `[0,1,2,3,4,5]`；T=512；H=`[96,192,336,720]`；seed 2024；10 epochs；batch 32；Adam lr `3e-5`、weight decay `1e-7`；PMCR/旧外生模块 off；允许 train/validation/development test，不能进入 M6 正式主表 |
| UrbanEV | F4；fold 6；history 12；label horizons `[3,6,9,12]`；volume；target 0；aux `[1,...,10]`；seed 2024；10 epochs；batch 128；Adam lr `3e-5`、weight decay `1e-7`；PMCR/旧外生模块 off；仅 train+validation |

UrbanEV 的 `train_validation_only` 必须在数据构造层隔离：不创建 test Dataset/DataLoader，不遍历 test，不预测或输出 test metrics，不伪造 test 字段，也不把 validation 写入 test。完整数据文件只可参与 byte-level fingerprint。必须复用 M1 fold/split/train-only scaler。其主门禁为 validation MSE macro 小于 control、validation MAE macro 不高于 control、至少 3/4 horizon validation MSE 改善、改善不由单一 horizon 驱动且是 full-precision 非舍入差。ETTm1 安全门禁为 validation MSE macro 退化不超过 0.5%、development test MSE/MAE macro 各退化不超过 0.5%、任一 horizon development test MSE 退化不超过 1.0%。只有 UrbanEV 主门禁与 ETTm1 安全门禁同时通过，才是 positive development signal；任一失败即按预登记停止，禁止自动调 d/K/alpha/gamma/dropout/epsilon/预算/batch 或转向其他阶段。

第二十三轮实际结果从 clean implementation commit `bd1e0ab45f7329d3eb8c24eed106de19e21d9884` 启动，8 个 ETTm1 与 8 个 UrbanEV artifact 均完成 10 epochs 并通过 schema-v2、13/13 checksum、Python verifier、系统 `sha256sum -c`、identity、finite 与无 staging 检查。full-precision macro 证据为：

| development gate | control | candidate | relative change of macro means | 结论 |
|---|---:|---:|---:|---|
| UrbanEV validation MSE | 0.487974883666633 | 0.446404234951513 | -8.519014% | 4/4 horizon 改善，主门禁通过 |
| UrbanEV validation MAE | 0.465939237469093 | 0.438367005436726 | -5.917560% | 不退化，主门禁通过 |
| ETTm1 validation MSE | 0.079599271299896 | 0.079622306340827 | +0.028939% | 低于 +0.5% 安全上限 |
| ETTm1 development-test MSE | 0.048442540257879 | 0.047921259864012 | -1.076080% | 改善 |
| ETTm1 development-test MAE | 0.165082955197693 | 0.163868899651695 | -0.735422% | 改善；最大单 horizon test MSE 退化仅 h192 +0.083839% |

因此登记 `positive development signal` 与 `Sonnet S2 development adequacy gate = Passed`。该裁决只覆盖已锁定的 S2、两个 development 数据协议、seed 2024 与 10-epoch 预算；ETTm1 test 是 candidate-development feedback，不能进入 M6 正式主表。它不证明所有 Sonnet 结构有效，也不构成因果归因、M5 冻结、最终外生模块或最终 EL-AMD 结论。Sonnet S2 仅成为当前 M4 leading development candidate；M4 保持 In Progress，下一结构未选择。


第二十三轮实际 artifact root 为 `artifacts/m4-development/ettm1-stage-i-sonnet-mvca-v1` 与 `artifacts/m4-development/urbanev-stage-i-sonnet-mvca-v1`。两者沿用 schema-v2 的 13-file payload、checksums、hidden staging 与 atomic publication，并显式记录 `evaluation_policy=train_validation_test|train_validation_only`、`artifact_purpose=m4_development_candidate`。`train_validation_only` 的 `metrics.json` 不得含 `test` key，manifest 不得含 `test_mse`、`test_mae` 或其他 test result 字段，但必须固定 `test_access_policy=forbidden`；RuntimeData 不得持有可遍历 test loader；summarizer 使用独立 validation-only 分支并拒绝混合 evaluation policy。不得降低既有 test-inclusive schema-v2 合同。

上述全部结构、source paper/repo/commit/PDF/core SHA、license-text-missing、retained/deleted components、raw/latent order、d/K/alpha/epsilon/dropout/gamma、FFT/denominator/scale/softmax/var_attn/reconstruction/readout/init policy、task/schema/order、evaluation policy 与 module-init-seed policy必须进入 resolved config、scientific/comparison hash、checkpoint、manifest、resume preflight 和 summarizer。resume 只允许同一 Sonnet variant/ablation/task/schema/order/T/d/K/alpha/policy/evaluation/scientific config 的 `strict=True` restore；跨 TimeXer/CrossLinear/XLinear、control/candidate、target/parallel、schema/order或结构不匹配、partial `sonnet_mvca.*`、key/shape/dtype 不匹配均须在写参前原子拒绝。

## 1.2 第四章：完整v10上的获批空间扩展（现行）

时间基础保持完整ModernTCN-U+V v10及G5/R4、原head/U/RevIN，fresh联合训练。v1–v3历史最终H融合、v4/v5历史预测端融合分别按§4.2及§11.0–11.4保留；不倒改216项或各版producer。v5结果诊断已接受、文档closure为`ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`，不代表PEMS效果达标。

当前revision为`ch4_v10_bd_slotroute_v9`，合同见§11.8。slotroute-v9在v8 full的B内加入逐历史位置来源选择A和路由内中心化时间交互T。完整H读取、历史日历、D与block后target融合沿用v8 full。 上一版为`ch4_v10_bd_calread_v8`，规格§11.7。B/D统一读完整原时间block输出的target H，并新增消费既有历史TOD/DOW；所有角在block后注入target一次，时间x/C、U/V/native head/RevIN和旧版本叶子保持。22fresh（full12、no_calendar5、stem_read5）＋5项v7 late双关闭缓存；只关闭新增日历不等于删除Urban原有日历。v7实现与生产、完成后诊断已接受；v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。

# 2. 第三章来源与未采用历史规划的边界

第三章当前采用来源从[七实验索引](CH3_Experiments_and_Data_Index.md)及其封存ledger查询，真实producer/引用链不改。完整v10已确定为第四章时间基础；本轮具体初始化、表示和接线按§10–16执行。§23的旧空间文献仅供历史追溯，不代表新增空间候选池、指定baseline、必须复现或当前贡献表述。

原来源角色表及未来贡献示例已从现行设计撤下；原文可查本轮证据`before/AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md`对应§2，以及上一包before/patch和Git历史。不得按旧文献表恢复已排除的路线，第四章选型遵循§1.2。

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

后续开发分支固定：

```text
AMD-paper-repro-custom-modules-v1
```

## 3.2 M0-A：只读审计

M0 唯一阶段报告：

```text
docs/milestones/M0_baseline_freeze_and_equivalence.md
```

机器生成的 patch、清单和原始证据统一放在：

```text
docs/evidence/M0/
```

至少记录：

- 相对 `upstream/main` 的累计行为差异，而不是只看最后一个 commit；
- norm、layernorm、weight decay、DDI 输入路径、best checkpoint、验证加载、布尔参数和 Solar header 修复；
- 已成功复现的数据集、命令、seed、指标和日志位置；
- `seq_len=12` 下 DDI 的 `patch={3,4,6,12}` 实际行为；
- checkpoint、数据、环境和源码 SHA-256；
- tag 的本地与远端指向；
- 当前 worktree 中 tracked/untracked 文件及其处理方式。

禁止使用：

```text
git clean -fd
git reset --hard
删除唯一论文或数据文件
用 stash 伪装干净状态
```

## 3.3 M0-B：pass-through 增强入口

只新建最小 `models/tsAMD_enhanced.py` 和对应测试；M0-B 不实现 PMCR、TEB、UrbanEV DataLoader、`H_time` 或随机 `StateProjection`，也不进入 M1。

增强入口必须逐句保持 baseline tag 上 `models/tsAMD.py` 的真实主路径：

```python
u_mdm = MDM(x_ch)
v = u_mdm
for block in DDI_blocks:
    v = block(v)
pred_all_norm, moe_loss = AMS(v, u_mdm)
```

M0-B 只增加 `return_state_source`。默认关闭时返回值仍为 `(pred, moe_loss)`；开启时额外返回确定性的 `state_source`，但预测与 MoE loss 必须完全不变：

```python
exo_context = v.new_zeros((v.shape[0], teb_context_dim))
state_source = torch.cat(
    (v[:, target_idx, :], u_mdm[:, target_idx, :], exo_context),
    dim=-1,
)
```

`target_idx` 必须是经过范围校验的单一目标通道索引，`teb_context_dim` 必须是固定正整数。形状合同为：

```text
state_source: [B, 2 * seq_len + teb_context_dim]
```

等价测试必须让 base/enhanced 使用相同权重与输入并同时处于 eval 模式；分别执行前恢复相同 CPU RNG 状态和所有可用 CUDA RNG 状态。`return_state_source=False` 与 `True` 两条路径的预测、MoE loss 相对 baseline 最大绝对误差都必须小于 `1e-6`。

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

所有未来正式 run 必须原生保存：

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

§4.1保留第三章原执行接口和历史合同，不是第四章DataLoader要求。第四章各版本已批准的输入组织与接线按§4.2、§11及§13执行；当前v9接口见§11.8，v8已执行接口见§11.7，v7及旧版本保留各自已执行合同。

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

**v9接口**　slotroute-v9在v8 full的B内加入逐历史位置来源选择A和路由内中心化时间交互T。完整H读取、历史日历、D与block后target融合沿用v8 full。四角的完整时间block、head/U、denorm均按原路径调用一次。

## 4.3 定向验收边界

v9核查来源与路由时间算子的独立FP32前向/VJP、遮罩与退化、非零Wo时初值精确恢复v8、双关闭四步优化exact及九组合成监督。

验收随已批准的版本接口适配：v1–v3检查spatial_disabled及实际执行空间但Delta_H=0的特征层路径；v4/v5检查spatial_disabled及Delta_q=0的预测端路径、最终H不回写和仅目标预测加法。检查冻结SHA/import绑定、P1/P12/P24适用形状、一次head/U/norm/denorm、target索引、各版非target保护、稀疏对dense、偏移与缺失/self、节点置换、实际梯度路径、baseline字段/输出/缺失及日历、统一协议、strict-best、OneCycle/optimizer/RNG恢复和一次test状态机。各版既有专门exact断言保持，普通浮点按适用政策，不删断言、增加skip或放宽容差。v6既有验收针对stem接口、调用次数、train/eval与BN、Wo零/disabled exact、因子化对显式alpha×beta前向/VJP、有限guard、节点身份/跨batch、梯度及三个消融；不把dense参考写成softmax(QK^T)。v7新增内容条件前向/VJP、Wc零数学退化、no_context原路径exact及短Adam/OneCycle缓存准入、22fresh＋5cached组序验收；full的新张量组织按原普通FP32政策，不替代缓存exact。v8检查三域共同初始化/RNG/注册量、双关闭非零Wo输出/公共梯度/clip/四步Adam-OneCycle exact、同读取源零日历投影exact、B/D独立日历公式与梯度、全部24/288合法槽及非法拒绝、H/stem读取和调用次数、mask/身份/批次边界与22fresh＋5cached九组监督。旧版本验收只复用适用证据，不因文档修正重跑；有限CPU检查不等于GPU容量、训练或效果复现。

# 5. 第三章任务模式、输入变量与目标输出合同

以下为第三章已执行协议及其历史调整，原数据、结果和访问边界不变。继承完整v10基础不使其中全部参数、目标、训练选点与test政策自动成为第四章协议；本轮已批准细节见§1.2及§10–16。

## 5.1 第三章统一 MS 精确合同与历史兼容边界（User confirmed）

第三章六个正式数据集统一采用“多变量历史输入、单个指定目标输出”的target_exogenous / MS精确任务合同，已由用户确认，本轮文档待ChatGPT审核/closure；最新确认见§9.1与M4 §50。MS不是S-to-S、target-only input，也不表示pred_len=1。除明确的target-only输入消融外，保留各数据集全部既定历史变量、fold与horizon；字段确认不等于未完成正式接口已经可用。

~~~text
task_mode = target_exogenous
feature_type = MS
input = [B,T,C]                  # 一个指定目标历史 + ordered aux 历史
target_indices = [target_idx]
prediction = [B,H,1]             # 指定目标的完整 H 步；UrbanEV 的 H_out=1 另见 §5.4
~~~

固定目标（去掉时间列后的0-based feature index）为：UrbanEV volume/0；EPF-PJM业务名price ↔ 原CSV字段OT/2；ETTh1 OT/6；Weather T (degC)/1；ECL OT/320；Exchange OT/7。六项字段选择均为User confirmed，绑定M4 §49.3的数据版本/SHA、名称、索引及输入顺序，不改写CSV、不按模型表现重新筛选。数据准入按用户本次确认的M5 §16收口，替代M4 §50.2在这些事实上的旧复合mandatory：版本/字段/端点是硬约束，已接受来源依据和解释范围单列，未知业务解释不能写成Passed。Weather作者分发文件已有重复时间，仅该域允许非唯一但非递减时间，按原记录T/H建窗，逆序拒绝；原行、原序、原值及36887/42157/52696端点不变，禁止删除/去重/排序/插值/补时间/重采样，不声称每步严格10分钟或重复记录是新样本扩增。ECL 321列/OT320与Exchange 8列/OT7的作者benchmark文本身份已证，原split及train-only scaler不变；ECL原转换全链条/客户业务身份/物理单位恢复、Exchange币种/基准币/报价方向未知改为必须披露的解释限制，不要求客户实名，不推导物理用电误差或交易收益。两域只报告既定train-standardized指标。PJM使用TimeXer@76011909357972bd55a27adba2e1be994d81b327的已核验A类CSV，不换Zenodo文件；n=52416，端点36691/41933/52416。价格及系统/COMED负荷forecast角色沿TimeXer/原EPF；原EPF §4.1的d−1可得性是documented source assumption，非record-level vintage audit Passed。逐记录发行审计、TimeXer到原EPF完整转换重建及两forecast未明物理单位保留为限制，不再作为当前运行前置，不声称没有潜在源数据风险。仍仅输入既定历史窗口，不增加未来forecast；全部test隔离、版本/字段顺序/切分/目标/scaler硬约束保持。

原“ETTh1/Weather/ECL/Exchange 采用标准 M-to-M，输出全部变量”的正式矩阵，被本轮 MS 调整方向替代。parallel_multivariate 的既有实现、永久测试、checkpoint 与历史指标保留兼容和证据身份；它不再是当前第三章正式任务规划。第 7 节的 parallel-TEB 仅属失败历史工程合同，不因为保留兼容代码而成为未来正式结构。

原§5.1末段关于第四章节点、数据域、输出与辅助接口的未来预设已撤下；原文在本轮before/canonical可追溯，不是当前矩阵或候选资格。第四章任务与接口均未确定。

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

正式训练合同（2026-09-19 User confirmed，M5 §17及§18取代此前所有baseline必须使用AMD数据集batch/LR的条款）：下表batch/eval batch/LR严格适用于A/J及既定N/S；epochs和early-stop仍适用于全部模型。DLinear、PatchTST、iTransformer、TimeMixer、ModernTCN、TimeXer仅允许经来源核定的batch/eval batch/LR覆盖，唯一映射为configs/ch3_formal_profiles.json的baseline_training_overrides，按共同项→dataset→外部覆盖解析；不得覆盖T、epochs、patience、scheduler、结构等其他项。论文初始LR作为项目固定LR，eval batch默认等于train batch，不线性缩放LR。§18已由用户明确选择本模型锁定官方脚本补值，57个来源待决run已清零；iTransformer/ECL采用脚本B16而非论文通用B32的差异明确保留。没有对应论文的迁移域维持既定项目值。新增未裁决来源仍Blocked，不能将缺省值冒称来源已核实。当前495任务范围沿M5 §13，无F0/TargetOnly；A/J输入消融与N/S匹配政策不变。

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

正式任务合同名确认 **ch3-ms-specified-target-full-horizon-v1**；本轮只锁定文档语义，不注册生产入口或宣称正式管线可用。未来formal purpose与M4 development purpose分开，按M4 §49.6绑定数据版本/SHA、task/目标字段/原始身份/索引、输入顺序/重排与ordered aux、split/scaler、T/H及标签位置、loss/metric scope、metric space/macro、test policy、formal seed list、模型/模块初始化及训练身份。配置、科学/比较hash、checkpoint、manifest、resume和summarizer须一致；跨task、target、metric scope、purpose、schema等不一致时，在权重反序列化/写参前拒绝恢复，同shape不等于同协议。历史U/M、M-to-M、S2、v1身份及hash不重定义，旧checkpoint/指标不改名复用为新MS结果。

# 6. 历史PMCR：ModernTCN-inspired 局部细化模块

本节保留早期AMD/PMCR路线的实现与来源合同，不是当前v10时间模型的结构定义，也不授权M7恢复该候选；当前time-only见§1.1/§8.0。历史数学、开关、测试及失败结论不改。

## 6.1 插入位置

```text
RevIN -> MDM -> DDI -> PMCR -> TEB -> AMS -> Forecast
```

M2 工程实现阶段尚未实现 TEB，因此该阶段的历史真实路径为：

```text
RevIN -> MDM -> DDI -> PMCR -> AMS -> Forecast
```

其中 `AMS` experts 使用 PMCR 后的 `v`，selector 始终使用原始 `u_mdm`；禁止让 DDI 重新接回 `x_ch`，也禁止把 PMCR 后的 `v` 送入 selector。

## 6.2 精确张量合同

```text
H [B,C,T]
H_bc = reshape(H, [B*C,1,T])
U = Conv1d(1,d,kernel_size=1)(H_bc)       # [B*C,d,T]
V = ReparamLargeKernelDWConv(U)           # groups=d，[B*C,d,T]
V = FeatureWiseLayerNorm(V)               # [B*C,d,T]
V = ConvFFN1(V)                           # [B*C,d,T]
delta_bc = Conv1d(d,1,kernel_size=1)(V)   # [B*C,1,T]
delta = reshape(delta_bc, [B,C,T])
H_out = H + gamma_pmcr * delta
```

公开分析接口固定为：

```python
delta = pmcr.compute_delta(H)  # 未乘 gamma_pmcr
H_out = pmcr(H)                # H + gamma_pmcr * delta
```

`B*C` 仅用于将每个变量视作独立样本，所有变量共享同一套 PMCR 参数；PMCR 内不得发生跨变量数据混合。保留 variable-independent temporal processing、large/small temporal depthwise convolution、结构重参数化、ConvFFN1 和外层 residual；删除 patchify stem、多 stage backbone、ConvFFN2、完整 ModernTCN 预测头及其他重复的跨变量建模。

## 6.3 归一化与 ConvFFN1

归一化固定为 feature-wise LayerNorm：

```text
[B*C,d,T]
 -> transpose [B*C,T,d]
 -> LayerNorm(d, eps=1e-5)
 -> transpose [B*C,d,T]
```

禁止 BatchNorm、跨 batch 统计以及分支内独立 GroupNorm/LayerNorm。large/small 两个纯线性卷积分支先求和，再经过一个公共 feature-wise LayerNorm：

```text
large DWConv ----\
                  + -> feature-wise LayerNorm -> ConvFFN1
small DWConv ----/
```

公共 LayerNorm 不参与卷积核融合，部署形态中继续保留。

ConvFFN1 固定为：

```text
Conv1d(d,2d,kernel_size=1,bias=True)
 -> GELU
 -> Dropout(0.1)
 -> Conv1d(2d,d,kernel_size=1,bias=True)
 -> Dropout(0.1)
```

固定 expansion ratio 为 2；ConvFFN1 内部不增加 residual，PMCR 只保留外层 `H_out = H + gamma_pmcr * delta`。

## 6.4 gamma 与初始化

`gamma_pmcr` 固定为所有变量共享的可学习全局标量 `nn.Parameter`，初始化为 `1e-3`，不施加 sigmoid、softplus 或非负约束。禁止固定常数、每变量 gamma、每特征 gamma 和零初始化。

初始化固定为：

```text
input/output 1x1 projection：Xavier uniform，bias=0
ConvFFN1 两个 1x1 projection：Xavier uniform，bias=0
large/small DWConv：Kaiming fan-in、linear；各分支权重乘 1/sqrt(2)，bias=0
LayerNorm：weight=1，bias=0
gamma_pmcr：1e-3
```

禁止 output projection 零初始化，以保证首次反向传播时 PMCR 内部参数可获得非零梯度。

## 6.5 kernel、padding 与重参数化

固定：

```text
stride = 1
dilation = 1
padding_mode = zeros
padding = kernel_size // 2
k_small > 0，k_large > 0
k_small、k_large 均为奇数
k_large > k_small
```

在 `AMDEnhanced` 集成时要求 `k_large <= seq_len`。独立 `ReparamLargeKernelDWConv` 不绑定固定 T，但必须保持 same padding 和时间长度不变。短/长序列参数只作为显式配置建议，不得依据 dataset 名称或 `seq_len` 自动选择：

| 数据类型 | k_small | k_large | d |
|---|---:|---:|---:|
| UrbanEV/CHARGED，T=12 | 3 | 7 | 4 或 8 |
| 标准长序列，L>=96 | 5 | 31 | 8 或 16 |

固定提供：

```python
get_equivalent_kernel_bias()
switch_to_deploy()
to_deploy()
```

语义固定为：

- `get_equivalent_kernel_bias()` 只计算，不修改模块；
- `switch_to_deploy()` 显式、原地、幂等，不在普通 `forward()` 中自动执行；
- `to_deploy()` 深拷贝当前模块，对副本执行 `eval()` 和 `switch_to_deploy()`，不修改原训练模块；
- small kernel 居中补零后融合：`K_eq = K_large + center_pad(K_small)`，`b_eq = b_large + b_small`；
- 部署后只合并 large/small temporal DWConv；公共 LayerNorm、ConvFFN1、输入/输出投影和外层 residual 均保留。

## 6.6 开关、配置与 checkpoint

```text
use_pmcr=False：
  self.pmcr = None
  不产生 pmcr.* state_dict key
  直接旁路
  冻结 AMD checkpoint 继续 strict=True 加载

use_pmcr=True：
  显式提供 hidden_dim、kernel_small、kernel_large
  实例化完整 PMCR
  完整 PMCR checkpoint 使用 strict=True 恢复
  从冻结 AMD 初始化时使用专用 allowlist importer
```

专用 importer 只允许：

```text
missing keys == 当前模型全部 pmcr.* keys
unexpected keys == 空集
```

校验必须在修改参数前完成；禁止把全局静默 `strict=False` 作为兼容方案。`use_pmcr`、hidden dim、两个 kernel、dropout、gamma init 及 deploy 形态均进入可追溯配置/checkpoint 元数据；M3 工程 runner 通过 `el-amd-pmcr-teb-v1` 和显式消融开关统一接入 PMCR/TEB。该 variant 只记录 M3 时点工程候选，最终正式 variant 由 M5 冻结。

## 6.7 必做测试

- shape 与 dtype/device；
- `use_pmcr=False` 严格 pass-through；
- 参数和输入梯度非零；
- 修改输入某一变量时，其他变量的 PMCR `delta` 不应变化，验证无跨变量混合；
- 训练态双分支与导出后重参数化卷积数值等价；
- `T=12` 下 kernel/padding 不改变长度。

# 7. 历史TEB：TimeXer-inspired 目标—外生桥接

本节及7A/7B保留早期TEB/CCE实现、接口、来源和负向证据；其中“当前”均指对应历史轮次，不是当前ModernTCN-U+V v10或新M7的状态接口。

当前正式 v1 定义为 **Global Target-Conditioned Residual TEB（全局目标条件残差桥接）**。它是在 AMD 隐表示上的轻量 Target–Exogenous Bridge，不是完整 TimeXer、缩小版 TimeXer Transformer 或第二套时间预测主干。

## 7.1 单目标模式

DDI+PMCR 输出：

```text
H [B,C,T]
H_y = H[:,target_idx,:]
```

目标 Query：

```text
q = LayerNorm_q(Linear_q(T -> d)(H_y)).unsqueeze(1)
# [B,1,d]
```

外生输入固定为 RevIN 后的历史 `normalized_input=x_norm [B,T,C]`，所有辅助变量共享同一个 projector：

```text
X_aux = normalized_input[:,:,aux_idx].transpose(1,2)
# [B,m,T]

E_aux = LayerNorm_exo(Linear_exo(T -> d)(X_aux))
# [B,m,d]
```

Cross-attention：

```text
c_exo = MHA(query=q,key=E_aux,value=E_aux)
# [B,1,d]

delta_y = Linear_out(d -> T)(c_exo.squeeze(1))
# [B,T]

H_y_new = H_y + gamma_teb * delta_y
exo_context = c_exo.squeeze(1)
# [B,d]
```

只替换 `target_idx` 通道，其他通道必须逐元素保持原值。`d = teb_context_dim`，不设置 `teb_hidden_dim`。

推荐：

```text
teb_context_dim=32
teb_heads=4
teb_dropout=0.1
teb_gamma_init=1e-3
```

`Linear_out(d -> T)` 使 TEB checkpoint 与 `seq_len` 绑定；runner/resume 必须把 `seq_len` 作为严格科学配置，不支持跨 `seq_len` 静默加载。第一版不改变 AMS selector 使用的原始 `u_mdm`，只改变 AMS experts 的输入。

`gamma_teb` 是所有变量共享、无约束、可学习的全局 scalar `nn.Parameter`，初始化 `1e-3`。禁止固定常数、零初始化、sigmoid/softplus 约束、每变量或每时间位置 gamma。零初始化会使受门控的 TEB 内部参数第一次反向传播梯度为零；`1e-3` 保持小扰动且梯度非零。

## 7.2 TEB 关闭合同

```text
use_teb=False：
    self.teb = None
    不产生 teb.* state_dict key
    v 保持逐元素不变
    exo_context = v.new_zeros([B,teb_context_dim])
```

不得返回 `None`，不得改变 StateAdapter 输入维度。空输入合同固定为：

```text
use_teb=False + aux_idx=[]：合法严格旁路
target_exogenous + use_teb=True + aux_idx=[]：明确报错
parallel_multivariate + use_teb=True + C=1：明确报错
parallel_multivariate + use_teb=False + C=1：合法旁路
```

单目标空辅助固定报错为 `TEB requires at least one auxiliary variable.`；parallel `C=1` 固定报错为 `Parallel TEB requires at least two variables.`。不得将空 Key/Value 送入 MHA、产生全 `-inf` attention 行、在 `C=1` 时取消 mask，或以 zero context 冒充 TEB enabled。

`target_exogenous` 的 `aux_idx` 必须显式、有序并规范化为 `tuple[int,...]`，保持调用方顺序，拒绝 bool、重复、越界和 `target_idx`。Scientific config 同时保存 feature/target/aux 名称与索引及 schema fingerprint。`parallel_multivariate` 固定 `parallel_aux_policy=all_other_variables`，非空手工 `aux_idx` 必须拒绝。

## 7.3 M-to-M 并行模式

用于 ETTh1/Weather/ECL/Exchange，一次向量化执行：

```text
Q = LayerNorm_q(Linear_q(T -> d)(hidden))
# [B,C,d]

E = LayerNorm_exo(Linear_exo(T -> d)(normalized_input.transpose(1,2)))
# [B,C,d]

diagonal_mask [C,C]
diagonal_mask[i,i] = True
diagonal_mask[i,j] = False, i != j

context_all = MHA(query=Q,key=E,value=E,attn_mask=diagonal_mask)
# [B,C,d]

delta_all = Linear_out(d -> T)(context_all)
hidden_out = hidden + gamma_teb * delta_all
# [B,C,T]

exo_context = context_all[:,target_idx,:]
# [B,d]
```

Mask 中 `True` 表示禁止。禁止 Python 循环逐变量运行完整 AMD；所有变量均参与更新和预测。`context_all [B,C,d]` 只在 parallel 内部更新全部变量；普通 `exo_context [B,d]` 只用于固定 `state_source`。`target_idx` 在 parallel 中只作为状态和可选分析锚点，不限制全部变量预测。

## 7.4 模块边界、checkpoint 与 runner

模块固定包含：

```text
Linear_q(T,d,bias=True) -> LayerNorm(d,eps=1e-5)
共享 Linear_exo(T,d,bias=True) -> LayerNorm(d,eps=1e-5)
MultiheadAttention(d,heads,dropout=teb_dropout,bias=True,batch_first=True)
Linear_out(d,T,bias=True)
scalar gamma_teb
```

除 gamma 外使用 PyTorch 默认初始化。第一版不加入 mean pooling、variable identity embedding、q residual、attention 后 FFN、额外 output dropout、endogenous/exogenous self-attention、多层 Transformer、TimeXer prediction head 或未来真实外生变量。唯一写回 AMD 隐表示的 residual 是 `H_new = H + gamma_teb * delta`。

checkpoint 使用显式 source-kind 精确 allowlist，并在修改参数前校验完整 key 集与 tensor shape：

```text
baseline  -> 允许目标模型全部 pmcr.* / teb.* 缺失
pmcr_only -> 只允许目标模型全部 teb.* 缺失
teb_only  -> 只允许目标模型全部 pmcr.* 缺失
unexpected keys 必须为空；部分 enhancement key 不得接受
完整同结构 `el-amd-pmcr-teb-v1` checkpoint/resume 使用普通 `load_state_dict(strict=True)`
```

禁止全局静默 `strict=False`。M3 已闭环工程 variant 为 `el-amd-pmcr-teb-v1`，并使用显式 `ablation_id` 表达其 v1 消融；它不是 M5 冻结后的正式 variant。M4 若实现任何结构变化，必须使用新的候选 variant，不得覆盖、复用或重新定义 `el-amd-pmcr-teb-v1`。最终正式 implementation variant 由 M5 冻结。runner 必须显式保存任务模式、目标/辅助名称与索引、schema fingerprint、PMCR/TEB 参数及 policy；M3 v1 路径中 `target_idx` 是唯一目标索引来源，`target_slice=None`，并遵循第 3.4 节 artifact/checksum/resume 合同。

## 7.5 公平对照

UrbanEV/EPF 的 U1 与 U2 必须使用完全相同的辅助 schema、变量顺序、划分、scaler、horizon 和 seed：

```text
U1: AMD-Concat，PMCR off，TEB off
U2: AMD-Concat + TEB，PMCR off，TEB on
```

M3 只以 tiny synthetic smoke 验证结构、配置和 artifact 流程，不据此宣称性能改善。M4 对正式评价数据集仅使用训练/验证证据；ETTm1 则按第 0.1 节登记为 development-only benchmark，可使用 train/validation/test 进行经用户授权的候选迭代。M5 完成公平筛选与结构冻结；UrbanEV、EPF-PJM、ETTh1、Weather、ECL、Exchange 的测试集只在结构冻结后的 M6 正式实验中使用。只有满足完整公平协议和 practical-effect threshold 后，才能把稳定增益归因于桥接结构。

## 7.6 M4 工程候选：T2 Patch-Conditioned TEB

用户已在 M4 第六轮明确授权实现 **T2 Patch-Conditioned TEB**。其工程身份固定为：

```text
implementation_variant = el-amd-m4-t2-patch-teb-v1
ablation_id = M4_T2
teb_architecture = patch_conditioned_v1
```

T2 是 M4 工程候选，不是最终 TEB 或最终 EL-AMD，不覆盖 Global TEB v1，不复用或重新定义 `el-amd-pmcr-teb-v1`；是否进入正式模型只能由 M5 冻结。

### 7.6.1 来源边界与固定配置

TimeXer 原始来源语义是 endogenous patch-level tokens 加 global endogenous token、exogenous whole-series variate tokens，以及 global token 对 exogenous tokens 的查询，外生信息再经目标侧 token 交互传播到 patches。本项目 T2 改为 target patch queries 直接查询 exogenous variate tokens，同时保留 global target context。因此 T2 必须表述为 **TimeXer-inspired hierarchical representation adaptation**，不是原样 TimeXer cross-attention、完整 TimeXer 或缩小版 TimeXer Transformer。

固定配置为：

```text
teb_context_dim = 32
teb_heads = 4
teb_dropout = 0.1
teb_gamma_init = 1e-3
teb_patch_padding = right_zero_crop
teb_patch_position = fixed_sinusoidal

ETTm1 / seq_len=512：teb_patch_size=32
UrbanEV / seq_len=12：teb_patch_size=3
```

`teb_patch_size` 必须显式配置，不得依据 dataset 名称自动选择。位置编码固定为不可学习、非 persistent 的 sinusoidal buffer；除共享 scalar `gamma_teb=1e-3` 外，Linear、LayerNorm 和 MHA 沿用 Global TEB v1 的 PyTorch 默认初始化语义。

### 7.6.2 Single-target 精确合同

```text
H_y = hidden[:,target_idx,:]                         # [B,T]
N = ceil(T/P); pad_len = N*P-T
patches = right_zero_pad(H_y).reshape(B,N,P)        # [B,N,P]
Q_patch = LayerNorm(Linear(P,d)(patches) + PE)      # [B,N,d]
q_global = LayerNorm(Linear(T,d)(H_y)).unsqueeze(1) # [B,1,d]

X_aux = normalized_input[:,:,aux_idx].transpose(1,2) # [B,m,T]
E_aux = LayerNorm(shared Linear(T,d)(X_aux))          # [B,m,d]
Q_all = concat(Q_patch,q_global,dim=1)                 # [B,N+1,d]
C_all = MHA(Q_all,E_aux,E_aux)                         # [B,N+1,d]

C_patch = C_all[:,:N,:]
c_global = C_all[:,N,:]                              # [B,d]
delta_patch = shared Linear(d,P)(C_patch)            # [B,N,P]
delta_y = delta_patch.reshape(B,N*P)[:,:T]           # [B,T]
H_y_new = H_y + gamma_teb * delta_y
```

只替换 `target_idx`，其他通道逐元素不变；`exo_context=c_global [B,d]`。`aux_idx` 继续是显式有序 tuple，非空、不含 target、无重复、无 bool 且不越界。

### 7.6.3 Parallel 精确合同

```text
hidden [B,C,T]
 -> patches [B,C,N,P]
 -> Q_patch [B,C,N,d]
q_global [B,C,1,d]
Q_by_variable = concat(Q_patch,q_global,dim=2)       # [B,C,N+1,d]
Q_flat = reshape(Q_by_variable,[B,C*(N+1),d])

E_all = LayerNorm(shared Linear(T,d)(
    normalized_input.transpose(1,2)
))                                                   # [B,C,d]

owner = arange(C).repeat_interleave(N+1)
mask[q,k] = (k == owner[q])                          # [C*(N+1),C]
C_flat = MHA(Q_flat,E_all,E_all,attn_mask=mask)
C_by_variable = reshape(C_flat,[B,C,N+1,d])

C_patch = C_by_variable[:,:,:N,:]
C_global = C_by_variable[:,:,N,:]                   # [B,C,d]
delta_all = Linear(d,P)(C_patch)
             .reshape(B,C,N*P)[:,:,:T]              # [B,C,T]
hidden_out = hidden + gamma_teb * delta_all
exo_context = C_global[:,target_idx,:]               # [B,d]
```

MHA 必须一次向量化执行，mask 中 `True` 表示禁止查询自身变量；不得逐变量运行 AMD 或完整 TEB。全部变量都产生 residual 和预测，`target_idx` 只选择 `state_source` 的 global context。`C=1` 且启用 T2 时固定报错 `Parallel TEB requires at least two variables.`。

T2 后状态源顺序和宽度保持：

```text
state_source = concat(
    v_final[:,target_idx,:],
    u_mdm[:,target_idx,:],
    exo_context,
) # [B,2*T+d]
```

### 7.6.4 模块、checkpoint 与 artifact 合同

T2 使用独立 `PatchConditionedTargetExogenousBridge` class，旧 `TargetExogenousBridge` 文件、class、state keys 和 forward 均不改变。T2 trainable parameter count 固定满足：

```text
2*P*d + 2*T*d + 4*d*d + 13*d + P + 1
T=512,P=32,d=32 -> 39,361
T=12,P=3,d=32   -> 5,476
```

T2 只允许 from-scratch 初始化和完全同结构的普通 `load_state_dict(strict=True)` resume。variant、ablation、architecture、patch size/padding/position、context dim、heads、dropout、gamma init、seq_len、task mode、target/aux/schema 以及 source/data fingerprint 全部进入 scientific config/checkpoint/resume 合同。禁止 Global TEB v1 与 T2 之间 strict load，禁止 source-kind 结构迁移、部分 key、`strict=False` 或自动补齐 missing patch keys。固定 sinusoidal position 不进入 state dict。

T2 使用现有 schema-v2 完整 artifact，路径以 `el-amd-m4-t2-patch-teb-v1` 为 variant 根；summarizer 必须保留该候选身份、核验完整 patch 合同和 13-file checksum、拒绝重复科学身份，不得把 T2 归入 `el-amd-pmcr-teb-v1`。旧 v1 scientific/comparison config 不得无条件增加 patch 字段，历史 hash 语义保持不变。

T2 明确不包含 T3 confidence gate、T4 Hidden-KV、T5 sparse/top-k、外生 patchify、外生或目标 self-attention、完整 Transformer encoder、attention 后 FFN、variable identity embedding、未来真实外生输入、第二套 selector、PMCR/P2/MDM-bypass 或任何空间模块。第六轮完成工程实现与测试，第七轮完成 ETTm1 development 实验；这些结果均不把 T2 冻结为最终结构。第七轮时 T3 尚处于暂缓状态；其后第十一轮已获用户授权、完成实现与 development，但为 `negative-or-negligible`。T4/T5 继续排除，任何后续 TEB architecture 仍须由用户另行确认。

### 7.6.5 第八轮 global-query 梯度语义

标准 `MultiheadAttention(Q,K,V)` 对每个 query row 独立计算 cross-attention；把 `Q_patch` 与 `q_global` 拼接后一次调用 MHA，只共享 K/V 与投影参数，不产生 query-row 间交互。当前 T2 的 production 时间路径严格为：

```text
Q_patch -> C_patch -> patch output projection -> temporal residual
        -> v_final -> AMS experts -> prediction -> prediction MSE

q_global -> C_global -> exo_context -> state_source
```

AMS selector 与 selector auxiliary loss 仍只依赖原始 `u_mdm`；production runner 调用 `model(x)`，不请求 `state_source`，总目标固定为 `MSE(prediction,y) + selector_auxiliary_loss`。因此当前源码没有 `C_global -> C_patch`、`q_global -> temporal residual` 或 `state_source -> 第三章训练目标` 的路径。

第八轮在四个 ETTm1 T2 best checkpoint 和 UrbanEV F4 single-target 真实 train batch 上各执行一次 production-loss backward，未执行 `optimizer.step()`。五个案例中，`C_global`、MHA global query rows 与 `q_global` 的 raw gradient 均为有限的严格全零张量，`exo_context.grad is None`；`global_query_projection.{weight,bias}` 与 `global_query_norm.{weight,bias}` 的 raw gradient 也全部严格为零。与此同时，patch query、`C_patch`、exogenous projector、共享 MHA、patch output projection、`gamma_teb` 与 AMD 主干均获得非零梯度。Global TEB v1 h96 正控制的 query projection/norm 则获得非零 production gradient。

独立 state-control loss 只使用 `exo_context` 时，single 与 parallel 的 `q_global/C_global` 及其专属 Linear/LayerNorm 参数均获得有限非零梯度，证明该图没有 detach。只扰动 global-query 专属 Linear/LayerNorm 参数时，ETTm1 h96 与 UrbanEV single 的 prediction、MoE loss、`C_patch` 和 temporal delta 均逐元素不变，而 `C_global`、`exo_context` 和 `state_source` 最后 `d` 维发生变化。

因此当前 T2 的 global-query 专属分支是 **state-output-live，但 forecast-loss-disconnected**。共享的 exogenous/MHA 参数仍可通过 patch residual 获得任务梯度；不得把这一事实扩大解释为整个 T2 无梯度、整个 `exo_context` 完全静止、T2 development 结果无效、T2 必须废弃，或已证明某一修复结构必然更好。既有“所有逻辑参数组梯度非零”测试使用 `hidden_out` 与 `context` 的联合 synthetic loss，只证明模块两个输出联合可导，不证明 production forecast loss 会训练全部逻辑参数。

本轮只确认事实并保留无代码方案比较，不提前批准下一 TEB architecture。后续可以由用户在保留 T2、用 forecast-supervised `C_patch` pooling 导出状态 context、或建立最小 global-mediated patch interaction 等方向之间另行决定；作出该决定前不得启动 P2。

## 7.7 M4 工程候选：T2G Global-Mediated Patch-Conditioned TEB

用户在 M4 第九轮明确批准实现 T2G；其身份固定为：

```text
candidate = T2G
public class = GlobalMediatedPatchTargetExogenousBridge
implementation_variant = el-amd-m4-t2g-global-mediated-patch-teb-v1
ablation_id = M4_T2G
teb_architecture = global_mediated_patch_v1
```

T2G 是 T2 的单因素 M4 工程扩展，不是原 T3、最终 TEB 或最终 EL-AMD；它不覆盖 Global TEB v1、T2 或 `el-amd-pmcr-teb-v1`。第九轮批准 T2G 时，是否进入 TEB 候选终点仍待 development 证据，T3 confidence gate 也处于暂缓状态；随后 T2G/T3 均已完成且为 `negative-or-negligible`，第十一轮旧 endpoint 又在第十二轮被撤销。TEB-first adequacy 顺序继续有效，T4/T5 继续排除。

### 7.7.1 来源边界与唯一结构变化

TimeXer 的 endogenous patch/global token self-attention 使用 residual + LayerNorm；global token 查询 exogenous variate tokens 后还使用 global residual + LayerNorm，且原结构不让各 patch 直接查询 exogenous tokens。T2 保留其 TimeXer-inspired 层级表示语义，但改为每个 target patch 直接查询 whole-series exogenous variate tokens。T2G 继续保留该 T2 patch 路径，只新增：

```text
global cross-attention response
-> q_global residual + post-cross LayerNorm
-> patch-conditioned global injection
-> temporal residual
```

T2G v1 明确不使用 `LayerNorm(Q_patch + A_patch)`、`Q_patch + A_patch`、额外 patch post-cross LayerNorm、patch FFN、patch self-attention 或 patch-to-patch attention。`Q_patch` 只能作为 patch cross-attention query，并经 raw `A_patch` 影响预测；gate 只能使用 `[A_patch;G_global]`，不得直接引入 `Q_patch`。这样保持 T2 已验证 patch-to-exogenous 路径不变，避免额外 target-only shortcut，也不把 patch residual 与 global-mediated interaction 捆绑为同一候选。

### 7.7.2 精确张量合同

沿用 T2 的 patchify、fixed sinusoidal position、shared exogenous projector、一次向量化 cross-attention、right-zero-pad/crop、owner diagonal mask、patch output projection、`gamma_teb` 和 AMD 外层 residual。MHA 输出命名必须是 raw response：

```text
A_patch, A_global = MHA(concat(Q_patch,q_global), E, E)

G_global = LayerNorm_global_bridge(q_global + A_global)

gate_input = concat(
    A_patch,
    broadcast_N(G_global),
    dim=-1,
)
a_patch = 2 * sigmoid(Linear_gate(2*d,1)(gate_input))

F_patch = A_patch
        + beta_global * a_patch * broadcast_N(G_global)

delta_patch = shared Linear(d,P)(F_patch)
delta = unpatch(delta_patch) -> crop to T
H_out = H + gamma_teb * delta
```

Single-target shapes 为 `A_patch/F_patch [B,N,d]`、`A_global/G_global [B,1,d]`、`a_patch [B,N,1]`。只修改 `target_idx` 通道，其他通道逐元素不变；`exo_context=G_global.squeeze(1) [B,d]`。

Parallel shapes 为 `Q_flat [B,C*(N+1),d]`、一次 MHA、`A_patch/F_patch [B,C,N,d]`、`A_global/G_global [B,C,1,d]`、`a_patch [B,C,N,1]`。mask `[C*(N+1),C]` 中 `True` 禁止 query owner 查询自身 key；所有变量产生 residual，`target_idx` 只选择 `G_global[:,target_idx,0,:]` 作为 `exo_context [B,d]`，`C=1` 继续拒绝。AMS experts 使用 `v_final`，selector 仍只使用 `u_mdm`；状态源固定为：

```text
state_source = concat(
    v_final[:,target_idx,:],
    u_mdm[:,target_idx,:],
    exo_context,
) # [B,2*T+d]
```

### 7.7.3 初始化、参数与解释边界

`global_bridge_norm=LayerNorm(d,eps=1e-5)`，weight=1、bias=0。`global_injection_gate=Linear(2*d,1,bias=True)`，weight=0、bias=0，因此初始 `a_patch=1`。`beta_global` 是所有变量共享、无约束 scalar parameter，固定初始化 `1e-3`；既有 `gamma_teb` 仍初始化 `1e-3`，所以 global-mediated 分支在 AMD hidden 上的初始有效系数量级约为 `1e-6`。禁止将 beta 初始化为 0，也禁止 sigmoid/softplus/非负约束，因为 beta=0 会让 global query、global bridge norm 与 gate 的首个 forecast backward 继续缺少或延迟梯度。

T2G 在 T2 上仅新增：

```text
global_bridge_norm.weight/bias       2*d
global_injection_gate.weight/bias    2*d+1
beta_global                          1
新增合计                              4*d+2
```

`d=32` 时新增 130；`T=512,P=32` 总参数 39,491，`T=12,P=3` 总参数 5,606。fixed positional buffer 继续 `persistent=False`，不进入 state dict。不得增加 learnable position、patch residual norm、FFN、target/exogenous self-attention、Hidden-KV、top-k、variable embedding、第二 selector、PMCR/P2 或空间模块。

因为 `G_global` 含 `q_global` target shortcut，后续 T2G development 必须同时登记正常外生输入、固定 checkpoint 后 batch 内确定性 exogenous permutation、`A_global` 旁路，并分别观察 prediction、`A_patch`、`G_global` 与 gate；任何改善都不得未经该诊断直接归因于外生变量。

### 7.7.4 Config、checkpoint、artifact 与恢复合同

T2G variant 强制 `use_pmcr=False,use_teb=True,d=32,heads=4,dropout=0.1,gamma=1e-3`，patch size 显式配置，padding=`right_zero_crop`，position=`fixed_sinusoidal`。以下 T2G-only 字段必须进入 resolved/scientific/comparison config、checkpoint metadata、manifest candidate contract、resume mismatch 与 summarizer identity，但不得改变旧 Global v1/T2 historical identity：

```text
teb_global_residual = query_plus_attention_post_layernorm
teb_patch_attention_residual = none
teb_global_gate = scalar_per_patch
teb_global_gate_input = patch_attention_and_global_bridge
teb_global_gate_init = identity
teb_beta_global_init = 0.001
```

T2G 只允许 from scratch，或完全同结构的普通 `load_state_dict(strict=True)`。必须拒绝 Global↔T2G、T2↔T2G、partial new keys、patch/beta/gate/global-residual mismatch、`strict=False` 和所有 source-kind importer；完整 key、shape 与 config 必须在任何参数写入前通过，失败后 parameter/buffer 逐元素不变。T2G 使用独立 schema-v2 identity；summarizer 必须检查 candidate contract、13-file checksum 与重复科学身份，不得与 Global v1 或 T2 混分组。

第九轮完成 T2G 工程实现、真实单 batch production-gradient 门禁和测试。第十轮在同源码 T2-refresh 控制下完成 ETTm1 development：T2G 四个 test horizon 的 MSE/MAE 均轻微退化，test MSE/MAE macro 分别相对 T2 退化约 `+0.08982%/+0.06270%`，validation 接近数值平局，因此分类为 **negative-or-negligible development signal**。global/gate/beta 参数均实际移动，故该结果不能解释为“结构没有训练起来”；它只说明简单 global-mediated patch injection 在当前 ETTm1 development 配置下没有额外收益。T2G 保留为可追溯负向工程候选，但退出当前领先候选；M4 不再围绕 T2G 搜索 beta、gate、MLP 或更复杂 global injection。该证据不能扩大为所有数据集、所有 global/patch interaction 或 TimeXer global token 设计均无效，也不构成 M5 淘汰。


## 7.8 M4 最后一个 TEB 结构候选：T3 Selective Patch TEB

用户在 M4 第十一轮明确授权 T3；其固定工程身份为：

```text
candidate = T3
public class = SelectivePatchTargetExogenousBridge
implementation_variant = el-amd-m4-t3-selective-patch-teb-v1
ablation_id = M4_T3
teb_architecture = selective_patch_v1
```

T3 直接从 T2 Patch-Conditioned TEB 派生，不继承 T2G，也不包含 T2G 的 `q_global` residual、`global_bridge_norm`、global-to-patch injection、`beta_global` 或 `global_injection_gate`。它是当时 M4 规划中的最后一个 TEB 结构候选，不是最终 TEB、最终 EL-AMD 或 M5 frozen variant，也不覆盖 Global v1、T2、T2G。

### 7.8.1 唯一结构变化与 post-projection gate

T3 完整沿用 T2 的 non-overlap target patch、fixed sinusoidal position、whole-series exogenous variate tokens、patch/global queries、一次向量化 MHA、parallel owner mask、patch output projection、right-zero-pad/crop、`gamma_teb`、AMD 外层 residual、`exo_context` 与 `state_source`。仅对 T2 raw patch attention response 的投影结果增加共享的 scalar-per-patch confidence gate：

```text
Q_patch = T2 patch query
A_patch = T2 raw patch cross-attention response
D_patch = patch_output_projection(A_patch)

gate_input = concat(Q_patch, A_patch, dim=-1)
gate_logits = F.linear(
    gate_input,
    patch_confidence_gate_weight,
    patch_confidence_gate_bias,
)
g_patch = 2 * sigmoid(gate_logits)

D_effective = g_patch * D_patch
unpatch/crop(D_effective) -> delta
H_out = H + gamma_teb * delta
```

Gate 必须在含 bias 的 patch output projection **之后**相乘；禁止 `patch_output_projection(g_patch*A_patch)`，以确保 gate 接近 0 时同时抑制 projection weight contribution 与 bias。Gate 输入固定为 `[Q_patch;A_patch]`：`Q_patch` 表示目标局部状态，`A_patch` 表示来自其他变量的外生响应；gate 只决定外生 residual 写回量，不直接生成预测内容，不把 `Q_patch` 加入 residual，也不形成 target-only output shortcut。

Single shapes 为 `Q_patch/A_patch [B,N,d]`、`D_patch/D_effective [B,N,P]`、`g_patch [B,N,1]`；只更新 `target_idx`，其他通道逐元素不变。Parallel shapes 为 `Q_patch/A_patch [B,C,N,d]`、`D_patch/D_effective [B,C,N,P]`、`g_patch [B,C,N,1]`；所有变量产生 residual，一次 MHA 的 owner mask 仍为 `[C*(N+1),C]`，`target_idx` 只选择 global context，`C=1` 继续拒绝。所有变量和 patch positions 共享同一组 gate 参数；禁止 per-time/per-feature/per-variable 参数、两层 MLP、attention gate、第二 selector、top-k 或 Hidden-KV。

### 7.8.2 初始化、RNG 与参数合同

为保证 T2/T3 公共初始化和构造后 RNG 完全一致，gate 不得先构造随机初始化的普通 `nn.Linear` 再清零，而须显式创建：

```python
patch_confidence_gate_weight = nn.Parameter(torch.zeros(1, 2*d))
patch_confidence_gate_bias = nn.Parameter(torch.zeros(1))
```

正式计算使用 `F.linear`，因此初始 `gate_logits=0`、`g_patch=1`，相同 T2 base state 下 T3 prediction、MoE、state source、raw/effective patch residual 初始严格退化为 T2。新增参数只允许 `2*d+1`；`d=32` 时为 65，ETTm1 `T=512,P=32` 模块参数固定 39,426，UrbanEV `T=12,P=3` 固定 5,541。不得出现 T2G-only keys、patch norm/FFN、learnable position 或其他未授权组件。

### 7.8.3 Global query 与分析接口

T3 完全沿用 T2 的 `q_global -> A_global -> exo_context -> state_source` 路径，不让 global query 进入预测 residual。其专属 projection/norm 在 production forecast loss 下预计仍为零任务梯度；这不是 T3 实现失败，也不表示 `exo_context` 已受预测损失直接监督。该状态接口留到 M7 处理，本轮不实现 StateAdapter、patch-context pooling 或其他 global repair。

T3 必须能明确分析 `A_patch`、raw `D_patch`、`g_patch`、effective `D_effective` 与 global `exo_context`。`compute_patch_confidence_gate(Q_patch,A_patch)` 返回 gate；`compute_raw_patch_delta(A_patch)` 只返回未门控投影；`compute_effective_patch_delta(Q_patch,A_patch)` 返回 gate 后结果；正式 forward 只消费 `D_effective`，分析接口不得改变正常 forward。

### 7.8.4 Config、checkpoint 与 artifact identity

T3 强制 `use_pmcr=False,use_teb=True,d=32,heads=4,dropout=0.1,gamma=1e-3`，patch size 显式配置，padding=`right_zero_crop`，position=`fixed_sinusoidal`。以下 T3-only fields 条件进入 resolved/scientific/comparison config、checkpoint metadata、manifest candidate contract、resume mismatch 与 summarizer identity，不得改变 Global/T2/T2G historical identity：

```text
teb_patch_confidence_gate = scalar_per_patch_post_projection
teb_patch_gate_input = query_and_attention_response
teb_patch_gate_activation = two_sigmoid
teb_patch_gate_init = explicit_zero_identity
teb_global_prediction_role = state_only_forecast_disconnected
```

T3 训练只允许 from scratch；恢复只允许完全同结构 T3 的普通 `load_state_dict(strict=True)`。必须在写参前拒绝 Global/T2/T2G↔T3、partial gate keys、unexpected/shape/patch/gate-contract mismatch、`strict=False` 与所有 source-kind importer，失败后 parameter/buffer 逐元素不变。“从 T2 派生”只表示结构继承，不授权加载 T2 checkpoint。

### 7.8.5 第十一轮历史 endpoint 与第十二轮治理取代

第十一轮按当时预登记规则形成了历史判断：T3 为 `negative-or-negligible development signal`，T2G 同样为 `negative-or-negligible`，T2 因而是已测试 TEB 中的领先候选，并曾登记 `TEB branch reaches M4 candidate endpoint`。第十二轮用户最新决定正式取代该治理结论：历史指标和 artifact 继续有效，但 endpoint 撤销。T2 只能称为 `best among tested TEB variants`，尚未通过 M4 TEB development adequacy gate，也不是最终 TEB、M5 frozen TEB 或正式 EL-AMD variant。

TEB-first 的退出条件现固定为以下二者至少满足一项：

1. 一个 TimeXer-inspired TEB 候选在与其功能定位一致、同输入、同输出、同源码的 AMD control 下取得明确 `positive development signal`；
2. 用户明确停止当前 TimeXer-inspired 路线，并授权更换另一篇近三年外生变量模块来源。

在此之前不得启动 P2，不得把 PMCR 潜在收益用于掩盖 TEB 负收益，也不得把“若干负收益候选中最好的一个”解释为 TEB 已通过。

### 7.8.6 第十二轮 ETTm1 target-exogenous adequacy 协议

本轮不新增 TEB architecture，只用现有 T2 验证其 target–exogenous 功能定位。ETTm1 仍为 development-only benchmark，允许使用 train/validation/test，但结果不进入 M6 正式主表，也不构成未见测试集泛化证据。本协议不表示正式 ETTh1、Weather、ECL 或 Exchange 的任务模式改为 `target_exogenous`。

固定输入 schema 为：

```text
feature order = [HUFL,HULL,MUFL,MULL,LUFL,LULL,OT]
target = OT
target_idx = 6
aux_idx = [0,1,2,3,4,5]
aux_feature_names = [HUFL,HULL,MUFL,MULL,LUFL,LULL]
```

公平对照固定为：

```text
U1 = AMD-Concat; PMCR off; TEB off
U2 = AMD-Concat + T2 Patch-Conditioned TEB; PMCR off; TEB on
```

U1/U2 必须使用完全相同的七变量历史输入、feature order、OT target、aux 顺序、split、train-only scaler、窗口、seed、batch、optimizer、AMD 主干、输出范围、metric space 和 best-checkpoint 规则；仅对 OT 未来标签计算 loss 和指标。现有 generic runner 必须先通过 zero-code capability audit；若不能安全表达该合同，本轮停止且不实现 workaround。

本轮 U2 只有在以下条件全部满足时才记为 `positive development signal`：full-precision test MSE macro 低于 U1、test MAE macro 不高于 U1、至少 3/4 test MSE horizon 改善、validation MSE macro 不高于 U1，且收益不是舍入假象或单一 horizon 驱动。若仍非 positive，不得自动创建 T4/T5/T6、调整 patch size/d/heads/gate、启动 P2 或继续大规模 ETTm1 test 搜索；下一步只能由用户另行确认一个严格匹配计算预算的 warm-start/adapter-style rescue，或更换来源模块。

### 7.8.7 第十三轮 generic target-exogenous runner / provenance repair 合同

第十二轮 capability audit 的事实继续有效：generic ETTm1 `feature_type=M` 返回七变量标签，不满足 OT-only 任务；`feature_type=MS` 返回七变量历史输入与 `[B,H,1]` OT 标签，是唯一正确的数据语义；repair 前 production adapter 拒绝 prediction `[B,H,1]` 与 target `[B,H,1]` 的合法组合；standard U1 manifest 缺少公共 target/aux schema block；第十二轮没有训练、forward 或 artifact，TEB adequacy gate 仍未通过。第十三轮用户只授权最小 runner/provenance repair，不授权 U1/U2 训练、warm-start、新 TEB、P2、M5/M7 或空间模块。

对于 `task_mode=target_exogenous`，正式 prediction 固定为 `[B,H,1]`。合法 target 只允许以下两种，且 criterion 前 prediction 与 target 的 shape 必须逐元组完全相同：

```text
A. prediction [B,H,1] + target [B,H]
   prediction_for_loss = prediction.squeeze(-1)
   target_for_loss = target
   criterion shapes = [B,H] / [B,H]

B. prediction [B,H,1] + target [B,H,1]
   prediction_for_loss = prediction
   target_for_loss = target
   criterion shapes = [B,H,1] / [B,H,1]
```

除这两种外全部拒绝：prediction rank 不是 3、prediction 最后一维不是 1、target rank 不是 2/3、三维 target 最后一维不是 1、batch 或 horizon 不一致，以及任何依赖 PyTorch broadcasting 的组合。只允许 `squeeze(-1)`，禁止无维度 `squeeze()`；不得改变 target 的 rank、内容、顺序或数值，不得修改 `CustomDataLoader` 的 MS `[B,H,1]` 标签合同。train、validation 与 final test 必须复用同一个严格 adapter，shape 错误必须在 criterion、metric 或 inverse-transform 前拒绝。Generic MS 的 loss/MSE/MAE 仅聚合 OT 的全部元素且不得二次切片；UrbanEV 原有二维 `[B,H]` target 继续仅将 prediction 显式 squeeze 为 `[B,H]`，其 loss、metric 与目标 scaler 语义不变。`parallel_multivariate` 行为保持不变。

所有 repair 后新生成且满足 `enhanced variant AND task_mode=target_exogenous` 的 artifact，必须在 resolved scientific config 与 checkpoint metadata 中条件登记：

```text
target_exogenous_schema_contract_version = target_exogenous_schema_v1
```

completed manifest 必须在 seal/checksum 前写入并验证公共块：

```json
"target_exogenous_schema": {
  "contract_version": "target_exogenous_schema_v1",
  "feature_type": "<runtime resolved value>",
  "feature_names": ["...runtime order..."],
  "target_feature_name": "<runtime target>",
  "target_idx": 0,
  "target_indices": [0],
  "aux_idx": [1, 2],
  "aux_feature_names": ["...runtime order..."],
  "schema_fingerprint": "<runtime fingerprint>"
}
```

示例索引只说明字段形式，实际内容必须来自已验证的运行时 schema。Generic ETT 以 `CustomDataLoader`/runtime preprocessing metadata、真实 feature order、真实 target indices 和 resolved aux schema 为事实来源；UrbanEV 以 M1 `UrbanEVFoldBundle`/`FeatureSchema` 的真实 target/aux/name/fingerprint 为事实来源。CLI/config 只作为 expected value 交叉核验，不得覆盖 runtime facts；任何不一致必须在训练或 artifact staging 前拒绝。索引序列序列化为 list；`target_indices` 在当前单目标合同中必须恰为 `[target_idx]`；`aux_idx` 保留调用方顺序，非空、有序、无重复、不含 target，names 必须逐项对应且所有索引在范围内。

ETTm1 U1/U2 的公共块固定为 `feature_type=MS`、`feature_names=[HUFL,HULL,MUFL,MULL,LUFL,LULL,OT]`、`target_feature_name=OT`、`target_idx=6`、`target_indices=[6]`、`aux_idx=[0,1,2,3,4,5]` 与对应六个 aux names；两者必须逐元素相同。U1 即使没有 architecture candidate contract 也必须具有该公共块；U2 同时具有公共块与自身 T2 candidate contract，二者不得互相替代。

schema 继续使用 schema-v2 的原目录、13-file checksum、staging/atomic publish 和 candidate contract，不升级 schema-v3。summarizer 必须以显式 version 区分新合同与 legacy：config 声明 v1 时，manifest block、version、path/task/target、feature/target/aux 顺序与 schema fingerprint 必须严格一致，任何缺失或篡改拒绝；历史 config 没有 version 时继续按原 legacy schema-v2 读取，不补写、不重算 hash，并显式标记 `legacy`。config 有 version 但 manifest 无 block、manifest 有 v1 block但 config 无 version、version 或字段不一致，以及 `parallel_multivariate` 错带 v1 contract，均必须拒绝。resume 不得跨越 legacy/v1 schema contract，且 mismatch 必须在参数写入前拒绝；旧 parallel scientific/comparison identity 不得因本 repair 改变。

该 repair 不改变 U1、T2 或 frozen AMD 的数学结构，不改变 ETTm1 数据、split、scaler、窗口或标签，不改变 UrbanEV M1 数据合同，也不构成 TEB performance evidence。repair 后仍须另轮、另经审核才能运行 U1/U2；本轮 TEB adequacy gate 仍未通过，P2 继续阻塞。


### 7.8.8 第十六轮 Frozen-AMD + Fresh-T2 warm-start adapter rescue 合同

本节是用户已正式锁定的 M4 训练协议，不是新的 TEB architecture。T2 数学结构和 public class 保持 `patch_conditioned_v1`；不得新增 TEB class、architecture 或 implementation variant。Adapter 和可选 matched-budget continuation 的身份分别固定为：

```text
Adapter:
implementation_variant = el-amd-m4-t2-patch-teb-v1
ablation_id = M4_T2_ADAPTER
training_protocol_id = m4_t2_u1_warmstart_frozen_adapter_v1
warm_start_contract_version = warm_start_contract_v1

Matched-budget continuation capability:
implementation_variant = el-amd-pmcr-teb-v1
ablation_id = M4_U1_CONTINUATION
training_protocol_id = m4_u1_matched_budget_continuation_v1
warm_start_contract_version = warm_start_contract_v1
```

Adapter 的 source 只允许对应 horizon 的第十四轮 completed U1 `best.pt`；source 必须为 PMCR off、TEB off、`ETTm1/MS/target_exogenous/OT`，`target_idx=6`、`target_indices=[6]`、`aux_idx=[0,1,2,3,4,5]`、`seq_len=512`、seed 2024、同 horizon 与同 data/schema fingerprint。目标为按 seed fresh 构造的 T2，不加载任何历史 T2/TEB 参数。四个唯一 source run、config hash、best epoch 与实际 64-hex checkpoint SHA 必须由 artifact 自身和 checksum 共同验证；h336 的实际 `best.pt` SHA 为 `89da2c854dce4e124c09575835d52e313bf3a6aeab2b556a060c7174709cb530`。

Source preflight 必须发生在 target staging、日志/provenance 写入和 optimizer 构造之前，且不得解析 source test 数值。它必须验证 completed schema-v2、精确 13-file checksum、系统 `sha256sum -c`、config/manifest/checkpoint/source/data metadata、dirty=false、source run/config/checkpoint/horizon/task/schema identity，以及 source state 无 `pmcr.*`/`teb.*`。全局 executable fingerprint 不相等时，不得只凭 strict load 接受；固定 `source_compatibility_proof_v1` 必须逐文件证明以下 critical source 与当前工作树相同：

```text
models/tsAMD.py
models/common.py
models/tsmoe.py
models/tsAMD_enhanced.py
models/modules/__init__.py
models/modules/patch_conditioned_target_exogenous_bridge.py
utils/dataloader.py
```

Compatibility proof 同时记录 source/current aggregate fingerprint、是否相等、critical file SHA、source/target/mapped key count、allowed missing、unexpected、shape mismatch 与 dtype mismatch。Adapter 映射固定为 source 60 keys、target 79 keys、映射 AMD 60 keys、allowed missing 精确为 fresh target 的 19 个 `teb.*` keys；continuation 为同结构 60→60。所有 metadata、key、shape 与 dtype 必须先完整验证，再从目标 fresh state 构造 merged state 并执行普通 `load_state_dict(strict=True)`；禁止 importer、`strict=False`、跨 horizon 或逐 key 边检查边写。失败必须恢复并以唯一 production helper 和逐 tensor `torch.equal` 共同证明完整 target parameter/buffer 未污染。

State mapping 与 rollback 的 digest 固定使用：

```text
state_digest_contract_version =
sha256_length_prefixed_state_dict_v1

key_policy =
exact_state_dict_keys_no_prefix_normalization
```

该 v1 输入仅允许 `Mapping[str, torch.Tensor]` 中的 dense strided、非 meta、非 quantized tensor；非字符串 key、非 tensor value、sparse/其他 layout、meta 或 quantized tensor全部拒绝。调用方传入的精确 key 不删除 `module.`/`teb.`、不补前缀、不重命名；key 按 UTF-8 bytes 升序。算法只在 little-endian production host 上定义，其他 host 明确拒绝。每个 tensor先 `detach()`、转 CPU、`contiguous()`；device 与 `requires_grad` 不编码。

固定 SHA-256 byte stream 为 UTF-8 header `sha256_length_prefixed_state_dict_v1\0`，随后是 big-endian uint64 key count。每个排序后的 key 依次写入 `LP(key_utf8)`、`LP(str(tensor.dtype).encode("utf-8"))`、big-endian uint64 rank、每一维的 big-endian uint64 dimension、`LP(raw_tensor_bytes)`；`LP(payload)=big-endian uint64 len(payload)+payload`，raw bytes 等价于 `detach().to("cpu").contiguous().reshape(-1).view(torch.uint8).numpy().tobytes(order="C")`。禁止使用 `torch.save(state_dict)`、pickle、JSON 数值序列、NumPy 默认字符串、tensor repr 或无明确 framing 的字符串拼接。

第十五轮临时审计值保留为 `legacy_unversioned_audit_digest`：保留 session 证据已恢复其实际 framing，即 key/dtype/raw length、rank 与 shape dimension 均使用 8-byte little-endian（dimension 为 signed），无 header/key count。第十六轮 repair 前的 production helper 则使用 key length=4-byte big-endian、dtype length/rank=2-byte big-endian、dimension/raw length=8-byte big-endian，也无 header/key count。相同 tensor 因上述 framing 与 endian 差异得到不同字符串，不表示 state 不同；历史未标版本的字符串不得与 production v1 做值相等判断。Fresh initialization digest 一般还受精确 RNG 起点与构造顺序影响，比较时必须另证这些条件一致。

当前 `source_compatibility_proof_v1` 不存储 source/mapped/target state digest，因此本合同不新增 artifact 文件、不升级 schema-v2、不扩张 summarizer sealed field set。Digest version/value只属于 mapping/rollback 与审计的 provenance/integrity evidence，不进入 architecture、training hyperparameter、scientific/comparison hash 或 duplicate identity。

Adapter 初始化顺序固定为：fresh T2 构造；只映射 source U1 AMD subset；使用 `torch.no_grad()` 将 `model.teb.gamma_teb` 精确置零；证明 CPU/全部 CUDA RNG 不变且除 gamma 外所有 T2 tensor 不变；再配置 freeze/mode/optimizer 和 epoch-0 validation。已有 architecture 字段 `teb_gamma_init=0.001` 继续表示 T2 constructor/default 合同；训练协议额外记录：

```text
gamma_initialization_policy = zero_after_fresh_t2_initialization
effective_teb_gamma_init = 0.0
```

Adapter 参数、buffer 与 module mode 固定为：AMD parameters frozen；AMD persistent buffers frozen；AMD/root module `eval()`；仅 T2 module `train()`；该 mixed mode 在每个训练 epoch 开头重新应用。由此 AMD BatchNorm buffer不更新，AMS selector Gaussian noise与 AMD dropout关闭，T2 MHA dropout保持训练态；validation/test仍使用全模型 eval。冻结只按参数名和 persistent buffer验证，不以“未加入 optimizer”替代。

Trainable allowlist 精确为以下 15 tensors / 22,881 parameters：

```text
teb.gamma_teb
teb.patch_query_projection.weight
teb.patch_query_projection.bias
teb.patch_query_norm.weight
teb.patch_query_norm.bias
teb.exogenous_projection.weight
teb.exogenous_projection.bias
teb.exogenous_norm.weight
teb.exogenous_norm.bias
teb.cross_attention.in_proj_weight
teb.cross_attention.in_proj_bias
teb.cross_attention.out_proj.weight
teb.cross_attention.out_proj.bias
teb.patch_output_projection.weight
teb.patch_output_projection.bias
```

Global-query-only 以下 4 tensors / 16,480 parameters 必须冻结且不进入 optimizer：

```text
teb.global_query_projection.weight
teb.global_query_projection.bias
teb.global_query_norm.weight
teb.global_query_norm.bias
```

Adapter optimizer 固定为 fresh Adam，只接收上述 15 tensors，learning rate=`3e-5`、weight decay=`0`、无 source optimizer/scheduler state。训练 objective 继续为 `prediction MSE + frozen selector auxiliary`，但 history 必须分别记录 prediction、auxiliary 和 total；永久测试必须证明 auxiliary 对 adapter trainable parameters 的 raw gradient 为常数零影响，即 total-loss 与 prediction-only 的 adapter gradient 在相同 RNG/input 下逐元素一致。Validation best 只依据 prediction MSE。

Epoch 0 表示 source-loaded、fresh-T2、effective gamma=0 的初始化 candidate，不表示已完成训练 epoch。它在训练前做完整 validation，进入 strict-improvement best selection，可保存为 `best.pt`/`last.pt`，其 `epoch_zero_checkpoint_role=source_equivalent_initialization`、`best_checkpoint_role=epoch_zero_initialization`。History 只允许 `1..completed_epochs`；`completed_epochs` 是实际执行的 adapter epoch 数，`best_epoch` 为 `0..completed_epochs`。相等不得替换 epoch 0；若所有训练 epoch 更差，最终 best 可保持 epoch 0，最终 test 仍只在全部预算结束并加载 best 后执行。Max adapter epochs=`10`，无 early stopping。

Warm-start run 自身失败后可以 resume 自己的 hidden staging：必须严格恢复该 target run 的 `last.pt`、model/optimizer/RNG/generator/history/best/epoch-0 metadata，不重新打开或映射 source artifact，不重新 zero gamma；last epoch 0 从 epoch 1 开始，last epoch k 从 k+1 开始，best epoch 0 可继续保留。Completed source U1 不得用 `--resume` 冒充 initialization。Standard resume、standard best 从 epoch 1 开始及其 artifact字段保持不变。

Warm artifact 继续使用 schema-v2、原路径后缀和 13-file checksum。受 checksum 保护的 config/checkpoint/manifest 写入完整 training protocol、稳定 source lineage 与 compatibility proof；runtime/manifest 可记录机器相关绝对 `source_artifact_path`，但该 path 不进入 scientific/comparison hash，summarizer也不得要求原机器路径可访问。稳定 lineage 至少包含 source run/variant/ablation/checkpoint role+SHA/config+comparison hash/commit/executable+data fingerprint/best epoch/task/feature/target/indices/schema。Standard from-scratch artifact 不携带 warm-start block，也无需迁移旧 artifact。

Scientific identity 固定包含 max epochs、stopping/epoch-zero/source/protocol/optimizer/freeze/mode/parameter scope/adapter seed/gamma/objective等预先决定的合同；comparison identity只移除 adapter seed，duplicate identity使用 `comparison_config_hash + seed`。以下 runtime outcome **不得**进入 scientific/comparison/duplicate identity：`completed_epochs`、`best_epoch`、best role、wall-clock、artifact size和最终指标。同 protocol/source/seed 即使 completed epochs 不同仍是 duplicate，不得借此绕过拒绝。

Matched-budget U1 continuation 本轮只提供 production capability，不自动执行：对应 horizon U1 best作为同结构source，PMCR/TEB off，普通 strict 60→60，fresh Adam、全部 AMD parameters、lr=`3e-5`、wd=`1e-7`、full model train、epoch 0纳入best、额外 epoch按1..10重新编号、无 early stopping；不恢复 source optimizer/epoch/history，不由 adapter runner 自动触发。

Rescue 的第一阶段固定为四 horizon各一个 adapter run。只有其相对固定 U1 形成 `provisional positive adapter signal`，才允许用户另行授权四个 matched-budget continuation；最终 TEB adequacy pass 必须等待 continuation 后裁决。No-op frozen control不运行。一次预注册 rescue 仍非 positive时，正式停止当前 TimeXer-inspired路线；不得自动运行 R-min、continuation、P2或任何新 TEB。该段前两句保留预登记合同：第十六轮只实现并验证 production capability，第十七轮已完成四个 adapter run 且未形成 provisional positive，因而未运行 continuation 并正式停止 TimeXer-inspired 路线；M4 保持 In Progress，TEB adequacy gate remains failed。

# 7A. CrossLinear-inspired CCE 历史候选与失败证据（Early CCE v1）

TimeXer-inspired Global/T2/T2G/T3/rescue 已按第十七轮结果触发失败停止线；CrossLinear 随后曾由用户锁定为替代来源，本节保留其 Early CCE 独立工程候选的来源、公式、身份、实现与实验合同。Early CCE 与后续 Late CCE 均已失败，本节不再表示当前已选定外生模块候选。来源身份固定为：

| 字段 | 锁定值 |
|---|---|
| paper_title | `CrossLinear: Plug-and-Play Cross-Correlation Embedding for Time Series Forecasting with Exogenous Variables` |
| conference | `KDD 2025` |
| DOI | `10.1145/3711896.3736899` |
| PDF SHA-256 | `45557c426ca8bfa88f35ec41f09fd87ab864c9a382eef1c659c2296a4a1b0152` |
| official_repo_url | `https://github.com/mumiao2000/CrossLinear.git` |
| official_repo_commit | `d22366e2f59ced560a02b2b1c7cc673e3c02a13f` |
| official_model_sha256 | `a062ac97231c55384c621f27981b8225bb87822f50704df201b381dd8e037593` |
| retained_component | `cross_correlation_embedding_only` |

论文原始 many-to-one 公式为：

```text
X_cross = Conv1D(Stack(X_exogenous_normalized, X_endogenous_normalized))
X_embedding = alpha * X_endogenous_normalized
            + (1 - alpha) * X_cross
```

官方代码在 `features=MS` 时把最后一列作为 endogenous target，使用 `Conv1d(dec_in,1,kernel_size=3,padding='same')`；在 `features=M` 时使用 `Conv1d(C,C,kernel_size=3,padding='same')`。官方完整模型另含自身的 instance normalization/de-normalization、可学习 `alpha/beta`、patch/value embedding、learnable positional embedding 与 forecasting head。CCE v1 不复制官方源码，只保留“单层 k=3 跨变量卷积嵌入”这一来源组件，并按 AMD 接口独立重参数化。

## 7A.1 输入、插入点与禁止重复职责

CCE 固定输入是 AMD 已完成 RevIN 后的：

```text
x_ch = normalized_input.transpose(1,2)  # [B,C,T]
```

唯一插入点是：

```text
normalized_input -> transpose -> CCE -> pastmixing/MDM
```

历史 Early CCE 实现路径固定为：

```text
RevIN -> CCE -> MDM -> DDI -> PMCR? -> AMS
```

CCE 内不得再次 normalization，也不得复制 CrossLinear patch embedding、positional embedding 或 forecasting head。AMD 的 RevIN 继续唯一负责输入 normalization/de-normalization，MDM/DDI/AMS 继续负责既有时间分解、channel mixing 与预测；CCE 只负责 RevIN 空间内、进入 MDM 前的局部跨变量线性相关注入。不得修改 `models/tsAMD.py`，不得把 CCE 放到 DDI、PMCR 或 AMS 后。

该历史候选的 PMCR 与全部旧 TEB 固定关闭。旧 TEB 文件、测试、checkpoint、artifact 与数学结构保持不变；CCE 不产生 `teb.*` 或旧 `exo_context`。

## 7A.2 固定 gate、卷积与 identity residual

全局共享 gate 固定为：

```text
lambda = sigmoid(logit(0.1) + rho)
rho = one learnable scalar Parameter, initialized exactly to 0
effective lambda at initialization = exactly 0.1
```

禁止 clamp、无界直接 gate、per-channel gate 或 per-output gate。卷积合同固定为：

```text
kernel_size=3
stride=1
padding=1
dilation=1
groups=1
padding_policy=zero_same
bias=True
parameterization_policy=identity_residual_delta_v1
```

CCE 参数是直接创建的零 `delta_weight` 与零 `delta_bias`，不得先调用随机初始化再清零并静默消费 CPU/CUDA RNG。初始化时 `delta=0`，因此 CCE 输出必须与输入逐元素 `torch.equal`，并使 AMD prediction、MoE loss 和 `state_source` 与 matched CCE-off control 严格相等。

`target_exogenous` 固定按调用方提供的 `ordered aux_idx followed by target_idx` 聚合卷积输入：

```text
source_idx = [*aux_idx, target_idx]
delta_target = Conv1d(x_ch[:,source_idx,:], C_source -> 1, k=3)
output_target = input_target + lambda * delta_target
```

只写回 `target_idx`；其他通道必须逐元素不变。参数量 golden 为：

```text
3 * C_source + 2
# delta_weight + delta_bias + rho
```

`parallel_multivariate` 使用原 feature schema 顺序：

```text
delta_all = Conv1d(x_ch, C -> C, k=3)
output = x_ch + lambda * delta_all
```

参数量 golden 为：

```text
3 * C * C + C + 1
# delta_weight + delta_bias + rho
```

两种模式的外部输入/输出都保持 `[B,C,T] -> [B,C,T]`。target 模式内部卷积为 `[B,C_source,T] -> [B,1,T]`，参数和主要 MAC 复杂度分别为 `O(3*C_source)` 与 `O(3*B*T*C_source)`；parallel 模式内部卷积为 `[B,C,T] -> [B,C,T]`，参数和主要 MAC 复杂度分别为 `O(3*C^2)` 与 `O(3*B*T*C^2)`。因此 ETTm1 `T=512,C=7` 的 target 路径计算随长序列线性增长，但 k=3 仍只表达局部滞后；UrbanEV `T=12` 时两端 zero padding 的边界占比更高，必须保留端点测试；ECL `C=321` 的 parallel 路径单模块即有 `309,445` 个参数并呈二次 channel 成本，而 target 路径若使用全部 321 个 source 只有 `965` 个参数。任何高维 parallel 正式运行都需在后续授权轮单独评估显存、吞吐与收益，本轮不得据 capability smoke 宣称可扩展性或性能。

模块必须提供只读分析接口，至少返回 effective lambda、ungated delta，以及与同一次 forward 等价的 CrossLinear-style kernel：

```text
equivalent_weight = selector_identity_kernel + lambda * delta_weight
equivalent_bias = lambda * delta_bias
```

target 模式的 selector identity 是目标输入在 center tap 上的 1，并按 source order/scatter 明确表达；parallel 模式是每个输出通道对应输入通道 center tap 的单位矩阵。分析接口不得改变参数、buffer 或 RNG。

## 7A.3 模式、索引与状态接口

`target_exogenous + CCE on` 要求 `aux_idx` 非空；`parallel_multivariate + CCE on` 要求 `C>=2`。target/aux 索引必须拒绝 bool、重复、越界及 target 出现在 aux，并严格保留 aux 明确顺序。target 可位于 feature schema 首、中、末任意位置，禁止依赖官方 target-last 假设。

`CCE off` 固定：

```text
self.cce = None
no cce.* state_dict keys
forward strict bypass
```

F0/单变量 `C=1` 不得伪装为 CCE enabled。当前 `state_source` 的 `u_target` 与 `v_target` 正常反映 CCE 对 AMD 主干的间接影响；第三段固定为 dtype/device 正确的确定性零张量，其语义登记为：

```text
legacy_width_compatibility_zero
```

该零段只维持冻结宽度接口，不是 CrossLinear-derived context，不得输出、命名或声称存在独立 CCE context。它对未来 M7 的影响仅登记为 state source 缺少独立外生 context；本轮不设计或实现 M7。

## 7A.4 Runner、artifact 与科学身份

历史候选 implementation variant 固定为：

```text
el-amd-m4-crosslinear-cce-v1
```

runner 必须原生解析并封存：

```text
use_cce
cce_kernel_size
cce_lambda_init
cce_padding_policy
cce_input_order_policy
cce_parameterization_policy
```

v1 强制 `kernel_size=3`、`lambda_init=0.1`、`padding_policy=zero_same`、`parameterization_policy=identity_residual_delta_v1`；target 模式 input order 为 `ordered_aux_then_target`，parallel 模式为 `feature_schema_order`。config、checkpoint、manifest 必须同时封存本节来源身份、retained component、插入点、mode/order/kernel/stride/padding/dilation/groups/bias、lambda transform/raw/effective init、normalization reuse policy 与 state zero-placeholder policy。

上述稳定来源与 CCE 合同进入 scientific identity。机器绝对参考仓库/PDF 路径仅可作为本地审计信息，不得进入 comparison identity；repo URL、commit 与 SHA 等稳定字段必须进入。artifact 继续使用 schema-v2、现有 13-file checksum、hidden staging 与同文件系统 atomic publication；不得新增 schema-v3 或第 14 个文件。

summarizer 必须把旧 standard AMD/U1、旧 TimeXer TEB variants、T2 adapter/continuation、新 CCE control 与新 CCE candidate 分开，并拒绝 CCE source/config/order/gate tamper、manifest/config/checkpoint 不一致及 `comparison_config_hash + seed` duplicate spoof。

## 7A.5 From-scratch development pair

development 身份固定为：

```text
development_protocol_id = m4_crosslinear_cce_from_scratch_pair_v1

M4_CCE_CONTROL:
    CCE off
    PMCR off
    all TEB off

M4_CCE:
    CCE on
    PMCR off
    all TEB off
```

两者均使用 standard from-scratch 训练身份：全部 AMD/CCE parameters trainable；fresh Adam；learning rate=`3e-5`；weight decay=`1e-7`；standard best 从 epoch 1 开始，不使用 epoch-0 best；不使用 source checkpoint、T2 warm-start protocol 或历史 TEB lineage。同一 run 的 resume 必须 strict same-structure，并恢复其自身 model/optimizer/RNG/generator/history/best。

第十九轮已按该锁定合同完成 ETTm1 四 horizon 的 4 个 control + 4 个 Early CCE paired runs。其科学合同曾由用户锁定且前置 implementation closure 已完成，因此属于可直接执行的合同内预登记实验，无需逐个 run 或逐轮重新授权；实际负向裁决见第 7B 节导语。

## 7A.6 Checkpoint 与原子 importer

CCE 关闭时保持现有严格恢复行为。同结构 CCE resume 只允许普通 `load_state_dict(strict=True)`。从 AMD/U1 state 初始化 CCE-on 模型只能调用专用 importer，并要求：

```text
missing == complete current cce.* key set
unexpected == empty
```

importer 在写参前必须校验完整 key set、shape、dtype、task mode、C、feature schema/order、target_idx、ordered aux_idx 与 schema fingerprint。成功时只映射公共 AMD state，fresh CCE state 逐 tensor不变；任一失败时全部 parameter 与 persistent buffer 原子不变。禁止 `strict=False`、partial `cce.*`、任何 `teb.*` 权重复用、target/parallel 间迁移、不同 C/schema/feature order 间迁移，以及把 T2 warm-start lineage 用于 CCE。

## 7A.7 梯度与阶段停止线

零 delta 初始化时任务损失对 `rho` 的第一次 backward 梯度为零，这是乘法结构的预期；由于 effective lambda 初始非零，forecast-connected delta weights（包括 target 模式的 auxiliary taps）在非退化真实 batch 上必须获得 finite nonzero gradient，公共 AMD gradient 必须与 matched CCE-off control 严格相等。第一次 optimizer step 后公共 AMD 参数须与 matched control 严格相等，delta 参数移动，`rho` 不得因 task gradient或 weight decay 漂移；构造 synthetic 非零 delta 后，第二次 backward 必须证明 `rho` 可获得 finite nonzero gradient。

Early CCE 未通过 M4 adequacy gate，后续 Late CCE 也按第 7B.4 节结果失败，因此当前 CrossLinear-inspired CCE 路线已触发有限开发停止线。capability、smoke 与 development 结果均不得称为最终外生模块、最终 EL-AMD 或正式论文性能。用户随后已明确选择 Sonnet/MVCA 作为当前下一来源候选；该选择不恢复 CCE，也不授权实现 Sonnet、启动 XLinear、PMCR/P2、M5/M7 或空间模块，精确合同须经第二十一轮审计与 ChatGPT 审核后另行闭环。

# 7B. CrossLinear-inspired CCE 历史候选与失败证据（Late CCE）

第十九轮 Early CCE v1（RevIN 后、MDM 前）四 horizon paired development 已完成，按预登记六项 adequacy gate 判定为 `negative-or-negligible development signal`：development test MSE/MAE macro 与 validation MSE macro 均退化，test MSE 改善为 0/4 horizon。该结果和八个 Early CCE artifact 保持不变，不得覆盖、改写或用 Late CCE 身份恢复。

用户当时已授权 Late CCE 作为 CrossLinear 路线最后一个有限插入位置候选；本节保留该历史候选的完整工程身份、公式、实现、artifact 与裁决证据。其工程身份固定为：

```text
implementation_variant = el-amd-m4-crosslinear-late-cce-v1
control ablation_id = M4_LATE_CCE_CONTROL
candidate ablation_id = M4_LATE_CCE
development_protocol_id = m4_crosslinear_late_cce_from_scratch_pair_v1
cce_architecture = crosslinear_inspired_hidden_state_late_cce_v1
cce_insertion_point = post_pmcr_pre_ams
cce_input_representation = amd_hidden_v_local
```

该身份在执行时也只属于 M4 工程/开发候选，从未成为最终外生模块、最终 EL-AMD 或 M5 冻结结果；现仅作为失败历史身份保留。

## 7B.1 精确路由、数学与来源边界

Late CCE 复用同一个独立实现 `CrossCorrelationEmbedding`，不新建第二个 Late class。插入位置由 `AMDEnhanced` 显式路由字段决定：

```text
normalized_input = RevIN(x)
x_ch = transpose(normalized_input)
u_mdm = MDM(x_ch)
v_ddi = DDI(u_mdm)
v_local = PMCR(v_ddi) if enabled else v_ddi
v_final = LateCCE(v_local) if enabled else v_local
prediction, moe_loss = AMS(experts_input=v_final, selector_input=u_mdm)
```

standalone Late CCE development 中 PMCR 与全部 TimeXer TEB 固定关闭，因而 `v_local == v_ddi`；`post_pmcr_pre_ams` 仍是体系结构位置。现有 CCE+PMCR coexistence guard 本轮保持，不解除、不重写。Late CCE 不改变 `x_ch`、`u_mdm`、`v_ddi` 或 AMS selector，只修改进入 AMS experts 的 `v_final`。

数学继续完全复用 CCE v1：kernel 3、stride 1、zero-same padding 1、dilation 1、groups 1、bias true；`lambda=sigmoid(logit(0.1)+rho)`，全局共享 scalar `rho` 初始化为 0；`delta_weight/delta_bias` 直接零初始化且 RNG-neutral。固定正号公式为：

```text
source_hidden = gather(v_local, ordered [aux_idx..., target_idx])
delta_target = Conv1d(source_hidden, C_source -> 1, k=3)
cross_target = target_hidden + delta_target
target_new = target_hidden + lambda * (cross_target - target_hidden)
           = target_hidden + lambda * delta_target
```

禁止实现负号。target_exogenous 只写回 `target_idx`，所有非目标 hidden channel 逐元素不变；parallel_multivariate 继续以 feature schema 原顺序执行 `C -> C`。不得增加 normalization、patch、PE、attention、额外 gate、FFN 或 CrossLinear forecasting head。

来源表述只能是 `CrossLinear-inspired hidden-state / late cross-correlation embedding adaptation`。Late kernel 的 lag `-1/0/+1` 表示 AMD 隐状态时间位置之间的局部相关修正，不得表述为原始物理变量数值的一步 lead-lag，也不得声称与原版 CrossLinear 的输入和插入方式完全相同。

## 7B.2 State source、参数与恢复隔离

Late 路线保持冻结宽度接口：

```text
state_source = concat(
    v_final[:, target_idx, :],
    u_mdm[:, target_idx, :],
    legacy_width_compatibility_zero,
)
```

第一段反映 Late CCE 后的 target hidden；第二段保持原始 `u_mdm`；第三段仍是 dtype/device 正确的确定性零占位。总宽度不变，不得称零段或 CCE 为独立 `exo_context`，本轮不设计 M7 StateAdapter。

Late target 参数量仍为 `3*C_source+2`，parallel 为 `3*C*C+C+1`。CCE-off 固定 `self.cce=None` 且无 `cce.*` keys；CCE-on 固定恰有 `cce.delta_weight`、`cce.delta_bias`、`cce.rho`。初始化 output、AMD prediction、MoE、selector input 与 state_source 必须和 matched control 位级相等；第一次 production backward 要求 aux delta taps finite/nonzero、target taps finite、`rho.grad==0`，公共 AMD 与 selector 路径 gradient 和 control 位级相等。

以下字段必须同时封存到 resolved/scientific/comparison config、checkpoint 内嵌 metadata、manifest candidate contract、resume mismatch 与 summarizer：

```text
cce_architecture
cce_insertion_point
cce_input_representation
```

即使 Early/Late 的 `cce.*` key 和 shape 相同，也必须在写入参数前依据 variant、route、mode、schema/order 与 candidate identity 拒绝交叉恢复；普通 `strict=True` 能读取 tensor 不代表科学结构兼容。Late same-structure resume 才允许 strict restore。control→candidate、target↔parallel、不同 C/schema/feature/target/aux order、partial/unexpected/shape/dtype mismatch 都必须原子拒绝。Late 是 standard from-scratch pair，不得继承 AMD/U1/T2 adapter checkpoint 或 lineage。

## 7B.3 八 run development 与停止线

ETTm1 development-only 实验固定为 horizon `96/192/336/720`，每个 horizon 顺序运行 `M4_LATE_CCE_CONTROL` 后 `M4_LATE_CCE`。共同合同逐字段复用第十九轮 Early pair：MS/OT、target_exogenous、feature order `HUFL,HULL,MUFL,MULL,LUFL,LULL,OT`、target 6、ordered aux 0--5、seq_len 512、seed 2024、10 epochs、batch 128、Adam lr `3e-5`、weight decay `1e-7`、`n_block=1,alpha=0,mix_layer_num=3,mix_layer_scale=2,patch=16,norm=true,layernorm=true,dropout=0.1`；PMCR/TEB off，全部参数 from scratch，best 从 epoch 1 开始，无 source/warm-start/adapter/continuation/epoch-0 best。

artifact 使用独立 root：

```text
artifacts/m4-development/ettm1-stage-h-crosslinear-late-cce-v1
```

继续使用 schema-v2、13-file checksum、hidden staging 与 atomic publication，不创建 schema-v3/第 14 个文件，不覆盖第十九轮 artifact。summarizer 必须把 Late control/candidate 与 Early CCE、旧 standard/TEB/adapter/continuation 分开，并拒绝 route/source/config/checkpoint tamper 与 duplicate scientific identity。

adequacy gate 不得事后改变，只有六项全部满足才是 `positive development signal`：test MSE macro 更低、test MAE macro 不高、至少 3/4 horizon test MSE 改善、validation MSE macro 不高、改善超过舍入噪声且不由单一 horizon 驱动。任一失败即登记 `negative-or-negligible development signal`，并正式停止：

> 当前 CrossLinear-inspired CCE 路线在 M4 有限开发中失败。

该段记录实验前预登记的裁决边界：失败后不得自动调 kernel/lambda/gate、再换插入点、转向 Sonnet/XLinear、启动 PMCR/P2 或进入 M5；即使当时取得 positive，Late CCE 也只会成为 CrossLinear 路线的 leading development candidate，不会自动进入 M5 或启动 P2。实际结果与当前停止状态见第 7B.4 节。


## 7B.4 实际 paired development 裁决

Late CCE production capability 已由 commit `43403f6c7f38b06a6cb5b62eb6f554c9ac215c9b`（parent `26f285d8e4dc0b9f250584cadefc906fb5abf006`）提交并推送；local/tracking/live remote 三端闭环后，才从该 clean HEAD 启动固定八 run。四 horizon control/candidate 均完成 schema-v2、history 1--10、13-file checksum 与原子发布；source fingerprint 为 21-file `adba794cdbc03b6d83a7c89f40d95bb5bf8163d2d32e23d530deff674e566005`。

ETTm1 结果只用于 development，不是正式论文结果。matched-control 对比中，Late CCE 的 development-test MSE macro 为 `0.047978709147`，高于 control `0.047930255147`（`+0.101093%`）；test MAE macro 为 `0.164059503280`，高于 `0.164051297863`（`+0.005002%`）；test MSE 改善为 `0/4` horizon；validation MSE macro 为 `0.079832489453`，高于 `0.079681071679`（`+0.190030%`）。六项预登记 adequacy 条件全部失败，h720 test MAE 的单项 `-0.033576%` 不改变总体裁决。

因此 Late CCE 判定为 **negative-or-negligible development signal**，并正式执行停止线：

> 当前 CrossLinear-inspired CCE 路线在 M4 有限开发中失败。

Early 与 Late CCE 的工程实现、永久测试和 development artifact 作为可复核负向证据保留，但不升级为最终外生模块、最终 EL-AMD 或 M5 冻结结构。不得继续调 kernel/lambda/gate 或再换 CCE 插入位置。用户随后已明确选择 Sonnet/MVCA 作为当前下一来源候选，XLinear 尚未被选择；Sonnet/MVCA 的具体范围、插入点、训练协议与 variant 仍待审核和后续 canonical 精确合同闭环，在此之前不得实现，也不得启动 PMCR/P2 或进入 M5。M4 继续保持 In Progress。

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

§8.1–8.3是历史M3/CCE接口与当时审核记录，不指导第四章选型，也不恢复旧接口资格。原第三章代码、状态与审核不改。

## 8.1 历史 M3 前向流程

本小节只保留 `el-amd-pmcr-teb-v1` 的历史工程合同，不代表当前存在已选定的 M4 外生模块候选。

```python
x_norm = RevIN_norm(x)
# [B,T,C]

x_ch = x_norm.transpose(1,2)
# [B,C,T]

u_mdm = MDM(x_ch)
# [B,C,T]

v = u_mdm
for block in DDI_blocks:
    v = block(v)

if use_pmcr:
    v = PMCR(v)

v_local = v
exo_context = v_local.new_zeros((v_local.shape[0], teb_context_dim))

if use_teb:
    v_final, exo_context = TEB(
        hidden=v_local,
        normalized_input=x_norm,
    )
else:
    v_final = v_local

pred_all_norm, moe_loss = AMS(v_final, u_mdm)
pred_all = RevIN_denorm_all(pred_all_norm)
pred = select_target_or_all(pred_all, task_mode, target_idx)
```

固定双输入语义：

```text
AMS experts  <- v_final
AMS selector <- 原始 u_mdm
```

不得让 DDI 重新接回 `x_ch`，不得把 PMCR/TEB 后的表示送入 selector，也不得先切出单通道再调用通用 RevIN denorm；单目标必须先完成全通道反归一化，再按 `target_idx` 选择 `[B,H,1]`，parallel 输出保持 `[B,H,C]`。

不得再出现：

```text
h = x_ch 后送入 DDI
```

## 8.2 历史M3 return_state_source与当时StateAdapter建议（非v10接口）

第三章增强模型只公开 M0-B 已冻结的原始状态源接口，不直接返回未训练的 `StateProjection` 或 `H_time`：

```text
v_target     = v_final[:,target_idx,:] # [B_region,T]
u_target     = u_mdm[:,target_idx,:]   # [B_region,T]
exo_context  = TEB 目标上下文或确定性零张量
             # [B_region,teb_context_dim]
state_source = concat(v_target,u_target,exo_context)
             # [B_region,2*T+teb_context_dim]
```

调用合同固定为：

```python
pred, moe_loss, state_source = model(
    x,
    return_state_source=True,
)
```

`target_idx` 必须显式提供并经过范围校验；TEB 关闭时，`exo_context` 必须是 dtype/device 正确的确定性固定零张量。`return_state_source=True` 只增加返回值，不得改变预测或 MoE loss；默认调用仍返回 `(pred, moe_loss)`。

2026-09-07 当前状态接口边界：TEB 关闭时继续使用 `state_source = concat(v_final_target, u_mdm_target, zero_context)`，shape 为 `[B,2*T+teb_context_dim]`。第三段是兼容零占位，不是有效外生摘要；S2 经预测路径影响前两段，不等于产生独立 exo_context。M5 冻结后，在 M7 依据最终时间模型落实状态适配器及其后续训练监督；下方 StateAdapter 公式及 `d_s=16/state_dim=32` 仅保留为历史建议，不是当前已锁定的新公式、宽度或训练协议。本轮不恢复失败 TEB、不添加 Sonnet global/context head、不删除零占位、不修改 state keys/宽度，不实现 H_time、Graph Mode 或空间模块。

M3 仍不创建 `StateProjection`、`StateAdapter` 或 `H_time`。到 M7 的第四章 Graph Mode 才允许新增并训练独立 StateAdapter，以 `state_source` 为输入：

```text
s_v = Linear_v(LayerNorm(v_target))
s_u = Linear_u(LayerNorm(u_target))
s_e = Linear_e(exo_context)
H_region = MLP(LayerNorm(concat(s_v,s_u,s_e)))
H_time = reshape(H_region,[B,N,state_dim])
y_time = reshape(pred,[B,N,H_out])
```

该 StateAdapter 必须属于第四章模型及其 checkpoint，并参与训练；不得把随机、未训练投影冒充第三章 EL-AMD 输出。推荐 `d_s=16`、`state_dim=32`，最终值只依据训练/验证集确定。

## 8.3 历史 Early CCE v1 forward 与 fixed-width state

`el-amd-m4-crosslinear-cce-v1` 的历史实现插入顺序固定为：

```text
normalized_input = RevIN_norm(x)
x_ch             = transpose(normalized_input)
x_cce            = CCE(x_ch)
u_mdm            = MDM(x_cce)
v_final          = DDI(u_mdm)
                  -> PMCR?  # 该历史 CCE pair 固定 off
                  -> TEB?   # 该历史 CCE pair 固定 off
pred             = AMS(v_final, selector=u_mdm)
```

CCE-off control 在同一位置严格旁路，`self.cce=None` 且无 `cce.*` state。CCE-on 的零 delta 初始化必须使 `x_cce` 与 `x_ch` 逐元素相等；因此 matched control 与 candidate 的 prediction、MoE loss 和 state source 在初始化时严格相等。

该历史 Early CCE 路线使用冻结宽度接口：

```text
u_target = u_mdm[:,target_idx,:]
v_target = v_final[:,target_idx,:]
legacy_width_compatibility_zero =
    v_final.new_zeros([B,teb_context_dim])
state_source =
    concat(v_target,u_target,legacy_width_compatibility_zero)
```

`u_target` 与 `v_target` 可以承载 CCE 的间接影响；第三段只维持历史宽度和 dtype/device 合同，不是 CrossLinear-derived context 或独立 CCE context。M7 之前不得据此设计、创建或训练 StateAdapter。

# 9. 第三章实验设计

本节保留第三章早期实验规划与当时协议/资源证据，当前采用范围以现有实验索引的七实验map为准，不据旧清单增加M6任务或替换已完成主表。§9.6.2单独更新为现行M7预算边界，其折叠旧情景不是第四章执行许可。

原先按target_exogenous与M-to-M划分正式矩阵的规划，已由用户确认的统一MS精确合同替代；六数据集字段选择及共同lookback已确认，保留两组既有baseline清单和原消融覆盖范围，不扩增模型、目标或消融。字段确认、Not verified元数据、未实现接口及实验授权分别登记，不能将本轮合同确认视为正式矩阵可执行。

本节及后续第四章规划中未带 variant 后缀的 “EL-AMD”，统一表示由 M5 最终冻结的第三章增强时间模型。它是项目/模型族名称，不等同于当前任何候选；S2 仍仅为 M4 leading development candidate，Sonnet+PMCR/P2 组合尚未实现或授权。正式 variant 与模块角色须在 M5 冻结，不能用无后缀名称暗示已入选。

## 9.1 必做数据集

六数据集均采用已确认的多变量历史输入、单个指定目标输出MS合同，原fold/horizon数保持；下表index均为去掉时间列后的0-based feature index：

| 数据集 | 唯一目标与确认状态 | 输入长度 / 预测合同 | 作用 |
|---|---|---|---|
| UrbanEV | volume，index=0；User confirmed，沿用既定合同 | T=12；label_horizon=3/6/9/12；model_pred_len=1；6 folds、全部区域；F4主表及既有输入消融 | 核心EV场景；正式执行仍待冻结 |
| EPF-PJM | price ↔ 原字段OT，index=2；项目双向字段映射User confirmed，不改CSV | T=168→完整24步；原历史输入；F=1、时间顺序70/10/20取整及无rolling/retraining见§5.5 | 锁定TimeXer版本/端点；论文级可得性按M5 §16接受，vintage及转换限制披露；正式训练仍待授权 |
| ETTh1 | OT，index=6；User confirmed，沿用已核验字段与数据版本 | T=512；H=96/192/336/720，完整区间 | 标准benchmark；新正式接口仍待验收 |
| Weather | T (degC)，index=1；字段选择User confirmed | T=512；四个H，完整区间 | 原记录建窗，时间非递减；重复及非严格10分钟限制按M5 §16披露 |
| ECL | OT，index=320；字段选择User confirmed | T=512；四个H，完整区间 | 作者benchmark 321列身份已证；仅标准化评价，转换/物理单位限制披露 |
| Exchange | OT，index=7；字段选择User confirmed | T=96；四个H，完整区间 | 作者benchmark 8列槽位已证；币种/报价方向未知披露，不作交易解释 |

完整dataset/version、target/index/unit、ordered aux、shape与split/scaler证据沿用M4 §49.3，当前来源/准入以M5 §§15–16为准，§50保留历史事实；上述T值现为同任务各比较模型的共同历史长度合同，不套用其他论文的T或仅末时刻指标。目标不由test、相关性排名或模型效果选择，当前用户批准以已核验ECL/Exchange基准列身份开展标准化比较，未知业务解释必须披露；不猜物理单位或币种。M4 development仅用UrbanEV fold6，正式六fold汇总不扩增P2范围。

最低正式范围仍为 UrbanEV + EPF-PJM + ETTh1 + Weather + ECL + Exchange。Solar、其他 EPF 市场仍是另行授权的可选扩展，不计当前默认资源情景；ETTm1 仅为 development，不进入 M6 正式主表。不得为了适配 S2 减少数据集、fold、horizon 或历史变量。

## 9.2 Baseline

统一 MS 不合并或扩大原有两组模型名单：

| 适用数据集组 | 8 个训练模型，保持原数量 |
|---|---|
| UrbanEV / EPF-PJM | DLinear、PatchTST、iTransformer、TiDE、TimeXer、ModernTCN、AMD-Concat、EL-AMD |
| ETTh1 / Weather / ECL / Exchange | DLinear、PatchTST、iTransformer、TimeMixer、ModernTCN、TimeXer、AMD（同输入 MS 输出适配）、EL-AMD |

TiDE本轮Deferred：保留在完整规划名单，UrbanEV/PJM当前分别推进其余7模型；标准四域仍8模型。仅暂缓TiDE对应25 runs，不新增替代模型。作者源码smoke中的AMD-upstream只作参考，实际A和不可变baseline不变；完整Sonnet只核对S2来源，不能作为新增正式比较模型或代替项目S2/J证据。

Last Observation 仍仅在 UrbanEV 单列评价，不计神经网络训练。第二组 TimeXer 的原 parallel 路径拟改为目标外生路径：features=MS、n_vars=1、显式目标末列映射；这是新任务适配，不重命名旧 TimeXer-parallel 结果。保留 TimeMixer，不因统一 MS 而向第二组添加 TiDE，也不添加完整 Sonnet、XLinear 或其他模型。

同一dataset/target/horizon/fold按§5.5统一lookback、信息集、split/scaler、mask、目标损失及指标聚合，并统一epoch/停止规则与共同优化配置；batch/eval batch及初始LR仅外部baseline按§5.5/ M5 §17已确认来源层覆盖，AMD家族保持原表。各模型可保留有来源的原生hidden/layer/patch/kernel等结构项，但每任务每模型单配置、0额外搜索；本次允许上述有限模型专属batch/LR，不新增搜索或暗中增加验证机会。AMD家族同任务公共骨干/共有模块匹配初始化，主表A/J与消融配置兼容时引用同一run。六域主表保留同输入AMD与最终增强模型；用户本次已明确冻结J为EL-AMD，执行身份保留J，正式结构身份为el-amd-s2-thls-v1。正式适配缺口继续按M5登记，来源默认值不是已批准结构表缺项的替代证据。

## 9.3 消融矩阵：当前角色与历史 identity 分离

未来正式消融按 M5 最终冻结的“外生模块”“局部模块”描述，不让历史 Global TEB 或 parallel-TEB 冒充未来结构：

| 当前正式规划角色（尚未注册新 ablation identity） | 已确认覆盖范围 | 比较问题 |
|---|---|---|
| 同输入 AMD / AMD-Concat | 六数据集主表已含 | 基线 |
| 仅最终冻结外生模块 | UrbanEV F4全部6fold×4H | 核心场景外生模块独立贡献 |
| 仅最终冻结局部模块 | UrbanEV F4全部6fold×4H | 核心场景局部模块独立贡献 |
| 最终冻结完整 EL-AMD | 六数据集主表已含 | 完整模型收益 |

全部消融只在UrbanEV：F4完整A/N/S/J模块消融中，A/J直接引用主表同run，只新增N/S；输入消融为A/J双方F1–F4，F1–F3各新增训练、F4各复用主表。§13仅恢复§12撤下的AMD/F1–F3共72个计划，不恢复F0或任何PJM TargetOnly，不增加替代实验。其他五域只有既定主表；六域主表只能检验完整模型表现，不能证明每个模块跨六域独立有效。M4旧artifact不得升级、改purpose/manifest或跨协议恢复；不为换阶段/表格重训。

F0=volume-only字段定义、旧代码能力和合法合成工程测试保留，但不产生当前正式run、probe代表或评价表行。J/F0非法且不以N/F0替代；主比较和模块消融均F4，A/J输入范围见§9.4。同组不能改变输入顺序、fold、scaler、训练政策或评价流程。

历史 identity 仅供追溯，含义不重定义：U0=AMD-TargetOnly、U1=AMD-Concat、U2=U1+TEB、U3=U1+PMCR、U4=M3 Global TEB v1+PMCR v1 完整工程候选；旧 parallel 消融 M0=AMD、M1=AMD+PMCR、M2=AMD+parallel-TEB、M3=AMD+PMCR+parallel-TEB。此处 M0–M3 是旧消融编号，与工程 milestone 不同。已有实现、测试、hash、checkpoint 和结果保留；新 MS 正式角色需独立 identity，不复用这些编号暗示换了任务或模块仍属旧协议。

## 9.4 UrbanEV 辅助变量消融

| input_variant | 输入 | C / aux | 当前角色 |
|---|---|---:|---|
| F0 | volume only | 1 / 0 | 仅定义/历史能力，不产生正式任务 |
| F1 | volume + calendar | 6 / 5 | A/J同输入消融 |
| F2 | F1 + e_price + s_price | 8 / 7 | A/J同输入消融，与F3并列 |
| F3 | F1 + weather | 9 / 8 | A/J同输入消融，与F2并列 |
| F4 | volume + calendar + price + weather | 11 / 10 | A/J输入消融各复用主表；A/N/S/J模块消融 |

F0的compact tensor只有`volume`，`target_idx=0`、`aux_idx=()`。J/S必须有非空有序aux；J/F0在配置/声明阶段明确拒绝，不能自动关闭S2仍叫J，不能用零辅助或复制目标伪造合法输入。当前正式表不产生F0行，旧F0上J的N/A事实不变。

F1–F4保持canonical字段顺序，volume为第0通道，其余为非空有序aux。F2与F3不是逐级加字段。每个F1–F4内A/J的字段/顺序、目标、scaler、fold、标签、训练及评价完全一致；A关闭增强模块，J同时启用S2/THLS。沿既有独立模块RNG子流隔离策略匹配公共AMD初始化，使用独立且同序的数据generator，不仅以seed相同代替匹配条件。汇总按相同输入方案给A/J对照，不新增run或择优统计。F4主表、模块表、输入表引用同一run。schema继续`ch3-target-ms-formal-v2`/`input_variant`，只更新真实任务/配置指纹；旧M4/封存证据不追改。

报告拆为两个 panel：

- 模块表：UrbanEV F4 A/N/S/J，A/J引用主表，只新增N/S。
- 输入表：UrbanEV A/J各F1/F2/F3/F4，双方F4引用主表；不生成F0或PJM TargetOnly表。

## 9.5 模块验收线

用户本次确认以“正式协议优先”替代旧冻结前多域模块效果筛选、0.5%安全/新practical-effect前置；不新增完整M5性能筛选矩阵，不声称旧门槛已满足。M5冻结前须完成正式协议/配置与必要工程验收准备：目标/信息集、身份/恢复、train-only scaler、test隔离、指标/选择及执行配置可核验；涉及结构适用性的事实或配置冲突必须先解决，其他未闭环任务保持blocked。随后依据既有开发证据与明确风险接受，提请用户另作最终结构冻结决定。协议确认或loader通过均不等于冻结J。

M6按§9.3/§9.4完成六域主表、UrbanEV F4独立/组合模块及A/J的F1–F4同输入消融，逐任务报告效果、负交互及参数/耗时等代价，不承诺正收益、不增新量化效果门槛。冻结结构不等于效果Passed；无独立模块外部域实验时不声称跨域单模块有效；负向结果保留并收缩论文论断，不按dataset/H替换模型或自动调参重训。

formal seed=[2024]、std=N/A、随机初始化稳定性Not evaluated保持；fold/H差异不替代seed方差。M4 development及ETTm1 development-test不能进入正式未见test主表，不改旧身份/manifest或旧失败gate；新正式test仅在M5明确冻结后按批准任务执行。两个模块实际有效性仍待正式证据，不以关闭模块冒充“两模块已验证”。

## 9.6 正式实验资源预算与效率预检

本节历史资源情景保留；当前有效授权为已冻结J和现有495个正式run/最多5340 run-epochs，M5已收口、M6进入用户分模型启动准备。可选扩展、额外seed和新增搜索不在本次授权内。第三章矩阵与统一训练合同依§5.5/§9.1–9.5；formal seed=[2024]，多seed稳定性Not evaluated。工程/失败成本、效率预检及正式训练分别授权，旧P2等历史预算不转为新额度。

证据标签统一为：**Measured**＝已有实际运行记录或现场只读观察（注明来源和限制）；**Extrapolated**＝依据已测数据外推；**Scenario**＝条件性算术情景；**Unknown**＝尚无可靠测量或合同未定。不能把后三者写成实测均值、性能结论或保证上界。

### 9.6.1 第三章任务数与完整消融情景

依据§9.1–9.4，含Deferred TiDE时每个主表panel包含8个训练模型；当前UrbanEV/PJM暂推进7个，四标准域8个。六数据集采用用户已确认的统一MS合同，两组保留各自既有模型清单，不新增替代者或目标任务。下列仍是条件性资源核算，不代表被blocked的正式任务已可执行。

| 任务域 | configurations / model / seed | 条件与边界 |
|---|---:|---|
| UrbanEV | 6 fold × 4 horizon = 24 | 正式主表按 F4 情景核算 |
| ETTh1、Weather、ECL、Exchange | 4 数据集 × 4 horizon = 16 | 统一MS及每个数据集一个指定字段已确认；原H不变，元数据/接口缺口仍保留 |
| EPF-PJM | F_PJM=1 | 无rolling/retraining；项目切分政策见§5.5，数据事实缺口不核销 |
| Last Observation | 不计神经网络训练次数 | 单列评价成本，仍按既定适用任务评价 |
| ETTm1 | 不进入 M6 正式主表 | 仅为 development，M4 成本另计 |

主比较训练数为 **N_main = 8 × (40 + 1) = 328**，当前S=1、seed=2024、F_PJM=1已确认。MS不按输出变量数C缩减次数。以下多seed数仅为未授权历史扩展情景：

| seeds S | 1（当前默认） | 3（未授权扩展） | 5（未授权扩展） |
|---|---:|---:|---:|
| 主比较 trains，F_PJM=1 | 328 | 984 | 1640 |

**历史§9时点的545规划快照（已被本节下方423/448规划替代，不再执行）**：当时主表F4，模块消融集中UrbanEV，原输入/TargetOnly保留：

| 组成 | 新增 trains / seed，F_PJM=1 | 去重依据 |
|---|---:|---|
| 主比较 | 328 | 已含 AMD / AMD-Concat 与完整 EL-AMD |
| UrbanEV N/S模块消融 | 2×24 = 48 | A/J已计主表；其他五域不默认N/S |
| UrbanEV/PJM target-only | 24+1 = 25 | 保留原覆盖，不扩增四标准域TargetOnly |
| UrbanEV F1–F3，AMD-Concat / EL-AMD | 3×2×24 = 144 | F4 已在主表，F0 已在 target-only 角色，不重复计数 |
| 合计 | **545唯一runs** | 单配置、seed2024；同run跨表引用 |

按dataset核算：UrbanEV408×10=4080 run-epochs；PJM9×最多20=最多180；ETTh1/Weather/Exchange各32×10=各320；ECL32×20=640。合计545 runs、最多5860 run-epochs。F0上J为N/A；不额外相加旧M5的112+4F筛选包，不沿用旧579或463剩余数。原568+11F/579属于已被替代的六域模块消融规划，历史时延记录不因此改写。

可选F0+PMCR、额外市场/Solar、效率预检及M4 development不在545内；额外配置搜索=0，必要工程/失败成本另列。兼容的正式主表与消融引用同一run，不为换表/阶段重训；旧development/parallel artifact不得改名复用。未知窗口/步骤/实测耗时仍Unknown，1.4只可标并发假设，不据旧耗时情景承诺工期。

**历史三包规划（已被下方按模型分组取代，不再作为启动规则）**：上列545/5860为含TiDE完整规划；TiDE只在UrbanEV/PJM，暂缓24+1=25 runs、24×10+1×20=最多260 run-epochs。当时520 runs/最多5600如下，均为规划而非正式训练授权：

| 独立用户启动包 | 唯一runs | 最多run-epochs | 范围 |
|---|---:|---:|---|
| 包1 | 82 | 920 | A/J六域主表，2×(24+1+16) |
| 包2 | 221 | 2500 | 其余非TiDE baseline主表：5×25+6×16 |
| 包3 | 217 | 2180 | 剩余消融：UrbanEV N/S48＋TargetOnly25＋F1–F3 A/J144 |
| 当前推进合计 | **520** | **5600** | 同run跨表引用，不重复训练 |

上表历史规则原为包内自动、包间不自动启动；本轮由以下模型组规则整体取代。PJM fit不再列Unknown：F=1与时间顺序70/10/20取整已确认，版本端点与窗口已在M5 §§15–16闭环，论文级可得性按用户确认范围接受；逐条vintage及转换限制仍披露，实测步骤耗时未取得。1.4只是历史并发假设；TiDE暂缓不计消耗或完成，M4旧artifact不升级。

| 当前独立用户启动模型组 | 唯一runs | 最多run-epochs |
|---|---:|---:|
| AMD/A（六域主表及UrbanEV F1–F3；PJM仅MS） | 113 | 1180 |
| J（主表及UrbanEV F1–F3；F0 N/A） | 113 | 1180 |
| DLinear、PatchTST、iTransformer、ModernTCN、TimeXer，各自一组 | 各41 | 各460 |
| TimeMixer（四标准域） | 16 | 200 |
| N、S（各自仅UrbanEV F4） | 各24 | 各240 |
| 当前合计 | **495** | **5340** |

当前独立核算：六域主表303＋UrbanEV N/S额外48＋A/J F1–F3额外144＝495；UrbanEV360×10、PJM7×最多20、ETTh1/Weather/Exchange各32×10、ECL32×20＝最多5340 run-epochs。TiDE25/最多260 Deferred，含暂缓完整规划520/最多5600。当前含TiDE的520集合与§11旧520不同，不凭相同计数接受旧计划/许可。§12曾撤下97计划，本次仅恢复AMD/F1–F3的72个；F0的24个及PJM TargetOnly 1个不恢复。447/4860包含非法J/F0，是错误建议，不能登记为用户曾批准。历史产物/失败日志不删。

原规则为用户每次启动一个模型组，组内按dataset→UrbanEV input_variant→固定H/fold波次执行，不跨数据集/输入方案补位、不自动启动下一模型。2026-09-30用户明确授权仅对剩余DLinear→iTransformer→ModernTCN→TimeXer→N→S六组，由用户一次启动总队列，按原波次顺序执行并在每组真实退出、技术核验通过后自动衔接下一组；不等待逐组人工结果审核。任一技术失败或STOP停止后续，不自动重试。项目GPU互斥锁禁止两个模型入口同时占同一GPU，总队列锁与GPU组锁分开持有。原独立启动历史保留；本次总队列不改变科学合同或允许结果驱动调参。A/J主表run直接被消融引用；训练表、信息集、seed2024/0搜索及正式test冻结边界保持。

**第三章正文范围及完整工程矩阵（2026-09-30用户决定）**：正文主要数据集介绍、主结果表与分析围绕UrbanEV、PJM、Weather、Exchange。UrbanEV是核心EV充电需求预测；PJM是电力市场电价预测，目标price↔OT/index2，不称负荷预测；Weather/Exchange用于不同领域时间序列预测适用性。ETTh1/ECL/NP/BE/FR/DE不进入正文主结果表，但已有结果及全部已批准训练任务保留，不调整参数或执行顺序，不缩减为180任务。此为当前正文呈现范围，不倒写为最初全部评测范围；“学校每章不超过四个”尚未核实，不作为硬性校规。不同数据集不求总平均，域内fold/H汇总沿原合同；UrbanEV输入消融F1–F4、F4上的A/N/S/J模块消融保持，无F0或新增消融，J冻结身份和第四章路线保持。Informer/Autoformer未获批准替换或新增。

完整矩阵仍为552目标任务/6240目标run-epochs，含TimeMixer已批准重复尝试上限568/6440。剩余六组228任务/最多2640 run-epochs、7,438,600 optimizer steps、73波：前四模型各45/540，N/S各24/240；四市场追加在前四模型原组末尾。DLinear/iTransformer/TimeXer为15波，ModernTCN为16波（ECL q2两波），N/S各6波q4；PJM及四EPF市场均q1，其余已接受q4。总控制器不计作训练run。每组技术完成标记与结果审核分离，完整权重/科学结果审核在总队列结束后统一办理；实际启动仍须修后字节审核、统一closure及匹配总许可/六子许可。实施与41-run审计范围见唯一M6 §5.14。

### 9.6.2 第四章预算：现行合同入口与历史情景

M7原216项、后续各版主模型及当版消融的现行合同和独立预算见§10–16；本批v4的32项已完成，计划上限2500 run-epochs/992400 updates，实绩2418/983500。承接模型不自动继承第三章训练配方；本轮不生成正式AUTH或启动。窗口/update预算由实际数据前缀和已批准batch计算，M7最新q1/T2资源采用及启动边界见§15–16。

以下仅保留旧情景与第三章历史成本记录；其矩阵、参数和“路线不变”等语句均无当前M7效力，不是新候选池或执行要求。

<details>
<summary>旧§9.6.2资源情景及历史缺口原文（非当前M7许可；其中阶段号为旧编号）</summary>


第四章单独核算（Scenario，当前 S=1、formal seed list=[2024]）：若 CHARGED 每城市仅一个正式切分、UrbanEV 主比较仍为 8 模型，且可复用完全匹配的 24 个第三章 S0，则新增主比较约为 **24×7 + 6×6 + 2×6 = 216 trains / seed**。三项分别是 UrbanEV 新增 7 模型、CHARGED 六城市各 6 模型、PEMS04/08 各 6 模型，依据 §10、§15–16。复用须任务、数据切分、输入输出、最终模型与训练身份等完全一致；任一条件不成立时重算，不能默认扣除 S0。

PEMS 未来 12 点是一次多步输出任务，不乘成 12 次独立训练。216 是名义 model/task/seed 主比较计数；空间消融、图构建、时间/空间训练阶段及辅助目标另计，不能把多阶段的实际 fit 次数或耗时隐藏在该数中。第四章总小时为 **Unknown，待本域管线校准**，不凭第三章时间模型外推，也不与时间模型耗时合并冒充实测。

目前覆盖缺口只登记，不因资源表而自行补实现：

- 原M-to-M规划与S2单目标数学之间的不一致已按用户确认的MS精确合同调整，字段选择不再待用户确认；Weather/ECL/Exchange/PJM按M5 §16细分版本事实、接受范围与未核业务解释，旧复合metadata阻塞已被精确新合同替代。S2公开runner/summarizer仍只锁定ETTm1/UrbanEV development身份，正式接入、完整H指标与冻结前test隔离仍需工程验收，不能称覆盖缺口已全部解决。
- EPF-PJM F=1、无rolling/retraining保持；限定train/validation前缀连通已通过。T168/H24/B128：train36500窗、285整批丢20；validation5219窗尾99；test10460窗尾92只作算术。论文级as-of依据与逐记录审计未做必须分开，不能据用户接受把未知forecast单位写成已验证。
- Sonnet+PMCR/P2 组合尚未实现、尚未授权；P2 specification review 不解除组合 guard。
- 正式epoch/早停与搜索合同现已确认于§5.5，相关接口/验收及正式执行预算未自动获批；不是继承M4旧开发身份。

MS精确合同与P2有限依赖调整已获用户确认；不得为补齐资源表重选目标、改成S-to-S、添加parallel Sonnet、恢复失败TEB或减少数据集。P2工程已获条件性授权，MS文档closure已完成；A/B最小接口已有实现、定向测试及单批证据（完整回归有受访问政策限制的skip，见M4 §51），ChatGPT implementation review=Passed且Git closure已完成；候选C production implementation complete、engineering gate=Passed，ChatGPT final implementation review=Passed且Git closure已完成（2f0bd489b7ebd408fba359811fe580984895fe10；有限工程范围见M4 §52.6–52.9）。M4 §§47.6–47.8原24-run现已完成；ETTm1两个安全gate Passed，UrbanEV完整性Passed、两个主效果gate Not passed，P2整体development adequacy=Not passed并停止该序列（M4 §55）。未参与下一轮两项P2 development任务的正式缺口继续blocked，不阻塞该有限工程范围；未实现模型/管线在效率预检中标blocked，不为profiling提前实施。S2结论、第四章路线与state_source/零context/M7边界不变。

</details>

### 9.6.3 完整 run 成本、现有证据与时间敏感性

完整 run 成本口径为：

~~~text
T_run = T_prepare
      + sum_epoch(T_train + T_validation)
      + T_final_evaluation
      + T_save_and_verify
~~~

prepare 包括必要的数据/模型准备；save/verify 计入各次 checkpoint 写入、最终保存及校验且不重复计费。H2D、数据预取与计算可能重叠，分项应注明计时范围，不把重叠分项直接相加；以完整 run 墙钟核对。final evaluation 仅指该阶段获准的数据边界：M4 UrbanEV 仍仅 train/validation，正式 test 不参与效率参数或模型选择。

必须分别记录串行等效工作量（各任务在独占条件下完整耗时之和）、实际 GPU 占用小时（按每张物理 GPU 的占用区间并集计时，再跨卡求和）和任务组墙钟时间（makespan）。并发进程重叠时长之和不是物理 GPU 占用小时；排队时间另列，GPU 利用率也不能替代占用时长或完成时间。

| 证据标签 | 已知资源数值 | 来源与适用限制 |
|---|---|---|
| Measured（继承历史记录） | ETTm1 8 runs = 5087.140 s；UrbanEV 8 runs = 31282.383 s；源记录总计 36369.524 s = 10.103 h | M4 §46.3 的 Sonnet paired development 资源记录；非本轮测量，不是正式全矩阵均值或并发 GPU 占用计量 |
| Measured（复用已审审计） | P2三臂ETTm1 Stage 1：12 runs、120 run-epochs；串行launcher墙钟7897.697474479675 s≈2.194 h，各run duration之和7828.4727437496185 s≈2.175 h | M4 §54.2的已封存resource-totals.json；两种时长分列，不冒称物理GPU独占占用小时；不是UrbanEV实测 |
| Extrapolated | P2 三臂约 14.49 h（历史规划值） | M4 §47.8以旧AMD control：ETTm1 40.220 min、UrbanEV 249.620 min，各乘三；不是P2实测或保证上界；ETTm1已完成，UrbanEV已完成，实际阶段墙钟另列，不将旧外推当实测（M4 §55） |
| Measured（复用已接受审计） | UrbanEV Stage 2：12 runs、120 run-epochs；launcher墙钟45795.64994764328 s（12.7210138743 h），run时长和45741.647010564804 s | M4 §55所列审计证据根的final/resource-totals.json；仅串行任务墙钟/工作量，不是物理GPU独占小时、正式矩阵均值或并发实测 |
| Scenario | 串行预留约 22 h | M4 §47.8 的约 1.5 倍余量建议，非保证上界、非预算授权或自动强杀时限 |
| Extrapolated | 六折四 horizon、AMD 10 epoch 约 14.6 h | M1 §12/§21 的训练窗口比例 × M4 §47.8 四个 UrbanEV AMD control 的 249.620 min，推导如下 |
| Unknown | 正式各 dataset/model 的完整 run 均值、epoch/早停、资源峰值与调度效率 | 待经审核的效率预检及正式协议冻结；不能用上述开发记录代替 |

源记录的两个已显示秒数小计之和为 36369.523 s，与总计显示值相差 0.001 s；保留原记录并注明显示精度差异，不重算旧指标、不改写历史资源表。

M1 §12 的六折 train split 长度为 576/1171/1747/2342/2937/3475，T=12，H=3/6/9/12。按 W=max(0, split_length−12−H+1)，每折四 horizon 的时间窗口数和为 2230/4610/6914/9294/11674/13826；六折总和 48548，fold6 为 13826。因此比例为 **48548/13826 = 3.5113554173**，乘共同的 275 区后仍相同（13350700/3802150）；不把六折简单乘六。

于是 249.620 min × 3.5113554173 / 60 = **14.6084 h**。这是历史按训练样本量的外推，当时正式epoch政策未锁定；现在§5.5已确认统一训练项，仍不能把14.6 h当新正式任务实测或保证上界。validation比例、准备、完整epoch、final evaluation和保存/校验等不随训练窗口严格线性变化，目标输出减少也不保证按C倍加速。

以下为 **Scenario**：F_PJM=1、主比较每 seed 328 次；S=1 为当前默认，S=3/5 为未授权扩展。假设平均完整 run 为 20/40/60 min，按每日连续运行 24 h 折算串行等效工作量：

| seeds | 20 min/run | 40 min/run | 60 min/run |
|---|---:|---:|---:|
| 1 | 4.6 日 | 9.1 日 | 13.7 日 |
| 3 | 13.7 日 | 27.3 日 | 41.0 日 |
| 5 | 22.8 日 | 45.6 日 | 68.3 日 |

旧579-run情景在40 min/run下约16.1日/seed仅保留为历史假设，不适用于当前495-run/统一训练合同（含Deferred TiDE为520）。上述均值及任何1.4并发折算都不是新矩阵实测工期或保证上界；缺少实际时延的任务保持Unknown。额外工程、profiling、排队和失败成本另列，不自动追加训练/搜索/seed。

### 9.6.4 A800 batch / 并发效率预检（有限对照完成、适用边界与后续规划）

**历史补测准备（M5 §23；已由§24全通过收口）**：44组/155代表继承、10组/40代表待补测，核心串行＋一个可行并发候选至多480 Adam；总硬上限594，额外额度0。四路资源不适合先按原规则两路；若已耗额度不足以完成可选回退并保留后续组核心额度，则只保留已验证单路，不把未测并发写Passed，不以降并发掩盖数值失败。RSS与条件数值规则见唯一M5 §23，原结果不改。新许可必须绑定实际closure/code/protocol/父证据及kernel证据；full probe由用户启动。

**历史数值准入（M5 §19；当前限定规则以§23–24为准）**：仅TimeMixer/Exchange四H具名tokenConv权重/梯度/Adam两动量采用逐元素atol=1e-7、rtol=0，finite强制；loss/归一化validation同界，初始/RNG/batch/步数与其他状态仍exact，其他模型域不放宽。旧exact失败保留，新六步H192串行/并发对照已通过；44组170代表仍待完整补测。机械余额450，3036补测额度未用，准备review/closure后用户启动，不进入M6。规则与完整证据见唯一M5 §19。

**历史收口（M5 §18）**：10组有条件继承核对、44组170代表补测计划保持；新增709已明确批准，2327＋709=3036，机械余额474单列。源码、范围、父证据和额度在输出创建前检查。双时点RSS检查已限定验收，旧AMD/ETTh1代表6步未触发；TimeMixer/Exchange串行重复亦不exact，完整补测仍Blocked，未放宽数值规则/改变确定性。工程commit/push不等于M5 Closed或M6启动。§17以下是此前时点。

**当前补测准备（M5 §17）**：原54组结果及失败成本见本节最新摘要/唯一M5；不重跑54组、不重置3510首验/512机械额度。新来源batch/LR改变的profile不能沿用旧数值轨迹或资源许可，当前精确补测44组/170worker、10组有条件继承；3036 Adam上限比首验余额2327多709，仅列待批，机械余额504单列，不默认挪用。每worker仍6 Adam/8 forward/6 backward/2 validation，固定四H波次及按模型分组不变。只做来源迁移，不搜索T/batch/LR/线程。新许可须绑定实际修后closure、完整配置/代码/来源/环境/硬件、精确followup摘要及父证据；没有review/额度/来源闭环不能启动。旧54组13 Passed不等于正式训练获批。

**首轮流程历史快照（M5 §13，沿§11–12轻量流程，当前补测见§17；取代下文P0–P3未执行长期流程）**：只测实际使用的model×dataset×input_variant组。标准域直接四H一组；UrbanEV各输入方案以四H/fold1代表GPU形状，不更换代表fold，六fold数据/标签与CPU占用证据另核并沿用。由495清单生成54组、Q=195：四标准域32组128worker、UrbanEV F4九组36、A/J F1–F3六组24、PJM七个单fit组7；47组四任务＋7组单任务，仅新增三个AMD组。正式清单与probe均无F0、无PJM TargetOnly。PJM端点与validation尾批99已由M5 §16限定前缀连通核实；仍仅一个fit，不复制四fit。每worker六次Adam（2 warm-up→一完整validation batch及真实余数尾批→4次更新），使用正式结构/batch与合成数据，保留原生辅助loss；数据前缀连通与模型资源负载分开。

先串行各worker建立唯一资源/初始与RNG/batch/短轨迹参照；q>1且资源准入时直接测该q任务组，最多四路。四路资源不准入/OOM或短包无收益才测相同任务的两路分波，仍不成立则只用已通过单路。每组最多一次各候选，不搜索batch/线程、不做完整1/2/4排列研究；同任务组makespan作分母，资源安全与短包收益分开。身份/初始RNG异常停止整个probe；数值/模型失败阻塞配置，不用降低并发掩盖。只有资源不足允许按计划降并发。短轨迹按§19限定例外及其余exact执行，禁止未获批的进一步放宽；六步不保证完整epoch绝无OOM。

首验保守上限18×195=3510 Adam；单任务不重复并发，实际固定流程至多3426 Adam（1170串行＋1128候选四路＋必要回退最多1128），对应4568 forward/3426 backward/1142 validation batch，另512只为明确机械修复/必要诊断上限、每受影响组一次，不借历史余额。每worker固定8 forward/6 backward/2 validation batch；不新增batch/线程/效果搜索。记录allocated/reserved、NVML整卡/进程与驱动保留显存、GPU UUID/NSpid、实际间隔、CPU RSS/配额；预留max(8GiB,显存10%)并扣除外部占用，不杀无关进程。进程归属/显存未知保持Not verified/null；§14在正常权限下以自有/proc sched内核PID及稳定启动时刻实现映射，已用1/2/4存活张量进程实际通过准入。尚未登记CUDA的自有进程不伪填0显存；未知外部PID、坏采样、UUID不符和余量不足继续拒绝，退出另作生命周期处理。此为监测链修复，不是正式组资源/并发许可；必须审核修后路径后才运行完整队列，不扩建PID平台或绕过保护。旧smoke整进程4GiB Not verified不倒改。M5 §16已落实用户明确确认的细分数据准入，54组/195worker的端点与尾批全部可计算；Exchange H336/H720实际validation仅425/41窗，小于B512，其合成完整batch只是保守资源检查，不能声称真实validation存在整批。完整probe仍待修后整体review、实际closure/clean及用户启动，尚无任何正式组并发许可。入口按完整协议/代码/源/环境/硬件及组覆盖核验，拒绝旧423/旧520许可/报告，不以旧数字本身判身份。正式入口另需冻结/M6授权、数据闭环及资源结果审核。当前数据接受范围、验收及完整命令见唯一M5 §16；§14.4保留当时Proposed历史。

当前第三章训练项以§5.5已确认表为准；本节下文历史效率探索与长期候选流程不授权改变固定batch/LR/epoch/停止或新增搜索。既有并发仅在原已验证范围复用，新的任务/形状不可凭1.4假设直接外推放行；没有实际时延的任务保持Unknown。

2026-09-16当前更新：THLS单模块两dataset既有结果保持；§67双数据集N/S/J工程/review/closure完成，N入口等价/初始化/首batch前置通过并复用既有同形状并发证据。S/J缺口兼容672/640/640已通过，随后按用户指定E-S→U-S→E-N→U-N→E-J→U-J六波、全局最多四路完成24run，无效果前置或逐波人工确认。实际墙钟39583.71105360985秒，不由短测或worker时长相除声称实测加速比。§68登记完整性及结果review Passed、原18项总gate Not passed（ETTm1 H192 J/N唯一安全失败），科学序列停止；本轮仅文本分析，不新增效率负载。下文旧AMD-Concat有限对照保留其历史适用范围，不是当前NSJ审批状态。

P2原24-run序列已结束，development adequacy=Not passed，工程implementation/review/closure的Passed/Completed不变（M4 §55）。效率工作的阶段接口保持：**M4做瓶颈核对与有限并发预检；M5确认实际选定模型的执行配置；M6依据批准清单调度，模型独占效率与任务组调度效率分开报告。** 这不是M5/M6开始、正式并发配置冻结或整体阶段重排授权。

成功短测及完成审计已获接受（M4 §56.1）：最终有效轮13子任务、496个Adam步骤、96.63924797601067 s，三次同任务组1路/2路的S₂中位数1.7420710448402421，范围1.6967539824489621–1.84298501373104；6组保存短轨迹逐位一致、max_abs=0。prepare占worker时间约41.7%–63.3%，合计采样CPU RSS峰值约1.897 GiB，后者不是GPU显存。旧序列另有已完成120步、初次失败≤8步，累计≤624步；496不是全部尝试成本，不追溯补造授权。短测不证明完整训练同样加速或必然逐位一致。

M4 §56四配置对照已获用户批准并执行；一次中断后仅重跑获批的最后完整R3/S2T4组，原11组＋唯一重跑组合并为12组48个有效worker、24,960个Adam步骤/192批validation，含被排除中断组的已完成部分后实际26,000步/200批validation，失败证据保留（M4 §57.1）。按每次重复的同任务组配对比值计算，S2T4、S4T4、S4T2相对S1T4的端到端加速median分别为1.3797898085425668、1.6929321420582246、1.6824019535320853；稳定训练段分别为1.2626251681240717、1.4752309538704576、1.4705046802809107。逐重复值、range及排除整个跨时段R3后的描述性敏感性见M4 §57.2–57.3，不用两个median相除替代配对统计。36个并发任务与同重复串行参照的已保存初始/RNG/batch、warm/final参数及Adam状态、loss记录逐位一致；仅限保存范围，不保证完整训练逐位一致。GPU约34%→99%是采样忙碌时间，约3.72 GiB为CPU RSS，约2.88 GiB为设备显存，不解释为理论算力利用率。

当前结论仅为：**UrbanEV h3/F4/fold6 AMD-Concat、batch128及本次环境下优先S4T4；S4T2没有稳定额外收益。** 这是执行配置候选，未注册全局默认，未外推P2/Sonnet、其他horizon/数据集或正式矩阵。效率探索本轮到此停止，不再测试6/8路，不修改runner、旧launcher、batch/workers/AMP/TF32/compile/MPS。后续真实任务按实际负载另行确认；下列分层流程继续作为长期规划，不代表当前启动许可，不按validation改善选择调度。

**P0：固定已有配置，识别瓶颈。** 优先覆盖 UrbanEV 短序列、低维长序列、高维长序列代表任务；只使用已实现且可用的模型/管线，其余标 blocked。分解 data 等待、H2D、forward/backward、optimizer、validation、checkpoint 和 checksum 耗时；CUDA 计时明确 warm-up、正确同步及多次测量，分别记录冷启动与稳定段。测量须覆盖完整训练状态建立后（含优化器懒创建状态）的 allocated/reserved、进程显存及峰值；单批 probe 不冒充完整 epoch 峰值。同步记录 CPU 线程、workers、RAM、存储和其他 GPU 进程竞争；不以主机总核心数/内存替代实际配额。

**P1：batch 与数据管线候选。** UrbanEV 训练 batch 候选为 128/256/512/1024；2048 只在前序有收益且余量允许时评估。其他任务从已验证配置逐级探测，不统一强制 128。evaluation batch 可独立研究，但保持 eval 语义、全样本覆盖、全元素 SSE/SAE 聚合和预定数值容差。workers、pin_memory、传输/切片优化逐项测，不默认 workers 越多越快；workers/预取等变更必须另验数据顺序、RNG 和 resume 合同。

batch 变化属于训练协议变化，必须同时记录每 epoch/总 optimizer steps、已见样本数、drop_last、LR、epoch/停止政策、BatchNorm 及相关损失行为。不盲目线性放大学习率，不将梯度累积称为完全等价的物理大 batch；吞吐预检不能替代 train/validation 效果检查。同一消融组训练政策一致；跨完整 baseline 可采用经验证的各自配置，但搜索机会和预算须公平。正式 test 不参与效率参数或模型选择。

**P2：多 run 并发预检。** 先比较 1 路与 2 路，仅当同一组任务的总完成时间确有改善后才考虑 4 路。每 run 独立进程、seed/RNG、artifact、日志、锁和 resume 身份，同时控制 CPU 线程、workers、RAM 和存储带宽。比较 makespan，记录 S_k=T_serial/T_concurrent；不以并发数冒充加速比，也不只看 GPU 利用率/显存。模型效率表使用独占、无竞争计时，调度效率另表报告。

MPS 仅列可选项，须核验权限、对共享 GPU 的影响及恢复策略；不得自行启动 MPS、修改 compute mode/MIG 或系统配置。未来若另获多 seed 扩展授权，优先作为独立任务调度，不自动变为预测集成；当前默认仅 seed=2024。

**P3：正式执行配置冻结。** 按 dataset/model/任务形状登记 train/eval batch、precision、workers/threads、并发度、训练预算、初始化/seed、实际吞吐/显存和验证选择依据；经审定后才生成完整运行清单及成本范围。AMP/TF32/compile 和环境升级各为独立候选优化，不与首轮 batch/并发优化同时默认开启。

未来长时任务仍须完成获准实现、review/closure 和独立训练前准备；守护方式实测后按 tmux > systemd-run --user > nohup+setsid 选择，提供完整启动、日志、进程/状态、完成判断和安全停止命令，默认由用户启动。失败/中断先审计 resume，不删除证据、不自动重跑。本节规划不等于执行上述流程的授权。

# 10. M7当前授权与来源

**当前slotroute-v9授权**　full12、no_slot_key5、no_route_time5，共22 fresh；双关闭仅引用v8 full的Urban四H和PEMS08五项。九组按Urban12（full四H→no_slot_key四H→no_route_time四H）、AMS、JHB、LOA、MEL、SPO、SZH、PEMS04、PEMS08三项（full→no_slot_key→no_route_time）执行。每组全部train/validation→全组best冻结→同序test-once→技术核验，再进入下一组。每个fresh任务独立初始化；单worker、T2、原batch和统一训练字段保持。 全批上限1700 epochs/681400 updates，开发test累计365；完成本批22次真实访问且无额外访问后才为387。新实现和操作草案待审。

**calread-v8已执行与接受的诊断**：calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。

revision=`ch4_v10_bd_calread_v8`，scope=`m7-bd-calread-v8-with-ablations-22-v1`。full12、no_calendar5、stem_read5，共22fresh；缓存角no_calendar_stem_read仅引用原v7 late的Urban四H及PEMS08，27逻辑格，不产生新训练/test/claim/成本。任务机械汇总full900epochs/370400updates，每消融400/155500，总1700/681400。九组Urban12（full四H→no_calendar四H→stem_read四H）→AMS→JHB→LOA→MEL→SPO→SZH→PEMS04 full→PEMS08 full/no_calendar/stem_read；每组全train/validation→全部best冻结→同序test-once→技术核验再自动下一组。实际新增22次test，累计365，缓存不计数。

逐任务继承epoch/lr/batch/patience/seed2024、Adam/完整OneCycle、weight_decay/clip5/FP32/AMP/TF32、split/scaler/L/H/P/节点/目标/损失/best/指标与test合同；唯一科学接口变化是固定读取/融合和新增历史日历消费，显式登记，不称科学字段完全不变。原q1/T2及域batch不改，T2不是两个worker并发。主模型与当版明确消融同链，不追加旧版fresh消融、搜索、static/pairwise或额外seed；未来任务数从获批矩阵推导。

本轮实际495来源绑定，403文本SHA、92数值来源沿冻结身份与stat；不读真实数组/权重、不重新评价。CPU 11唯一ID、19次执行（18通过、1失败）；最终同一候选字节7模型＋4监督全通过。首轮失败为train态配对forward未对齐原dropout RNG，修正为同入口RNG并新增出口RNG断言，输入/参数构造/容差/生产实现不变，原日志快照保留。资源结论“基于既有证据复用与差异评估接受；本轮未重新实测”，计入全K post-time H/target融合反向保存、日历表/投影及Adam状态；不预称显存/速度或效果。以上为原实现送审证据。正式执行与结果见下文。

实际producer为 M7-BD-calread-v8-implementation-r1/run-v8-r1，commit `893bbdaf108e93f00a9ac28a8ca4792e7325eacd`，父提交 `4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`。计划/config SHA-256 为 `ce81500d0e6bb966cc06e1119358663576583e7ec50f3f02dfd06eaea3a8fccd`，正式AUTH为 `5bf79cd13a351cf2bb175d70ed819be89c097c2448bc18692978893008e183a7`。22份train与22份test收据、22个claim和九组冻结顺序通过文本对账。共1591 epochs、659019 updates、77919.15 worker秒，5项v7 late缓存零新增成本与访问，343＋22＝365。

相对v7，PEMS04/08的MAE分别降低2.7954%/4.7796%，MSE降低4.7042%/8.3987%，固定18池双指标分别升至第6/7。两域全部位置双改善，P12仍比该位置最优参照高0.020319/0.011432 MAE。Urban四H等权MAE/MSE改善0.2506%/1.0352%；CHARGED六城等权MAE退步2.7656%、MSE改善0.6866%。SZH双改善、LOA/MEL双退步，AMS/JHB/SPO指标分歧。

同为block后注入时，PEMS08在两种读取源下均受益于新增日历，full去日历使MAE/MSE升4.8268%/8.5016%；关日历时H读取在P10–P12反而提高MAE。Urban开日历时H读取使四H综合MAE略升、MSE下降。不能拆分B/D各自日历贡献，CHARGED和PEMS04无四角。单seed开发反馈仅作条件描述。路线取舍应结合长位置领先差距、六城代价与可区分的接口假设，由ChatGPT决定。 详见外置 M7-BD-calread-v8-postrun-diagnosis-r1。

### 10.7 contextread-v7整轮诊断与信息/接口审查（2026-12-08历史交付，已接受并closure）

以下保留原诊断交付时点的待审和不进v8措辞；其后ChatGPT已接受该诊断，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`。原诊断包和生产Pending字段均不翻写。

实际producer为`M7-BD-contextread-v7-implementation-r1/run-v7-r1`，commit=`7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。原计划SHA=`ef76b2d450affcbd5a5fd6b159e6acbe0afdbdcfd591753f30532bafadd8c0d3`，正式AUTH SHA=`bb1d19a6fde0ac4b3c41a315f3ff18c0e674978e47b58b2bf328976fb1099273`，complete SHA=`772e263ba2d2daf83f719b57ec80994ce9095fc8293acecf8e1df7b3297d6264`。原封存scientific_review=Pending不翻写。22fresh（full12/static5/late5）及5cached来源分别核对；22train/22test、best/claim/receipt/access和九组train→freeze→test真实顺序一致，无所属运行/失败/额外attempt；1562 epochs、666340 updates、累计343。所有新增optimizer事件finite，原完整周期lr/beta1与history一致，旧优化证据复用。生产781文件全包校验声明复用，本轮只实核消费文本，272运行二进制及缓存best仅存在/大小，不读真实权重/观测/预测数组。

24完整模型×12=288主结果、固定17参照＋v7的18池，PEMS full位置576＋本版消融24=600。未舍入值、并列最小名次、标准化与物理辅助分开。相对v6：Urban四H等权MAE/MSE为0.40208691043289796/0.36625841913797946，综合双退，固定18池四H仍双第一；CHARGED六城为0.05121038377799339/0.09013510272058603，综合双进但MEL MSE、JHB/SZH MAE退，SPO贡献主要净改善。PEMS04/08整体改善0.430883%/0.954537%及0.242043%/0.704569%，两池均双7/双8；对STAEformer P12仍高20.481425%/30.897118%和17.092048%/28.504753%，不把排名不变写成误差不变或效果达标。

同版ΔE=(ablation/full−1)×100%：Urban static −0.497085%/−1.318685%、late −0.092337%/−0.406713%、缓存no_context −0.546334%/−1.010397%；PEMS08 static +1.209964%/+2.078768%、late −0.106171%/−0.047046%、缓存no_context +0.242631%/+0.709568%。不支持全域去D；late仍读stem，未验证post-time读取。额外历史v6 static依据未改父类路径、共同初始化/RNG、已有no_context exact与static验收及任务科学字段相等，作组合代码推导的描述性第四角：E11=v7 full、E10=v7 static、E01=v6 full、E00=v6 static。Urban I双正、PEMS08整体双负但位置符号不同；组合本身未另行实测CPU/CUDA，不称显著或已识别内部责任，不改变原22fresh＋5cached或累计test。

full12/static5/late5实绩为798/391/373 epochs、359232/154528/152580 updates，worker elapsed为44637.47503197566/16983.247264751233/15961.378338485956秒，总77582.10063521285秒；可观察跨度77848.30572533607秒，不是GPU小时。PEMS04/08同更新数较v6 full耗时+3.4361%/+7.2859%，末20轮新增best收益0.02061976%/0.00323650%，末10轮均0；不据cap加epoch，不把成本变化归给单算子。

信息消费实核：Urban x含5项日历；PEMS/CHARGED state无日历。GraphWindows提供history_calendar，但v6/v7 predict仅传x/available；实际绑定STAEformer、D2STGNN、PDFormer adapter/native消费历史TOD/DOW。PEMS冻结builder以2018-01-01/2016-07-01为起点、5分钟零基行轴；metadata边界一致，README支持月份/采样聚合，精确起点是冻结构造定义，不冒充原始逐行时间观测。消费差异不自动等于漂移、泄漏、不公平或性能根因，新增字段消费须登记科学接口变化。

读取源、关系算子与注入分开：full为T(S+Δ(S))，late为T(S)+Δ(S)，两者Δ均读原stem；H=T(S)、H+Δ(H)仅是ChatGPT指定研究接口。原block有H残差，不称BN必然洗掉增量；native head与U并存，不套U控制点限制整个输出。三研究轴为合法历史时间身份、完整时间表示读取、同输入接口的因式路由/直接节点关系；本轮只审softmax常量消去/等价性、shape/mask/梯度、计算与完整反向保存及最小判别逻辑，不选v8公式/rank/top-k/日历编码或实验矩阵。AMS N2449/batch4的直接窗口/逐k/全时空单score FP32为366.0645/4392.7742/52713.2900MiB，尚不含概率/梯度/原时间模型；分块不消除N²计算，未验证FP32 Flash可用。

外置`M7-BD-contextread-v7-postrun-diagnosis-r1`提供完整报告、未舍入表、全部22项训练图、PEMS/同版消融图、信息消费与接口成本、来源SHA及文档diff。绘图首轮默认Python ABI不匹配失败保留，后用历史固定解释器及独立包完成，训练环境不改。现有信息消费和读取源值得分轴比较，不默认继续小改；具体结构及是否替代交ChatGPT。本轮未做新模型计算/test/GPU查询或权重读取；新增诊断与文档待审，效果由用户判断，M7不自动Closed。

### 10.H6D globalroute-v6完成后诊断的已接受历史交付

以下保持诊断交付时点的待审/停止措辞与原producer；本次用户确认ChatGPT已接受这些诊断及两文档，实际文档closure见上文。原报告、manifest和complete科学Pending字段不翻写。

**当前globalroute-v6完成后诊断合同**：实际代码closure与训练producer均为`6f6780b3ca4b4500584873ccb06d0332af954ea8`，父为v5文档closure `ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`。工作区/分支`CH4-v10-BD-v6`/`M7-v10-BD-v6`；唯一生产来源为`/public/home/yueweiting/大论文/amd-execution-evidence/m7/M7-BD-globalroute-v6-implementation-r1/run-v6-r1`。计划SHA `77beb62a2ff7fb0abc57d8eaf68a6a29fadcca5007f6f0964ce33edd41fbb30c`，正式AUTH SHA `4da407e82dcdf9f28e82400edc9a0f15c0814e51c18eab81eaaf96448c22ee87`，complete SHA `59fc7cefc88330568c26b3b1c547dc5b49737f13b5834b827332c22ed7192e47`。实现、CPU/计划/执行链审核及用户最后启动已完成；此次只审计既有文本，不运行新模型或实验。入口本地HEAD=tracking、0/0、clean；本轮未重新联网，不冒称实时三端一致。

**技术实绩及来源边界**：full12+self_only5+static_response5+late_injection5=27fresh，27 train/test、27冻结best、27 claim、54收据；九组Urban16→AMS→JHB→LOA→MEL→SPO→SZH→PEMS04一项→PEMS08四项按组内全部train→全best冻结→同序test→技术核验接续。1964 epochs、800661 updates；此前294+27=321次development_feedback_not_blind，无新增缓存、重复/额外访问或失败训练成本。800661条optimizer事件finite，lr/beta1逐点符合原完整周期公式且与history一致；strict-best、早停、cap与访问账一致。所属监督器/worker按PID/start核对原实例结束，所属tmux不存在，无STOP/failure/running/staging或额外v6 attempt。389来源绑定中297文本实核，92数值来源仅复用冻结身份及存在/原记录大小；运行312份二进制仅stat，生产926文件全包校验声明按原范围复用，未读取/反序列化/重哈希真实checkpoint、观测或预测数组。原scientific_review=Pending保持。

**完整结果与同版消融**：由真实标量SAE/SSE/count复算本版27项；固定17参照+v6为18池，固定17参照+v1—v6为23池，并列取最小名次。276条完整模型结果和15条新消融分列，PEMS为552+36位置。Urban四H均较v5双改善，等权macro MAE/MSE=0.39989017309358077/0.3625577559023756，改善0.714319%/1.790497%，固定18池四H均1/1。CHARGED等权macro=0.05219266057775179/0.09225158595303079，较v5退0.260533%/3.166428%；AMS/JHB/LOA/SPO双退、MEL MAE进而MSE退、SZH双进；MSE macro退步主要绝对贡献来自MEL/SPO，不能以AMS相对退步最大代替贡献核算。PEMS04/08相对v5改善5.72134%/9.50603%及6.29026%/10.92984%，两池分别7/7、8/8；相对STAEformer仍高12.5452%/19.1269%及10.9652%/19.5493%。两域所有12位置较v5双改善，后段剩余差距仍较大。

消融误差增幅`100*(E_ablation/E_full−1)`：Urban四H等权self/static/late依次为MAE/MSE +0.108261%/+0.262025%、+0.423046%/+0.821885%、+0.187087%/−0.009315%；PEMS08依次+15.417145%/+29.720576%、+0.907784%/+1.583158%、−0.203197%/−0.882175%。显式通信收益在PEMS08全部位置存在、后段更大；static的MAE短位置略优而MSE全位置退，条件响应并非所有位置双指标同向。late后段更优、整体略优full，前置注入未显示稳定优势。self_only仍较纯时间有收益，不能将full全部收益归于跨节点。本轮没有组合关闭角，不使用v5四角交互公式；CHARGED/PEMS04没有同版消融，城市原因仍待识别。

**成本、机制与停止点**：full12/self5/static5/late5分别为816/381/391/376 epochs、350446/153438/154528/142249 updates，worker elapsed分别41917.52271935064/15870.017055555247/16501.854215162806/16273.366199516691秒，总90562.76018958539秒；首train至末test可观察跨度90849.56993460655秒，不含初始准入/最终封存，均不冒称GPU时间。PEMS04/08同更新数worker耗时较v5减少68.7392%/69.5841%，环境/资源口径相同但跨运行时段，不能当纯模型benchmark或归因单算子。late PEMS08早停181轮与单步成本分开；full04/08末20轮新增best收益仅0.00868917%/0.02315779%，末10轮0/0.000267686%，不自动加epoch。保留有效通信和条件响应的研究价值，优先交ChatGPT比较接口重组及替代路线，不默认继续小幅叠加；不从全模型日志推定路由塌缩、gamma饱和、Wo幅度或具体样本责任。单seed不称显著，v5→v6多项变化不作单因素归因。用户仍不满意PEMS效果，M7未Closed；本轮新增诊断/文档待ChatGPT审核，Codex不选择或实现v7。

外置`/public/home/yueweiting/大论文/amd-execution-evidence/m7/M7-BD-globalroute-v6-postrun-diagnosis-r1`保存REPORT/RESULTS/ABLATION/POSITION/TRAINING/CAUSE-MATRIX、未舍入表、完整逐epoch/优化摘要、27任务训练图及PEMS/消融PNG与SVG、来源读取账和交付清单。诊断目录不是新producer，物理辅助与标准化分开；历史版本图仅内部诊断，论文完整主比较仍一张表。§10.1方法正文不改，原生产/实现/历史包保持。

### 10.H6 globalroute-v6实现与执行准备的历史交付时点

以下保留原送审字节及失败记录；其中“未提交、无AUTH、未启动、待审、真实新增test为0”仅指实现送审当时，后续审核、closure/AUTH及27项实际执行见本节现行记录。

**本轮globalroute-v6开发合同**：ChatGPT依据持续结构授权明确§11.5规格，Codex只实现固定方案，不再选模块。v5已审诊断及两文档澄清以`ffddbba8e6d1755ca1552699a9cdacfc6bf6a338`精确closure，v5模型producer仍为`34c6862b79a86e1e2c9b5660b68e5c806d9af381`。本版新工作区`CH4-v10-BD-v6`、分支`M7-v10-BD-v6`基点为实际文档closure；index空、实现未提交，无正式AUTH或真实attempt。

完整主模型12项＋三个当版消融各5项=27fresh，不复用旧消融为本版第四角。上限full900epochs/370400updates、每消融400/155500、总2100/836900。九组固定Urban16（full四H→self_only四H→static_response四H→late_injection四H），AMS/JHB/LOA/MEL/SPO/SZH各full一项，PEMS04 full一项，PEMS08 full→self_only→static_response→late_injection四项。组内全train/validation→全best冻结→同序各一次test→技术核验→下一组；单总启动器q1/T2，不按中途效果调整。全部科学字段从冻结v5父计划逐项继承；明确允许模型身份、结构、消融、矩阵/组序及来源接线变化，B旧geo/sem硬支持改为全节点是获批结构差异，不误称支持不变。当前累计test294，计划新增27，实际完成后且无其它访问才321；development feedback非blind。

本轮13个唯一CPU用例、23次执行（21通过、2失败），最终同一生产字节9模型（含直接原生v10前向/BN补强）＋4监督用例全通过。原FP32 VJP在WV[38,3]超差1.4659017e-6，实际逐元素容差1.2618925e-6；一次按k/head显式matmul重排未解决，保留原错误。FP64仅辅助表明代数一致；定位WV长归约后改为逐k共享WV投影、每k只算一次，原fixture/seed/cotangent/容差不变，原用例通过并受影响8项复验通过。无FP64生产、自定义backward、缩放、skip或门槛变化。完整27项合成监督及组后故障停止通过；真实新增test为0。

资源结合全k beta/summary/value/D/fusion副本及反向、优化器作差异评估，结论“基于既有证据复用与差异评估接受；本轮未重新实测”。保留原batch/q1/T2，不预言提速，不新增GPU探针；389项绑定按实际依赖收集，准备态AUTH commit=null、两批准false。外置`M7-BD-globalroute-v6-implementation-r1`保存实现、失败与复验、27-task/资源/操作草案；所有新字节待ChatGPT实现审核。U/V及原head结构、第三章来源、旧图文件/旧scope/生产包不改。用户最后启动前仍需精确closure与实际AUTH。

### 10.H v5及此前完成后诊断的历史交付记录

以下保留原交付时点；其中“待审、不进v6”等是当时停止边界。v5技术文本与数值诊断、本次两处确定性澄清已由ChatGPT接受，不表示效果达标或M7 Closed；D/REPORT、CAUSE-MATRIX省略口径的平均名次改善只指历史22共同池，固定18池MAE退/MSE进，以已澄清数值为准。原诊断包不改写或重封。

**当前lagreadout-v5完成后诊断（2026-12-04，北京时间；本轮新增字节待ChatGPT审核）**：实际producer commit为`34c6862b79a86e1e2c9b5660b68e5c806d9af381`，父为v4文档closure `9ba2543e09cfa669f781582fa9b0158547f2a312`。唯一结果为`M7-BD-lagreadout-v5-numerical-repair-r1/run-v5-r1`；计划SHA `9803e3a0d9765c3c15672ff3bbbfe12c8fe1aeb98e02ca10fe288e348616312d`，正式AUTH SHA `b96694b8288e946a569f804d6c4604ad93fda00d55f58b6c7c0e72e4818a8a9f`，complete SHA `2c68cf30f1a482def12a39fc6ec25dd88800111aad92f0fe020d2f2e69d60cd0`，manifest SHA `ba10db476f45276903fc08207826e4ce58e37a44f007ab545488ee68f8fc53c8`。原Omega A/B数值阻塞已闭合并获ChatGPT增量审核，14路径closure与实际AUTH已完成；本轮核验本地及实时origin三端一致0/0，入口clean，不将先前代理离线误称训练失败。

22fresh的唯一task ledger为full12、no_lag_correction5、shared_readout5；另5项v4 full缓存第四角无新增训练/test/成本。九组Urban12→AMS/JHB/LOA/MEL/SPO/SZH各1→PEMS04一项→PEMS08三项，组内全部train/validation完成、全best冻结、同序test及下一组顺序均对账。实绩full835epochs/363296updates、no_lag391/154528、shared382/153556，总1608/671380；22train/22test、22best/claim、44receipt、累计272+22=294。监督器及44worker按PID/start确认结束，会话不存在，无所属失败/运行/暂存或STOP。q1/T2、原batch/seed2024/Adam/完整OneCycle/FP32/clip5、EV50-20与PEMS200-40及数据/图/指标/best合同保持。

本轮全部671380优化记录finite，与原OneCycle公式和history一致；381来源中289文本SHA实核、92数值来源仅冻结身份/stat复用；272份运行二进制只核对封存引用与存在/大小，不读取或重哈希。生产781项完整checksum成功声明按原范围复用，不冒称本轮重做。旧v4优化摘要复用，不重扫旧日志；原complete scientific_review=Pending及全部封存包保持。独立诊断`M7-BD-lagreadout-v5-postrun-diagnosis-r1`含REPORT/RESULTS/ABLATION/POSITION/TRAINING/CAUSE-MATRIX、未舍入CSV、读取账、脚本、日志与内部诊断图，不是新的训练或评价producer。

当前固定17参照＋v5为18模型，历史完整版本共同池为22模型；264完整结果、10本轮消融，528完整模型PEMS位置＋24消融位置。标准化与物理辅助分离，并列最小名次。PEMS04/08相对v4 MAE/MSE改善0.16614%/0.43720%、0.43145%/1.36753%，固定18池均9/9；历史22池04为10/9、08为9/9，名次不变不等于误差不变。Urban四H等权MAE/MSE为0.40276721678764427/0.36916769309826764，较v4退；H3双改而H6/H9/H12双退。CHARGED六城等权为0.052057034998190595/0.08942016052376446，较v4退，固定18池平均名次为3.5/5（相对v4的3.0/5.166666666666667，MAE退步、MSE改善）；历史22共同池平均名次为4.666666666666667/6.666666666666667（相对v4的5.166666666666667/7.5，两项改善）。AMS/JHB/LOA/SZH双改、MEL/SPO双退，保留MSE弱项与尺度/名次口径差异；用户对PEMS排名仍不满意，效果由用户裁决，不设自动通过线。

四角E00=v4缓存、E10=shared_readout（仅新lag）、E01=no_lag（仅Omega）、E11=full。Urban两个单项test等权略优E00而组合退；PEMS08组合全部位置双指标最优，单项无稳定双改善。I_E用原误差尺度E11−E10−E01+E00：Urban为+0.0030872324491480474/+0.004820255440044663，PEMS08整体为−0.0011340587184602846/−0.0005763235609995213。PEMS08 I_MAE十二位置均负，I_MSE在P1为+0.000014061275068019685、其余负；full排序最优不等于交互处处同号。单seed、跨时段缓存和联合训练限制保留，不把验证/test分歧或组合效应冒称内部干扰/饱和/抵消的因果实测；CHARGED/PEMS04无完整四角。

训练worker elapsed合计167395.027371726秒；可观察首worker至末test退出跨度167681.80245113373秒，非GPU小时，不含初始准入/最终封存。PEMS04/08同更新数成本较v4增加42.43536%/45.88018%，不能只按参数量称轻量或全部归因Omega数值修复。full末20轮累计best收益仅0.0131982%/0.0560564%、末10为0；PEMS所有本版路径clip>5为0，不因best近cap加epoch。现有B/D相对纯时间仍有收益，但跨域退步与成本不支持默认继续小改；把现有机制实质改造、关系/消息/响应/融合接口重组和替代B/D多文献比较交ChatGPT作结构决定。本轮不选新模块/公式/插点、不建v6计划/AUTH/attempt，不模型计算、不新训练/test、不stage/commit/push；本轮诊断及两文档新增字节仍待审核，M7未Closed。

**forecastcond-v4已接受完成后诊断（2026-12-02，北京时间；原交付快照保留）**：唯一producer为`M7-BD-forecastcond-v4-implementation-r1/run-v4-r1`，实际commit `7702237d043781f535f946cfe642331ba1dde1ca`；计划SHA `e440f52b2765e1da82ef9adaaa05ecb02961c390348c216299b3200756364cdd`，AUTH SHA `9196c9bf865fd17c4d373a710b06213be75660a315d7dc442cb747fa0805f168`，complete SHA `dc5173d8176e6647ec47c30e1a5e6da28ff54294ea0da08e5db965dc008218bd`，manifest SHA `f00c2ddba206a566085e4fecab6f72349912bb9772423191dc07b450bc9687fe`。32训练/32test、32best/claim、九组顺序和访问逐项对账；12 full实绩860epochs/366036updates、v4两消融770/307760、v1两追加788/309704，总2418/983500。worker训练elapsed合计173560.60475499462秒，首worker至末worker可观察跨度173982.52520799637秒，非GPU小时且不含初始准入/最终封存。原监督器及64worker身份均退出、会话不存在，无所属失败/运行/暂存任务；本批新增32、累计272开发test。

983500新optimizer事件finite且与原OneCycle公式/history一致，未重扫旧优化日志；352二进制仅stat并复用生产1071项校验声明，不读权重/原始观测/预测数组。21完整模型252条、20消融、552位置及固定18池独立复算，标量SAE/SSE/count与表对账。v4相对v3为5双改善、6双退、1分歧；Urban等权MAE/MSE为0.4001673388/0.3650064407，21池macro rank2.5/2.5、固定18池1/1。六城macro为0.0513907295/0.0887943518、21池rank4.5/6.833333；JHB/MEL/SPO改善、AMS/LOA/SZH退，MEL MAE第1/MSE第12的弱项保留。PEMS04相对v3双退0.20943%/0.30675%，PEMS08 MAE改善0.02621%而MSE退0.01937%；短位置损失抵消后段小收益，PEMS04后段也退，不能概括预测条件主要改善长位置。

同版PEMS08 uniform相对full：v1双改善1.19257%/2.94246%，v4双改善0.15602%/0.57430%；Urban v4 uniform双退0.57110%/0.77069%，v1为MAE退0.20910%而MSE改善0.33646%，不据此全域uniform或称B无用。v4 no_forecast在PEMS08使误差增加2.94110%/4.19833%、全部位置双退；支持新增条件在当前融合内的价值，不分离q/u，不证明新融合优于旧融合。v3→v4条件、读出与插点组合变化不可拆为已证独立贡献；Theta秩、native head能力和U增量边界按实际接口分析，不把K=P=12认定必然压缩。用户认为PEMS仍不满意、CHARGED部分城市改善，效果由用户裁决；不设置自动通过线。独立诊断`M7-BD-forecastcond-v4-postrun-diagnosis-r1`及两文档已获ChatGPT接受并以`9ba2543e09cfa669f781582fa9b0158547f2a312`精确closure，原complete科学Pending/封存包保持；v5授权来自本轮明确规格，非从v4效果推定。

原216项正式train/validation及test已封存，生产commit为`791ab775e808f3ed0c9a93136d26b37774f99fb3`。后续v2实现及单句文档审核Passed、精确14路径closure/AUTH后，由用户启动并完成12训练/12test，producer commit=`01e6abb04fc937b165298650b9f7d612842b0845`。complete SHA=`abb37b8fd74e3df6560ddd9cab31511dca3169c331862bca51c3e6641741ce75`，832实际epochs、350692 updates；累计test评价228，test_usage=development_feedback_not_blind。原complete科学审核仍Pending，不修改封存标志。用户认为效果仍不够好；诊断及补审已接受。§11.2 msgcond-v3已通过实现审核、实际closure/AUTH并完成12训练/12test，producer=`bbcc72dd85164e7ec874da35914e97abe9dc781c`；844实际epochs、364276 updates，累计test由228增至240。唯一结果为`M7-BD-msgcond-v3-implementation-r1/run-v3-r1`，complete SHA=`84f1960ba991d389c00f9ee1c61da7f06fc4d1966c650723e2661adafcadee8e`，原scientific_review=Pending保持。v3诊断已获接受，效果仍由用户判断；v4随后完成实现审核、closure/AUTH及32-task运行；详见本节历史完成记录；v4结果诊断已接受；v5已审实现及22任务已完成，当前v5完成后诊断待审。

**后续开发的现行协议（主模型与当版消融同链；不是启动许可）**：每个新主模型revision必须覆盖全部9域、12task：UrbanEV H3/H6/H9/H12各P1；AMS/JHB/LOA/MEL/SPO/SZH各H1/P1；PEMS04/08各H1/P12。同时纳入与当版实际结构及融合方式相符的消融，暂定数据范围为Urban四H与PEMS08；具体消融矩阵由ChatGPT随当版方案明确，Codex不得自行选择或扩大。主模型12task的上限仍为900 run-epochs、370400 updates；当版消融任务及其上限单列，整批总数和预算在启动前固定，不把主模型子集上限冒称整批上限。不重复训练其余17个baseline/参照，不再自动追加以前版本的消融。fresh模型/优化器、q1/T2、原batch、seed2024、Adam/OneCycle/FP32、EV50/20及PEMS200/40、原数据划分/指标保持。每个数据组完成其全部预定train/validation→冻结本组全部best→对应test各一次→技术核验，再自动进入下一数据组；不等全部数据集训练结束才统一test，不按中途test效果改参或选择后续任务。最终完整汇总封存标准化MAE/MSE、物理辅助、PEMS逐位置、成本与来源。不同revision/config/task/运行目录/包严格独立，不覆盖旧结果，不warm-start或混checkpoint；原216及v2/v3历史执行身份保持。

**历史v4已完成的32-task范围（不作为v5任务表）**：完整v4九域12task（900 run-epochs/370400 updates）；v4 uniform_relation、v4 no_forecast_condition、原v1 uniform_relation、原v1 static_response各Urban四H与PEMS08五task（每块400/155500）。共32fresh、2500 run-epochs、992400 updates；原完整v1、M7纯时间v10及16外部baseline只复用合法M7来源，不重训完整v1，不使用M6不同合同结果。原数据/字段/图/seed2024/Adam/OneCycle完整周期/FP32/clip5/各域batch/EV50-20/PEMS200-40及loss/best规则逐项继承，除获批结构/消融/身份/增加任务与组内test编排外科学差异为零。

历史v4固定九组：Urban20（完整v4四H→v4均匀关系四H→v4去新增预测条件四H→v1均匀关系四H→v1静态响应四H），AMS、JHB、LOA、MEL、SPO、SZH、PEMS04各完整v4一项，PEMS08按上述五模型顺序五项。每组全train/validation→本组全best完整冻结→同序各test一次→技术核验，再自动进入下一组。单总启动器、q1/T2；不按中途test效果取消/改参/换任务；技术失败停止后续。原216/v2/v3全批冻结模式保持；该历史分组实现绑定`m7-bd-forecastcond-v4-with-v1-ablations-32-v1`，当前v5以独立`m7-bd-lagreadout-v5-with-ablations-22-v1`窄适配，未来版本按同一逐数据组原则制定各自独立计划，不修改历史scope。本批32次实际test已逐项对账，累计由240增至272；失败仍按实际访问和成本计账，不把计划数提前当完成数。仅额外追加原v1消融属于本次例外；以后训练链仍包含当版消融，其具体矩阵按当版真实结构与融合方式由ChatGPT明确，Codex不得自行扩展；不再自动追加以前版本的消融。

每版test用于用户开发反馈和模型选择，必须累计访问，明确标为开发阶段test反馈，不称从未接触blind test；validation仍只负责best epoch，test不自动选epoch。没有Goal1/2/3或额外数值通过门槛；完整结果后由用户判断是否达到要求，Codex停止等待ChatGPT下一明确方案或用户新指令，不自行选择后续版本。B/D可以实质改造，但U/V结构及第三章冻结实现不改；新模块选择由ChatGPT进行多文献比较，模块总数2，位置/融合灵活且须机制依据。本轮不作文献选型，不改变既定B/D来源。

v3开发基点为实际文档closure `98644673ce3b222e82982a9b8a2c2c0765f718dd`；v2运行producer仍为`01e6abb04fc937b165298650b9f7d612842b0845`。本轮不创建正式AUTH或真实attempt，不训练/评价。用户给予持续结构方案授权：ChatGPT在本章与保护边界内完成机制分析、提出明确结构方案后，可一并下发实现、必要CPU验收和主模型12-task及当版明确消融的分组执行准备指令，无需逐版另等结构确认；用户可纠正、拒绝或不执行。此授权不涵盖改变训练超参数、seed、任务集合、额外实验额度、test边界、资源硬上限、破坏性操作或跨章受保护结构；实现审核、精确closure、实际commit/AUTH绑定和用户最后启动真实长负载的流程保持，不复用旧AUTH启动新revision。

主机制来源：PDFormer `f8c8f6ad007a04fad3baee958b89504711852ce9`；HimNet `2a9aa44d1864f6fb60bdf9d14bafd6c1681e81a5`。其它外部来源详见M7来源注册；原已排除HSTGCN/core、ASTGRN/SADR、G-STAN/SC-SimGCA不恢复。PatchSTG按最新决定全局退出本轮集合，已下载来源和历史证据保留，不补入替代模型。

## 10.1 每轮主模型与消融结果分析及下一步指令生成方法（现行）

1. **任务矩阵先行**：每轮从获批计划生成唯一task ledger，区分fresh主模型、fresh当版消融、明确追加实验与复用历史结果；计划、完成、失败、未完成、新test和复用评价分别记账。总任务数由唯一task身份集合推导，不永久固定为12、22或32；同一full在主比较和消融比较中引用不重复计数，缓存复用不冒称新训练或新评价。
2. **全链身份与技术完成**：核验全部fresh task的producer、源码/config/data绑定、train/validation/best、冻结、claim、test、访问记录、manifest/checksum、进程归属及完成状态；按当版批准数据组核对train→组内全部best冻结→对应test→技术核验→下一组，不依中途效果取消、改参或选择后续任务。先读真实schema，不把test专属字段硬套train；区分本轮文本核验、原封存二进制证据复用与真实内容读取，诊断包不是新producer。身份冲突先停止报告。
3. **主模型完整比较**：同一任务同时分析标准化MAE/MSE、绝对差值、相对变化和排名；Urban四H与CHARGED六城分别等权综合，PEMS整体及全部预测位置，物理辅助单列，不跨域按绝对误差排名。保留当轮全部已完成完整版本与固定17参照的历史共同池诊断，并补固定17参照＋当前full的排名视图；声明池大小、并列最小名次规则，区分误差变化与入池变化，部分任务消融不入完整主模型池。论文完整主比较集中一张表，跨页同表号；历史版本只内部诊断和溯源，不形成论文版本演进实验、章节、表或图。
4. **独立消融分析**：每项消融只与所属版本full配对，明确删除、关闭或替换的真实计算，以及保留的信息、支持、参数及融合；局部消融不得改称删除整个B/D。统一ΔE=(E_ablation/E_full−1)×100%，正值更差；零分母记null。Urban展示仅四H等权MAE/MSE，逐H原值及SAE/SSE/count保留核验和内部定位，不池化计数冒充等权；PEMS08同时分析整体及所有位置。矩阵随当版结构/融合确定，未消融某域时不把其他域结论当该域已验证因果。
5. **训练与优化分析**：主模型和全部消融均覆盖完整history、best、早停/cap、末10/20轮新增best、validation-test方向和实际优化记录。按producer语义检查finite、lr/beta1、裁剪及原周期公式；区分冻结best前后，共同update前缀使用原计划周期，不因早停重新归一化。全模型范数不是B/D分模块或Adam更新量；best靠近cap不自动支持加epoch，正常早停及效果差不是技术重跑择优理由。原统一科学合同保持，新增实验或实质改参另按权限处理。
6. **成本比较**：主模型、当版消融、明确追加实验分块报告实际epoch/update/耗时与失败成本。版本比较采用相同任务范围，必要时给每epoch/update描述性成本并说明可比性限制；worker elapsed、可观察运行跨度与GPU时间分别表述，不混用，不把前者除updates称纯GPU步时。历史复用结果不重复计新成本。
7. **信息流与机制审查**：对应实际B关系选择、消息生成、D条件响应、输出融合与U/V接口，检查shape、有效输入、graph/lag支持、归一化、训练梯度路径及信息边界。审查softmax不变性、等价重参数化、固定条件可吸收性和真实接口秩。组合变化不能拆成独立已证贡献；条件在当前融合内的消融收益不等于该融合优于其他融合。图支持外、窗口外、原输入缺失的信息不能声称仅改D即可获得；不把U增量约束套到整个native head。逐数据域核对数据管线可提供、实际传入和模型最终消费的信息集合，包括观测、历史日历、节点与位置身份及合同允许的已知未来标记。区分信息来源、读取表示、交互算子、注入位置和输出接口。未消费某信号仅能确认代码上的信息差异，未经受控证据不得认定为性能根因或比较不公平；新增消费字段须作为科学接口变化显式登记。
8. **证据分类**：逐项区分已验证数值事实、源码/数学推导、合理机制假设与未知。单seed不称统计显著，MAE/MSE不直接定位具体异常样本，全模型日志不冒充B/D分模块观测；相关性不当因果。需要真实权重、激活、观测或预测数组的问题列证据缺口，不越权读取或自动新增实验。
9. **改造与替换决策**：评估现有B/D方向的机制解释力、跨域收益/代价、接口可行性、可检验性及失败风险。“尚未证明必须替换”不等于“继续小改最优”，考虑重组/替换不以先证明现结构绝无改进可能为门槛。具体下一结构由ChatGPT根据当轮实验结果和机制分析形成方案；如需进行文献调研，应扩大新增文献的检索范围，关注充电需求预测、交通时空预测及其他领域可迁移的新方法；新B/D须ChatGPT深入阅读多篇文献并比较，Codex不自行选模块、公式、插点或超参数。新增模块总数2，允许有机制依据的实质性重构，包括替换B/D、调整两者职责、插入位置与融合方式，也允许原创轻量结构，来源不以顶会或现成模块为必要条件；不以简单残差或堆叠函数、层、rank、参数替代论证。第三章U/V结构和已排除路线边界保持。
10. **下一轮指令与反馈**：明确方案后，ChatGPT可依用户持续授权直接给实现、必要验收及完整主模型＋当版批准消融的分组执行准备指令，不重复请求同一结构许可；用户可纠正、拒绝或不执行。新实现仍审核、精确closure、实际commit/AUTH绑定，长负载由用户最后一次启动；一次性追加旧版消融不自动延续。结果、失败成本和test访问累计，标development feedback非独立盲测；validation选best、test不自动选epoch。不设置目标一二三、自动效果通过线或事后门槛，效果由用户判断；Codex交付后停止，不自动下一版，不擅自新增seed/HPO/任务/实验额度或改变科学合同，不覆盖旧版本和封存来源。

历史应用（v2诊断时点）：v2在共同19模型池Urban四H MAE/MSE macro rank=1.25/1.50；CHARGED由v1的3.166667/4.50变为5.00/7.00，LOA双改善而SZH仅MAE改善、MSE退步；PEMS04/08相对v1改善MAE/MSE为0.9275%/1.7928%及2.2116%/4.4759%，均双9/19。AMS/MEL/SPO最佳validation改善但test MSE退步，暂不归为已证根因。PEMS末20轮best validation改善仅0.126833%/0.006941%，不据此加epoch。上述为已接受的v2诊断结果，用户仍不满意；原诊断候选不倒改为实施规格。后续用户明确同意的msgcond-v3以§11.2为唯一规格并已完成执行；上述v2历史数字不改写成本轮20模型名次。


历史应用（msgcond-v3完成后诊断，现已接受）：12训练/12test、12best/claim、844 epochs/364276 updates及累计240访问逐项对账；25个原监督器/worker PID与原会话已退出，无所属运行/失败任务。本轮仅重哈希实际消费文本，192个二进制只stat并引用生产封存身份，473文件全包校验复用生产声明，不读权重/原始观测/预测数组。20模型池独立重算240整体与480位置，SAE/SSE/count核对通过；不新增test评价。

v3相对v2为3项双改善、8项双退、1项分歧。Urban四H双退，等权MAE/MSE macro rank2.75/2.75；CHARGED为5.50/8.00，AMS/SPO双改善，JHB/LOA/MEL双退，SZH MAE退/MSE改善。PEMS04相对v2改善0.4247%/0.7219%、排9/20；PEMS08退0.03765%/0.30959%、排10/20；相对STAEformer整体误差仍高19.3238%/31.8144%及18.9580%/36.0538%。PEMS04长位置小改善而PEMS08 P8–P12双退，不能称统一解决多步差距。全部未舍入表和物理辅助独立结果见本轮外置报告，不跨域按绝对误差排名。

增量364276条optimizer事件finite且lr/beta1符合原完整OneCycle公式和history，旧714850条按已审摘要复用；没有优化协议漂移证据，不冒称本轮v3-v2逐点exact。PEMS均未触发clip5，末20轮best新增改善0.10165%/0%，末10轮均0，不凭cap加epoch。Urban验证best改善而test退、SPO相反；不是已证根因。worker elapsed合计77020.292421秒，首train至末test可观察跨度77224.563030秒，非GPU小时且不包含初始准入/最终封存。固定receiver时D新增实际消息条件能力已由源码确认，但Wm作用、gamma饱和及分支责任未知；共同B/U/V仍联合训练。仅保留聚合分布信息、状态相关lag先验两个待审研究问题，不选新模块或下一版规格。该次外置诊断及图形已获ChatGPT审核；两文档已精确closure，原报告送审时点不回填，效果由用户判断。固定下一结构以本轮§11.3为准，不由历史候选推定。

# 11. 空间实现规格：历史v1–v8与当前slotroute-v9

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

新配置仅12task、900最大run-epochs/370400 updates，严格继承原主模型12task顺序及科学字段，只改revision/task ID/固定space规格和来源身份。原216断言保留，新增明确12项scope而非任意任务数。全12train/validation→全best冻结→12test各一次→封存；test标开发反馈、按原216加本版实际访问累计，不自动续训、重测或训练17基线。资源继续q1/T2、原batch；E_old=2Sg+Ss，E_new=4Sg+2Ss，是gather/logits主项2倍而非全模型倍数。delta_params=320(d_s-2)+12，分别5772/2892/2252。实现准备时的资源结论为“基于既有证据复用与差异评估接受；本轮未重新实测”，保留当时身份；之后本版已完成正式12-task，不能把旧探针峰值改名为新版峰值。v2诊断/补审已结束且获接受；历史v3边界见§11.2、v4见§11.3，当前v5见§11.4，不补GPU测量。未来实际OOM等按正式失败策略停止，不降batch或追加探针。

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

### 11.4.H 原实现与Omega修复送审快照（2026-12-02历史时点；其后已获审核、closure和真实运行）

以下失败、复验、待审及未启动表述保留原交付时点，不作为当前状态；当前producer、完成事实和本轮诊断边界以§10为准。

**证据、风险和当时停止点**：原implementation-r1保留48次执行、46通过2失败及全部中间版本，未改包或重封。ChatGPT已接受固定规格、科学合同、缓存来源、旧路径与执行接线审查，原Omega FP32条件是本轮唯一数值阻塞。新包`M7-BD-lagreadout-v5-numerical-repair-r1`恢复r1的FP32 square().mean()及r3未归一化linspace共同cotangent，两条件独立ID，原fixture/seed/构造顺序/输入幅度/atol1e-6/rtol1e-5不改。原路径A的left.weight有2个超界；B的w0.weight有1个、继续检查left.weight有3个。仅改W0顺序消除B的W0超界而未解决left；Omega两项分别先投影消息后标量归约，A/B全部六组具名梯度修后均通过。FP64只辅助代数定位，归一化FP32/FP64补充不替代A/B，不以误差小自动接受。

本轮8个持久定向ID全部通过，另2个诊断ID分别用于原路径、W0单项定位、两项投影和生产修后四个阶段；共10唯一ID、16次case执行，12通过4失败（原路径和W0单项各A/B失败，共5个具名梯度subTest失败），失败和数值完整保存，不改原48次账。复验覆盖非零旧w下E/Omega0的exact、原A/B、补充数学参考、空mask/finite、梯度启动、消融/退化和投影复用/绕过；B独立公式、共同初始化、旧分派与22-task监督等未受影响证据按源码SHA复用，未机械重跑。仅Omega生产函数/调用及测试、两文档变化，原14路径其余10条保持原送审SHA。

新R使用未修改的prepare生成22fresh＋5缓存计划；22个task对象与原E完全相等，1700epochs/681400updates、九组、q1/T2、各域batch和科学字段不变。实际381绑定，修后源码和R资源/缓存文件身份更新；原E及v4计划保持。额外投影保存按全P两支计数，另计反向/临时情景，参数及优化器状态增量0；基于历史余量的最小剩余情景约30523.66MiB，不是实测峰值或严格上界。资源结论“基于既有证据复用与差异评估接受；本轮未重新实测”，未来设备/空闲/进程硬门禁保持。本轮无真实模型负载、GPU查询、真实权重/原始test数组读取；只有准备态AUTH草案，新字节及执行材料仍待ChatGPT增量审核，未closure或启动。

机制来源思想只引用用户指定PDFormer arXiv:2301.07945、GMAN arXiv:1911.08415、STAEformer arXiv:2308.10425；本轮未重新开展文献选型，不称完整模型复现。原外置`M7-BD-lagreadout-v5-implementation-r1`保留初次送审快照及历史失败；修后执行材料统一在`M7-BD-lagreadout-v5-numerical-repair-r1`，含增量diff、具名数值、CPU日志、计划/资源/缓存、AUTH和操作草案。新字节待增量审核，效果尚未评价，M7未Closed。

## 11.5 globalroute-v6历史已审执行规格（27-task及完成后诊断已接受）

**接口与来源取舍**：采用§4.2的前置stem target注入，不用v5 lag校正/q/u/Theta/Omega，不用geo/sem硬支持，不增第三模块。B计算思想按ChatGPT指定的[Efficient Attention, arXiv:1812.01243](https://arxiv.org/abs/1812.01243)，完整历史关系组织参照[D2STGNN, arXiv:2206.09112](https://arxiv.org/abs/2206.09112)；比较名单为STAEformer、AGCRN、Graph WaveNet、MTGNN、Crossformer。实现送审时仅读取前两者官方摘要页，未新读全文或比较名单论文，不冒称文献复现/重新选型；精确公式以本次获批规格为准。D是本项目HimNet启发的条件响应家族，不是原生HimNet公式或整网复现。现有实验与同版消融见§10；不将技术完成宣称为创新成立或效果达标。

**B公式**：K12、64消息、4heads、每head16routes×16value。S[B,12,N,64]来自原stem target；c直接复用history_state（Urban20、CHARGED11、PEMS9），a=target availability bool[B,12,N]。`t_i=GELU(Wh vec_k([where(a,S,0);c;float(a)]))`，按k和原特征顺序展开，Wh[32,12*(65+ds)]有bias。E_R/E_S[N,16]独立；`route_query=Wq[t;E_R]`、`route_key=Wk[t;E_S]`，两者无bias [64,48]，reshape为4×16。`alpha_ihr=softmax_r(query)`；`beta_khrj=safe_softmax_j(key_jhr,a_kj)`；`value=WV[S;c]`无bias[64,64+ds]→4×16。`context_khrd=sum_j beta_khrj value_kjhd`，`m_kihd=sum_r alpha_ihr context_khrd`，concat为64。

包括self、不减对角线或1−Aii归一化；不同样本独立。全空源先finite guard再softmax并显式清零，receiver不可用时注入为0；无epsilon/clamp/nan_to_num补救。a不是全变量可靠性，0不是缺失；c保留原填补/摘要语义。Q/K在窗口内共享，k差异来自源mask归一化；隐式每head关系rank≤16，不是任意图或dense softmax(QKᵀ)的exact替代。生产只收集/分发，无N²、无P循环。每k的WV投影各一次，逐k/head矩阵乘保留因子化计算；代价包含12个投影调用及累加，不承诺比单flatten GEMM更快。

**D公式**：`gamma=tanh(W2 GELU(W1[S;m;c;E_R]))`，W1[32,144+ds]与W2[8,32]有bias；`T=W0 m+R((L m)⊙gamma)`，`Delta_H=Wo T`。W0[64,64]、L[8,64]、R[64,8]、Wo[64,64]无bias。全空间仅最终Wo零、W0单位阵；其余linear Xavier、bias0，两个embedding Normal(0,.02)。先原样构造时间模型，再隔离CPU子流39028构造B/D并恢复调用者RNG；实验seed仍2024，全部fresh联合训练。W2/L/R不得同时零；Wo首步梯度有效，上游首步零为预期。

**三个消融**：`_self_only`用m=WV[S;c]绕过跨节点聚集/分发，保留D/前置注入和全部注册参数，名为去跨节点通信；不把原训练BN当作B/D显式通信。`_static_response`固定gamma=0、不执行condition/L/R，保留B/W0/Wo及前置注入，名为去D条件调制。`_late_injection`仍只从原stem S/c算一次Delta_H，原block消费未注入H0，在block输出target加增量后head/U；比较F(H0+Delta_H)与F(H0)+Delta_H的插点，联合训练后增量数值不保证相同。三者公共初始化及参数注册一致；注册数与生效数单列，不新增双关闭fresh或旧消融。

**参数与代价**：相对纯时间，B=35232+448ds+32N，D=14120+32ds，总49352+480ds+32N；实际实例独立核对，和v5净差另见parameters.json，不能把此总数写成相对v5增参。self_only未生效history/E_S/Q/K；static未生效condition/L/R。主要传播O(BKN×4×16×16)；完整历史摘要另有O(BN×12(65+ds)×32)，value/D及原时间block照算。保存beta[B,12,4,16,N]、mask/softmax、摘要、value/D、融合H副本及反向临时量；无P响应展开。原实现资源评估时旧余量不等于v6实测；其后用户启动的initial admission及正式运行已完成。本轮只比较保存的worker成本，不追加GPU查询或将其冒称独立GPU性能实测。

**能力与风险**：扩大全节点支持并在原时间block前提供消息，可能让原时间/变量交互利用空间输入；同时低秩路由可能过平滑、完整历史摘要可能丢细节、共享Q/K无法逐k按内容另选关系，原填补状态可能影响关系。跨节点信息也可能伤害局部域；late与self/static仅检验所定义干预，不识别全部内部责任。不能由新支持推出道路方向/物理cost语义、窗口外信息或已有效果。三种消融只在Urban四H/PEMS08，城市与PEMS04无同样因果证据。效果由完整实际结果交用户判断。

## 11.6 contextread-v7固定规格（历史：实现、22fresh及完成后诊断已接受）

本节保留原实现/诊断交付快照，旧待审措辞不作当前v8合同；真实producer仍为`7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。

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

**验收与解释边界**：12个唯一CPU用例、28次实际执行（26通过、2失败/错误），最后适用字节8模型＋4监督均通过。两次cache断言问题分别为公共未使用参数grad=None的张量比较、OneCycle绑定方法的对象身份比较；原输出保留。改为双方None一致或tensor exact、调度器方法实现/标量状态和实际lr/betas exact，不改fixture、cotangent、loss、容差或生产数学。no_context非零Wo的train/eval输出、BN、公共梯度/clip、短Adam具名状态/参数、OneCycle及RNG exact；full Wc0非零Wo按普通FP32数学退化，独立C/alpha/A全依赖dense参考前向和VJP通过，未用其代替缓存exact。空源/receiver、节点置换、跨batch、全部历史位置、Wc梯度启动、相同旧混合而内容不同对照及消融接线均覆盖；22项九组合成监督与组后技术失败停止通过，缓存无新claim/test事件。原送审时合成累计343不是实际新访问；其后真实22次test已完成，当前实际累计343，二者不重复计账。

**能力、来源与成本**：新增能力是当前接收S/c对实际route内容C的非线性softmax分发选择；同一输入下每head仍经16条route分解，rank≤16，不是任意dense softmax或突破秩上界。相同route内容时score可能只产生共享常量，不要求该退化情形有路由收益。多路径共同训练的跨域取舍现由完整结果及同版消融诊断；路由相似性及内部责任仍未知，不能预称效果达标或创新成立。[Efficient Attention Eq.(3)–(4)](https://arxiv.org/html/1812.01243v10)的因子化思想与softmax非exact限制、[Set Transformer MAB/ISAB Eq.(6)–(10)](https://proceedings.mlr.press/v97/lee19d/lee19d.pdf)的内容汇聚/读取、[Agent Attention Eq.(3)–(4)](https://arxiv.org/html/2312.08874v3)的代理A与聚合内容VA区分已定向读取官方正文；本版把C用于score是本项目固定改造，不复制其完整模型或附加结构。

传播仍O(BKN×4×16×16)，增加Wc投影O(BKN(64+ds)64)、全K score/softmax[B,12,N,4,16]、C参与score反向及拼接/保存。沿原v6正式成功、资源准入与余量，差异场景包含全部K和两条C反向依赖、原时间激活及optimizer，最小估计剩余约27099.88MiB；这是静态场景，不是实测峰值或上界保证。资源结论“基于既有证据复用与差异评估接受；本轮未重新实测”；不预言加速，不改q1/T2或batch，不查询GPU。计划22fresh＋5cached、九组和1700/681400上限见§10；该实现送审时未stage/commit/push、无正式AUTH或负载的历史边界保留在原包；随后已完成实际closure/AUTH及运行。本轮仅诊断与两文档增量未stage/commit/push，待ChatGPT审核，无新增模型负载。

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

**验收与限制**：11唯一ID，19次实际执行18通过/1失败，最终同一生产与测试字节11项通过。原失败、RNG配对修正和日志见§10及外置包。非零Wo下同读取源A_B=A_D=0日历开关输出exact；新日历始终在图，embedding需非零投影后获得有效梯度。B源分数及D逐k响应分开公式/VJP检查，普通FP32 atol1e−6/rtol1e−5；专门exact不放宽。24/288全部槽、跨日周、非法输入、mask/节点置换/批次独立、H/stem来源、一次原模块调用、旧分派与完整九组监督均覆盖；合成技术失败停止测试不是真实训练失败。新CPU证据不能代替效果或GPU测量。

**资源与科学解释**：在v7同设备成功与既有准入余量上，计入post-time H/融合反向保存（全K/全C场景）、g/B/D投影、广播后preactivation、参数/梯度/Adam；4倍额外激活场景剩余最小约26349.06MiB，非实测峰值或严格上界。原B传播无新增N²或P维，新增投影MACs=B*(K+1)*16*32，不预言速度。保持q1/T2和batch，结论“基于既有证据复用与差异评估接受；本轮未重新实测”。2×2只描述新增日历整体、读取源及组合，不能拆B日历/D日历贡献；CHARGED无机制消融，不由full变化做单因素归因。潜在失败包括日历与Urban既有编码冗余、H分布与接收条件失配、联合训练优化取舍；不是已证根因。生产已完成，结果及四角证据见§10。

外置`M7-BD-calread-v8-implementation-r1`包含独立计划、495绑定、参数/逐字段差异、缓存链、CPU逐ID及失败快照、资源评估和不可启动操作草案。原草案及送审快照保留；实际closure、正式AUTH与生产结果见§10。论文主比较一张总表，Urban消融四H等权、PEMS08整体/位置，历史开发仅内部诊断；不设自动效果通过线。

## 11.8 slotroute-v9固定规格与实验边界（实现待审）

四角均从原RevIN、stem、完整时间block各一次得到的H读取target视图S[B,12,N,64]。历史状态c为原pre-RevIN的20/11/9维，a为原target_valid；仅使用既有历史TOD/DOW及24/288槽校验。沿用calendar_B(g_last)、calendar_D(g_k)、节点身份、WV逐k投影、Wc、原分发ell。D按v8的原gamma、W0/L/R/Wo计算，clone H后仅target注入一次，原native head、U、完整多通道denorm各一次。保持G5/R4、U/V、残差、BN与原dropout，时间参数参与fresh联合训练。

A在原窗口来源分数L[b,h,r,j]上加Z[h,r]·V[b,k,h,j]/4，用同一V同时求分数和聚合值。按a在来源j轴归一化得到beta，C=beta V，形状[B,12,4,16,16]。Z[4,16,16]共1024个参数。两有效来源的对数权重比从L_j−L_l变为L_j−L_l＋Z·(V_kj−V_kl)/4，可以随k改变；相同的来源增量会消去。包括self，空来源先保护softmax输入再输出零。

T按每个batch/head/route独立处理C。live_t表示该槽至少一个来源有效。对于live_k，J={t≤k且live_t}；s_kt=C_kᵀ M_h C_t/4＋λ_hr[k−t]，其中λ_hr[0]固定零。C̃_k=C_k＋Σ_{t∈J}(softmax_J(s)_t−softmax_J(0)_t)C_t。当前空槽输出零，单合法槽保持C。匹配用ell＋Wc([S;c])·C̃/4，分发值也用C̃，接收端依原availability屏蔽。M[4,16,16]及λ[4,16,11]合计1728个参数。同一head各route共享M，各route单独学习11个相对偏置。无预测轴循环、节点两两矩阵或新增模块。历史方向t≤k限于该内部算子，H和窗口摘要仍消费完整历史窗。

v8公共初始化之后直接注册三个全零张量，合计2752，无新增随机抽样。零M/λ令合法softmax与均匀项相消；Wo非零时，非恒定消息可使M、λ、Z收到梯度。真实Wo零初始化下首步上游受阻。四角注册相同参数；仅A关/T关/双关分别停用1024/1728/2752，双关沿原v8 full计算次序及D前向，缓存保留其真实producer和test身份。固定输入、固定权重时每头每个(k,t)节点对映射仍通过16条route；整网另含非线性和跨变量时间路径。动态来源可能削弱跨槽route的一致性，中心化差分也可能放大噪声；跨域收益和对长位置差距的影响仍待实证。

后审沿用§10.1。固定17参照＋full为正式18池，另报v8、纯时间v10及完整历史共同池；10个时空模型子池仅用于内部机制诊断。Urban主模型列四H与等权综合，消融正文只列等权综合；PEMS04/08列整体及全部位置，PEMS08四角分近远期和领先差距。CHARGED列六城对v8和纯时间v10的MAE/MSE、等权macro及城市贡献。四角E(A,T)记录同尺度条件差异E10−E00、E11−E01、E01−E00、E11−E10，交互I=E11−E10−E01＋E00，另列相对full的误差变化。单seed、局部消融和开发test限制保留；full最优并不能确定每个位置的交互符号。论文完整主比较一张表，跨页同号；历史版本只作内部诊断。效果由用户判断。

# 12. 空间关系与baseline结构

v1–v5主模型的历史geo定义（v6/v7不消费此硬支持）：UrbanEV官方275区域distance.csv；CHARGED各城官方WGS84椭球距离；PEMS采用发布distance.csv的距离权重（单位及是否道路物理长度未核实），派生无向图、平行边取最小合法权重、最短路不可达∞。各节点取至多8个非self有限近邻，并列按固定node order，双向并集+self，不用∞补满，不静默修改原adj。对称支持不要求对称attention。

v1–v5主模型的历史sem定义（v6/v7不消费此硬支持）：仅相应任务train目标，24小时日内均值剖面；PEMS仅构图时按小时先聚合。去均值L2归一化，严格正cosine至多8个非self，保持有向row-top-k+self。norm(centered)<=1e-12 max(1,norm(profile))为常量，仅self且不作为别人候选；真实零参与、缺失独立mask，缺训练小时不得借validation/test补齐。缓存绑定数据版本、split/node order、来源及代码SHA、方法参数。

16个外部baseline为AMD、DLinear、ModernTCN、PatchTST、TimeMixer、TimeXer、iTransformer、PDFormer、HimNet、TESTAM、D2STGNN、MegaCRN、STDN、STAEformer、Graph WaveNet、AGCRN；另列完整v10及v1主模型，共18，指原216项比较集合；v2当时诊断共同池为19模型；v3历史共同池为20模型；v4诊断时加入完整v4为21完整模型，消融另列，固定17参照＋该轮v4另构成18模型排名视图，不改原216项集合。保持原生机制和全部批准历史字段输入，时间模型按BN计算、无显式跨节点传播。结构与训练配置分区保存。七时间baseline跨全部第四章数据域继续使用第三章当前采用的最新统一第二轮UrbanEV MS结构，只适配N/C/L/P、target、输入及日历；不恢复历史M、C.1或弃用版本，PatchTST按实际MS的e_layers=2，ModernTCN保持B_cfg。只有九个新增空间/时空baseline适用对应数据集作者结构→作者推荐完整默认/默认入口→构造器明确默认的回退，缺必需值则报告，不任选相近数据集。完整v10与已封存主模型结构不倒改；v2已完成§11.1实现审核及12-task训练/test，producer为`M7-BD-histstate-v2-implementation-r1/run-v2-r1`、commit=`01e6abb04fc937b165298650b9f7d612842b0845`，U/V结构保持保护；v3历史规格见§11.2，实现、运行及诊断已接受；v4固定规格及历史消融见§11.3，已审实现/closure/AUTH后完成32任务，诊断已接受；v5固定规格见§11.4，已完成22任务且诊断已接受；本次v6已审执行规格见§11.5，全节点因子化B为明确支持变化，正式AUTH及27项运行已完成；v6当时23完整模型池保留；历史已完成v7为24完整模型共同池和固定18池另列，不修改各历史集合。v6完成后诊断已接受；v7已执行规格见§11.6，22fresh结果及信息消费/接口诊断见§10.7，已接受并closure；v8已完成规格见§11.7，已核验25个完整模型×12任务的内部共同池及固定18池。三类来源均不能携带旧训练参数覆盖§14统一协议。

Graph WaveNet固定gcn_bool/addaptadj/randomadj=True、aptonly=False、adjtype=doubletransition，随机初始化仅指自适应参数，不随机化固定图。MegaCRN用model/traintest_MegaCRN.py默认结构；STDN PEMS08用作者默认入口conf/PEMSD4_1dim_12.conf结构，训练字段全部覆盖。PDFormer原生baseline保留train-only DTW/模式构造，主模型cosine是改造，不能互相冒名。

**固定地理图迁移（用户批准的现行定义）。** CHARGED逐城以官方距离D按目标node_order显式对齐行列ID，核对有限、非负、对称、对角零。sigma=std(vec(D),ddof=0)包含完整矩阵全部元素及对角零；W=exp(-(D/sigma)^2)，严格小于0.1置零、等于0.1保留，得到基础加权A，Aii自然为1。float64计算、阈值后float32缓存；非self零距离有效，不减距离均值、不加2/epsilon、不跨城估sigma。缺失/负值/错位/sigma<=0阻断该城图准备。这是DCRNN来源高斯核向CHARGED的明确迁移，不称官方邻接或已验证最优关系，不搜索阈值。

令R(A)=diag(A1)^(-1)A，零度行输出零。Graph WaveNet消费[R(A),R(A.T)]；D2STGNN消费[R(A).T,R(A.T).T]，分别保存gwn_supports与d2_supports，不混用未注明方向的supports。即使对称A导致两槽重复仍保留两槽；D2后续动态关系、归一化及mask+1e-7按来源保留，固定先验阈值不意味着动态图外严格零。

PDFormer的CHARGED输入A已经是权重，不再高斯化；hop由A>0求有向跳数，对角0、不可达/截断511。若后续绑定结构实际使用dist，必须保留原始距离为代价，不能把相似度当距离；当前登记profile为hop。STDN非PEMS消费B=1[i!=j且Aij>0]再走原cal_lape维度32。不得因孤立点/维度不足缩编码、删节点或补边。UrbanEV基础拓扑保持原adj.csv和节点顺序，不全局对称化/改成高斯；模型派生自环/二值化另记。PEMS预制连接来自发布有向边的0/1邻接，cost单列为距离权重；PDFormer来源PEMS bidir=True仅作用于其连接副本，主模型无向距离近邻规则不变。原生模型若实际需距离转权重，须记录来源流程，不能将更大cost作为更强连接。

HimNet/MegaCRN/AGCRN/TESTAM保持内部学习关系，STAEformer不增加固定图mask或图位置编码，七时间baseline及完整v10不注入空间图，v1–v5历史模型用自己的geo/sem，v6/v7使用获批全节点因子化支持。逐域保存距离/原邻接SHA、node_order SHA、sigma/阈值/dtype、自环政策、基础及模型派生SHA；排除自环后报告边数、密度、度分布、无外邻居、孤立点及强/弱连通分量。图密/孤立本身不授权改图；仅真实接口/数值不可执行阻断受影响项。地理构图不读取需求validation/test或据其调阈值。

TESTAM保留原生12输出槽，Urban四H独立训练选索引2/5/8/11，CHARGED选0，PEMS用全部12。主损失、全部专家误差、路由伪标签及mask同时选对应位置，无额外未来监督、不新增可学习P1头。历史TOD加L后选择H，小时周期24、五分钟周期288；不得改成加H后再选H。未监督槽不称已训练12步成果。

# 13. 数据和主模型12变体（v9全批22fresh＋5cached见§10）

UrbanEV 275区域fold6端点3475/3909/4344、L12、H3/6/9/12各P1；原train-only scaler及split-local窗口不重写。F4顺序volume,e_price,s_price,Ta,P,h,hour_sin,hour_cos,weekday_sin,weekday_cos,is_weekend，target0。只预测t+H，未来calendar对应t+H，不用案例测试周替代主比较完整test。

CHARGED v3 Hourly DOI10.5281/zenodo.15814263，2023-04-01至09-30共4392小时，端点3513/3952/4392，六城独立train/graph/eval、无参数共享。AMS2449/JHB47/LOA229/MEL63/SPO47/SZH1445完整站点，按volume列顺序核对距离/站点ID，不按全期总量排序、不top300、不remove_zero。C4=[volume,temp,humidity,pressure]，volume为kWh，城市天气复制到节点；L12→下一小时P1。每城正式主表各保留MSE/MAE，不用汇总均值代替；额外六城等权相对改善只可描述，不是效果门槛。

PEMS来源为原始基准发布者wanhuaiyu/ASTGCN，固定commit `86efe627f8d7a1d461be9446a3c9d0960c301d0b`；data/PEMS04/pems04.npz、data/PEMS08/pems08.npz及各distance.csv。README明确flow,occupy,speed，分别[16992,307,3]和[17856,170,3]；时间轴2018-01-01起/2016-07-01起5分钟，L12→P12只监督flow。60/20/20端点10195/13593/16992及10713/14284/17856；整数边索引对应数组节点轴，不能推造GPS/传感器ID或距离单位。

新数据先切时间轴，标签完全在本split，历史可来自之前时点；每连续变量在train有效值跨时空拟合均值/总体std，城市天气按唯一时间统计，零方差scale1。缺失输入只因果ffill、无此前值用train均值；缺失目标不填监督，真实0有效。全部模型同节点/时间原点/标签/输入/scaler/mask；未来仅时间戳日历，不供实测未来天气/价格/需求。CHARGED发布端已有IQR/零序列插值等处理，PEMS为作者加工基准；train-only拟合不能写成整个数据生产链严格无未来信息。

# 14. 同数据域统一训练、评价与早停（最新patience）

| 数据域 | 初始候选同步全图batch | max_epochs | patience | weight_decay |
|---|---:|---:|---:|---:|
| UrbanEV四H | 32 | 50 | 20 | 1e-5 |
| AMS | 4 | 50 | 20 | 1e-5 |
| SZH | 8 | 50 | 20 | 1e-5 |
| JHB/LOA/MEL/SPO各城 | 各32 | 50 | 20 | 1e-5 |
| PEMS04/PEMS08各域 | 各16 | 200 | 40 | 1e-4 |

同一数据域全部18模型完全共用本表，batch是B个同步原点×全部N，时间模型flatten BN，不切节点microbatch；train/eval同B，accumulation1，drop_last=False，train独立固定数据RNG shuffle，val/test不shuffle。

Adam constructor lr=.001、betas=(.9,.999)、eps1e-8，全可训练参数同衰减，无专属参数组；clip global norm5，FP32、AMP关闭、seed2024。TF32 matmul/cudnn关闭，cudnn benchmark=False、deterministic=True；线程/环境绑定实际资源。模型固有dropout保持来源结构。第一轮就监督完整批准P，关闭horizon curriculum与未来真值回灌/teacher forcing/scheduled sampling，保留自回归解码自己的预测。

OneCycleLR每成功optimizer.step后一次：max_lr=.001、pct_start=.10、cos、div_factor25、final_div_factor10000、three_phase=False、cycle_momentum=True、base_momentum.85/max_momentum.95、beta2=.999。初始lr4e-5、计划末端4e-9；beta1随OneCycle变化，不称始终.9。total_steps=max_epochs×真实steps_per_epoch，早停不重算、不补周期、不根据best重缩放。

每完整epoch一次完整validation，以训练集标准化MSE严格“<”更新同一best，并列保留早best；只有严格改善清零stale，连续达到20/40轮未改善停止。无课程模型特殊延后。所有预测误差统一标准化MSE，AMD selector、TESTAM全专家/路由、MegaCRN记忆辅助项按固定来源分别记账，不用辅助loss选择best，不称总损失完全相同。正式指标仅标准化MSE/MAE；原物理单位MSE/MAE另标辅助。按有效元素SSE/SAE/count汇总，不平均batch均值，不计算RMSE。

全部216项训练技术完成后冻结所有配置和best清单，再各一次正式test，固定顺序自动接续；不逐epoch test，不据validation删模型，不用test择参。test执行身份不明则停止该项自动恢复，不重复后择优。Urban四H另作等权，PEMS整体及12位置来自同次预测，六城独立列示，不混不同物理单位作总平均。第三章Urban test曾参与开发的历史保留。

# 15. 预算、有限资源探针与恢复

已完成的216项fresh比较保留原task ID/原顺序：216个单任务训练波次→全best冻结→原序216次test→封存。v2/v3已按各自全批冻结/test流程完成；后续每版按§10纳入完整主模型12task及当版批准消融，逐数据组完成train/validation→本组全best冻结→对应test，不重跑17基线；训练、validation、test仍不与另一任务GPU计算并行。

用户已批准统一q1/T2：torch intra-op、OMP/MKL=2，interop=1，OPENBLAS/NUMBA/NUMEXPR/VECLIB=1，DataLoader num_workers=0。UrbanEV/JHB/LOA/MEL/SPO batch/eval_batch=32，AMS=4、SZH=8，PEMS04/08=16。任务仅training.threads由1改2，其余科学字段完全保持：18模型、216项、seed2024、Adam/OneCycle/FP32、50/20与200/40，16200run-epochs、6667200最大更新不变。线程环境在子进程启动前设置，worker在任何模型/数据计算前核验环境、设置并读取torch实际线程；train/test同入口，生成器不退回T1。

联合探针r2完整54组/324条件/756波/1296worker/32400更新，全部成功，无OOM/失败/预算未覆盖；本次8271.264713955112秒，历史累计18718.58358510118秒。独立resource-adoption.json采用原producer及SHA，旧not_admitted、r1导入失败7.977536864578724秒、原日志和成本不改。q1/T2是用户基于实测作出的统一工程选择：主模型与完整v10训练段未从并发获益，部分baseline及短测端到端存在并发优势；q1下T2/T4训练成本接近，T2降低线程配置。不声称所有模型串行最快、GPU必满载或全局最优。

资源选择已固定，resource_frozen=true；execution_authorized=false。结束并发/线程选型，不再追加任何GPU探针（含更名smoke/暖机/数值一致性）。38280秒上限及剩余量只属于历史资源探针，不是正式训练总时限或算力余额；正式任务按各自epoch/update上限、strict validation best及早停执行，不新增任意总墙钟截止。正式OOM/nonfinite/身份及其它技术失败停止后续并保留现场，诊断修复审核后处理，不沿用探针局部跳档，不改batch/seed、不删任务、不自动重测test或扣减任务完成额度。原finite、STOP、有界所属清理、恢复身份、test-once及封存机制保持；不保存逐步完整状态。

启动时按合法单GPU分配、driver UUID/minor及预期设备核验，要求无已有GPU计算进程和必要空闲显存，不任选空闲卡或让用户手找UUID。当前8逻辑CPU、父quota未知证据不扩大为16核。正式调度统一q1，保持既定CPU亲和。排期可由逐task T2/q1训练段和实际更新量估算；validation/checkpoint/I/O及长任务差异单列假设，不作为新准入硬预算。

## 15.H 已完成资源选型的历史准备合同（以下保留原时点，不再作为当前启动或补测依据）

216项fresh：Urban72×50=3600、CHARGED108×50=5400、PEMS36×200=7200，共16200最大run-epochs。逐项update上限=cap×ceil(真实合法train原点数/B)；B须正式训练前冻结。无HPO/额外seed/消融/效率或备选模型额度；技术失败成本另记，不因效果差重跑，不清零续训计数。

旧r1–r4的25项资源测量已完成（24项历史采用＋r4一项新测量，无跳过），保留真实producer、原failed波次及成本。用户随后暂停“整轮全q1、维持原216顺序”的冻结决定；`M7-resource-adoption-and-formal-preparation-r1`中的q1表格和估时仅是已撤回采用方向的历史草案，不能作为现行冻结依据。当前资源未冻结、正式执行未授权。

当前唯一资源准备路线为真实任务组、同工作量的T2/T4与q1/q2/q4联合对照，外置`M7-real-task-thread24-q124-probe-r1`待修订后ChatGPT增量工程复审。用户已批准T2/T4范围，并在原14400秒上追加23880秒，累计38280秒；运行期8GiB预警化及指定T4/q4超额订阅亦已批准，不重复请求资源裁决。原`M7-real-task-q124-probe-r1`4线程准备包保留原字节；更早486同构缺项准备和189.48小时候选仍为未采用历史，不作为当前启动入口。正式216任务、343绑定、模型/输入/划分/batch/seed/Adam/OneCycle/FP32/50与200epoch/20与40patience/MSE与MAE/test-once不改，16200run-epochs及6667200更新上限保持。

直接继承原54个四任务组的task ID、成员顺序、q2两对与离线分组依据，不重新分组。18组UrbanEV同模型H3/H6/H9/H12，36组为每模型其余八域分两组，AMS/SZH分开；每正式task在分组表恰好一次。T仅2/4、q仅1/2/4：每条件q1四波[a]→[b]→[c]→[d]，q2两波[a,b]→[c,d]，q4一波[a,b,c,d]。奇数组T2/q1→T4/q1→T2/q2→T4/q2→T2/q4→T4/q4，偶数组各q先T4后T2；单控制器串行完成条件，无跨T重叠。完整54×2×3=324组级条件、756波、1296短worker实例、32400探针更新（6480准备/25920计时），不新增科学任务或正式实验，不新增高q/线程/强制复测。

统一参数化协议`real-task-e2e-25-thread24-v1`：每task各条件fresh模型/优化器、seed2024、独立数据RNG、同一合法train取用规则，完整正式OneCycle长度，仅前5准备+20计时，共25更新；无校准/自适应长块。任务配置及原task SHA不变，线程为独立资源override。保留数据搬移、origin/日志、predict、辅助loss、backward、clip、标量读取、optimizer/scheduler及必要更新日志；仅两训练块边界同步。无validation/test计算、checkpoint读写、数值一致性探针或逐步完整状态转储。

每条件全部worker一致使用T：torch intra-op=T、OMP_NUM_THREADS=T、MKL_NUM_THREADS=T；interop=1，OPENBLAS/NUMBA/NUMEXPR/VECLIB=1，loader num_workers=0。子进程启动前设置环境，worker初始化设置并实际验证torch getter及环境值；不能只检查计划。控制器自身1线程仅为记账，不是T1候选。线程进入condition key、目录、slot、ready/GO、身份、回执、OOM、成本和汇总，拒绝跨线程GO/结果、继承错环境、混合slot或状态复用。可见8逻辑CPU、本层quota无限、父quota未知；T4/q4配置16计算线程，不声称16核，不扩亲和或改系统，记录CPU使用/节流/争用与未知边界。完整比较T2/T4后确定统一最终线程，再采用各组并发方案；正式comparison-plan当前线程字段保持原字节，资源冻结时再同步。

主指标为固定四任务本条件首worker启动前至全部worker退出及必要wave回执完成的端到端时间，含全部波次与最慢尾部。全计划/Git/完整SHA仅一次准入，在条件比较外、总成本内；每task原loader和实际import核验仍一致保留。并列初始化、5/20训练块、退出收尾、排空吞吐、显存/最低空闲、CPU/I/O；CPU累计统计区间注明，GPU util仅以实际训练块区间内的样本计算，未采到记未知。

联合汇总保留每组六格及状态。第一层同组同q的R=T4时间/T2时间，R>1表示T2更快；q1/q2/q4分别只在共同成功组计算总时间之比，列共同覆盖、OOM与缺项，不以胜负数或逐组比值算术平均选线程。第二层分别形成全T2与全T4方案：每组在该T成功q中取最短端到端值，只有全部54组可用才给完整同任务集总时间，缺组不能删掉让方案变快。最短完整方案仅为实测候选，结合配对覆盖、容量与CPU争用后送审统一线程，再列该T的各组q；跨q线程反转、差异小或覆盖不足如实记录。不宣称统计显著、全局最优或把短测倍数乘正式数天耗时。

仅明确结构化CUDA OOM可局部淘汰精确(group,T,q)：保留原failed、异常/slot/PID/start/UUID/退出码/部分更新/成本，清理所属worker且确认退出、归属与资源恢复后跳过该条件剩余波，继续其它条件。部分成员成功不算条件成功；T4/q4 OOM不推断T2/q4，q2 OOM不推断q4。q1 OOM报告实际task当前batch正式准入问题，不自动降batch、换组或重试。其它程序/非finite/身份/损坏控制文件/未知退出/清理未确认仍停止全队。旧显存投影只辅助分组估时，不直接跳档。

**已获用户批准的资源规则**：核验独占归属后，运行期8GiB空闲线仅预警/记录，不停止或预判跳过q，不记作OOM。启动空闲、OOM清场后8GiB恢复、合法设备分配/外来进程/实时归属/非finite/其它技术错误及总预算继续硬门禁。T4/q4最多16计算线程在可见8逻辑CPU上作为已指定超额订阅对照，不提前排除、不声称16核、不扩亲和或改quota。资源决定记录与整体工程批准分开：当前无可启动resource-review或运行attempt；新代码字节仍待增量复审。

旧409同构成功、16443历史文件、原failed与成本保持真实1线程身份；旧T4准备未运行。均只能作分组/容量/成本及仍适用工程证据，新主对照直接复用0项，不能冒充T2/T4新协议实测。

现行累计硬上限38280秒=原14400+本次已批准23880；历史已用10439.34133428149秒只计一次，本次余额27840.65866571851秒。至少60秒最终收尾，负载截止=foreground arm单调起点+余额−60，实际准入已消耗时间自然扣除，组准入仍要求其全部六条件高情景+20秒清理；不足保留budget_uncovered，不选便宜条件凑完成。旧单T4的9480秒建议不叠加。T2分项低/中/高5558.71/6826.01/14386.44秒、T4为5239.22/7188.71/13335.60秒，共享准入30秒后合计10827.92/14044.72/27752.04秒；情景估计保持，不冒称实测或完成保证。预算及资源规则已批准，剩余门禁仅是修订字节的工程复审和用户最后启动。

预算以计划绑定的resource-decisions.json为唯一获批资源字段来源；启动review、cumulative_remaining、controller deadline、整组准入、终端成本和inspect均核同一cap/prior/reserve及规则身份。未来整体批准必须精确匹配plan/harness/accounting模块/资源决定SHA和累计额度，不能用任意字符串或无绑定布尔值放行。本轮不生成overall approved=true或正式训练AUTH。

资源探针最终计账采用terminal-card-cost-v2，保持组级T/q排名的计时边界不变。执行返回后记录execution_ended；cumulative-cost.json仅是明确final=false的执行快照，不作后续累计引用。成功路径先确认自有worker退出，完成coverage/summary、payload manifest、Python身份与系统sha256sum校验、result-seal.json及其身份核验，再采样最终cutoff；最后原子发布complete.json，其final_cost是独立于payload的唯一成功最终成本，亦为完成标记。完成检查必须验证该最终成本，不能只看到result-seal或执行快照就认定成功。manifest不含自身、checksums/result-seal或终端回执；checksums包含manifest、不含自身；终端回执绑定已封存身份，不递归自哈希或重封。

失败路径保存原始异常、真实退出及完整/部分更新现场，尝试部分coverage/summary整理并写failure.json，再采样最终cutoff，发布final-cost.json；终端成本绑定failure及可得汇总身份。整理/封存失败不会替换原始失败；退出未确认、记录损坏或整理异常令accounting_complete=false，不能生成成功complete。失败最终回执自身无法落盘时保留原失败和可确认部分，不保证SIGKILL/掉电仍可落盘。最终成本=历史一次+cutoff−arm起点，细分execution/finalization；收尾预留不当实际耗时，成本不裁剪到cap，真实超限如实失败。cutoff位于全部必要完整性检查之后、终端回执自身构造/原子发布之前；不递归计入该最后回执的末次写入。CPU user/system保持进程累计统计口径，不用与不同起点wall相除宣称纯训练利用率或证明CPU瓶颈。

五路径原子发布closure `3e387a9a3b52af4f0ab02763977ac399c475a6f9`（父`ee9110140a7cd2ee8c0cadbc766ea9d156ead8be`）保持，本轮不重复closure、不改正式comparison-plan或执行代码，不stage/commit/push。完成新字节增量工程审核后用户最后一次启动tmux总队列；当前仅准备代码/计划/CPU证据和关闭门禁的命令草案，不查询GPU或运行模型。资源冻结和216正式AUTH另待后续；不以无精确混合池为由自动全q1，也不为凑同构并发新增正式副本。

**第四章并发数值验收修订（用户2026-11-14批准，现行规则）。** 并发选择前后均不要求或运行串行与并发的专门数值等价检查：不比较模型参数、梯度、Adam状态、逐步loss或预测张量，不设exact、allclose、逐位一致或最大误差门槛；不为取得数值等价证明增加训练计算。不得将已取消的等价探针改名为smoke、暖机或稳定性检查继续执行。上述5次准备更新只为资源计时准备，不承担数值等价验收。

资源准入与正式训练不默认生成numeric-full-step-*.bin、完整逐步参数/梯度/优化器状态转储或等价的持久化数值轨迹。正常best/last checkpoint与已批准epoch指标记录继续保留，不把恢复所需状态保存取消。正常finite检查、OOM处理、进程归属、checkpoint/resume身份、数据一致性、test访问边界和产物完整性校验均有效；已有模型接口、空间零增量、稀疏/dense等正确性断言也不因本并发政策而删除或放宽。

资源证据记录实际显存、安全余量、耗时、吞吐、GPU忙碌/资源争用、设备/线程和适用范围。并发数值等价统一登记为“本轮按用户批准不执行；基于任务独立执行机制、既有证据及差异风险评估接受”，不得记为新版数值等价实测Passed。通用/历史probe浮点容差条款不再构成第四章串并行比较门禁，第三章历史探针记录及证据保持原样。仅并发资源OOM优先减并发、保留科学batch；独占OOM仍按同域batch规则。本次仅落实政策，不授权GPU资源测量、正式训练或test；18模型/216项/16200 run-epochs及§14协议不变。

恢复须保留model/optimizer/scheduler、全部RNG、best/patience、已完成epoch/update。技术失败留现场和失败成本，最小修复与审核后续办；不自动无限resume或额外延长上限。

# 16. 启动、产物和职责

此前工程审核、79路径/r4/原子发布及q1/T2接线closure均已完成；q1/T2生产commit为`791ab775e808f3ed0c9a93136d26b37774f99fb3`，外置AUTH及216任务运行身份已封存。comparison-plan的execution_authorized=false保持原设计，由真实外置AUTH承担当次执行授权，不为完成状态回填配置。现正式run complete记录216训练、216test；不修改原封存包或AUTH。原诊断及文档治理已完成；v2实现与增量文档已审核、精确closure及独立AUTH后完成12-task训练/test。v2诊断/补审已接受并完成文档closure；v3按§11.2完成实现审核、closure/实际身份/AUTH及用户启动的12-task运行；v3诊断文档现已closure；v4按§11.3完成实现审核、closure/AUTH及九组32-task运行，诊断文档已接受并closure。v5的22任务结果诊断与两文档澄清已获ChatGPT接受并closure，当时累计294开发test。globalroute-v6完成27项训练/test、1964 epochs、800661 updates，累计321开发test；其诊断与两文档已获ChatGPT接受，用户仍不满意PEMS效果。calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。v6正式AUTH与唯一run-v6-r1历史身份见§10，v7正式AUTH及run-v7-r1已完成绑定执行，run-v5-r1保留为历史producer。后续版本仍遵守§10/§10.1，不复用旧AUTH启动新模型。初始联网/合法设备/clean与来源门禁、tmux守护、对应批准scope的完整best冻结再test-once（后续开发按数据组执行，历史全批流程保持）、有界停止及失败计账机制保持；不自动重测test或恢复训练。B1仍仅helper与worker接口恢复证据，不冒称生产续跑已验收。

实际依赖绑定须覆盖主模型、全部baseline、数据准备/读取、worker/supervisor和封存的执行链，包含包初始化、函数内导入及实际读取的配置。M7的proc_start/JSON小工具独立隔离，不再为该工具导入旧launcher。静态保守依赖闭包、实际import审计、运行时读取/验证的资产与作者来源快照分列；历史参考不是执行入口。任何漏绑/篡改负例仅使用临时合成副本，不修改第三章文件。

最终封存严格按“写完关闭产物→任务/收据/claim/best/指标/集合核对→Python全部身份验证→系统sha256sum -c→原子发布complete.json”。manifest覆盖全部payload（含新汇总），排除manifest/checksums/complete控制文件；checksums覆盖payload+manifest，排除自身及complete；complete绑定manifest与checksums SHA，不做循环自哈希。失败保留现场且无成功标记。正式worker由supervisor记录每次启动/退出的UTC及Unix时间、monotonic墙钟、PID/proc_start、日志路径与SHA、config/runtime身份及真实退出码；墙钟截至supervisor观察到退出，包含轮询延迟，不称GPU小时。失败独立写入不可覆盖的failures/<task>-<phase>.json，不混入成功receipt集合；缺失/损坏成功receipt也拒绝技术成功。train的completed_updates只计启动偏移之后完整有效的optimizer_completed事件，事件在optimizer和scheduler均完成后、无关汇总前立即写入并flush；累计update最大值另记。completed_epochs及last_completed_epoch只取新增完整history，history位于完整训练、validation和best/last保存之后，不读取checkpoint推测恢复点。截断、损坏、范围不明的日志保留可确认计数并置accounting_complete=false及明确错误。异常类型采用结构化worker记录或明确的监督验证异常，信号退出保留负returncode，不据traceback猜根因。test使用独立test-access.jsonl及启动偏移：before_forward的0基batch=b与after_forward的batch=b+1配对，按同步预测起点样本计已开始、已完成和未确认范围，不使用train更新/epoch计数；成功receipt的batch/origin总数也须一致。缺失、损坏或未配对记录保持不完整，claim和已发生访问保留，不自动重测。正式worker使用独立session/进程组并绑定创建关系、PID/start；首失败、STOP、Supervisor异常和可处理SIGTERM/SIGINT统一进入有界收尾：合作STOP最多10秒，必要TERM后5秒，必要KILL后5秒，各slot共同轮询。发送信号前核对所属PID/start/组/session，不杀无关进程。上述常量只用于异常收尾，不给正常训练增加run/epoch超时。到限仍未确认退出时，保留returncode=null、exit_unconfirmed及accounting_complete=false；日志只读有限快照前缀并记录字节数，不追逐仍增长文件。失败回执及Supervisor failure.json保留原始异常、清理/计账错误、真实退出码或未确认状态，不能等待无界或继续调度/发布complete。首失败停止后续机制不变。SIGKILL/掉电/内核不可中断状态/监督器被强制终止不保证回收或最后回执落盘；事件未持久化不冒称已确认进度，不扩建自动恢复系统。生产216覆盖断言不因少量CPU夹具被放宽；集成测试须真实覆盖监督调度与seal，而非仅单worker。

外置资源探针跨进程JSON控制文件采用同目录唯一临时文件，完整写入/flush/fsync并关闭后，以原子hardlink create-if-absent发布并fsync父目录，拒绝覆盖；仅清理本调用且inode身份匹配的临时文件。ready、GO、calibration、身份及收据统一由该发布入口生成；消费者仍验证阶段、slot、wave-spec SHA和精确工作量，不忽略JSON错误或无界重试。r1非原子发布失败原字节保留；r2历史测量通过真实producer路径、receipt/GO/结果SHA纳入统一视图，不复制冒充fresh、不重跑q1。原子发布修复前只读定位的正式队列owner/runtime启动读取及STOP诊断竞态，此前已在runtime_io.write_new应用同目录临时文件+flush/fsync+close+原子hardlink的create-if-absent发布，保持原JSON序列化和字段，不改调用方、训练计算或test-once。只清理本次inode匹配临时文件；文件发布/目录fsync异常仍失败，不放宽身份。当时新增5项CPU用例及2项受影响正式队列合成用例通过；该五路径修复已审核并closure至3e387a9a3b52af4f0ab02763977ac399c475a6f9，不再列为待审；不扩建执行平台。

外置资源探针的退出监测采用逐slot状态：运行、退出待确认、已取得退出码、产物已验收。仅同一已登记Popen的明确退出迹象可进入2秒固定确认窗口，并受原wave/全局截止时间约束；实际PID/start/namespace/boot矛盾立即拒绝，不进入等待。状态推进融入监督循环，不能阻塞其它q2/q4 slot；未确认时不发新GO。退出0仍验收完整产物，非零退出仍失败。旧GPU样本中退出PID最多2秒等待刷新消失，不作为存活证明或永久白名单；未知PID仍拒绝。2秒是50ms循环的有限调度宽限，不保证所有内核状态能在期限内确认；超时安全失败。保留原始读取阶段、身份字段、异常类型、单调时间及前后poll，小型诊断不包含数值状态转储。正式队列不复制该namespace/NVML监测器。旧24项测量保留旧producer commit，其r4复用依据为当时计算路径字节/AST与任务身份不变；该修复审核、9路径closure及最后一配置现已完成。已完成的补充探针当时改变了updates/completed_worker等计时AST，其旧测量复用仅限当时认可的容量/成本及历史参考，不声称不同计时版本AST全等；此处不登记新的探针待办。

PDFormer固定图、候选选取、初始化与模式拟合通过分别绑定的identity引用，不能按默认目录/文件存在判断就绪。现行候选合同为用户选择的方案B：“PDFormer来源预处理的时间覆盖适配”，不称原论文未经修改的原生配置。用全部合法训练窗口的起点计数L_legal，固定K=min(cand_key_days×steps_per_day,L_legal)；K>1时i_k=floor(k×(L_legal−1)/(K−1))，k=0,…,K−1，以整数除法实现；K=1取0，无合法窗口则拒绝。PEMS08保留21×288个候选起点预算，PEMS04保留14×288，其余域14×24；这些天数现在只定义数量，不再限定训练期开头连续天数。KShape仍为16簇、max_iter5、random_state2024、模式长度3；原中心更新公式、SBD及空簇检测不变，仅按下述新策略处理更新后空簇。确定性显式中心规则保持；不搜索seed、初始化次数、簇数或窗口，不引入额外归一化。

确定性初始化版本为`native-sbd-farthest-first-v1`（ch4/pattern_initialization.py），九域同一规则。原候选先按tslearn实际输入转换为float64，不逐序列去均值/缩放。固定数值判定阈值tau=1e-12，只用于退化/距离并列，不搜索。初始中心候选须满足范数平方≥1e-9（对应原生相关分母的退化分支），且去均值后的范数>tau×max(1,原范数)；此处去均值仅作退化检测，传给距离和KShape的值不改变。零范数、常量及近常量不得作为中心，但全部原候选仍进入fit，不删零需求或站点。

第一个中心取原展平顺序最早的合格候选；之后每次计算各合格候选到已选中心的最小原生形状距离，取该最小距离最大的候选。距离使用1−max(全线性滞后的归一化互相关)，不另做去均值；保持tslearn 0.6.3的FFT、滞后和范数乘积<1e-9时分母为∞约定。与最大距离相差≤tau视为并列，取原展平索引最小者；最大最小距离≤tau或不足16个合格候选即明确失败，不加噪声、不生成中心或换规则。数值不同但正比例/平移等价的候选不能仅凭索引不同重复选入。选定16个中心后，用实际KShape._cross_dists/_assign在这些池内样本上验证self距离接近0、每个样本对自身中心的严格归属余量>tau、16簇各有一个见证样本；失败则阻断，不能只检查中心数值互异。

选点以向量化单中心FFT实现，时间O(16×M×ell log ell)、内存O(M×ell)，本任务ell=3、FFT长度8；不建立M×M距离矩阵。选定中心原值经原生init=array接口传入；n_init=1、tol=1e-6等既有默认不变。不修改第三方库、原生中心提取与更新公式。初始化身份绑定规则/源码、库源码、方案B候选身份、展平索引、中心文件与数组SHA、原生16点归属见证；最终模式另绑定实际fit成功/参数及pattern keys。初始化通过只保证首次归属非空；原生更新后仍可能中心趋同或空簇，失败时不自行另选中心。

用户已批准统一`post-update-empty-rollback-stop-v1`，由M7局部`ch4/kshape_rollback.py`适配tslearn 0.6.3，校验原库源码SHA。每次更新前复制上一合法中心、中心范数、标签、inertia及_iter/n_iter_存在性与值；继承原生更新和归属，仅捕获此次更新后_assign抛出的EmptyClusterError。恢复完整前态并重新验证16簇非空、中心/范数/inertia有限；已有至少一次完整合法更新时提前结束，失败更新不计入合法次数。首次更新即空簇仍失败，不把初始分配冒充fit成功。初始化归属失败、更新函数异常、非finite、其他异常、来源不符均不转换为回滚成功；原生正常收敛与inertia比较/回滚路径保持。没有新中心搜索、重置、空簇重分配、候选过滤或容差放宽。未被本策略接受的EmptyClusterError仍遵循原生内部失败处理，不修改其既有尝试上限。

新模式身份必须同时绑定方案B、确定性初始化、回滚策略及源码、kshape-policy.json和实际fit结果。记录触发迭代/空簇编号、更新前/失败后/恢复后状态摘要、尝试更新数、完整合法更新数、最终保留更新数、最终16簇占用/inertia/中心shape与finite、是否提前终止及原因。原生inertia回滚可能丢弃最后一次合法更新，完成次数与最终保留次数分列，原生n_iter语义不改；新空簇提前终止的n_iter只计已完成合法更新。不得将空簇回滚提前终止记为原生正常收敛；完整成功门禁与最终输出SHA仍必须通过。

合法窗口要求完整L12历史及批准目标均在train：L_legal=train_end−L−H−P+2。UrbanEV四H采用交集H12/P1，因此共同L_legal=3452；CHARGED各城H1/P1为3501；PEMS04/08 H1/P12分别10172/10690，保留5分钟轴。每个选定起点仍按来源取历史最前3点，按起点→固定node order→历史位置组织，保留所有节点和真实零。候选索引唯一递增并覆盖合法起点首尾（不是将最后一段不满足完整窗口的train行补入）；全部合法历史和标签边界检查只用train时间轴。候选identity绑定索引及SHA、规则/代码、数据版本、split/scaler元数据、节点顺序、频率与时间范围；模式identity必须绑定该候选，拒绝旧前缀候选缓存作为方案B结果。

**缓存准备阶段历史（回滚适配送审时点）**：以下“本轮”“审核通过后”及未执行/未授权描述仅指当时，不是当前缓存或正式运行状态。新模式尝试使用新目录。已有DTW仅在输入、节点/时间、radius6、生产源码快照和文件SHA核对后引用，不随候选、初始化或空簇策略变化而重算。旧UrbanEV成功、旧AMS失败和r2首失败停止等历史事实/成本保持。随后native-cache-launch-r1已完成UrbanEV、AMS、JHB、LOA四域，MEL失败后SPO、SZH、PEMS04、PEMS08未执行；四域按原pattern-identity完整SHA识别为未使用新回滚策略的历史生产，不补写身份、不重拟合、不自动采用。MEL失败、单次观测及DTW/中心/日志全部保留。本轮仅新回滚实现和合成CPU验收，不运行真实fit或九域初始化。方案B源码、九域候选身份与数量不变。审核通过后才为MEL及后续四域建立新attempt/队列、复用MEL DTW、刷新当前代码绑定并交用户最后启动，首技术失败停止；不执行旧CPU命令或重启旧r2目录。完成后须技术审计再显式采用。CPU线程/身份/墙钟/CPU消耗单独计账，守护不依赖持续SSH/代理；无GPU、正式训练/test、closure或正式AUTH授权。 **后续已完成事实**：五域补做、九域产物审核及缓存采用接线均已完成，来源及原失败/成本见唯一M7 §5.J–K；原四域与新五域保留各自生产身份，并已用于原216项正式运行。前述首次失败和当时停止边界不倒改，当前不重拟合或重算DTW。

一个总启动器：旧216/v2/v3保留全部train/validation→完整best冻结→统一test；后续开发按§10逐数据组train/validation→组内全best冻结→组内test，技术完成后自动接续，最终全批校验/汇总/封存；历史v4 scope固定九组；历史v5独立scope为Urban12、PEMS08三项；v6历史scope固定Urban16、PEMS08四项；历史v7 scope固定Urban12、PEMS08三项；v8已按full/no_calendar/stem_read执行；现行v9按full/no_slot_key/no_route_time执行，五项v8 full缓存不派发。v8使用同一九组组织，五项v7 late缓存不派发。组级冻结/complete独立路径，train/test波号各自全局递增，claim以全局task ID唯一，不覆盖wave-0或他组冻结记录。预定顺序不按成绩调整；技术失败停止后续调度、保留日志/staging/访问记录。复用owner PID/start、锁、STOP、receipt机制；后台不依赖持续SSH/代理，不反复联网Git。绑定代码/config/data/AUTH之后不在线修改。

每任务保留resolved结构和训练配置、源码/环境/数据/split/scaler/图身份、epoch/update/LR/beta1、best/last、strict-best证据、访问账、MSE/MAE两尺度、预测/真值/mask/时间/node ID及manifest/checksum/receipt/状态。原216汇总保留18模型×12任务；各新scope汇总包含其获批完整任务矩阵、完成和失败项，结果诊断按§10.1构成共同池及独立消融，不只导出赢家，不自动选择论文案例、裁曲线或宣布效果成立。

原216项的工程准备、实际closure与AUTH已完成，运行结果已封存。v2/v3开发及执行是已完成历史；v4实现与32-task执行也已完成，v5–v7的执行和已审诊断保持历史；v8已完成获批开发、审核、正式执行及文本对账；未来开发版本的AUTH仍须对应版本审核及实际closure身份，不预填commit或复用旧AUTH。本工作区canonical维护合同，唯一M7维护执行审核，docs/README导航；不创建平行milestone/current_status。M6及第三章采用索引/产物保持原字节。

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
- UrbanEV、EPF-PJM、ETTh1、Weather、ECL、Exchange 的测试集只在模型结构、变量和超参数冻结后运行；ETTm1 按第 0.1 节的 development-only 例外治理。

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

# 18. M7开发与验证：v8诊断已接受，slotroute-v9实现与准备待审

原独立ch4 wrapper、18模型适配及执行系统完成工程审核、资源采用、closure和AUTH，原216训练/test已封存。histstate-v2随后完成独立实现审核、14路径closure及12-task正式运行。已接受的v2诊断/补审保留用户认为效果仍不够好的判断。msgcond-v3的11项合成CPU及实现/计划/执行链接受后，完成独立closure/AUTH及12-task运行；v3既有文本完成核验及诊断已接受并精确文档closure；v4与四块消融其后经审核、closure及AUTH完成32训练/32test，累计272；v4技术文本核验、完整结果及同版消融诊断已获接受并closure；v5的22任务结果诊断与两文档澄清已获ChatGPT接受并closure，当时累计294开发test。globalroute-v6完成27项训练/test、1964 epochs、800661 updates，累计321开发test；其诊断与两文档已获ChatGPT接受，用户仍不满意PEMS效果。calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。第三章冻结实现不修改。

# 19. 现行组织与旧编号映射

| 阶段/会话标题 | 当前职责 |
|---|---|
| M0–M6 | 历史编号/名称与产物保持；M6七类数据完成、暂停新增实验，非正式Closed |
| 大论文 07｜M7 第四章开发与实验 | v1–v8累计365次开发test；v8为22fresh＋5cached引用，技术文本核验通过；v8诊断已接受；v9实施包待审，效果由用户判断，M7未Closed |
| 大论文 08｜M8 论文正文、图表与结果分析 | 正文、图表、结果叙事；原旧M12职责 |
| 大论文 09｜M9 终稿审校、复现材料与答辩 | 终稿、复现材料、答辩；原旧M13职责 |

旧M7–M11合并到新M7，旧M12→新M8，旧M13→新M9；旧编号不是现行逐模块顺序。唯一记录是[M7第四章开发与实验](milestones/M7_ch4_development_and_experiments.md)，不建第二份milestone。原8路径已在24c45c9cb907148ac78cd438b4c953e6b244f0ac收口。该历史closure不作为新版本许可；原216项及v2生产身份、后续开发边界按§10–16和唯一M7 §6–9，不预填未来commit/AUTH。

# 20. 当前结果采用与后续展示组织

## 20.1 第三章当前采用入口

采用口径固定为现有[实验资料索引](CH3_Experiments_and_Data_Index.md)的七实验map及封存集中包，不能用旧正文里的ETTh1/Weather等历史规划替换当前主表。当前主对比UrbanEV四H＋五EPF、模块/输入消融、四H＋NP敏感性、UrbanEV H6/PJM效率、全275四H区域及五市场位置数据均保留原来源/单位/成本；Goal1/2 Met、Goal3 Not met不改。

最终区域/曲线名单和论文叙事后置，不自动选区/排名或改原指标。完整内部CSV保留但不要求正文/附录列全表；图稿尚未定不等于数据未完成。

<details>
<summary>20.1.H 旧第三章展示规划（历史，不替代七实验采用入口）</summary>


表 A：UrbanEV / EPF-PJM 的 MS 单目标外生协议（固定 seed 2024）

```text
Model | UrbanEV h3/h6/h9/h12/Avg | EPF-PJM MSE/MAE | Avg Rank
```

表 B：ETTh1 / Weather / ECL / Exchange 的统一MS任务（字段目标已User confirmed；元数据/接口缺口按§9.1保留；固定seed 2024，替代旧M-to-M规划）

```text
Model | ETTh1 | Weather | ECL | Exchange | Avg Rank
```

两表均绑定明确目标与metric scope；标准长序列报告完整H区间，UrbanEV保持偏移单点，不能混入旧M-to-M或development结果。报告固定seed实际值、seed std=N/A；fold/horizon macro不是seed均值，不以其波动表示初始化稳定性。不同数据集指标不直接求数值平均，只报告平均排名。

可视化：

- 历史 TimeXer TEB 的 attention/residual 只作为失败路线诊断；
- 历史 Early/Late CCE 的等价 CrossLinear kernel、effective lambda 与 ungated delta 分布只作为负向 development 诊断；
- PMCR 在峰值和突变窗口的残差响应；
- AMD 与 EL-AMD 峰值预测案例；
- 不把 attention 权重表述为因果贡献。

</details>

## 20.2 第四章结果与展示组织

论文不做版本演进实验、章节、表格或图形，也不换名展示开发流水账；内部各版结果保留诊断和真实来源。主对比统一一张主表：16外部baseline＋M7纯时间v10＋最终采用空间模型，跨页仍同一表号续表。未获最终采用的开发版本不预称论文最终模型。

UrbanEV消融正文只展示四H等权macro_MAE=(MAE_H3+MAE_H6+MAE_H9+MAE_H12)/4，macro_MSE同理；每H原始结果、SAE/SSE/count与producer仍完整保存，不能合并SAE/SSE/count后冒称等权macro。当轮消融按该版真实结构解释，v4曾一次性追加的v1消融按v1历史结构解释，不把跨版本差异当单因素消融。只规划/生成已有合法结果支持的图表，不为展示追加搜索、重复训练或评价；独立matplotlib绘图环境不混入固定训练环境。


原216项训练/test唯一producer为`amd-execution-evidence/m7/M7-q1-t2-resource-adoption-and-formal-preparation-r1/run-formal-r1`；v2新增12项唯一producer为`amd-execution-evidence/m7/M7-BD-histstate-v2-implementation-r1/run-v2-r1`。这两份历史包及各自commit、负向结果、失败与成本原样保留；旧diagnosis-r1与histstate-v2-postrun-diagnosis-r1均只是既有结果整理，不是新评价producer。v2历史诊断按19模型共同池比较v2/v1/17参照；六城等权macro、Urban四H、PEMS整体/12位置、MAE/MSE与物理辅助分开报告。v2完成时累计test228且用于开发反馈，不称blind test；用户认为v2仍不够好，不设额外达标线，不自动选案例、改指标或启动消融。msgcond-v3新增12项唯一producer为`amd-execution-evidence/m7/M7-BD-msgcond-v3-implementation-r1/run-v3-r1`，实际commit=`bbcc72dd85164e7ec874da35914e97abe9dc781c`。v3历史诊断按20模型池重算240整体/480位置，当时累计实际test240；`M7-BD-msgcond-v3-postrun-diagnosis-r1`只是既有标量整理，不是新评价producer。前述19模型/228访问属于v2诊断历史。历史v4新增32任务唯一producer为`amd-execution-evidence/m7/M7-BD-forecastcond-v4-implementation-r1/run-v4-r1`；21完整模型252条与20消融独立记录、552条位置及固定17参照＋v4的18模型视图按§10.1分析。v5历史22项唯一producer为`amd-execution-evidence/m7/M7-BD-lagreadout-v5-numerical-repair-r1/run-v5-r1`，当时累计294；已完成v6唯一producer为`amd-execution-evidence/m7/M7-BD-globalroute-v6-implementation-r1/run-v6-r1`，27项实际完成后累计321。v6当时历史共同池为23完整模型276整体/552位置，v6三项同版消融另列15整体/36位置，同时给固定17参照＋v6的18模型视图；仅部分域消融不进入完整主模型排名池。新诊断包不是评价producer，效果由用户判断。

# 21. 研究迭代与技术失败

每版训练完成后按§10.1进行身份、指标、训练行为、结构溯源与可行性复审，由用户判断效果；ChatGPT可依§10持续授权给出下一明确结构和实现准备指令，用户可纠正、拒绝或不执行。超出该授权的科学合同变化须另行决定。技术故障保全证据、必要修复/复验后送审；不以效果差重跑、不替换时间基础、不借失败扩大训练上限。已排除空间路线保持排除。

### 21.H 历史时间候选与旧双模块失败替换策略

临时降级可以用于定位问题。两个经过修改且通过消融的时间模块、以及既有空间模块路线，是用户当前的创新组织目标；“两个近期论文来源模块”是用户选择的研究组织策略，不是已核实的学校/导师硬性要求。保留真实来源、历史证据与现有模型，不据此强行凑模块数量、改写来源或自动调整M4/M5/M6任务表；新支路的项目修改与底层卷积来源须分开表述。

| 模块 | M4 诊断与候选边界 | 保留来源的备选实现 | 最终仍失败时 |
|---|---|---|---|
| TimeXer-inspired TEB（失败历史路线） | Global/T2/T2G/T3/rescue 的 artifact、实现与诊断保持可追溯；第十七轮已触发停止线 | 不再继续 T4/T5/T6、patch/gate/beta 调参或新 TimeXer-derived TEB | 后续 CrossLinear 路线也已失败；当前下一来源候选已转为 Sonnet/MVCA |
| CrossLinear-inspired CCE（失败历史路线） | Early（RevIN 后、MDM 前）与 Late（post-PMCR/pre-AMS）实现、artifact 和诊断保持可追溯；两者均未通过 M4 adequacy gate | 不再调 kernel/lambda/gate 或增加插入位置 | 当前路线已触发有限开发停止线；当前下一来源候选已转为 Sonnet/MVCA |
| Sonnet/MVCA（当前 M4 leading development candidate） | joint embedding + learnable wavelet + paper-defined MVCA + no-Koopman reconstruction + target residual | RevIN 后/MDM 前；target_exogenous only；matched from-scratch；固定 d/K/alpha/gamma 与双数据 development gate | implementation/review/closure 完成；16-run paired development 为 positive signal 且 S2 adequacy Passed；证据仅覆盖单 seed 固定 S2，仍不得称为最终外生模块或最终 EL-AMD，XLinear 不同时启动 |
| PMCR | M4 只诊断 kernel、hidden、作用范围与 residual；任何参数或结构候选须经用户确认 | 可评估保留 Reparam DWConv + ConvFFN1 来源边界的候选；不得预先选定 | 更换另一篇近三年局部时间模块 |
| SADR | b_lambda 更负；k/d_a；正则 | ASTGRN global adaptive graph 与 DTW 的残差融合 | 更换另一篇近三年空间图模块；退回静态双图只算排障结果 |
| SC-SimGCA | rho 初始化；层数；SimAM lambda | 保留 G-STAN 层融合，移除 Graph-SimAM，改名 SC-GCF | 若仍失败，更换另一篇近三年空间传播模块 |

本次确认以§9.5的新冻结前置替代旧“单模块正式通过线由M5执行”：不再要求冻结前新增EV＋外部域单模块效果矩阵或锁定新practical-effect，不把旧0.5%安全线、多域改善/组合稳定不退化要求记为已满足。M5以正式协议、必要工程准备、既有开发证据与明确风险接受提请冻结；两模块有效性、组合交互与代价在M6的UrbanEV完整消融和六域整体模型比较中如实评价。负向结果须保留并收缩主张，不为凑数量新增候选、不按dataset/H关模块冒充同一模型；改变结构/任务须另行决定，不能看test后救援。

formal seed list=[2024]、std=N/A，原三seed方向一致性暂缓且Not evaluated，不记Passed；两个来源模块“经消融有效”是待证目标，结构冻结不是其证明。M4所有来源、停止线、原gate Not passed、H192及1%阈值原样保留，失败历史路线和第四章来源合同不改。

# 22. 历史来源导航与当时工作量估计

以下仅为未采用历史规划与第三章来源记录，不是第四章候选资格、优先项、必做复现、预算或当前仓库可用性声明。实际科学选择仍未定，本轮未检索或下载论文/源码；旧工作量估计不约束M7。

| 论文 | 官方代码 | 本方案使用难度 |
|---|---|---|
| AMD | https://github.com/TROUBADOUR000/AMD | 已复现 |
| CrossLinear | https://github.com/mumiao2000/CrossLinear | CCE 独立重实现与配对合同：低—中；不复制 normalization、patch、PE、head |
| TimeXer | https://github.com/thuml/TimeXer | TEB：低—中，2-4 个有效开发日 |
| ModernTCN | https://github.com/luodhhh/ModernTCN | PMCR：中，3-5 日 |
| HSTGCN | 未检索到可核验作者仓库 | HSTGCN-core：中，3-6 日 |
| ASTGRN | 未检索到可核验作者仓库 | graph learner：低—中，2-3 日；完整 baseline 5-8 日 |
| G-STAN | 未检索到可核验作者仓库 | SC-SimGCA：低—中，2-4 日 |

数据/官方仓库：

```text
UrbanEV：https://github.com/IntelligentSystemsLab/UrbanEV
CHARGED：https://github.com/IntelligentSystemsLab/CHARGED
```

# 23. 既有参考文献历史记录（不构成第四章候选资格）

原文献记录保留，不表示当前采用、须复现或被列入候选池；其中历史选型不覆盖§10–16已经批准的当前方案。

[T0] Hu, Y., Liu, P., Zhu, P., Cheng, D., and Dai, T. Adaptive Multi-Scale Decomposition Framework for Time Series Forecasting. AAAI, 2025.

[T1] Wang, Y., Wu, H., Dong, J., et al. TimeXer: Empowering Transformers for Time Series Forecasting with Exogenous Variables. NeurIPS, 2024.

[T1R] Zhou, P., Liu, Y., Liang, J., Song, Q., and Li, X. CrossLinear: Plug-and-Play Cross-Correlation Embedding for Time Series Forecasting with Exogenous Variables. Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2, 2025. DOI: 10.1145/3711896.3736899.

[T2] Luo, D., and Wang, X. ModernTCN: A Modern Pure Convolution Structure for General Time Series Analysis. ICLR Spotlight, 2024.

[S0] Wang, S., Chen, A., Wang, P., and Zhuge, C. Predicting Electric Vehicle Charging Demand Using a Heterogeneous Spatio-Temporal Graph Convolutional Network. Transportation Research Part C, 153, 104205, 2023.

[S1] Wang, S., Li, Y., Shao, C., Wang, P., Wang, A., and Zhuge, C. An Adaptive Spatio-Temporal Graph Recurrent Network for Short-Term Electric Vehicle Charging Demand Prediction. Applied Energy, 383, 125320, 2025.

[S2] Jiang, D., Gong, X., Wei, Y., Peng, B., and Xu, Z. An Electric Vehicle Charging Demand Prediction Approach Based on a Graph-based Spatio-Temporal Attention Network. Sustainable Energy, Grids and Networks, 44, 101975, 2025.

[D1] Li, H., Qu, H., Tan, X., et al. UrbanEV: An Open Benchmark Dataset for Urban Electric Vehicle Charging Demand Prediction. Scientific Data, 12, 523, 2025.

[D2] Guo, Z., You, L., Zhu, R., et al. A City-scale and Harmonized Dataset for Global Electric Vehicle Charging Demand Analysis. Scientific Data, 12, 1254, 2025.

# 24. 当前跨章基础与历史路线边界

第四章承接完整ModernTCN-U+V v10，原216项统一比较及histstate-v2新增12项均已完成封存；不修改第三章冻结实现或采用结果，不恢复已排除路线。M7统一工程实验，M8正文/图表/分析，M9终稿/复现/答辩。原工程与v2实现均完成相应审核、closure及独立AUTH，资源沿用q1/T2。v2诊断与补审已获接受，用户仍认为效果不够好；msgcond-v3按§11.2完成实现审核、closure、独立AUTH及12-task运行；v3当时累计240开发test；v4随后完成32项并累计272，诊断及文档已接受。v5的22任务结果诊断与两文档澄清已获ChatGPT接受并closure，当时累计294开发test。globalroute-v6完成27项训练/test、1964 epochs、800661 updates，累计321开发test；其诊断与两文档已获ChatGPT接受，用户仍不满意PEMS效果。calread-v8固定方案由ChatGPT依据持续结构授权确定：完整时间编码H读取＋新增合法历史日历通路，具体公式与缓存角见§11.7。v7已完成22fresh及5cached引用，1562 epochs、666340 updates、累计343开发test；其诊断、信息/接口审查与确定性单句澄清已获ChatGPT接受，文档closure为`4dfd6c4f9e9f575af53c079ecedc91eba934d5bb`，父为真实v7 producer `7f0df1c4cfda686fd98ed846c7f6ca14a36df7f2`。当时工作区`CH4-v10-BD-v8`/`M7-v10-BD-v8`从该实际closure建立；v7保持clean。v8生产已完成，诊断与证据边界已获ChatGPT接受。累计365次开发test；用户仍不满意，M7未Closed。slotroute-v9实现及22 fresh＋5 cached准备待ChatGPT审核，见§11.8。本轮不新增AUTH或attempt。§10/§10.1规范后续逐版研究，不等于自动启动许可。历史探针、失败、审核与生产身份保留。

## 24.H 旧M4/M5时间路线与旧双模块总路线（原时点历史）

以下长段成本/失败/审核原文保留，其中AMD/EL-AMD、旧阶段号、“最终/必须”不覆盖现行§0/§1.2/§8.0/§19合同。

```text
第三章：AMD
  + ModernTCN-inspired PMCR
  + Sonnet-inspired S2 MVCA target-residual development 候选（development adequacy gate 已 Passed，仅为 M4 leading development candidate）
（TimeXer-inspired TEB 与 CrossLinear-inspired CCE 均作为失败历史证据保留；最终内部结构仍只由 M5 冻结）
数据：UrbanEV + EPF-PJM + ETTh1 + Weather + ECL + Exchange
任务：统一多变量历史输入→指定单目标MS精确合同已User confirmed；未决正式元数据/接口仍blocked
当前：MS文档、A/B接口及P2生产实现review/Git closure均已完成；C production implementation complete、engineering gate=Passed，有限工程范围及skip见M4 §51–52。原24-run完成：ETTm1两个安全gate Passed；UrbanEV完整性Passed、两个主效果gate Not passed；P2 development adequacy=Not passed，序列停止（M4 §55）。有限1/2/4路及4路×2线程预检已完成并获接受，S4T4仅为UrbanEV h3/AMD-Concat负载优先候选，效率探索暂停扩展；当前已完成24-run曲线及16份C权重CPU只读统计，原有限validation激活/旁路诊断已获用户批准并完成：8份权重、504次batch前向、0优化步骤，有限检查通过且结果已获ChatGPT接受（M4 §58）；当前THLS §59结构/身份、工程验收及A/N八个新run/80 run-epochs、独立160步兼容提案已获用户确认；模块、入口/汇总和18项永久测试已写入；reconstructed工具及当前精确限制已启用，4项当前批准不冒充历史恢复。§60.7历史新增验收7 passed、1 failure、10 unexecuted，停止于CPU T512关闭A/冻结AMD输入梯度逐位相等断言；继承314项及真实probe未执行，THLS engineering gate=Not passed。§60.8历史诊断及第二组缺失数值原样保留。§60.9累计102/24/0保留；本轮用户批准的共同DDI CPU GELU兼容patch已实现，身份ddi_cpu_gelu_cotangent_contiguous_v1，局部布局回归Passed，M0/tag不变、前向及CUDA路径不变。24-file source更新为7bade9b11541eb5d5c53c95910276af45282dfd60da2d4320944312155b7c3c9，后续训练仍须绑定修后source和实际commit，旧checkpoint不获跨source恢复豁免。§60.10的333 ID为1 passed、1 failure、331 unexecuted，保留历史。§§60.11–60.12固定参考超限、修订后的weight前置通过及CUDA bias旧逐位失败保留历史。§60.13仿射组参考和关闭等价结果已获接受，11 passed/1 error/321 unexecuted与累计253/70/0保留历史。§60.14已完成单行导入修复，未获预算时仅做静态检查。最新§60.20用户明确批准新增合成累计上限824/193/49，携入621/153/33，临时fixture修复后的唯一封存验收序列已完整通过：GELU1＋THLS18全部Passed；继承314为293 passed＋21原精确策略skip。共333 ID=312 passed＋21 skipped，failure/error/blocked/unexecuted均0，不能称333项全部通过。CPU/A800 CUDA实际覆盖原必需case；原36 forward/4 backward/0 Adam真实UrbanEV单批probe完成，四horizon A/N的train/validation前缀、CPU/CUDA batch2及h3/h12 CUDA batch128检查通过，test读取越界/解析/构造/迭代/评价哨兵均0。全文件读取仅为既定字节指纹，实际观测解析限原3909时间点前缀；无历史checkpoint读取、完整评价或development产物发布。三个业务阶段非预期受禁访问均0。新增本轮179/40/16、累计800/193/49，剩24/0/0；继承992/298/148及真实36/4/0另计，历史失败成本保留。未新增生产/测试repair；旧CCE可移植性断言在原字节下Passed。仅原指定float32 RevIN仿射参数组保留对称1e-7/1e-6数值规则，其他严格断言不变；报告整理的双方None字段错误从完整原记录修正，未重算模型。THLS implementation complete、engineering/implementation review Passed，统一代码closure=f13dd26dfa72e140c8e4c05b146ea39d6643f889；UrbanEV已提交文档/训练来源为e93f008f9f82546e13bf4c7f2522b1728d81cbdf，24-file source=16343e9298a9c4a1eb477c061f7b58552ab04b0706f751b8b83e42749b703a7f。§61独立N160步兼容和训练前方案已获审；随后按用户明确授权执行A四H→N四H两波，8/8、80 run-epochs、594040有效Adam步骤、墙钟22573.999078273773秒。最新ChatGPT接受完整性Passed、UrbanEV五项gate Passed及严格限本合同的positive development signal：N/A主MSE macro−0.873577%、MAE−0.715574%，四H及全部leave-one-out改善；旧中断A-h3成本与审计脚本修正保留（M4 §62.1–62.4）。ETTm1最小接入incremental engineering及ChatGPT implementation review均Passed，统一closure/训练HEAD=667a1b82bdf799a10a6ce7d813b424c0f223a5cf，24-file source=4d707b1d878d3490a55243e060a3d43258c60a70414edf23d2ff3fc4acedbc9a。已批336/320/320兼容检查完成后采用A四H→N四H两波；8/8、80 run-epochs、84260 Adam步骤、实际墙钟3142.443908929825秒。ChatGPT本轮接受完整性与§62.7四项安全线全部Passed：主validation MSE macro +0.112646595%、development-test MSE −0.032258338%、MAE −0.160544776%，最差H720 test MSE +0.466123118%；两种macro和逐H原值见M4 §64.2，不能称所有H均提升。结合UrbanEV五项gate Passed，THLS单模块本轮开发验证收口，ETTm1仍是development-only test；旧source和审计Pending快照不追写。§66–67双数据集N/S/J比较已完成统一接入、工程/review/closure及兼容，训练来源为4abb099d69db04532f066986fde0c43aedf2465a、25-file source=6a11d88f6d22861e49db0122bf685b642b197af2796ab8de4b7a424b4548a97a。24run按E-S→U-S→E-N→U-N→E-J→U-J六波完成，240epochs/1017450 Adam，墙钟10小时59分43.71秒。§68本轮结果review Passed；UrbanEV J/S与J/N各5/5、ETTm1 J/S 4/4，J/N因H192 test MSE +1.542951806%超过1%而3/4；原18项总gate Not passed、科学序列停止。ETTm1两组validation MSE macro安全项分别−0.049560234%和−0.133132443%，均Passed，不因摘要只列test而省略。有限十二run曲线未发现具体训练/选择异常，不自动重训、改模型或准入。以下§65失败/修复为已被§67续验取代的历史记录，不是当前工程状态：用户当时明确确认§64唯一结构/独立身份、8 fresh runs/80 run-epochs、五项效果gate及三笔独立额度；§65四文件组合接入和八项新增验收已执行至6 passed、1 summary负例failure、1 unexecuted。source负例参数传递错误已最小修复并静态检查；累计123/45/24、剩37/19/8，不足以按原要求在修后版本完整复验，当时engineering Not passed/未完成、implementation review/closure Pending，真实20/8/0未执行。当时25-file source=75458a103145f60b98314bd206330e45442ce65043c3161362208cecb10207e8；原工具/skip/模型数学及数值边界不改，当轮320步兼容和八run未启动。当前已完成新24-run且总gate Not passed；S2 Passed/leading、THLS单模块已接受结果、P2原Not passed、M4 In Progress保持，正式结构/variant未冻结，不启动M5/M6/M7。

第四章：EL-AMD + HSTGCN-core + ASTGRN-inspired SADR + G-STAN-inspired SC-SimGCA
数据：UrbanEV + CHARGED 六城市 + PEMS04 + PEMS08

所有正式比较/消融当前固定seed=2024（std=N/A），不追加或择优；
所有数据域独立训练；时空模型使用全部节点的完整图窗口；空间模块只输出 residual；
产物按 variant/dataset/task_mode/target/horizon/fold/seed/run_id 隔离。
```

## 2026-10-01 用户新增：独立七baseline M实验（待审分支，未合入生产）

本次用户决定新增独立`m-baselines-v1`批次，父生产commit为`5341fbcb7c9f4f97658728d79b1af5487f7d38c3`。本节只存在于独立分支`m6/m-baselines-v1`及worktree `AMD-m-baselines-v1`的待审字节，未合入生产分支；生产MS队列、原552目标与历史执行账保持。ECL仅在本次M批次暂缓，不取消原ECL任务或删除结果。

模型顺序为AMD→DLinear→PatchTST→iTransformer→TimeMixer→ModernTCN→TimeXer；每模型ETTh1→Weather→Exchange，每域H96/192/336/720、单fit/seed2024，共84个fresh run、最多840 run-epochs。无J/N/S、UrbanEV、PJM、NP/BE/FR/DE、ECL，也不新增Informer/Autoformer/TiDE、J-M-anchor或J-M-parallel。M与MS分别标识，不去重、不合并排名。

每个M profile从该父版本实际resolved MS profile派生，T、batch/eval_batch、固定LR、epoch、optimizer及其他训练/结构参数逐项保持。TimeMixer三域LR为0.001/0.001/0.0003；无scheduler/warmup。ETTh1 T512/C7/端点8640,11520,14400；Weather T512/C21/36887,42157,52696；Exchange T96/C8/5311,6071,7588。使用已接受前缀元数据和train-only scaler来源，不重新下载/解析真实观测；Weather重复记录政策不变。这是现有配置下的M对照，不是论文最佳M recipe或超参数搜索。

输入[B,T,C]，标签/输出[B,H,C]，全部C通道参与训练及validation。MSE/MAE在train-standardized空间累计全样本/H/C误差和元素数后归一；按全变量validation MSE选择best，相等保留更早epoch，结束后仅best一次test。同次test遍历记录逐变量与旧MS目标诊断：ETTh1 OT/index6、Weather T (degC)/index1、Exchange OT/index7；诊断不用于另选checkpoint。保留原始列顺序和逐通道归一化，不提供未来真实输入。

AMD使用既有MDM→DDI→AMS全通道路径，关闭全部增强、保留aux定义/系数；其余模型使用自己的锁定作者全通道输出，不复制目标充当C通道。TimeXer使用commit `76011909357972bd55a27adba2e1be994d81b327`、TimeXer.py SHA `b334d7869544d0a5de7a35501d0342d7bd0be4ebda06ccc045855a42819728c0`的原生features=M/forecast_multi、n_vars=C及C个global tokens，保留全输入cross embedding，不使用MS目标末列重排或自制parallel结构。

结果根为原E下`m-tasks/m-baselines-v1/formal-<MODEL>/<MODEL>-<DATASET>-M-f1-h<H>-s2024/`；总控制器位于其`queues/m-baselines-v1`。一个tmux内同步等待每模型真实退出与技术交接，再启动下一模型；STOP/技术失败停止后续，不自动fresh重试、不依效果跳过模型。组内q须来自新M准入，不能继承MS Passed。重复启动及已有失败/staging/输出冲突拒绝。

新M probe真实生产路径为preflight→精确scope/config→已有受限worker/监测→6步完整状态/梯度/Adam比较→来源绑定报告。21组，每组四H串行参考再q4，名义168 worker、1008 Adam/1344前向/1008反向。仅明确resource失败允许一次q2两波，最坏额外84 worker、504/672/504；总GPU技术计划上限1512/2016/1512，独立待审核，不挪旧余额。q2资源失败仅可使用同条件已通过的串行q1；数值/身份/guard/业务/未知失败立即停止，无机械GPU重试。21份数值政策逐模型/域注册为Proposed，按同scope父依据限定拟用规则，不全局扩大旧容差，不能将MS规则或证据当作M通过。

隔离CPU准备已完成54次合成完整前向（上限64），Adam/反向/GPU初始化均0；七模型各独立作者进程，AMD和TimeXer覆盖所有H，其他模型H96/720。无模型验收及专用合成tmux生命周期证据、失败与局部复验账在现有P的唯一`m-baselines-v1`准备包内。没有真实数据/test解析、正式权重加载或新正式run；不能从CPU输出检查推定M资源/并发Passed。

GPU执行须经本轮实际字节审核、独立分支clean closure、排他许可绑定及旧总队列TimeXer/N/S全部结束的技术边界核验。旧结果科学审核仍待审时如实保留，M批次不豁免旧统一完成审计。当前不后台等待、不GPU执行、不部署、不stage/commit/push。正式长训练最终由用户一次启动，原作者源码、环境、AGENTS、Closed M0–M5、baseline tag均保持。

汇总按各域四H主表/宏平均、逐通道及旧MS目标诊断分别输出；不跨域平均绝对误差，不把M/MS混排，没有J时不声称验证J竞争力。父72份MS runtime是估时参照，TimeXer当前运行中的结果不读；M总工期及最终q在M准入后修正，六步包不整体除6作整批实测。完成后按精确84任务/168 best-last权重CPU检查、history/budget/best/final-test证据和源数据状态统一审计，不重评test；technical-complete与result-review-pending分开。

本次审核repair仅修launcher身份、报告逐H参数表和新增handoff调度；84份科学profile、数值规则及独立预算保持。wrapper以noclobber创建日志，绑定本次scope、许可SHA、log inode/owner及一次性launch token；真正start只豁免已核验的本次日志/本次tmux pane，旧日志、错token、串scope、旧controller/result/session及重复claim仍拒绝。直接裸Python start没有对应launch身份时拒绝。

新增start_m_handoff.sh仅Prepared、未启动。后续审核及独立closure后，用户可一次启动独立handoff tmux：WAIT_OLD_QUEUE→OLD_BOUNDARY_SEALED→WAIT_PROBE_APPROVAL→PROBE_RUNNING→WAIT_FORMAL_REVIEW→FORMAL_RUNNING→COMPLETE。旧全队运行时仅60秒控制器身份/完成/failure/STOP轮询；异常消失或身份/完成范围不符即停。边界排他seal且科学review仍pending；等待实际probe-review后同步执行新M probe，等待ChatGPT真实probe审核和formal-review后才同步84-run。不自行签发许可、不改reviewed、不跳过probe审核；等待期间不占GPU。STOP只通知本handoff当前自有child的PID/start_ticks，不操作旧MS/其他进程。本轮无等待器、模型或GPU执行，修后字节仍待审核。


### M批次后续执行政策：预授权自动技术准入（2026-10-01）

用户最新决定只改变本批执行准入方式，取代上述等待probe-review/formal-review的handoff运行快照；旧段落保留其当时事实。未来用户一次启动handoff：WAIT_OLD_QUEUE→OLD_BOUNDARY_SEALED→PROBE_RUNNING→AUTO_PROBE_AUDIT→FORMAL_RUNNING→COMPLETE。旧生产启动锚点、PID/start_ticks、failure/STOP和完整旧队列技术边界保持。仅在本次后续实现实际字节获审、独立分支clean closure、固定计划/来源/环境/硬件及资源条件匹配后，程序排他生成仅限M probe的预授权许可。

probe结束后从实际21组、串行/并行状态与监测、原预登记数值规则、finite/初始化/RNG/batch、资源/RSS/收益、全部SHA和实际预扣/消耗账重新复核。全部gate自动Passed，才可基于实际probe complete SHA、21项decision及最终q，排他生成formal execution permit并在同一handoff同步继续84-run；正常成功路径无需用户、ChatGPT或Codex再次运行时签发许可。自动许可明确review_mode=preauthorized_machine_gate、manual_review=false、reviewed=false，不冒称ChatGPT人工审核probe或预测效果Passed。原probe报告及科学result_review保持pending。

任一工程gate失败、STOP、未知失败或需要改变合同/预算/容差/参数时停止人工裁决；不自动retry、删证据、搜索或择优。仅明确resource失败可沿原q4→q2→合法串行q1规则处理，预算不退款。84任务/840 run-epochs/294790更新、7模型与三域四H、seed2024、全部profile/模型数学/M监督与指标/test合同、ECL仅本批暂缓、独立probe上限1512/2016/1512及原numeric policies均不变。正式组同步等待真实退出及技术交接后进入下一模型；全队COMPLETE只表示technical complete，result_review=pending，用户随后报告“训练好了”再统一结果审计。

STOP只通知本handoff拥有的probe/formal PID/start_ticks链；旧队列等待期只停止等待器，自动审计期不持有GPU且STOP禁止formal签发/派发。该政策仅在独立W分支实现，未合入生产R；本轮不GPU、不probe、不训练、不启动handoff、不stage/commit/push。新字节仍待ChatGPT审核。


### 用户最新执行决定：native_time_mark_v1 与统一 successor chain（2026-10-01，隔离分支待审）

本节取代此前“旧 MS 直接接续 M handoff”的运行快照，保留此前记录的历史事实。原仅等待的 M supervisor 已按用户授权正常 safe-stop；其日志、STOP/failure 与执行目录保留，此次退休为协议替代而非科学失败。生产分支和旧 MS 总队列不改动。

只有 iTransformer、TimeMixer、TimeXer 恢复作者原生 historical x_mark_enc 接口。mark 使用已绑定 timestamp 的同一历史输入窗口，hourly timeF 的 HourOfDay/DayOfWeek/DayOfMonth/DayOfYear；不使用未来业务变量/target，不增加业务通道 C，不对 mark 拟合 scaler。UrbanEV F4 的 11 个业务输入（含五个既有日历列）全部保留。其余模型调用不变，TimeMixer 的 use_future_temporal_feature 不变且为 0，不新增 x_mark_dec。

三个模型的 UrbanEV F4 六 fold×四 H 加 PJM/NP/BE/FR/DE 各一项，共 87 fresh replacement：最多 1020 run-epochs、3,687,530 optimizer updates。新 revision/run ID 与结果根独立，旧 common-input/x_mark=None artifact 保留。新协议完整执行后这 87 格固定采用 native-time-mark-v1，不依效果择优。旧 ETTh1/Weather/ECL/Exchange-MS 不新增 replacement；通用 benchmark 后续比较采用 M。

M 仍为七 baseline×ETTh1/Weather/Exchange×四 H＝84 fresh runs、840 run-epochs、294,790 updates。仅上述三模型增加 historical x_mark；所有 frozen profile 的 freq 保持原值（包括 Weather/Exchange 当前 h），结构、T/H、batch、LR、seed、监督、metric/test 合同不变，ECL 本批仍暂缓。M protocol 重新绑定，旧许可不复用。

新独立 scope 为 m6-native-tmark-chain-v1。未来用户一次启动：old MS 全部 technical complete → 自动 seal → native mark probe/落盘技术审核 → 87 replacement → replacement technical boundary → 新 21-group M probe/落盘技术审核 → 84 M formal → COMPLETE。M 同时绑定 old MS 与 87 replacement 两条边界。机器许可 manual_review=false、reviewed=false、review_mode=preauthorized_machine_gate，正常成功路径无需中途人工许可；任一 gate 失败则停止、保留成本/现场，不改容差/参数/科学合同，不自动 retry。COMPLETE 仅为技术完成，scientific result_review=pending，科学结果审计在用户最终回复“训练好了”后进行。

原 M probe 上限 1512 Adam/2016 forward/1512 backward 不变且尚未执行。native mark probe 单列待审计划：16 个计算身份、7 个调度组、28 worker 名义；仅 resource q4 失败允许一次 q2，两档资源失败且串行有效才能采用 q1。TimeMixer/UrbanEV 保留已批准两点评价和阈值，单 worker 为 6/10/6；其余为 6/8/6。最大 40 worker、240 Adam/392 forward/240 backward。本轮不执行 GPU，也不启动新 handoff；实际字节审核、独立分支 closure 与匹配新许可是未来执行前条件。新代码/文档尚未合并生产 R。


### 用户最新决定：N/S 退休与 native successor v2（2026-10-02，工作区待审）

本节替代前节要求原552全部完成后才接续的运行快照；此前方案及失败记录保留。用户授权立即退休剩余N与全部S，两次既有safe-stop已停止旧MS队列自有N执行链及仍处WAIT_OLD_MS的v1等待器。生产R源码未改；停止产生的STOP/failure、已完成结果、partial checkpoint/history/staging/budget均保留，预算不退款，此次为用户协议退休，不是模型效果失败。

旧552实际完成520项；N完成16项、4项partial、4项未启动，S24项全部未执行，合计32项退休。边界kind=old_MS_user_authorized_retirement_boundary_v1，绑定原552精确集合、520完成与32退休集合、partial状态、用户退休回执完整SHA、原controller/PID/start_ticks退出、STOP/failure及原生产source/data身份；original batch technical_complete=false、retirement_accepted=true、scientific_failure=false、result_review=pending。不得写成552/552 Passed。N持久化消耗575959 Adam/646897 forward/575959 backward、172条已完成epoch记录；partial epoch未强行取整，历史已删除TimeMixer尝试成本不重建也不退款。

新scope固定m6-native-tmark-chain-v2，独立准备根native-time-mark-chain-v2、session ch3-native-time-mark-chain-v2，结果执行根revisions/native-time-mark-v2与m-tasks/m-baselines-native-time-mark-v2。输入科学协议及87项revision/run身份仍native-time-mark-v1；执行namespace v2不改变profile。v1 controller/STOP/failure/launcher均保留且不能授权v2。

新状态顺序为WAIT_OLD_MS_RETIREMENT → OLD_MS_RETIREMENT_BOUNDARY_SEALED → TMARK_PROBE_RUNNING → TMARK_AUTO_AUDIT → TMARK_FORMAL_RUNNING → TMARK_BOUNDARY_SEALED → M_PROBE_RUNNING → M_AUTO_PROBE_AUDIT → M_FORMAL_RUNNING → COMPLETE。启动时直接验证closure-bound精确退休回执，不再等待旧552 complete。M仍同时绑定退休边界与87 replacement技术边界。机器许可仍reviewed=false、manual_review=false、review_mode=preauthorized_machine_gate；总COMPLETE只表示后续技术链完成，保留original_old_batch_technical_complete=false和科学result_review=pending。

replacement增量probe只覆盖实际计划并发：三模型UrbanEV各fold1四H q4；iTransformer与TimeMixer分别四个兼容EPF市场q4，剩余第五市场固定单路；TimeXer的PJM/BE/FR batch16三任务使用q4容量（实际宽度3），NP/DE batch4两任务直接q2。正式任务按相同兼容组合派发，batch16与batch4不合并。UrbanEV其他fold及EPF同构singleton继承仅限已登记计算身份；市场/label/fold/data来源继续逐任务绑定。

真实计算身份由旧16收敛为7种、实际并发组合7个（不是沿用旧7组单路EPF方案）。为保留每个并发成员自己的串行数值与同任务耗时基线，需25个代表任务、50个名义worker，300 Adam/416 forward/300 backward；六个q4容量组最多各一次q2 resource复验，共最多73个worker、438/608/438。初始两任务q2组资源失败时仅可采用已测合法q1，不重复同一并发。旧16/7/240-392-240方案保留为历史；由于现在覆盖此前未测的跨市场并发，此待审上限高于旧方案，不能称为计算额度减少、挪用旧probe余额或自动启用。numeric/finite/identity/data/guard/未知失败立即停止，不作为resource降级。

87 fresh replacement（1020 run-epochs、3687530 updates）与84 fresh M（840 run-epochs、294790 updates）全部科学profile、数据、seed、模型数学、time-mark、M监督、metric/test及数值阈值不变，不加入N/S；M21组probe及1512/2016/1512独立上限不变。已完成N/J等旧来源保留，论文是否使用N/S留给最终审计。本轮只做退休、隔离实现与无GPU验收，不启动v2/probe/formal，不stage/commit/push；新字节待ChatGPT审核，尚未合入生产canonical。

### 用户最新决定：replacement v3 统一有限绝对阈值（2026-10-02，候选待审）

v2 实际在 TMARK_PROBE_RUNNING 因 TimeMixer-EPF-combination-0 的 serial/parallel 数值差异停止；iTransformer-UrbanEV-native、iTransformer-EPF-combination-0、TimeMixer-UrbanEV-native 三组已通过原 gate。失败组 worker exit0、finite=true、resource admission=true，不能据资源通过替代数值通过。原 v2 failure、permit、trajectory、budget 与所有现场永久保留，不能改为 Passed、覆盖或用于授权 v3。v2 已消耗 192 Adam / 272 forward / 192 backward，budget_refund=false。

已有落盘合成状态的只读量化：iTransformer 两组 state_max_abs=0；TimeMixer UrbanEV 最大 2.60770320892334e-6，TimeMixer EPF 最大 2.2735408720109263e-6；EPF loss_max_abs=1.1920928955078125e-7，归一 validation metric 最大 3.409995175118752e-9。这是已观察的 GPU 并发浮点扰动，不能据此断言唯一算子根因或正式效果。用户批准针对 replacement 的窄绝对上界，不是作者论文标准，不按结果效果择优。

v3 全部 18 个 replacement model/domain（iTransformer、TimeMixer、TimeXer × UrbanEV/PJM/NP/BE/FR/DE）统一 kind=full_float_state，state_atol=1e-5、loss_atol=1e-6、metric_atol=1e-6、loss_rtol=rtol=0、equal_nan=false。完整浮点参数、buffer、梯度、Adam exp_avg/exp_avg_sq 使用该界；初始化/RNG/合成 batch/order、step、非浮点/非张量 optimizer/model 状态、param groups、shape/dtype 与任务/profile/source/data 身份继续 exact。finite 必须通过。此前 replacement TimeMixer/UrbanEV 的 1e-4 在 v3 收紧到 1e-5；历史 1e-4 政策与证据保留，不修改旧报告。第2/6步评价及原 6/10/6 计算顺序保持，其他 replacement worker 仍 6/8/6。

新 scope m6-native-tmark-chain-v3 使用独立 package/session/log/permit/probe 与 revisions/native-time-mark-v3、m-tasks/m-baselines-native-time-mark-v3；科学输入协议仍 native_time_mark_v1。必须从头独立运行全部七组，各代表先重新 serial reference，再实际 parallel：三模型 UrbanEV fold1四H q4；iTransformer/TimeMixer 各四兼容市场 q4、第五同身份市场 formal 后续单路；TimeXer PJM/BE/FR batch16 实际三并发、NP/DE batch4 q2。共7计算身份、25代表、50名义/73最大 worker，名义 300/416/300，本次独立 caps 438/608/438、起始 debit=0；与已消费 v2 合计历史 actual+v3 worst cap=630/880/630。不得退款、搬用 v2 余额或从第四组续跑。

任何 state/loss/normalized metric 超差、finite、身份、数据、guard、业务或未知失败立即停止，不能 resource fallback 或运行时改阈值。仅明确 resource failure 允许 q4→一次 q2→合法已测 serial q1；TimeXer planned q2 资源失败只能采用合法 serial q1。成功链仍为精确用户 N/S retirement boundary → 七组 replacement probe/落盘自动 audit →87 replacement → replacement boundary →21-group M probe/落盘自动 audit →84 M →COMPLETE，无中途人工许可。机器许可 reviewed=false/manual_review=false，COMPLETE 仅技术完成，result_review=pending。

87/1020/3687530 与84/840/294790科学任务、训练参数、seed、数据/time-mark/M监督/test合同全部不变。M 的21项原数值政策及1512/2016/1512预算保持原字节，不将 replacement 阈值扩到 M。此轮仅 W 实现与无模型验收，模型构造/forward/backward/Adam/GPU均0；不 commit/push/start。新字节待 ChatGPT 实际审核及精确 closure，生产 R 未修改。

### 用户最新决定：replacement v4 恢复既有 full-state 准入尺度（2026-10-02，隔离工作区待审）

v3 的 state_atol=1e-5 是用户临时统一窄阈值。v3 已通过 iTransformer-UrbanEV-native 和 iTransformer-EPF-combination-0 q4，随后在 TimeMixer-UrbanEV-native 的 H12 代表失败：step5 normalize_layers.0.affine_bias 差 1.0162340231545386e-5，step6/overall state_max_abs=2.0210838556522503e-5。六步 training loss 逐项相同，第2步原 validation 完全相同；第6步 endpoint evaluation 有微小差异，MSE/normalized SSE 分别 1.5663930819087568e-8 / 1.5663930825898752e-8，MAE/normalized SAE 分别 1.1427270241171072e-9 / 1.142727085417765e-9，均低于既定 metric_atol=1e-6。finite、初始化/RNG/batch exact 与资源检查通过；原失败项仍仅是浮点状态超过 v3 的 1e-5，不能将 failure 改为 Passed。

用户随后明确要求“按之前实验阈值设置”。历史已审核 reviewed-resource-report 及原 TimeMixer/UrbanEV 确认计划证明此前项目正式使用 state_atol=1e-4、loss_atol=metric_atol=1e-6、rtol=0；原 full-state 比较器强制 finite，拒绝非有限状态。旧计划未显式单列 equal_nan/kind/loss_rtol，原字节保持；v4 将 full_float_state、equal_nan=false、loss_rtol=0 明确登记。此决定恢复项目已使用的 full-state 准入尺度，不是继续试探新阈值，不是作者论文标准，不根据正式效果择优。

新 m6-native-tmark-chain-v4 将全部18个 replacement scope（iTransformer、TimeMixer、TimeXer × UrbanEV/PJM/NP/BE/FR/DE）统一为 native-tmark-replacement-fullfloat-atol1e-4-v4：state_atol=1e-4、loss_atol=metric_atol=1e-6、loss_rtol=rtol=0、equal_nan=false。全量浮点 parameters/buffers、gradients、Adam exp_avg/exp_avg_sq 使用绝对界；initialization、RNG、batch/order、optimizer step、非浮点/非张量状态、param groups、shape/dtype、task/profile/source/data 仍 exact，finite 必须 Passed。不引入 loss_rtol=1e-5 或 ModernTCN-ECL 的1e-3特殊规则，不修改M的21项数值政策。

v1/v2/v3 package、failure、permit、trajectory/full-state、budget、controller/progress/launcher 永久保留，只作历史依据，不能授权v4或退款。v2实耗192/272/192，v3实耗144/208/144。v4独立package/session/result根为 native-time-mark-chain-v4、ch3-native-time-mark-chain-v4、revisions/native-time-mark-v4、m-tasks/m-baselines-native-time-mark-v4；科学协议仍 native_time_mark_v1。v4 debit=0，nominal300/416/300、caps438/608/438；历史实际加v4 worst cap=774/1088/774，仅为成本账，不是v4 cap。

v4从头重新生成全部七组独立 serial reference，再运行原实际并发组合：三模型UrbanEV各四代表q4；iTransformer/TimeMixer EPF各四代表q4；TimeXer batch16三代表、q4容量实际宽度3；TimeXer batch4两代表q2。保持7计算身份、25代表、50名义/73最大worker、原formal waves。只有明确resource failure允许q4→一次q2→合法已测serial q1；planned q2仅可退合法serial q1。numeric/finite/identity/RNG/batch/data/source/guard/业务或未知失败立即停止，不能降级掩盖、改阈值或自动retry。

87 replacement（1020 run-epochs / 3,687,530 updates）与84 M（840 run-epochs / 294,790 updates）、seed2024、科学profile、结构、LR/batch、数据/time-mark、监督及test合同全部不变。configs/ch3_formal_profiles.json保持原字节，M protocol仍831163583475c86604286db561cc309b10b31a6d4df10f3b57c0a52f6c74b3fa，M 21-group probe caps1512/2016/1512不变。

正常成功链仍为精确N/S retirement boundary→v4七组probe/落盘机器audit→87 replacement/boundary→原21组M probe/机器audit→84 M→COMPLETE，无中途人工许可；机器准入manual_review=false/reviewed=false，COMPLETE仅技术完成、result_review=pending。本轮只在W实现与无GPU验收，不stage/commit/push/start，不修改生产R；新字节待ChatGPT实际审核及精确closure，不能宣称当前Ready。

### 用户授权：v4 formal admission / recovery execution repair（2026-10-03，隔离字节待审）

v4七组replacement probe已技术通过，formal已开始；现场发现formal准入链反复回放已通过的probe完整数值证据，属于执行效率和职责耦合问题，不是科学结果失败。用户授权调用既有safe-stop中断自有v4链。实际中断在iTransformer第三个UrbanEV wave：8个完整结果保持原字节，4个fold3任务保有epoch7的last/best/history，75个任务未启动；87项分类A/B/C/D/E=8/4/0/75/0。所有STOP/failure、partial、staging、checkpoint和日志保留，原因登记user_authorized_execution_repair_stop，scientific_failure=false、budget_refund=false、result_review=pending。

科学持久化进度与实际成本分账。4项B在checkpoint后已消耗8407 Adam、8408 backward、8410 forward，未保存partial work不退款、不视作已保存epoch。历史实际259281 Adam/259282 backward/288464 forward；从合法checkpoint继续的未来最坏成本3436656/3436656/3898201，已包含必要重复工作，不再次相加。总最坏3695937 Adam/3695938 backward/4186665 forward；相对原optimizer上限3687530，Adam缺口8407。forward的原4178255仅为冻结算术派生上界，不冒称原许可独立授予该forward cap。当前恢复不可执行，必须另有精确额外执行预算授权；不能用可能early stop解释通过。

恢复scope为m6-native-tmark-chain-v4-recovery1，是execution identity，不是新科学variant。science_baseline_commit=0734f3e91f15854f75907c30d10d43e942f69267；原A保持真实旧执行commit，B记录旧checkpoint前缀与新worker执行版本，C/D记录新closure的实际worker版本。controller_execution_commit和worker_execution_commit在后续实际closure后取得，本轮不预填。science computation fingerprint绑定未变模型/作者源码、adapter、数据/time-mark、profile、更新/评价/optimizer/BestState和训练epoch循环。

原固定v4 probe complete是派生artifact manifest的信任根：先验原报告SHA，再提取其expected artifact SHA、校验当前文件并登记size；紧凑admission-summary由固定原报告确定性投影，不能现场自签Passed。准备投影核验与未来每个formal监督器生命周期一次SHA完整性scan分别记账；formal group/wave/task/worker只消费紧凑许可与跨进程、当前自有启动链认证的runtime-admission，不回放probe数值或读取raw sidecar。M仍保留各组即时gate，M_AUTO_AUDIT完整审计一次，M formal新生命周期扫描其manifest一次；M的16项None政策仍完整exact检查，5项full_float_state不再对相同generic payload重复比较，TimeMixer UrbanEV专属endpoint gate保留。

A只读继承、不train/test；B严格read-old/write-new，恢复model/optimizer/RNG/generator/BestState，从最后完整epoch+1继续，历史是不可变prefix与新suffix，旧best仍胜出时使用其精确字节来源；C必须精确0模型工作并保留旧准备材料，新路径fresh；D新路径fresh。若某任务无法确认正式test是否已经访问，或其执行身份无法确认，则该任务必须标记为E类；不得自动恢复，也不得再次执行正式test，必须停止该任务的自动恢复流程并返回后续明确处理。有效87格来源按inventory固定，不按效果选择；只在原wave内跳过A，不跨wave补位、不提高q。87成功closeout/seal只做一次，未成功seal的中断校验可在后续合法生命周期重做；进入M后只轻量消费sealed boundary。

drain-stop持久写DRAIN_STOP，不signal当前wave；当前wave技术完成后停止下一wave/group，登记DRAINED、technical_failure=false、resume_eligible=true，恢复仍需inventory/预算/版本/来源/资源/STOP核验。emergency safe-stop保持owned PID/start_ticks清理。原87/1020/3687530科学合同与84/840/294790 M合同、21组M probe/caps1512/2016/1512、各数值政策完全不变。本轮只完成repair、受限CPU checkpoint审查和无模型fixture验收，没有重跑v4 probe、没有恢复训练、没有修改生产R或stage/commit/push；新字节尚待ChatGPT实际审核。

### M6 最新用户协议修订：baseline-unified96-onecycle001-v1（隔离 W 待审候选）

用户本轮明确取代此前 replacement/recovery 剩余执行安排：七个 baseline 按 AMD、DLinear、PatchTST、iTransformer、TimeMixer、ModernTCN、TimeXer 顺序，在新统一协议中全部 fresh 重训。MS 是 UrbanEV F4 六 fold×四 label horizon 加 PJM/NP/BE/FR/DE 各 H24，203 项；M 是 ETTh1/Weather/Exchange×H96/192/336/720，84 项，共287项。J 保持既有冻结身份及结果，不改结构/L/LR，不重训或重新 test；N/S 不加入，ECL 仍不进入 M。这里统一的是七 baseline 新训练协议，不能声称 J 与 baseline 使用完全相同超参数。

UrbanEV 仍 T=12、pred_len=1、C=11、label H3/6/9/12，既有 F4 业务列/target/aux、split/scaler/metric/test-once 不变；其它 MS/M 全部 T=96。MS 中 iTransformer/TimeMixer/TimeXer 从已审核 native v4 profile 继承，其余四模型从生产552矩阵对应 F4/EPF profile 继承；M 从当前已审核 M profile 继承。结构、batch/eval_batch、epochs、dropout、seed、原生 historical time-mark/freq 和其它冻结参数不变。只有 T、training.lr 及 scheduler 变更，287份 old→new 全字段对照存于外置新包。

统一 scheduler 取自锁定 TimeMixer 作者 commit e24610583b36fdd8c76cc17a8df4e65759a5f460 的 scripts/long_term_forecast/ETT_script/TimeMixer_ETTh1_unify.sh、run.py 和 exp/exp_long_term_forecasting.py；正式 PyTorch2.0.1 签名已读取。显式冻结 OneCycleLR(max_lr=0.01,pct_start=0.2,anneal_strategy=cos,cycle_momentum=true,base_momentum=0.85,max_momentum=0.95,div_factor=25.0,final_div_factor=10000.0,three_phase=false,last_epoch=-1,verbose=false,total_steps=None,epochs=该任务冻结上限,steps_per_epoch=该任务 train_batches)。Adam 的 beta2/eps/weight_decay 等父值保留，beta1 按标准 cycle_momentum 更新；不是 fixed LR0.01。UrbanEV/M 继承10epoch、EPF继承20epoch，不能把作者 ETTh1 的10epoch套到所有域。这是用户选择的统一公平/诊断协议，不是各 baseline 作者原始推荐设置。

scheduler 仅在成功 Adam update 后 step 一次，validation/test 不 step。新 best/last 使用 ch3-state-v2-onecycle 并保存 scheduler config/state/count/LR/betas；resume严格校验身份并恢复，旧 ch3-state-v1 仍供原协议读取，禁止跨协议恢复。PyTorch2.0.1 state_dict 中的 anneal_func 绑定方法以冻结 cosine 身份处理，其余实际状态完整序列化，避免将带 optimizer 的 callable 写入 probe JSON。

当前旧 recovery1 已使用自身 safe-stop 退休：停时 REMAINING_TMARK_FORMAL/iTransformer，16项有效完成、4项 fold5 partial（四H history到epoch2）、67未启动，原 supervisor/group/四 worker 与其监测子实例均退出。原因 user_authorized_protocol_supersession，不是科学/模型/效果失败。原 v4＋recovery formal实耗 Adam/backward/forward=573259/573261/641201，全部checkpoint/history/result/STOP/failure保留，不退款；旧8407 allowance不转给新实验。退休回执 baseline-unified-protocol-retirement.json SHA256=64869e3735c49334dfd2e127691c1c2c958670c0e3d5f3d3b59f5e696aa26604。旧完成/partial/checkpoint均不得进入新287格。

新 scope m6-baseline-unified96-oc01-v1、新结果根 baseline-unified96-onecycle001-v1/{MS,M,probe,queue} 独立。单次用户启动正常链：协议 preflight→MS probe→MS AUTO_AUDIT→MS七模型串行正式→seal MS boundary→M probe→M AUTO_AUDIT→M七模型串行正式→COMPLETE。技术失败停止且保留证据，不自动重试/调参，不按中途效果取消模型。每组即时数值/资源 gate 保留，AUTO_AUDIT完整落盘审计一次；formal 每生命周期仅一次 probe manifest SHA scan，worker只消费紧凑许可/runtime refs，不重放 raw numeric。COMPLETE仅技术完成，result_review=pending。

新预算为待审提案：MS203/2380 run-epochs/7974050 Adam、backward/9019739 forward；M84/840/300150 Adam、backward/359040 forward；合计287/3220/8274200 Adam、backward/9378779 forward。MS最小代表计划15组63代表（UrbanEV每模型fold1四H，EPF按真实兼容结构/batch分组，因各市场 scheduler 步数不同，各市场保留独立短轨迹）：名义126 worker、756/1024/756，cap187 worker、1122/1520/1122。M21组84代表：名义168 worker、1008/1344/1008，cap252 worker、1512/2016/1512（Adam/forward/backward）。数值政策逐scope继承，未扩大容差；额外核 scheduler state/LR/beta1/steps exact。仅资源失败允许登记的q4→一次q2→合法serial q1；原q2组仅可退合法q1。

旧结果永久保留，新协议若最终用作论文 baseline，主结果整体采用新协议，禁止按 test 在 old/new 间逐格择优。J仍如实使用自身冻结协议。工期依据已绑定历史同模型/域 worker runtime、精确新窗口/batch/epoch 和固定 wave估算，非新协议实测；probe后须用初始化/稳定 update/validation 分项修正，不将六步包整体除6外推。本轮只实现、CPU/无负载验收、dry-run与模板preflight检查；未stage/commit/push、未GPU/probe/formal/start，生产 R 原字节不动，W尚未合并生产，新字节待 ChatGPT 实际审核和新预算批准。

### M6 最新用户门禁修订：baseline-unified96-onecycle001-v2（2026-10-03，隔离 W 字节待审）

v1 closure 为 22b6447c4e62078d903446690225504f26e7a3ed。MS probe 在11/15组Passed后，于ModernTCN-EPF-compatible-0因exact numeric gate失败自动停止，未进入正式训练。四个已完成q4成员的state/loss/normalized metric最大差分别为：PJM 1.3441592454910278e-4 / 1.1920928955078125e-7 / 1.0502029601511254e-7；NP 2.063065767288208e-4 / 1.1920928955078125e-7 / 2.1928189686271082e-7；BE 2.4513527750968933e-4 / 2.384185791015625e-7 / 2.3932049497688013e-7；FR 1.7508119344711304e-4 / 2.384185791015625e-7 / 3.2853599907234354e-7。v1 failure/progress/trajectory/full-state/budget与所有历史现场保持原字节，实际642 Adam / 642 backward / 872 forward，budget_refund=false，不resume、不改成Passed。

用户明确批准仅MS ModernTCN-PJM/NP/BE/FR/DE五scope从None/exact改为full_float_state：state_atol=5e-4、loss_atol=metric_atol=1e-6、loss_rtol=rtol=0、equal_nan=false。全部浮点parameters/buffers、gradients、Adam exp_avg/exp_avg_sq按有限绝对阈值比较；初始化/RNG/batch/order、optimizer step、非浮点状态、param groups、shape/dtype、task/profile/source/data、scheduler配置/step/LR/beta1仍exact，finite必须Passed。ModernTCN-UrbanEV仍exact，其余模型MS与全部M政策不变。这是用户批准的M6 technical numeric admission threshold revision，不是作者论文标准。

v2协议/结果身份baseline-unified96-onecycle001-v2，scope m6-baseline-unified96-oc01-v2，package/result/probe/queue/launcher/session与v1隔离。原v1配置保留，新v2配置逐项证明287份正式训练profile完全一致，仅任务/协议namespace、数据元数据索引绑定及上述五scope政策变化；UrbanEV T12，其它T96，OneCycle、batch/epochs/结构/data/seed2024/metric/test/native mark均不变。七baseline、MS203＋M84、J/N/S/ECL排除保持，不能以v1的11组Passed拼接v2准入。v2必须fresh重跑完整15组MS probe，后续仍为MS_AUTO_AUDIT→203 MS正式→seal MS→21组M probe→M_AUTO_AUDIT→84 M正式→COMPLETE；正常成功路径一次用户start，科学result_review=pending。

用户独立批准v2 MS probe从0计账，cap1122 Adam / 1122 backward / 1520 forward；v1 actual＋v2 worst为1764/1764/2392，v1不退款、不转移余额。M probe cap1512/1512/2016不增加。正式预算保持MS203/2380/7974050 Adam及backward/9019739 forward、M84/840/300150 Adam及backward/359040 forward；total287/3220/8274200 Adam及backward/9378779 forward。仅明确resource失败允许q4→一次q2→合法已测q1，原q2组仅可退合法q1；numeric/finite/identity/scheduler/data/guard失败立即停止，不自动放宽或重试。

本轮只做无模型验收及v1保存payload的只读离线新政策重放；重放不构成v2实测admission，DE不能据四个旧q4成员重放冒称已通过。真实dry-run/模板preflight仍拒绝不可执行模板及尚未closure的新字节；未生成可执行start authorization，未GPU/probe/formal/start、未stage/commit/push，生产R与旧artifact不改。新实现与文档仍待ChatGPT实际字节审核，未合并生产canonical。

### 用户最新协议切换：baseline-unified96-onecycle001-v3（2026-10-03，隔离 W 新字节待审）

本小节取代 v2 剩余执行计划，以上正文保留历史时点。用户明确要求安全中止 v2，并以全新 v3 fresh 重跑完整链。开发基线为 b1a88bff143e4513761ac02895efd683fe32b499，生产 R 仍为 5341fbcb7c9f4f97658728d79b1af5487f7d38c3，不合并、不部署到 R。停止前实读为 MS_FORMAL_ALL_BASELINES、AMD、已完成 wave1；当时 wave2 为 fold3 四H。只调用旧唯一 safe-stop：入口先持久化 STOP，随后因旧 command_has 要求 start 而拒绝合法 group-child，返回 exit1；运行 controller 继续按既有 STOP 逻辑清理 owned tree，未人工追加 signal。supervisor 16699/169639165、group-child 31619/169810770、workers 54584/170649808、54585/170649816、54586/170649822、54587/170649835、监测子 14310/171196207 原实例全部退出，原 tmux 已退出，GPU计算进程为空。原 STOP/failure/controller/progress/result/checkpoint/history/budget/log/probe 保留；v3 同时以实际完整命令＋PID/start_ticks＋parent 校验修正该停止入口的 group/probe-child 判定，不扩大信号范围。

退休性质 user_authorized_protocol_supersession、scientific_failure=false、budget_refund=false、result_review=pending、resume_into_v3=false。MS实际为8 completed、4 partial/staging、191 not-started；M为0/0/84。四个partial为 AMD UrbanEV fold3 H3/6/9/12，history均完成epoch6；持久预算 Adam/backward/forward 分别为24295/24296/26930、24519/24519/27112、24411/24411/26968、24514/24514/27028。MS正式持久累计244649/244650/272116，MS probe实际756/756/1024；正式持久计数作为可证明下界，未持久化瞬时消耗明确unknown，不猜测为0、不退款、不转移。退休回执 native package v3/v2-retirement-evidence.json SHA256=f4a85296ece0cadb9f3835e0c3252517d0b18f9d89150cb81bd6b1675d6cf20e。v1/v2所有结果只作历史证据，禁止resume、copy/hardlink/symlink、旧best初始化、旧test填格或按效果逐格择优。

新 scientific_protocol baseline-unified96-onecycle001-v3、scope m6-baseline-unified96-oc01-v3、tmux ch3-baseline-unified96-oc01-v3，package/result/probe/queue/permit/launcher/STOP全部隔离。七baseline固定 AMD→DLinear→PatchTST→iTransformer→TimeMixer→ModernTCN→TimeXer；MS为UrbanEV七模型六fold四H共168＋五EPF共35=203；M为ETTh1/Weather/Exchange四H共84；total287 fresh，J/N/S/ECL排除。J冻结身份、结构、来源、结果及test不动。

直接从审核 v2 config 的固定path/SHA继承。唯一新训练科学变化是168项 UrbanEV training.epochs 10→20、patience None→5、training.scheduler.epochs 10→20；每任务 steps_per_epoch不变。UrbanEV仍T12、pred_len1、C11、F4、batch/eval128、Adam、weight_decay1e-7、seed2024；EPF仍20/5，M仍10/None；T/H/结构/dropout、optimizer、数据/split/train-only scaler、feature/target/aux、native historical time-mark、metric/test/source全部保持。OneCycle其余显式字段全部与v2一致：max_lr=.01、pct_start=.2、cos、cycle_momentum=true、base/max_momentum=.85/.95、div_factor25、final_div_factor10000、three_phase=false、last_epoch=-1、verbose=false、total_steps=None。最大UrbanEV schedule为20×各任务train_batches；沿用BestState严格validation MSE改善、tie留早best、连续5次未改善在下一epoch前停，正式test仍仅对validation-selected best.pt一次；不得test驱动停止或取消后续任务。

MS/M numeric registry逐项继承v2且diff=0：MS registry SHA d29aaf90b9db5dfa8625500b114ee2f580bfa01e453dce31064bbee40d1be811，M registry SHA 3f20ba5a36d921f1b4178b98648421774469d861b9ab6f794d4e3c0385cfc084。ModernTCN五EPF仍5e-4 full_float_state、loss/metric1e-6、rtol/loss_rtol0、equal_nan=false，UrbanEV仍exact；其它policy不改。数据metadata科学值不变，仅task-id索引投影到v3。旧probe不授权v3：MS fresh15组63代表、M fresh21组84代表，serial→planned parallel→numeric/resource gate→AUTO_AUDIT；仅明确resource允许原q4→一次q2→合法已测serial q1、原q2→合法q1，numeric/finite/identity/scheduler/RNG/batch/data/source/guard/unknown失败立即停止。

用户本次已明确授权全部新独立预算，按正式helper独立算术复核一致（以下顺序均Adam/backward/forward）。MS正式203 runs、4060 max run-epochs、15274280/15274280/17173829；M正式84/840、300150/300150/359040；正式total287/4900、15574430/15574430/17532869。MS probe nominal756/756/1024、cap1122/1122/1520；M probe nominal1008/1008/1344、cap1512/1512/2016；两阶段probe worst2634/2634/3536。v3 debit=0，各旧消费不转移；additional_search=0、seed2024，不因early stop挪用预算、不自动扩cap或追加候选。

单次成功链仍为BASELINE_PROTOCOL_PREFLIGHT→MS_RESOURCE_NUMERIC_PROBE→MS_AUTO_AUDIT→MS_FORMAL_ALL_BASELINES→SEAL_MS_BOUNDARY→M_RESOURCE_NUMERIC_PROBE→M_AUTO_AUDIT→M_FORMAL_ALL_BASELINES→COMPLETE，正常技术Passed路径无需逐模型/阶段人工介入，COMPLETE仅technical complete、result_review=pending。76/76无模型方法验收通过，0 skip；torch/models导入被禁止，模型构造/forward/backward/Adam/GPU initialization均0。ch3_runner仅code_binding新增v3登记，训练/update/evaluate/checkpoint/test数学函数AST保持开发父版本。模板所有执行授权布尔值仍false、closure_commit=null，真实模板preflight必须拒绝；用户预算已登记并不等于未来未知closure已审核。本轮不stage/commit/push，不生成start-review、不启动v3/GPU/probe/formal/test，新实现字节待ChatGPT实际审核。

#### v3 审核后历史测试版本隔离修复（2026-10-03，新修复字节待审）

原 Codex targeted 76/76 Passed 证据继续保留，其范围为当前 unified＋v3，未包含历史 v2 模块。ChatGPT 服务器实读审核的 broader v2＋v3 regression 实际为48项、5 failures、2 errors：历史 v2 测试错误使用当前 v3 mutable globals，取得了 v3 package/session/profile/budget/probe task IDs。这是 test harness regression，不是科学、模型或效果失败；此前失败事实和上一版交付材料留存，不改写为从未失败。

本次仅在 tests/test_m6_baseline_unified_v2.py 将18个历史测试绑定冻结 v2 commit b1a88bff143e4513761ac02895efd683fe32b499、固定 SHA 的 v2 config/start-review/plan及准备证据。历史许可拒绝行为只提取旧源中的校验函数，不加载或运行旧链；过去准备时的fresh状态按留存证据审核，不要求已经退休的v2现场重新变成fresh。测试方法、原断言语义及数值容差保留，无skip/expectedFailure。正式Python、CUDA_VISIBLE_DEVICES=''、PYTHONDONTWRITEBYTECODE=1及指定restricted_regression PYTHONPATH下，v2＋v3复验48/48、统一三组复验94/94均Passed，0 failure/error/skip；仅纯数据fixture及已保存payload只读比较，模型构造/forward/backward/Adam/GPU initialization均0。

相对于修前v3候选，科学配置/profile/numeric registry/预算和全部科学及执行代码字节均未变；本次只增加历史测试修改与两份文档的审核记录。MS203、M84、total287，UrbanEV168项20/5、EPF35项20/5、M84项10/None，numeric diff=0和全部已授权预算保持。未stage/commit/push、未生成start-review、未启动v3；新测试/文档及刷新交付证据仍待ChatGPT最终实际字节审核。


### M6 用户新增：baseline-type1-followup-v1（2026-10-05，独立 N 分支候选，未审核/未启动）

本轮在 `m6/type1-followup-v1`、`AMD-type1-followup-v1` 从运行基线 `df6a16403e10d51097db8c88829909c533d15652` 创建独立 worktree。运行 W 的 v3 与生产 R 的 `5341fbcb7c9f4f97658728d79b1af5487f7d38c3` 不编辑、不停止；锁定作者仓库与环境不改。新分支仅为候选权威增量，未合并生产，未stage/commit/push，ChatGPT尚未审核本轮新字节。

新协议 `baseline-type1-followup-v1`，scope `m6-baseline-type1-followup-v1`，session `ch3-baseline-type1-followup-v1`；package/result/probe/queue/log/permit/STOP 全部独立。七模型固定顺序 AMD→DLinear→PatchTST→iTransformer→TimeMixer→ModernTCN→TimeXer。第一环 UrbanEV F4 只选 fold1、6 × label H3、12，共28项，覆盖训练规模/跨度两端，非按test挑选；这是首批28格正式补充实验，覆盖28/168而非完整六fold，也不是validation-only开发。T12/pred_len1/C11、20epoch/patience5、batch/eval128、结构、输入11列、target/aux、原生historical marks、split、train-only scaler、seed2024及其它父值不变，只改优化调度。第二环 PJM/NP/BE/FR/DE ×七模型、H=pred_len24，共35项；T由96恢复168，只再改变优化调度，20/5及各模型/市场自己的batch/eval/结构和其它profile保持。T依赖的train窗口/batch与metadata按固定endpoints重算，validation/test目标边界和scaler不变，无test标签预算读取。合计63 fresh run/1260 max run-epochs；J/N/S/ECL不入队，无新M，不补齐其余140个UrbanEV格。

学习率仅借锁定TimeXer commit `76011909357972bd55a27adba2e1be994d81b327` 的type1规则，来源run.py、utils/tools.py、exp/exp_long_term_forecasting.py、scripts/forecast_exogenous/EPF/TimeXer.sh逐份SHA绑定；tools SHA `64048f154f899221d202ee740d06a32d30b5ba01425c9d69a3f20af8e43c15b8`，exp SHA `c235090c91d22275ba871ed6972a9e4521c6b5b53239ef38b4a757b742adcacc`。不执行作者训练脚本，不搬入作者每epoch访问test或默认10/3。两环Adam initial_lr=1e-4，基础betas固定，eps/weight_decay保留，移除OneCycle动态beta1。第e轮实际LR为 `1e-4*0.5**max(e-2,0)`：前两轮均1e-4，第3轮5e-5，第4轮2.5e-5。epoch末validation与BestState更新后、若继续训练才调整下一轮；严格val MSE `<`、tie保留早best、连续5次无改善停止不变。独立type1 checkpoint schema保存updates/completed_epoch/LR位置/current-nextLR/固定betas/config，完整恢复避免重复/漏衰减；旧OneCycle路径保持兼容，跨科学协议checkpoint禁止恢复。

用户明确授权每个新run在validation-selected best锁定后一次正式test，两环均如此。probe不访问正式test；训练/早停不依据test。已有v3及T168旧formal/补做（包括supplements/epf4-timemixer-v1）对照只读落盘指标与身份，不重训、不重test、不逐格择优、不自动替换论文主表。历史test曾被查看如实登记，单seed std=N/A。未来同协议扩展需另行授权且精确继承28项，不因队列改名重训；本轮不实施扩展。若无法确认test是否已访问，停止该项自动恢复，不再次test；checkpoint恢复须审计scheduler/optimizer/RNG/best/patience/history一致性，本链fresh-only，不构建无限resume平台。

新等待器未来一次用户start/arm即可持久tmux等待。固定上游v3 start-review SHA `4c39ec5e025ca8ea492129d459ba395c70e68d1d2a6a698b2b142518bf8e632d`、controller SHA `1b8e6098450326577a3f42091ac09237a2c84caac12d2aff7a9b6403645dda79`、owner36799/start_ticks171530843及scope/commit/path进入代码和许可绑定。等待期间不初始化GPU、不占组GPU锁、不启动probe/worker；旧链running是合法arm状态。只有合法顶层complete覆盖203 MS＋84 M、MS/M sealed边界和完整唯一结果索引/来源/expected refs一致、无旧STOP/failure、原owner及登记owned实例全部退出，才能启动新计算。只完成MS、owner消失无complete、伪造/错误SHA/缺失/重复/来源变化均不能启用。旧链不做test/probe数值回放；旧checkpoint只继承其sealed索引引用，不反序列化。新handoff完成核验后由当前受控生命周期MAC封存，不能以现场JSON自签READY。新的safe-stop只影响新scope，不向旧v3发信号。

正常链：WAIT_V3_COMPLETE_AND_RELEASED→协议preflight→Urban probe→Urban AUTO_AUDIT→28 formal/test→Urban sealed boundary→EPF probe→EPF AUTO_AUDIT→35 formal/test→COMPLETE。第一环效果不控制第二环；技术完整就按固定计划继续，无中途人工许可。技术失败保留现场并停后续，不自动调参/改阈值/fresh retry。COMPLETE仅technical complete，result_review=pending。

必要技术准入共15组63代表，各自独立serial六步，再实际parallel。Urban每模型f1H3/f1H12/f6H3/f6H12同波候选q4；非TimeXer六模型EPF五市场q4候选4+1；TimeXer PJM/BE/FR为batch16实际3、q4容量，NP/DE为batch4 q2，不跨模型并发，不改batch。跨epoch减半/20轮/resume以无模型合成测试证明，不把六步称作完整epoch。全部numeric逐scope继承v3；ModernTCN五EPF仍5e-4 full-state、Urban exact，浮点完整state/gradient/Adam moments与finite/初始化/RNG/batch/order/step/身份检查保留，scheduler/LR/betas exact，TimeMixer Urban step2/6 endpoint gate保留。仅resource可一次q4→q2→合法serial q1、原q2→serial q1；numeric/finite/identity/scheduler/data/guard失败不得fallback。每环AUTO_AUDIT完整审计一次，随后compact summary/manifest/permit/runtime refs；每formal监督器生命周期一次manifest SHA scan，group/wave/task/worker零probe原张量回放，generic payload不重复比较，第二环轻量消费第一环sealed边界。GPU组锁由实际执行子组持有，等待supervisor不自锁。

用户授权固定预算已由helper独立复算，数字顺序Adam/backward/forward：Urban正式28/560，2414440/2414440/2711114；EPF正式35/700，672860/672860/778932；总63/1260，3087300/3087300/3490046。Urban probe 7/28，nominal336/336/464、cap504/504/696；EPF probe8/35，nominal420/420/560、cap618/618/824；总nominal756/756/1024、cap1122/1122/1520。cap含预登记resource回退，不含无限重试；所有旧消费保留、不退款、不抵扣，技术失败不抹账，效果不佳/正常早停不增加预算，不新增seed/search/candidate。预算本轮已经由用户批准，模板flags仍为false，仅表示尚待新字节审核/closure/start-record绑定，不是再次请求预算授权。

192/192无模型验收Passed，0 failure/error/skip；真实模型构造/forward/backward/Adam update/GPU initialization均0，GPU未初始化。原OneCycle和历史v2/v3回归保留；历史配置/来源显式版本隔离，所有fixture输出移到新P，不让新worktree或旧链实时结果误作历史fresh状态。初轮80项1failure、后续111项2error、187项5failure及187项1failure/3error均保留，属于测试/执行身份接线发现，不删断言/skip/改容差。送审前纯metadata复核发现15项EPF native mark形状仍继承T96，已按T168更正并增加逐项shape/window绑定验收；scaler/prefix/source内容和所有预算保持，未发生任何真实模型尝试。合成tmux首轮因缺start argv被身份门禁拒绝，重做的受控fixture已证明SSH启动器返回后等待存活、owned safe-stop退出、old_chain_signal_sent=false；没有启动真实新等待器。

工期为历史同model/域runtime、精确窗口/batch/max20及实际wave的估算，不是新协议实测：候选q通过且无其它GPU负载时，Urban约27.8–55.6小时、EPF约2.9–5.8小时；新probe名义约0.24–1.07小时，总新计算约31–63小时，另加旧v3剩余等待。资源退为serial时正式约2.95–5.90天；early stop可能减少actual但不扩大cap。当前只生成不可执行模板，dry-run exit0展示计划且blocked、模板preflight exit2按预期拒绝未review/closure/start-record绑定。READY_TO_ARM_HANDOFF与READY_FOR_GPU_EXECUTION分别登记；本轮二者false，没有start-review、真实session、结果根、GPU/probe/formal/test。外置P存完整task/profile/source/budget/调用链/验收失败账/diff/SHA与操作命令，N最新canonical/M6为候选，W/R原文和历史artifact保持。
#### baseline-type1-followup-v1 审核后完整审计职责修复（2026-10-05，N候选修后待复审）

ChatGPT服务器实际字节/代码路径审核确认：原type1候选许可只有type1_scope，run_probe尾部仅排除recovery_scope/unified_scope，因此probe全部成功后仍调用validate_probe_completion，随后对应AUTO_AUDIT再次调用。原192/192无模型证据继续对其原覆盖范围有效，但未覆盖这条双调用路径；该发现来自代码审核，不是已启动GPU后观察到的耗时、数值或科学结果失败。

本轮仅在utils/ch3_native_execution.py的尾部归属条件加入type1_scope排除，与既有recovery/unified保持一致；不伪造unified_scope，不删除legacy完整审计，不删除serial自检及逐组numeric/finite/resource/identity即时gate，不延迟失败组检查，不删除AUTO_AUDIT。新增tests/test_m6_type1_followup.py中的7项调用位置回归，用合成fixture驱动实际run_probe及audit_probe入口；仅模型/进程计算和完整数值回放使用可计数替身，没有整体mock这两个待验证入口。

实际成功调度证据：URBAN_SUBSET的run_probe尾部完整审计0、AUTO_AUDIT完整审计1；EPF_ALL同为0/1；两环合计2而非4。逐组实际compare和串行自检继续执行，numeric/finite/identity失败均不派发后续组、不走resource fallback。legacy尾部仍1，recovery/unified尾部仍0。formal permit/config/worker/group/wave的完整probe审计及原始张量比较均0；formal监督器manifest扫描仍每生命周期1次，子路径不再次扫描，跨进程轻量绑定、第一环sealed边界消费方式不变。

本轮原192项覆盖加新增7项实际共199/199 Passed，0 failure/error/skip；模型构造、真实forward/backward/Adam、GPU初始化全部0。首轮实际199项出现1个error：recovery兼容fixture错误读取旧退休scope的STOP，已将该fixture的CONTROL显式绑定其临时目录，保留原STOP检查和全部断言；失败日志及旧送审材料完整归档，不加skip或放宽容差。

两份type1 config、63任务/profile、numeric registry、数据metadata、TimeXer来源recipe、type1 scheduler实现、正式/probe计划与预算逐份SHA保持原值；W/v3与生产R、作者仓库及环境不改，不signal或停止旧链。候选变化仍为原24项（12 modified+12 untracked），本轮相对上次候选仅执行文件、测试文件和两份最新文档4项变化。外置P刷新调用次数、验收/不变证明、inventory/完整patch/report/evidence-index及受代码绑定影响的非执行fixture；保留原192和前一版审核材料。未stage/commit/push，未物化可执行许可、未启动真实等待器/probe/formal/test；修后新字节仍待ChatGPT审核。

### M6 用户最新协议：baseline-type1-followup-v2 三环准备（2026-10-05，N候选待实际字节审核）

本轮在同一N分支 `m6/type1-followup-v1` 从真实closure `9341e4eb44ed9225a3965b102b2504b1fecfe830` 开发v2，不新建worktree。先复核N/W/R的HEAD、tracking、live remote、0/0、clean和原owner身份，再仅调用原v1的safe-stop。停止时v1仍为WAIT_V3_COMPLETE_AND_RELEASED，owner PID22206/start_ticks187020263，没有owned计算子进程、probe或正式输出；停止后原实例和原tmux均退出。实际completed/partial/not-started为0/0/63，模型、GPU、forward/backward/Adam和正式test消耗均0；旧STOP/failure/controller/log及许可保留。退休性质为user_authorized_protocol_supersession，scientific_failure=false、budget_refund=false、old_v3_signal_sent=false、resume_into_v2=false。外置新包的 `v1-retirement-receipt.json` SHA为 `b472ac18d204d4d668e4c55ed2ae3b848f8d420888e997e2ade67f08df97a5de`。原v3 owner36799/start_ticks171530843停止前后及交付核验仍存活，进度可自然推进；W的df6a164...和R的5341fb...、作者仓库、环境和数据均不编辑、不signal。

新协议 `baseline-type1-followup-v2`，scope `m6-baseline-type1-followup-v2`，session `ch3-baseline-type1-followup-v2`；package/result/probe/queue/permit/log/STOP全部fresh隔离。七模型固定顺序仍AMD→DLinear→PatchTST→iTransformer→TimeMixer→ModernTCN→TimeXer。URBAN_SUBSET为F4 fold1、2×H3、12，共28项：T12/pred_len1/C11、train/eval batch128、20epoch/patience5；它只覆盖28/168，不是完整六fold，也不补其余140格。EPF_ALL为五市场PJM/NP/BE/FR/DE×七模型，共35项：T168/H=pred_len24、所有模型实际train/eval batch32、10epoch/patience3。M_ALL为ETTh1/Weather/Exchange×H96/192/336/720×七模型，共84项：T96、所有模型实际train/eval batch128、10epoch/patience=None、全通道监督和全通道评价。合计147 fresh run/1750 max run-epochs（560/350/840）；J/N/S/ECL、新seed/候选/搜索均排除。

batch来源绑定冻结v3的TimeMixer M profile：ETTh1/Weather四H原128，Exchange四H原512由用户明确覆盖为128；不引用在线最新脚本或TimeXer batch。accumulation=1，不缩小microbatch、增积累、开AMP或修改BatchNorm来绕过资源。逐项parent→new profile差异仅包含本次批准的抽样/身份、T、batch/eval_batch、epochs/patience、lr/scheduler；模型结构、目标及有序特征、native historical marks、split/scaler、seed2024、Adam基础betas/eps/weight_decay、dtype/threads/workers/shuffle/drop_last保持。T/batch相关窗口、marks形状、批次尾部和预算重算；评价仍按全元素SSE/SAE加权，eval_drop_last=false，未读正式test标签做预算。M正式closeout验证真实all-channel身份、输出顺序与元素总数，不把MS换标签冒充M。

调度身份为 `type1_horizon_scaled_v1`：Adam initial_lr=1e-4、基础betas固定，无OneCycle动态beta1。第e轮实际LR为 `1e-4*0.5**(max(e-2,0)*c(E))`，E<=10时c=1，E>10时c=8/(E-2)。E10逐轮等价锁定TimeXer type1；E20的拉长是本项目本轮用户明确修改，不是作者原配置。前两轮均1e-4；E20第3轮约7.348672461377994e-5、第10轮约8.504937501089857e-6、第20轮3.90625e-7。E预先固定，不随早停/暂停/恢复重新缩放，不按validation临时调速。epoch末validation/BestState之后、若继续训练才用绝对epoch闭式设置下一轮LR，再保存边界；独立state/checkpoint schema绑定类型、公式/E、updates、completed_epoch、LR位置、current/next LR与固定betas。旧type1及OneCycle实现兼容，新协议拒绝旧checkpoint，模型前向、损失、数据和评价数学未改。

上游仍绑定完整unified-v3的df6a164...、固定start-review SHA `4c39ec5e025ca8ea492129d459ba395c70e68d1d2a6a698b2b142518bf8e632d`、controller SHA `1b8e6098450326577a3f42091ac09237a2c84caac12d2aff7a9b6403645dda79`及原PID/start_ticks。未来用户只arm一次；合法旧链running允许READY_TO_ARM_HANDOFF，等待期间READY_FOR_GPU_EXECUTION=false、不初始化GPU、不占训练组锁。只有合法顶层完成覆盖203 MS＋84 M、完整结果索引和sealed边界一致、无旧STOP/failure且登记owned实例释放，才自动启用新三环。链为等待→新preflight→Urban probe/AUTO_AUDIT/formal/test/seal→EPF probe/AUTO_AUDIT/formal/test/seal→M probe/AUTO_AUDIT/formal/test/seal→COMPLETE。每环技术完整就继续下一环，效果不控制派发，无中途人工许可。M只消费本新协议28＋35项前序边界，不复用旧M许可，不残留87/203/287项新边界硬编码。

必要probe为Urban7组28代表、EPF8组35代表、M21组84代表，共36组147代表，各自独立serial六步。Urban实际跨fold1/2的四成员候选q4；非TimeXer EPF五市场固定4+1，TimeXer保留PJM/BE/FR三成员q4容量及NP/DE两成员q2，统一batch32不等于结构等价；M每模型×数据集四H候选q4。不超过q4、不跨模型补位。numeric registry逐scope继承v3，diff=0；ModernTCN五EPF仍5e-4 full-state、Urban仍exact，M原21项政策不变，TimeMixer Urban endpoint gate保留。仅resource可预登记降q，q1也放不下固定batch则阻塞，numeric/finite/identity/scheduler/RNG/batch/data/source/guard失败即停、不放宽。三环实际调度分支验证run_probe尾部完整审计0、AUTO_AUDIT各1，合计3而非6；逐组即时gate保留。formal零完整probe回放、零逐task原始probe张量读取，每环formal监督器生命周期一次manifest scan，子进程用紧凑summary/permit/runtime refs；后环轻量消费前序sealed边界。

用户已授权固定147项和必要技术计划，helper独立复算预算（Adam/backward/forward）：Urban正式28/560为1028440/1028440/1143128；EPF正式35/350为399000/399000/467845；M正式84/840为108080/108080/128877；总147/1750为1535520/1535520/1739850。Urban probe nominal336/336/464、cap504/504/696；EPF nominal420/420/560、cap618/618/824；M nominal1008/1008/1344、cap1512/1512/2016；总nominal1764/1764/2368、cap2634/2634/3536。probe/formal独立核账，cap含固定resource回退而非无限重试，旧消费不退款、不转移。效果不佳和正常早停不构成补做理由。

三环均由validation严格MSE改善、tie保留早best和既定patience选best，锁定后正式test一次；probe无正式test。若无法确认某任务正式test是否已访问，停止其自动恢复，不再次test。全部147项保留，不按旧新test逐格择优，不自动替换论文主表；对照只读合法既有指标，包括EPF supplements/epf4-timemixer-v1，不重训/重test旧run。保留此前test曾被查看的研究历史；本次同时改变batch/scheduler/EPF轮数/Urban抽样，不能把效果差异单独归因于batch，单seed std=N/A。

保留原199/199证据及其覆盖范围；本轮相关历史版本隔离94项、OneCycle11项和新增v2 81项，实际186/186 Passed，0 failure/error/skip。全程禁止计算钩子记录真实model construction/forward/backward/Adam/GPU initialization均0。旧测试方法/断言保留，无skip或容差放宽；新增实际M完整落盘审计及M closeout合成fixture。初次72项3failure、182项1error、合成文件语法/缩进及启动材料辅助脚本失败均保留，修正fixture/期望/准备接线后183/185和最终186证据分别保留。真实模板dry-run另发现source_states按数据集名筛选路径键而成为空记录，已改为冻结v3预期路径记录的确定性投影，再校验实际stat；数据文件/profile/numeric/预算均未改变，初始配置和CLI证据归档并增加回归。

AST/JSON/bash-n/restricted bundle SHA/git diff --check通过。修后真实模板dry-run exit0，preflight exit2；blocked只剩未review、未closure和未物化真实start-record三项，来源/数据/环境检查通过，模板五flags=false、closure_commit=null。本轮READY_TO_ARM_HANDOFF=false、READY_FOR_GPU_EXECUTION=false，无真实新许可、结果根、tmux、等待器或计算。工期仅工程估计，按同模型/域runtime、精确批次和实际wave重构，不用六步除6外推正式epoch：候选q通过的新正式约10–55小时，含必要probe和检查的规划区间约11–60小时；退q2约16–97小时，全串行约30–182小时。M batch128和M输出开销尚无新实测，代理估计保留较宽不确定性。旧v3剩余等待单独记录，不纳入新计算估计，也不作启用门禁。本轮未stage/commit/push，W/R原字节不变，N增量及完整P材料待ChatGPT实际字节审核。

#### baseline-type1-followup-v2：M新增ETTh2/ETTm1/ETTm2（2026-10-05，231项完整候选待实际字节审核）

用户在未commit、未物化许可、未启动的同一v2候选中新增ETTh2、ETTm1、ETTm2，不新增协议/worktree或第四环，不重新退休旧队列。扩展前147项送审材料及18份候选原字节已保留于外置P的reviewed-147-candidate；原186/186和历史失败账继续按原覆盖范围保留。W/unified-v3不编辑、不停止、不signal；原type1-v1退休事实和全部证据不变，生产R、作者仓库、环境与数据原文件不改。

新增参数来源只采用固定论文TimeMixer: Decomposable Multiscale Mixing for Time Series Forecasting，ICLR2024，arXiv 2405.14616v1 PDF第14页Table7（URL https://arxiv.org/pdf/2405.14616v1 ，PDF SHA256 a599b338e44af70d8e9c87be3c5417bde7864b2c92074e1346703f3e2b641e3d）。表中ETTh1/ETTh2/ETTm1/ETTm2均为train batch128、epochs10；本轮仅据此对齐新增ETT的这两个字段，eval_batch128及patience=None继承项目M合同，不声称来自Table7。initial_lr=1e-4、type1_horizon_scaled_v1、seed2024不改；不迁移论文LR、宽度、层数或重复次数。Weather继续10/None/batch128，明确没有对齐论文Table7的20轮。

三环现在精确为Urban28/560、EPF35/350、M168/1680，共231 fresh run/2590 max run-epochs。M包含ETTh1/Weather/Exchange后追加ETTh2/ETTm1/ETTm2，七模型固定顺序，每模型每数据集H96/192/336/720；保留原147项相对顺序和全部resolved scientific profile（逐项diff=0），Urban及EPF两份配置字节不变。新增84项以当前v2同模型同H的ETTh1 M profile为固定模板，保留各自结构、正则化、优化器、全通道路由、split/scaler政策、seed和训练设置，仅更新数据集/任务身份、实际采样/time-mark字段及派生窗口/批次/scheduler steps。此为固定跨数据集迁移，不声称复现各模型在新数据集的全部作者超参数，不按test选择模板。T96、pred_len=H、train/eval128、10/None、accumulation1、eval_drop_last=false；不加入ECL/J/N/S或额外Urban格、seed/候选/search。

三份本地CSV已与官方ETDataset锁定提交1d16c8f4f943005d613b5bc962e9eeb06058cf07的对象逐字节一致。ETTh2 SHA a3dc2c597b9218c7ce1cd55eb77b283fd459a1d09d753063f944967dd6b9218b，17420行、小时采样、固定endpoints8640/11520/14400；ETTm1 SHA 6ce1759b1a18e3328421d5d75fadcb316c449fcd7cec32820c8dafda71986c9e，ETTm2 SHA db973ca252c6410a30d0469b13d696cf919648d0f3fd588c60f03fdbdbadd1fd，均69680行、15分钟采样、固定endpoints34560/46080/57600。七通道顺序HUFL/HULL/MUFL/MULL/LUFL/LULL/OT核验一致；未使用的尾行保留。各自新source_admission绑定真实官方对象、本地SHA/stat、作者hour/minute reader与timeF证据，不复制ETTh1 data SHA/scaler或冒称已通过旧M5。新scaler仅fit各自train prefix，validation/test保留T96历史上下文和固定目标边界；准备只做原始checksum、schema/时间元数据及train/validation数值前缀，不执行正式test推理或用test标签调参。

ETTh2沿小时freq=h、原4维历史timeF；ETTm1/2显式freq=t、实际间隔15min、5维MinuteOfHour/HourOfDay/DayOfWeek/DayOfMonth/DayOfYear，与锁定作者time_features逐值一致，不把小时clock盲复制给分钟数据。N仅补充time-mark生成/形状门禁与adapter K检查，未改作者模型或model forward、loss、scaler、window切片和evaluate数学；原小时marks输出及原147项profile/metadata保持。新增模型接口验证使用非训练合成调用替身，不构造真实模型。

原有每个numeric scope diff=0；新增21个model×dataset条目显式继承同模型ETTh1 M规则，None/exact仍exact，full_float_state保持原阈值与覆盖，只更新dataset/id/适用范围，不把MS/ModernTCN EPF5e-4套给M。新增政策不是旧准入Passed，必须在本链真正probe时验证。必要probe为Urban7/28、EPF8/35、M42/168，共57组231代表，独立serial六步及实际四H组候选q<=4，逐组即时gate/finite/完整state/gradients/Adam/RNG/batch/scheduler/LR/betas与资源检查保留；只允许预登记resource降q，固定batch128若q1仍容纳不了则阻塞。probe尾部完整审计0、每环AUTO_AUDIT1，三环合计3；formal零完整probe回放、零逐task raw sidecar读取，manifest scan仍每环监督器生命周期1次。

上游等待仍严格为原unified-v3的203 MS＋84 M=287项，不变成168个M；新链完成必须包含28＋35＋168=231项，旧84项M边界不足以通过新COMPLETE。新来源/profile/policy/metadata/plan纳入config及许可/runtime/worker/guard绑定；旧147项模板不能授权扩展后的231项。用户未来一次arm即可等待上游完整技术完成并释放owned计算进程后自动三环，无中途人工许可，效果不影响后环派发。三环每项只用validation选best/早停、锁定后正式test一次；无法确认test已访问状态时停止该项自动恢复，不再次test。结果全部保留，不逐格择优、不自动替换论文主表、Urban仍仅28/168，result_review=pending。

独立budget helper复算（Adam/backward/forward）：原147项预算不变，新增84/840为166880/166880/227325；扩展后Urban28/560为1028440/1028440/1143128，EPF35/350为399000/399000/467845，M168/1680为274960/274960/356202，总231/2590为1702400/1702400/1967175。probe Urban nominal336/336/464 cap504/504/696；EPF nominal420/420/560 cap618/618/824；M nominal2016/2016/2688 cap3024/3024/4032；总nominal2772/2772/3712 cap4146/4146/5552。固定范围由本轮用户授权，预算只作运行保护及真实记账，不无限重试，旧消费不退款/转移/抵扣，additional_search=0。

本轮复验相关历史type1/OneCycle/三环M与新ETT范围，实际221/221 Passed，0 failure/error/skip；真实model construction/forward/backward/Adam/GPU initialization全部0，GPU未初始化。原147项数据合同测试绑定保留候选快照，保留原方法与断言；新增35项覆盖84格迁移、数据来源/reader/scaler/分钟marks、全通道接口、窗口尾batch、政策、新旧完成边界与许可、budget及科学数学AST。辅助来源获取的GitHub API403已保留，改用只读git ls-remote锁定提交及原始对象获取；来源脚本语法错误及一次原子patch上下文拒绝记录保留，未产生模型计算或科学尝试。没有删除断言、skip或容差放宽。

AST/JSON/bash-n/bundle/diff-check通过；真实不可执行模板dry-run exit0，preflight exit2，blocked仅为未实际字节审核/未closure/未物化start record三项；五授权flags仍false、closure_commit=null。本轮READY_TO_ARM_HANDOFF=false、READY_FOR_GPU_EXECUTION=false，没有新start-review、真实等待器/tmux、probe、formal/test或结果根。工期重新按231项实际固定波次及同模型/H的ETTh1代理、分钟数据实际train/val/test workload比计算，未以run数等比例或六步除6外推：候选并发新正式约10.1–78.7小时，降q2约15.1–131.7小时，串行约29.4–248.0小时；M的新增数据/batch128缺同任务实测，区间为较宽代理估计而非置信区间，另加未实测probe/完整性检查开销及旧v3剩余等待，不复用旧147项11–60小时为新工期。本轮只在N/P形成候选，未stage/commit/push，扩展后字节待ChatGPT审核，不宣称已审核或已同步。

#### 第二轮112项补齐/Weather20修订与第三轮Weather20续接（2026-10-06 UTC，N候选）

本次来自用户明确科学调整，不冒称已证明旧实现有科学bug。日常仍只有三轮：第一轮＝初始全量及已接受补做；第二轮＝unified-v3及本次amend1；第三轮＝type1-followup内部revision v3，不称第四轮。开发仅N，基线5bd62dc93d611b3271467a46fd16335b622e0af1。W原v3继续203 MS＋84 M=287，代码/config/docs/许可/历史artifact不改；R、作者、数据、环境、Closed milestones及baseline tag不改。

旧第三轮v2原owner46708/start_ticks189114285经scope、完整argv、parent/owned核验，用原safe-stop入口退出，session退出。停止时仍WAIT_V3_COMPLETE_AND_RELEASED，无probe/formal/test及消耗，Adam/backward/forward/test均0；退休性质user_authorized_protocol_supersession、scientific_failure=false、budget_refund=false、old_v3_signal_sent=false，原STOP/controller/日志/许可永久保留。W owner36799/start_ticks171530843未被发送信号，继续合法执行；自然进度不作版本异常。

第二轮补做独立baseline-unified96-onecycle001-v3-amend1，七模型AMD→DLinear→PatchTST→iTransformer→TimeMixer→ModernTCN→TimeXer，每模型ETTh2四H→ETTm1四H→ETTm2四H→Weather四H，共112 fresh/1400 max run-epochs。新增ETT84项从冻结v3自身同H ETTh1-M实际profile迁移结构；L96、pred_len=H、train/eval128、10/None、seed2024、accumulation1，全通道监督/评价。独立数据SHA、split、train-only scaler、小时/15分钟marks继承现有已审核来源，不能套ETTh1数据SHA/scaler或小时marks。采用冻结v3 OneCycle：max_lr0.01、pct_start0.2、cos、cycle_momentum=true、base/max_momentum0.85/0.95、div25、final_div10000、three_phase=false、last_epoch=-1、verbose=false、total_steps=None、epochs10、steps_per_epoch按实际批次；每成功Adam update后推进，validation/test不推进，max_lr不等于固定/第一步LR。Weather28只改training.epochs和training.scheduler.epochs 10→20；patience=None、各模型自身原batch/eval_batch、steps_per_epoch、结构/数据/marks及其余OneCycle不变，fresh20，不加载10轮checkpoint或拼接旧轨迹。

来源复核固定论文2405.14616v1第14页Table7，PDF SHA a599b338e44af70d8e9c87be3c5417bde7864b2c92074e1346703f3e2b641e3d；TimeMixer作者commit e24610583b36fdd8c76cc17a8df4e65759a5f460与四份来源源码SHA一致。对齐限定指定L/batch/最大epoch及ETTh1-derived OneCycle安排，eval128/patience=None为项目合同，不能声称各模型作者最优或完整复现。差异明确：冻结TimeMixer迁移至ETTm2仍d_model16，Table7为32；本轮不扩大结构修改。

第二轮唯一日常主结果入口371有效格＝原MS203＋原ETTh1/Exchange56＋新Weather20的28＋新ETT84，原287边界不扩成371。新Weather28全部技术完成后按预先固定规则整批切换，效果更差也不逐格选旧结果；此前显示revision Pending，不冒充10轮值是20轮。原Weather10和其他旧artifact保留位置、真实时间/config/commit；索引只引用并保存来源ref/SHA、profile/protocol、实际执行版本、revision及supersedes，不搬移/重写。371格区别于原287＋112＝399次计划正式运行，其中Weather28是替换重复计算；probe与失败attempt另记。第三轮结果汇总消费封存的第二轮修订来源，旧v3记录另标历史，不自动按test替换主表。

第三轮新baseline-type1-followup-v3仍231 fresh，Urban28（f1/2、H3/12，T12、20/5）、EPF35（T168、batch32、10/3）、M168（六域/四H，L96、batch128）。只Weather28变20/None、scheduler.epochs20、coefficient4/9；其他203项resolved scientific profile diff=0，全numeric registry逐项不变，ModernTCN EPF5e-4不套给M。总max run-epochs2870。复用type1_horizon_scaled_v1，lr(e,E)=1e-4×0.5**(max(e-2,0)×c)，c=1(E<=10)或8/(E-2)；WeatherE20首两轮1e-4、e3约7.348672461378e-5、e10约8.504937501090e-6、e20=3.90625e-7；E固定，基础betas固定，不残留OneCycle动态beta1，不拼接旧10轮。无J/N/S/ECL、新seed/search或额外Urban格。

未来一次总arm：旧287完整技术完成＋owned释放→112项必要probe/AUTO_AUDIT/formal/test/seal→第二轮371来源封存→第三轮Urban→EPF→M各自probe/audit/formal/test/seal→COMPLETE，result_review=pending。第三轮不得仅等旧287绕过112；旧v3 running允许审核closure后arm等待，等待不初始化GPU、不占训练组锁。效果不控制后环，技术失败停止派发；仅明确resource按预登记降q，q<=4，不改batch/精度/结构/容差。即时gate不删，probe尾部完整审计0、每个AUTO_AUDIT1，四执行阶段合计4；formal compact引用贯通、零完整probe回放/逐task raw读取，manifest扫描每阶段监督器生命周期1次。补做仅新增scheduler类型接线到原OneCycle精确检查，legacy/type1行为保留。

helper预算（Adam/backward/forward）：补做112/1400=608000/608000/734673；第三轮Urban28/560=1028440/1028440/1143128，EPF35/350=399000/399000/467845，M168/1960=354480/354480/446642，第三轮231/2870=1781920/1781920/2057615；新增总343/4270=2389920/2389920/2792288。补做probe cap2016/2016/2688、第三轮4146/4146/5552，总6162/6162/8240；nominal总4116/4116/5504。用户批准固定科学范围，机器准入与step核账由工程层负责；技术失败成本保留、不退款，诊断修复和实际字节审核后的合法補做不扣减原任务完成额度，不盲重试，不把效果差/正常早停当故障或据节省做搜索。

每任务只validation严格MSE改善选best、既定早停，锁定best后正式test一次，probe无test，后环派发不依test；test状态无法确认则停止自动恢复，不重复访问。保留已看test及协议修订研究历史。runner的formal_worker/evaluate/save/restore/audit_resume/init_training函数级AST不变，只code_binding纳入新增文件；OneCycle/scaled/data/time-mark/adapter数学字节保持。历史测试绑定冻结C3/147版本，原方法与断言保留，不skip/放宽。

定向验收/最终复验与失败账绑定外置amend1包，原221项证据保留原覆盖，不机械全跑。首次79项1error发现OneCycle误送type1校验，修正窄路由；随后79项1failure为即时/最终比较次数混计，现分开验证；82项定向通过，真实model/forward/backward/Adam/GPU均0。辅助语法/白名单遗漏、patch上下文/重复操作拒绝保留，不形成科学计算。模板dry-run exit0展示112/28/35/168，preflight exit2只有未review/closure/start-record绑定三项，flags=false、closure=null。READY_TO_ARM_HANDOFF=false、READY_FOR_GPU_EXECUTION=false，无新真实许可、等待器/tmux、结果根、probe/formal/test；本轮未stage/commit/push，停在候选待ChatGPT实际字节审核，不宣称已审核、closure或训练完成。

最终定向复验84/84 Passed（此前82/82及83/83通过记录同时保留），0 failure/error/skip，真实model construction/forward/backward/Adam/GPU initialization全部0。实际调度分支证明四阶段probe尾部0、AUTO_AUDIT各1，formal完整审计/数值回放/raw读取0，runtime完整manifest扫描各1；合成tmux持久等待及owned safe-stop通过。JSON/AST/bash-n/bundle SHA/git diff --check通过，全部修后SHA、完整patch、固定来源/预算/调用次数及失败账由本轮外置包绑定；该Passed是CPU验收，不是实际GPU准入、科学结果review或ChatGPT对新候选的审核。

<a id="m6-moderntcn-uv-v1"></a>
**本轮：v3审核裁决与v4 TFT辅助内容实现（统一送审，尚无真实效果）**

v3已审REPORT SHA-256=`e141bddc8a9a95eb01050ee4aadd5c1f5e882ffe7d8984e0a3d4dc92b1c870f0`，manifest=`79b9f890a5f728b0f69a549f21636ad42fc8c23d2d0d8d06e86dc56dda7c1c7b`。接受范围是保存产物/结果与原声明的有限机制观察；独立U/V有效证据及组合退化并存，原因未唯一确认。本次保留V3、替换U是用户委托ChatGPT后的唯一科学选型，不回写旧报告/许可/结果，也不继承v3的8/10为v4通过。

新身份为`moderntcn-uv-dev-v4`；revision为`u=tft_target_conditioned_auxiliary_patch_selection_v4`、`v=target_state_conditioned_low_rank_temporal_filter_post_ffn1_v3`、`fusion=post_ffn1_v_then_auxiliary_content_target_update_pre_ffn2`。U取有序aux的pre-RevIN历史原生patch：Urban p1/stride1/N12，EPF p8/stride4/N24，右端仅复制最后已观测值4次。各aux独立p→8 embedding及GRN；selector输入aux-major展平J×8并以当前h_v目标D64 latent作context，GRN输出8维后score8→J、沿aux softmax，加权内容由零初始化W_out8→64只写目标槽。target不进入辅助Value，其他槽字节不变，无虚拟token或未来观测。

GRN为ELU(L_in(a)+L_ctx(c))→L_hidden→sigmoid(L_gate)⊙L_value→skip+LayerNorm8；LN eps1e-3/affine/float32，context投影无bias，其余四Linear有bias，selector有独立J8→8 skip。U内部dropout0；除W_out直接零外Linear均Xavier/bias0，LN gamma1/beta0，独立CPU子流17011，V子流17021不变。V继续过滤原h，U context来自h+ΔV；没有冻结、detach、额外loss/归一化或预测端修正。出口初始零仍执行真实计算图，内部loss梯度在出口打开后激活；不把weight decay当loss梯度。

来源为TFT arXiv1912.09363v3及官方google-research固定commit `8bedbbd982e7dcf5c5280e6ae2f0769295c3369e`。官方`tft_model.py` SHA=`53f0046e12b9b79ffea096516b2278774e65d760df684f97600341b9abef9a2c`，Apache-2.0 LICENSE SHA=`cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`，PDF SHA=`79580118987a028db9c83c9bfedbc5b8bc126d40c357bf0284dcf044299db5b5`。保留版权/许可，记录apply_gating_layer/add_and_norm/GRN及lstm_combine_and_mask变量选择函数；本次没有搬LSTM/attention/future/static encoder/quantile loss或TFT训练协议。scalar→patch、static context→当前target latent、aux-only内容、8维selector后score、target-only零出口均为本项目改造，不是整套TFT复现或效果保证。细粒度exo未必更好的风险保留，不声称原创性或因果互补已证。

参数公式U=J×(449+8p)+1272实测一致，联合较v3多4032（Urban F4）/688（EPF）。新U主要激活BNJ8、selector和target delta需反向保存，V的BCD4N basis不变；参数/梯度/Adam、原workspace与carrier开销分别列明，不以单张量或参数量冒充GPU峰值。已有正式q4、CPU证据及差异评估支持准备q4复用；本轮未重新GPU实测、不安排探针或强制降q1。

非执行配置`configs/moderntcn_uv_fold6_epf_aux_content_v4.json`绑定40项实际运行依赖；九格V3保存文本保留原task/producer/config/source/manifest/metrics/spec/seal与SHA，只是等价引用，不是v4 fresh或新test。新U和UV共18项必须fresh，旧U和旧UV不能代替新成绩，也不能warm-start。B_cfg只读复用；MS单fold6、EPF五市场、7/10严格胜B_cfg、目标一无B链/逐H全胜及目标三同revision合同不变。F1/F2/F3只保留接口/scope，不执行。所有新结果Not evaluated。

完整/本轮增量diff、来源逐项迁移、11项验收、计数修复与消费、V-only等价、资源和命令模板集中外置。模板commit=null/review_approved=false，配置execution_authorized=false；本轮没有可消费AUTH/真实attempt。新字节审核通过后再同轮精确closure→实际commit/source绑定→正式AUTH/轻量preflight→用户启动交接，不为回填字段机械再审批。本轮停止于实现和定向验收齐备、待审。以下旧待审记录保留历史时点。

**2026-10-25：v3完成后审计与“单臂有效、组合退化”诊断（新材料统一待审）**

训练/closure commit `683d6725ee710c4d894ee0124c34cc0d434402ca`，candidate `moderntcn-uv-dev-v3`，原配置/AUTH/runtime与40项执行依赖保持。18fresh V/UV、六波、228轮/700626更新/18次原test；9格U仅来源引用，不计新训练或test。保存产物、strict-best/patience、每步LR/beta1与Adam时刻、BN/RNG/finite、checksum/seal/claim/receipt/registry及数据/scaler/profile自检通过；36份best/last各CPU反序列化一次，未恢复训练。owner和末波child退出、staging空，无failure/STOP；progress末尾RUNNING保留其快照含义。中间波逐PID/start历史未完整留存，波次由runtime、逐run回执及固定派发源码支持，不伪造调度时间线。

Urban仅fold6四H等权：U test=0.4292047424030744/0.44044568609070744，v3 V=0.4318767256921122/0.4428699701890627，UV=0.4406210605788158/0.44583574625479233。目标一覆盖完成，UV两删除对照的平均正向贡献均未支持；H6/H12占UV−U净MSE差额77.9074%，两格UV均best1/总6，MSE/MAE最小轮均1，最后完整validation MSE只较best差0.732%/1.114%，不称技术失败、不补轮。H3/H9行为不同。目标二对B_cfg为8/10（MSE4、MAE4），四个获益市场UV亦优于两单臂，PJM相反；目标三未执行。test作为开发反馈如实登记，不称盲测或单seed显著。

主干已有DW时间加工、FFN1 latent混合、FFN2变量交互和全历史head；Urban适配N12/K7/r1、EPF N24/K51/r1，不套用C.1。固定样本提示状态相关残差和独立U/V校正重叠，也存在各自独有改善；不能预先指定“U管状态、V管时间”。context的ctx0/独立train均值替换在H6改善、H12/BE恶化，PJM即时作用小。真实kernel有动态变化，EPF route高饱和在失败/成功市场均存在，不能据此调温度。合法mask分解显示V同时具有位置增益与邻域差分，二者抵消且非正交；没有证据直接删除增益、改zero-DC或加正交loss。96次原序缓存重建exact，代数重排按预登记舍入界核验，不倒改旧失败或用于放宽效果比较。

H12固定UV关U、关V均恶化，独立UV却较两单臂差；off路径不等于独立训练消融。H6/H12 last端点中P_s、BN和核谱发生共同变化，但有限eval端点不能证明梯度冲突、BN错误、冻结主干或延长训练有效。BE抽样MSE排序与完整test不同，保持固定样本并明确不外推。结论分别为：U保留独立有效能力；V保留本版单臂改善证据；组合需要重新审视功能分工，继续机械加状态/换位/调门或rank依据不足。只交付能力需求、反证与验证边界，由ChatGPT比较机制后选择，不强行产生v4公式。

本轮预登记核心H6/H12/PJM/BE共8个best模型，条件触发H6/H12 UV last共10构造；36次唯一CPU加载、276完整forward、15840次呈现，另96次缓存局部滤波与4次局部context校准（806窗口）。任务窗口3518条、不同物理历史区间3188，呈现数非独立样本数。观察器输入/输出/参数/持久buffer/RNG保全；旧B/U/v1/v2/C.1 checkpoint读取0、新CSV读取0，新test、完整backward、局部autograd、optimizer、训练、GPU均0；无模型/状态审计失败或复验重读。报告及逐份SHA位于`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v3-postrun-review-diagnosis-r1/`。工程Passed、新结果review待审、科学数值条件分开登记；本两文档与材料统一送审，不单独closure，不生成新AUTH。

收口元数据工具故障（shell提示前缀的JSON解析、补丁块顺序及文件用途映射缺项）均保留失败输出与修复记录；失败未改实验产物；已定位修复并保留记录，未增加模型/状态读取/GPU消费、未改代理或环境。

**2026-10-24：v2结果审核裁决与v3目标状态路由实现（新实现待审）**

用户转达ChatGPT已直读审核v2统一报告`e6182f54839ca46bfa92607d7383ba62817bf73d456d02590033d071c1081841`及manifest `b78911186752f1e6feefd65de979f2bcd103f1ac11053adb75543b8119858759`，保存产物/结果和限定机制观察review Passed，边界不包含CUDA恢复/训练重演/唯一训练根因。18fresh/9U引用、原训练244epochs/812310updates/18test与诊断失败成本原样保留；目标一V正向平均贡献未支持、目标二B_cfg 7/10、目标三未评价，不继承为v3结果。

v3冻结图为原RevIN→stem→DW/BN/FFN1/dropout一次得到h，`s=U(h,X)+V_new(h,Z,X_y)`→原FFN2/H skip/head/denorm。唯一改动：`s_y=[mean_L X_y,log1p(mean_L((X_y-mean_L X_y)^2))]`，`a_j=tanh(W2 GELU(W1 Z_j+P_s s_y))`。状态float32、总体方差，target由schema读取Urban0/EPF2；无epsilon/clamp/detach/新增状态，非finite明确拒绝。V-only独立计算本次目标状态，显式传X，无跨batch缓存；V滤波仍读h，U与V不读取对方更新。`P_s[16,2]`直接零Parameter，原B/U/V初始化顺序与CPU子流17011/17021不变。A零导致首步P_s合法零loss梯度；出口开启后P_s/router有有效梯度，不以weight decay代替证据。

身份`moderntcn-uv-dev-v3`；revision为`target_conditioned_window_state_modulation_v1` / `target_state_conditioned_low_rank_temporal_filter_post_ffn1_v3` / `first_block_post_ffn1_parallel_u_v_pre_ffn2`。独立`moderntcn_dev_v3`、配置`configs/moderntcn_uv_fold6_epf_target_state_v3.json`及入口；40项执行依赖覆盖真实v1/v2只读复用，旧字节不改。训练循环、Adam/OneCycle、loss、strict-best/patience、恢复、test-once、封存、owner/STOP等沿已审逻辑，仅版本身份分派。配置execution_authorized=false，非执行模板commit=null/review_approved=false。

13项定向CPU检查均通过，无模型验收失败或容差放宽；两次只读路径定位错误无模型消费，保存记录；两处v2/v3说明文字修正经AST主体一致核对并刷新来源绑定。零P_s且旧分支非零时train/eval公共输出/梯度/BN/RNG与v2 exact；U-only与v1/v2两步Adam/scheduler/state exact；非零P_s/A fixture证明目标状态改变route/实际核/ΔV，非目标均值变化在固定Z下不误触发。覆盖F1–F4、EPF P24/target2、无跨batchcontext、条件核独立参照、版本拒绝及观察器保全。实际完整/局部消费见文件头及外置events，不重跑历史训练/恢复大全套。

静态训练体比对首次遗漏独立证据目录名的映射而失败，已保存原工具/输出并仅补齐该精确路径映射，复验通过；没有模型或训练逻辑修复、额外数值消费或容差调整。启动脚本实际0755，继承core.filemode=false引发的patch mode提示用单命令filemode核验处理，不修改Git配置或index。

实测U不变；Urban F4 V=572、UV增量2382；EPF V=2076、UV增量3686，比v2 V/UV各加32，U-only加0。新增O(BL)目标统计、32B投影乘加、16BC广播加法；主滤波张量shape不变，但反向保存和输入引用可能变化，静态小张量不是完整GPU峰值。结合v1/v2正式q4与定向工程证据准备q4复用，分别记录OOM和数值风险，本轮未重新GPU实测/无探针。router显式获得目标状态不等于必然互补，可能与U重复、发生饱和或损失已有EPF收益；不承诺目标改善。

科学范围仍单fold6 `[3475,3909,4344]`/275节点/L12/P1/H3/6/9/12及五EPF L96/P24；B_ref=B_cfg，C.1历史保留。非执行映射为九格v1 U来源引用（不计v3 fresh/test）＋十八V/UV fresh，六波4/4/1/4/4/1、q4、360轮/1245080更新。v2 V/UV不复用、不warm-start。目标一无旧B链/逐H全胜，目标二10格至少7格严格胜B_cfg，目标三同revision fold6 F4；F1/F2/F3仅scope，不执行。

来源如实登记：现有CondConv-inspired受约束条件滤波；Non-stationary Transformers为统计回注到算子条件的机制参考，不复制De-stationary Attention、不声称其理论保证。按用户转达，本次选型已比较CondConv、Dynamic Convolution、Non-stationary Transformers、DUET、TimeXer；未引入DUET/TimeXer执行模块，本轮不重新选源/下载。32参数本身不构成独立原创贡献。全部新字节统一交ChatGPT审核；通过后再同轮完成精确closure→实际commit绑定→正式AUTH/preflight→用户最后启动，不为填commit/许可另加机械审批，本轮不跳过实质审核。

**2026-10-24：v2首批完成后审计、v1→v2定向机制诊断（新结果统一待审）**

当前科学口径：增强仅MS、Urban只用fold6端点[3475,3909,4344]，275节点、L12/P1、H标签3/6/9/12；目标一独立UV/V/等价U逐H及四H等权，不恢复U<B/V<B链或逐H全胜。B_ref=B_cfg=cfg_adapted_v1；目标二五EPF双指标十格至少七格严格胜，平局不胜/缺项不缩分母，无各指标70%。目标三本轮未做F1/F2/F3，未来F4必须同v2/revision。C.1保留历史、未采用，不加载其checkpoint或更换主表。

实际runtime为`runtime-4fccd9d6bd2f43f6a49cdd00684e51c3.json`（SHA `aa531f9eb3604e643caa77c4f40a835816c9048eaf1d8e681c5dd0a4566cc144`），AUTH SHA `19872f55fdfd1391fad877859e4a43a6aed4ce8a002bd3f6dfeab9d8e29c6077`，配置SHA `6cd579123469000206729b9d4ad3fe27722fc6774e2443eb2eb8ac9abc8ac7a7`，训练commit `170c27e685686ed1932849090b65c9c79de36e8c`。18fresh/18回执/六波、staging空、无failure/STOP、owner及末波child退出；末progress RUNNING是历史快照。Python/系统checksum与493文件/414payload、严格best、完整LR/beta1、Adam/scheduler/BN/RNG、test-once/receipt/seal/registry及36状态CPU审计自检通过。244轮/812310更新/18次原test，9U保留原producer/来源身份且不算fresh；18项data-metadata与同格原U完整相等。未重审v1的54状态或进行CUDA恢复、训练重演。

Urban U/v1UV/v2UV test MSE为0.4292047424030744/0.4341288578374556/0.43411778425054237，MAE为0.44044568609070744/0.44336884940291527/0.44436801109805873。v2 UV对U test +1.1447%/+0.8905%，validation +1.7869%/+1.0666%；V单臂对v1 V改善约0.9169%/0.5524%。H12 UV best1/总6，validation双指标最小均在1，正确早停；占四H净MSE差额81.8%，不因此补轮、改LR/patience或换best。EPF v2对B_cfg 7/10（MSE3、MAE4），BE对v1 UV差8.2023%/10.4933%，NP联合弱于两单臂，PJM/FR/DE仍有联合正向证据。工程Passed沿用、新结果review待ChatGPT，数值条件与机制价值分开。

主干已具备DW时间加工、FFN1特征混合、FFN2变量交互及全历史head；不能声称没有时间/变量建模。U独立有正向证据，联合状态中BE关闭U却改善，不能默认U总正确。v2核有实际动态变化；部分Urban原子能量集中，但单位方向有效秩仍近4，H12 UV/BE并无四基塌缩。H12/NP固定train均值route优于动态route，BE相反。非零训练状态确认两支路同h/直接输出独立、原序合并exact，预测端交互仍存在；offV不是独立U、offBoth不是B，未测梯度冲突或唯一训练根因。有限样本H12/BE较高历史状态组是具体反例，未把它外推为test尾部事实。

本轮15个CPU eval模型，1121次完整前向、28359次呈现；复用E1样本/预测，无CSV读取/refit，5699条任务窗口对应4498个不同历史区间，非统计独立样本。36状态审计后外置event字段冲突、构造前失败，保留失败与预计数校正，增量登记重读15必需状态，累计51读取；另两次纯文本字段定位错误及修复保留，新增模型成本0。观察器output/input/持久state/RNG exact；原序局部合并exact，重排式浮点残差如实登记，未放宽旧断言。新test、完整backward、optimizer构造/更新、训练、GPU查询/负载均0；3项缓存dropout解析不冒称训练因果。

裁决建议：保留U；V条件时间加工需求合理，但不推荐继续仅换位或调rank/温度；一条未实施、待ChatGPT选择的假设为在原router hidden加入目标历史状态项P[mean(X_y),log1p(var(X_y))]，P为16×2，增32参数，其余核/插点/U不动。依据是具体状态分组残差与缺少显式目标状态的接口，最强反证是U已供状态、BE动态V即时有利及优化/选点解释仍未排除；不承诺有效，可能损失现有EPF收益。若ChatGPT不接受该证据，应返回多机制/文献比较，不能直接当v3执行。完整REPORT、配对数值/轨迹、审计、缓存/干预/失败/消费及SHA清单统一位于`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v2-postrun-review-diagnosis-r1/`。模型/源码/配置/许可/原产物/旧证据原字节保留，建议未实施，无新候选或训练许可。本轮仅两权威文档修改、未暂存、index空，统一交ChatGPT审核。

**2026-10-23：v1审核裁决与同层并联v2统一送审**

用户转达ChatGPT对v1扩展27项产物/结果及限定机制诊断的review Passed，原REPORT SHA-256为`692e5a64cb5c0c793d8eb1935f454528130dbd2a0b1fb83407659e6bcc0c5985`。两项float64展开式比较仍记Failed；原序float32缓存重建exact，不倒改失败、不扩称CUDA恢复或训练重演。目标一消融覆盖完成，但V加入U的平均正向贡献未获支持；目标三未评价。最新决定将B_ref固定回B_cfg=`cfg_adapted_v1`，v1目标二对该B严格胜7/10格（MSE4/5、MAE3/5），不与C.1的历史分项混用。C.1实验保留为已执行、未采用，不改主表、不追加工作或删除其结果。

增强Urban模块/输入消融只用现有fold6，端点[3475,3909,4344]、275节点、L12/P1和H标签3/6/9/12、train-only scaler不变。fold1/4是历史，旧未执行输入消融superseded。目标一报告独立UV、w/o U=V、w/o V=U逐H与四H等权双指标，不恢复U<B/V<B、逐H全胜或U/V排序；覆盖与正向贡献分开。目标二五EPF/H=P24共十指标格，UV对配对适配B至少七格严格胜、平局不胜、缺项不缩分母，不加各指标70%。目标三仍为fold6四H等权的双指标F4<F2<F1、F4<F3<F1，F4必须同候选/revision。

当前只实现用户批准的`moderntcn-uv-dev-v2`：revision U=`target_conditioned_window_state_modulation_v1`，V=`input_conditioned_low_rank_temporal_filter_post_ffn1_v2`，fusion=`first_block_post_ffn1_parallel_u_v_pre_ffn2`。X是loader已缩放的RevIN前历史，Z是唯一一次原生RevIN后的历史；H为stem输出。原dw及内部BN、block.norm、FFN1/drop2原序各执行一次得到h，先计算ΔV=V_filter(h,Z)，再h_u=U(h,X)，s=h_u+ΔV，最后原FFN2和H残差/head/一次denorm。两支路都读同一未修改h；没有把旧V(H,Z)搬到U后，也没有新增目标状态router。去掉V扰动直接通过U乘性算子的路径，不等于共享主干、FFN2/head或优化梯度完全解耦，不保证泛化改善。

v1的U/V公式、初始化和模块源码直接只读复用，主干构造/RevIN/stem/head适配继承原实现；新增版本只覆盖首block接线。Urban/EPF适配结构、CPU RNG偏移17011/17021、loss/Adam/OneCycle/seed/batch128/选模/test-once保持。v2独立spec/config/入口/worker/封存/汇总身份，真实依赖37项全部绑定，v1/v2同shape状态及旧许可不能串用。原训练循环和恢复/封存主体按namespace版本化，差异逐项外置；v1执行文件及旧配置不改。

13项必要CPU用例最终覆盖通过，累计14次执行、无skip；非零fixture证明U和V的滤波输入确为同一个h且router只读Z，双分支局部独立且梯度回h，Urban/EPF中性输出/公共state/dropout RNG/BN/梯度exact。U-only同v1非零train/eval/梯度/少量Adam更新exact；共享基与显式核float64参照按预登记1e-10/1e-9通过。实际合成worker完成严格best、一次合成test、原子封存和epoch恢复exact，成功不可覆盖，身份负例保留。首轮aux元组/列表断言失败仅修测试容器比较；forward计数截获遗漏按保存routes及精确调用流补账，未为补数重跑模型。累计30构造、90完整forward/179呈现、47backward、27主进程Adam（子进程0）、6局部autograd、6/6合成checkpoint保存/读取；真实checkpoint、真实数据模型前向、真实test、真实训练、GPU查询/负载全部0。

实测新增参数相对v1为0：UrbanF4 U/V/UV=1810/540/2350，EPF=1610/2044/3654，作者注册但未执行参数保留。V的[B,C,D,4,N]基滤波临时量在batch128下Urban16.5MiB、EPF9MiB，仅为单个forward中间量，不是总GPU峰值；V现在也经FFN1/norm/dw反传，激活存活/反向调度可能变化。资源说明复用既有v1真实q4、历史Urban/EPF及有效CPU证据和形状差异，未新做GPU/OOM/数值/恢复探针，也未声称延迟或峰值实测。

非执行配置`configs/moderntcn_uv_fold6_epf_parallel_v2.json`精确18项fresh V/UV（Urban八项＋EPF十项），九格U以原task/producer/config/source/result SHA显式引用，标记等价单臂复用，不能冒称v2重训完成。六波依次V Urban4、V PJM/NP/BE/FR4、V DE1、UV同序，预算360 run-epochs/1245080 updates；v2 fresh完成0。另保留fold6 F1/F2/F3十二格scope，不可启动；未来F4仅引用v2 UV四格。B只读复用，不重训/重test。三个v2效果目标Not evaluated。

统一外置证据`M6-ModernTCN-UV-v2-same-level-parallel-implementation-r1`保存起点快照、相对HEAD完整diff及相对本轮起点增量diff、来源/代码差异、失败/消费、参数资源、九U映射和18任务非执行模板。模板commit=null/review_approved=false，无真实AUTH/runtime/attempt。本轮仅实现及自检，新字节待ChatGPT实质审核；不stage/commit/push，不创建新worktree、不改C.1/AMD/作者源码/AGENTS，也不恢复撤销的网络准入实现。通过审核后下一任务连续closure→实际commit/source绑定→正式AUTH/轻量preflight→用户启动交接，本轮不越过审核训练。


**2026-10-23：单fold6科学范围与27项完成后诊断（本轮新结果/机制待ChatGPT审核）**

实际训练及现场HEAD为`900fb19c792251ca549ef8c4cebcc3b725d5fe22`。扩展配置/runtime/AUTH分别保持`fd0bdca9637ea19858ba60ec7f63136fc881846f3e288ce59392dd7feeb418b4`、`cfa6ec00e2466c6ac96cf5d9b9df093f35eaa51854e6e43825f218ec6ef6e525`、`23ad4385142af999ff46142ac875b29934c6d1ce47b4e7af3359c051517f6991`。27项/9波/回执/registry、全部736文件与621 payload双checksum、54份CPU保存状态、history/journal/OneCycle/严格best/test-once自检通过，382轮/1272765更新/27test。一次旧launcher远端Git失败发生于worker创建之前；当前27项均fresh一次，无训练恢复/重试。原失败日志保留，不计成第二次科学训练。CPU状态审计不等于CUDA恢复或轨迹重演。

用户最新决定替代旧增强Urban双fold合同：今后模块及输入消融仅用现有fold6，切分[3475,3909,4344]、275节点、L12/P1、H标签偏移3/6/9/12、train-only scaler及seed2024不变；不把validation/test并入训练。旧24项fold1/4 F4完成记录保留历史，旧24项未执行输入消融superseded；当前fold6三臂12＋EPF三臂15已完成，未来fold6 F1/F2/F3四H共12项只登记scope，不执行、不建许可。F4只能复用同候选/revision四格。C.1六fold和M基线计划不受影响，原配置/AUTH/runtime的旧目标不回写。

当前目标一按独立UV、w/o U=V、w/o V=U逐H及四H等权报告双指标，不再要求U<B/V<B，也不增加逐H全胜。fold6 U test MSE/MAE=`0.4292047424030744/0.44044568609070744`，UV=`0.4341288578374556/0.44336884940291527`；UV对U为+1.1473%/+0.6637%，validation为−0.0305%/+0.1238%，H3/6/12 test较差、H9较好。覆盖完成，但V加入U后的均值正向贡献未获支持；U加入V有正向结果。B_cfg=旧cfg_adapted_v1用于归因；B_ref=paper_C1_r8_v1用于目标二。本轮现场C.1已53/53封存，五EPF UV严格胜新B_ref 7/10（MSE3、MAE4），数值满足，不跨市场平均误差、不加每指标70%或其他baseline门槛；新结果review待审。目标三fold6输入消融Not evaluated。

外置`M6-ModernTCN-UV-v1-fold6-epf-review-diagnosis-r1`预登记后执行CPU单线程eval诊断，Urban四H及PJM/BE/NP同格配对；6652条task-window含5168分析＋1484独立train校准，共5094不同物理历史区间。实际87次checkpoint读取（61不同文件、工具故障后26次重复）、29次模型构造、1971次完整forward/49737次呈现；test/backward/optimizer/训练/GPU均0，C.1 checkpoint访问0。原scaler直接复用，无refit、无test样本。观察器输出/输入/持久状态/RNG exact；736原文件及执行源码最终保全。外置导出上下文和零余弦分母工具错误保留修复成本；70项局部公式比较68通过，H6两组float64展开式超原2e-5界仍记Failed，原float32顺序缓存重建四路径exact，未放宽容差或改模型。

直接证据支持U实际工作，V也非静态/四基塌缩：UV固定validation核中心化/总RMS约0.878–0.987，有效秩约2.954–3.664；V关支路或固定train均值路由的作用依任务而异，BE/PJM有保留价值、NP未显示一致动态收益。同X关V时q exact，U的(I+M(q))对目标扰动RMS倍率约1.19–2.89；这是局部耦合证据，不能推断梯度冲突或训练根因。有限样本在部分格与完整成绩排序不同，不能外推test尾部/节点偏差。27项best后最坏validation MSE约为best的1.355倍，未见严重失控。建议保留U，优先交ChatGPT审查V移到U后、FFN2前以解除直接乘性传递的接口假设；次选为V补充目标窗口状态条件，两者均未实施、未冻结。EPF收益风险及反证条件见统一REPORT。仅两文档增量未暂存，index空，不单独closure、不选新来源、不启动下一训练。

**2026-10-22首批审计与27项扩展增量**

首批实际训练commit为`5ff5ea17732891556270789aeb504e2ab356ecfb`。24项身份/回执、runtime六波、成功registry、封存成员及Python/系统checksum、history/update journal、严格validation MSE best/早停/OneCycle LR和beta1、一次正式test与SSE/SAE/elements完成核查；48份best/last在CPU只读检查保存参数/BN buffer、活动Adam、scheduler、BestState、进度与RNG格式。未构造模型/optimizer、未执行恢复或CUDA恢复/训练重演；key/shape按保存参数名与同臂/同profile状态核对，不能冒称新模型载入验证。655原文件保持。首批370轮/1038487更新/24test；原53计划Partial不等于首批失败。fold1四H MSE B/U/V/UV=0.8650273498189662/0.6931539555005402/0.8830968997368811/0.6979381201822326；fold4=0.4522708881943221/0.45604676476825784/0.44917289620612294/0.4267214645241454。双指标逐fold目标一Not met，目标二/三Not evaluated；不把效果差判作技术失败，新结果review Pending。

独立配置`configs/moderntcn_uv_extension_f6_epf_3arm_v1.json`使用`task_scope=development_extension_f6_epf_3arm_v1`，仍走受保护development链路。冻结27项完整科学字典/参考SHA，明确九波：U Urban4、U PJM/NP/BE/FR4、U DE1；V同序；UV同序。原53项精确网格继续校验，原配置字节不改；五EPF UV完整task身份复用、fresh尚未执行，另增22身份，不覆盖原24完成任务。fold6继续M1累计六个月切分端点[3475,3909,4344]，train-only scaler/节点275/特征/标签不变；四H每epoch batches=7435/7429/7422/7416。EPF各285 batches/epoch，C3/target2/有序aux[0,1]/L96/P24保持。预算独立复算Urban1782120＋EPF85500=1867620 updates，27×20=540 epochs。9格B只读引用第二轮cfg_adapted_v1，不重训/重test、不切换paper结构。

原目标一仅fold1/4，fold6只是扩展比较；新汇总分列fold6各H/四H均值及EPF B/U/V/UV。目标二仅完整五市场UV十指标格至少七格严格胜B，不因缺项缩分母，不加单指标70%门槛；U/V仅解释独立贡献。目标三原八格与输入消融保留，本批不判目标一/三，也不把27项技术完成误判为全局覆盖失败。checkpoint/成功registry/test-once/恢复/STOP保护不改；旧AUTH/runtime仍绑定旧执行字节，不能用于新配置。五EPF UV保留成功身份键，防止将同一科学任务重命名择优重跑；正常恢复还须原独立恢复许可及检查。

资源沿历史ModernTCN-UrbanEV-F4与ModernTCN-EPF-compatible-0 q4 Passed、首批实际q4完成及已审CPU证据进行差异评估，免新增探针。fold6每步形状不变；EPF共享基激活约9MiB、Urban约16.5MiB，EPF动态基卷积MAC为110886912、Urban30277632，计入反向/优化器风险，均非GPU总峰值实测。正式启动仍保留UUID、余量、共享锁和owned保护。17项定向元数据/fixture通过；两项外置交付工具问题（schema字段名、模板继承旧路径/额度）修复并保留前件/日志，追加模型消费0。原15项模型验收复用，不重跑；本轮48次已训练状态CPU读取之外，模型构造/forward/backward/optimizer/真实新test/GPU均0。

统一外置证据：`/public/home/yueweiting/大论文/amd-execution-evidence/m6/M6-ModernTCN-UV-v1-extension-f6-epf-implementation-r1`。含审计、精确27配置/31执行依赖、9B、9波、来源与预算、资源复用、测试失败修复及patch/SHA。规划新结果根`moderntcn-uv-v1-development-runs/urbanev-f6-epf-3arm-uv-v1-extension-v1`、attempt=`urbanev-f6-epf-3arm-moderntcn-uv-v1-extension-r1`，均未创建。非执行模板commit=null/review_approved=false；本轮只送新范围实质审核，不生成可消费AUTH，不stage/commit/push。以下历史记录保留原时点。
## M6 ModernTCN-U+V v1：冻结方案实现（2026-10-22，新工作区送审）

本候选 `moderntcn-uv-dev-v1` 从实际父提交 `0fe117517a3dff6bc4f3c66a9228a72dda06f525` 的已提交字节派生，独立目录 `/public/home/yueweiting/大论文/ModernTCN-U+V`，分支 `M6-ModernTCN-UV-v1`。只在新工作区新增 `moderntcn_dev_v1`、入口、启动脚本、配置和永久定向测试；原TimeMixer工作区、共享作者代码、训练进程及历史产物不改。作者ModernTCN固定commit `56a9a2c018385cd5acef015378cae7f084d1b11c`，实际绑定第二轮源码及MIT许可；没有重新选源或下载论文。详细证据在 `amd-execution-evidence/m6/M6-ModernTCN-UV-v1-implementation-r1/`。

B_ref=B_cfg=`cfg_adapted_v1`：Urban patch1/stride1、N12、large7/small3、dropout0.1；EPF patch8/stride4、N24、large51/small5、dropout0.3。均单block/D64/ffn_ratio1、原生RevIN且affine0、head_dropout0，不融合大小核。保留作者注册但未执行的层、参数和初始化顺序。通用配置里的d_model512/patch_len16/stride8不冒充实际消费的dims64/patch_size/patch_stride。另列 `paper_C1_r8_v1` 非执行配置：论文通用结构＋第二轮统一训练/正则化协议，单block/D64/ffn_ratio8、patch8/stride4、large51/small5；UrbanN3/EPFN24仅合成shape检查，未切换B_ref、未改成绩表。

U读loader缩放后、RevIN前X，以float32均值与总体方差的log1p、每变量独立r8状态、目标条件sigmoid权重和固定null权重1构造q。在首block FFN1后/FFN2前，仅目标槽增加 `Wo(q⊙WhH_y)+Wbq`；Wo/Wb零初始化，其他槽在此局部接口不变。V读唯一原生RevIN后/ stem前Z，以共享无bias L→16→4 router得到tanh系数，对原首block输入作共享基cross-correlation；在原native_dw之后、原block.norm之前加DeltaH。原大/小核及内部BN、FFN、head、denorm全保留。A零、T四行正交非零、router Xavier；新增模块各自隔离CPU RNG，seed偏移17011/17021。实际计算零出口，不以旁路截断首步梯度。

仅53项MS：UrbanF4三臂24、五EPF UV5、UrbanF1/F2/F3 UV24；13格第二轮ModernTCN B只读引用，同版F4 UV八格复用。Urban L12/P1与H预测间隔分离，C6/8/9/11 target0；EPF L96/P24 C3 target2。目标一逐fold四H等权、双指标UV<U<B且UV<V<B；目标二10格至少7格严格胜配对B，不追加逐指标70%；目标三双fold四H八格等权，双指标F4<F2<F1且F4<F3<F1。训练/data/scaler/seed2024/Adam0.01/OneCycle20/pct0.2/batch128/patience5/严格validation MSE best/test-once沿第二轮，不新增搜索或科学臂。

实测UrbanF4 B/U/V/UV注册参数169929/171739/170469/172279；EPF126268/127878/128312/129922。U新增1810/1610、V新增540/2044，与公式一致。V主临时基输出为[B,C,D,4,N]，静态batch128的UrbanF4为16.5MiB、EPF为9MiB；不是总训练显存或q4实测。原GPU互斥入口只绑定路径，本轮不打开锁；非执行q4分波不构成资源审核通过或训练许可。

15项CPU合成用例最终覆盖通过，17次执行；包括四臂中性初始化公共state/输出/梯度/BN/RNG exact、V显式核前向/梯度参照、U非零出口/无aux/target0与2、所有schema及paper shape、延迟梯度、观测不侵入、实际合成worker四臂与合法epoch恢复exact、重复发布与错误schema拒绝、53/13/8及严格gate。首轮一个测试误用不存在的调度器方法名，修正为原after_successful_update后定向通过，未改调度器或容差。初始工具未截获部分forward/backward事件，保留原账，以保存worker routes及已完成测试控制流逐项补账；不是补跑模型。累计30次完整模型构造、130次完整合成forward/259次呈现、58次backward、6次局部autograd.grad、48/0主/子Adam（登记上限64）、15次合成序列化/9次反序列化。真实数据模型前向/真实checkpoint读取/真实训练/正式test/GPU均0。

本轮无commit/push、真实AUTH或attempt，index空，项目增量待ChatGPT审核；三个效果目标均Not evaluated，完成数0。后续closure、实际commit和资源绑定、授权/preflight及用户最后启动仅备非执行操作方案，不能消费TimeMixer许可。合成恢复不等于CUDA恢复或效果证明，未来机制干预须单独登记，不能把同权重关支路当独立B。
