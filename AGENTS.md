# 仓库工作规则

1. 本文件只规定工作方式，不替代科学合同。canonical：`AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md`。进度以最新 Git/现场与对应唯一 milestone 为准；权威冲突先报告，不猜测、不静默采用旧状态。

2. 新会话不等于全文重读：先核验 SHA、提取标题索引，再依次读 canonical、当前及最近 milestone、必要来源的相关内容。同 milestone 默认只读文件头、当前状态、本轮合同、最新相关轮次和 diff；Closed milestone 默认仅核验 SHA，确需历史合同才读相关小节。ChatGPT 优先通过 Remote Desktop Commander 服务器直读 canonical/current milestone；未经实际读取，不宣称 ChatGPT 已核验该版本。连接失败时使用可核对至对应 SHA 的片段/diff 或临时上传 fallback。直读渠道不授予任意服务器写入、test/checkpoint 读取或负载启动权限。

3. 科学合同锁定后，普通实现、测试、训练准备和 closure 不重读论文全文；仅新来源首次审计、重大合同修订或真实冲突才扩大读取。完整计算文件 SHA 不等于全文输出。

4. 大型代码先定位符号、调用点和相关测试，再读必要区间。搜索限定目录和文件类型；无必要不递归扫描 data、artifacts、.git、环境、缓存或所有参考仓库。工具输出有界；截断后定向补读，不把截断当作证据不存在。

5. 测试按本轮风险与验收要求执行；纯文档变更不自动重跑整套训练/模型测试。完整日志保留在获准位置，聊天只报结果与必要失败上下文；不隐藏失败、不降低测试门槛。

6. 最终回执默认只报结论/gate、关键数值、变化文件、测试、Git 状态和文档同步，不重复 milestone 大表或 artifact 全部命令。训练前交接必须提供完整可执行启动和操作命令。

7. 长时训练默认停在启动前最后一步，由用户启动。守护方式实测后按 tmux > systemd-run --user > nohup+setsid 选择；提供日志、进程、完成判断与安全停止命令。实验因程序、运行或恢复等技术问题失败时，先诊断、必要修复和复验，由ChatGPT审核后再继续或重新训练。失败消耗照实记录，但不从原计划实验完成额度扣除，也不要求用户因此重新批准同一实验额度。例如20轮任务第4轮技术失败，修复后确需从头训练仍最多20轮，不是只剩16轮。从checkpoint继续保留真实进度，不能加载旧状态后清零多训。正常早停、效果不好不是技术失败，不反复择优；长训练仍默认由用户最后启动。详细规则见[canonical](AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md#experiment-authorization-and-technical-failures)。

8. 每阶段只维护一份 milestone，Closed 不追加；各原仓库 docs/archive 不作当前决策依据，不创建 current_status.md 等重复摘要。不把候选当前状态、最新 commit 或指标复制到 AGENTS.md。

9. 永久回归测试保留；仅清理本轮明确创建且获准清理的一次性文件。不擅自删除 artifact、checkpoint、staging、history 或日志，不移动 baseline tag，不执行未授权破坏性 Git 操作。本文件不授予新增模型/任务/seed/搜索、改变科学实验设置、推进阶段或突破用户明确资源硬上限的权限。经诊断、修复、必要复验和ChatGPT审核的同任务技术补做，不因之前失败消耗而被视为新增实验额度。

10. 每次最终回复独立设置“本次文档变更与 ChatGPT Project 同步提醒”。对变化文档逐份报告相对路径、增/改/删、完整 SHA-256、摘要/用途及 Project 操作。canonical/current milestone 默认“无需上传（ChatGPT通过服务器直读核验）”，此为核验渠道，不代表修后版本已被读取；AGENTS、代码、测试和工具默认“无需操作（仅服务器端）”。无变化时写：“本次未新增、修改或删除任何文档，无需同步 ChatGPT Project。”

用户决定研究做什么及重要科学取舍。必要技术检查、准入文件、SHA和执行计数由Codex落实、ChatGPT审核，不逐项交给用户批准。详细证据保留，日常回执优先报告结论、实质变化、异常和需要用户决定的事项。

常规probe浮点比较使用[canonical的统一默认政策](AMD_EV_Thesis_Final_Implementation_Plan_v2.1.md#baseline-numeric-admission-defaults)，不先以exact失败作为取得容差的前置；专门等价和身份断言保持。

11. 所有后续长训练与自动接续链采用“arm时联网准入、后台离线核验”。用户执行arm时须同步核验完整HEAD、tracking、实际远端分支SHA一致、ahead/behind=0/0及worktree/index clean；联网核验失败不得报告arm成功。通过后原子、独占保存Git准入凭证，绑定实际commit/远端SHA、AUTH/config/source与固定任务/队列身份；凭证完整SHA必须进入arm请求、后台owner/runtime、子进程及封存/汇总溯源。后台等待、延迟启动、worker、封存和结果汇总不得再依赖远端Git、SSH代理或用户SSH会话；接续时核对凭证及实际本地Git/源码/配置/数据身份，并保留进程归属、互斥锁、GPU UUID/余量和STOP保护。凭证缺失/损坏、身份漂移或上游失败必须阻断；已准入固定版本不得仅因网络离线而阻断，不得以跳过本地检查替代凭证。新增或复用旧启动器前，必须用纯CPU控制fixture覆盖联网准入后SSH/代理消失仍可推进，以及缺证/漂移/上游失败拒绝；核查全部子进程路径没有隐含联网。未迁移的历史联网后台入口不得直接用于新的自动接续链。修改在独立开发工作区送ChatGPT审核后用于后续队列；不热改正在运行的worktree、commit、AUTH或attempt，不回写历史凭证与结果。

公共文档根为 /public/home/yueweiting/大论文/docs；实际生产身份以执行时已审源码、配置、AUTH 和封存为准。历史 SHA 只能用原字节复核。公共文档先独立审核提交并核对远端，再处理分支清理。
