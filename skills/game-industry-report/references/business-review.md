# 业务价值与演讲复核

新生成或重生成的报告执行本页。覆盖窗口结束日自 2026-12-24 起两道校验强制执行，历史归档不回写。根对象写 `business_review_version=business_value_v1`，保留已有版本和 `industry_promotion_version=evidence_promotion_v1`。仅行业使用 E×R+M 和 5 分线。业务价值不额外加分。

## 先判断事件，再看主体和品类

去掉品牌、规模修饰和“首次”“创新”，什么事实改变了产品、研发、经营、组织或市场判断？普通展会、签到、现场兑奖、联动福利、个别玩家跨场报名为 E0，不能因公司、竞技标签、千人参赛或奖励比例升档。若有独立披露的跨产品转化、后续活跃、商业收入等，按披露本身重新核实事件档位及来源，不自动升档。

非 E0 行业候选逐条写 event_assessment，包含 kind 和非空 basis，说明事件档位所依据的具体事实。E0 可沿用批量排除。枚举沿用原分档。

- E1 重大生命周期 lifecycle、实质战略表态 strategic_statement、劳动事件 labor。
- E2 平台政策 platform_policy、市场数据 market_data、结构性排名 ranking_structure、延期停运重启跨平台 product_status、关停取消 closure。
- E3 上线首测首曝等 launch、资本 capital、高管 leadership、重大合作或战略 strategic_action、例外财务 exceptional_finance。

每条行业 include 另写 business_impact（实际业务影响和证据边界）、decision_relevance（读者据此能判断什么）、result_scope（product/company/team/platform/market/ecosystem）和 result_linkage（direct 直接结果、measured_relationship 数据关系、coexistence 同期并存、unknown 未明、not_applicable 不适用）。只有 individual 或 onsite 层面的现象不能独立入选。不要为过校验改写证据范围。

## 特别提拔仅作用于已入选消息

非常规实践必须有直接业务结果 direct，例如直播销售对应的成交表现。数据关系需 measured_relationship，有可复核的对照、口径和统计期，例如同款产品下载与收入峰值的时间差。沿用 signal/result 逐字取证。撤下试玩后游戏销量高只证明并存，不能推断贡献或提拔。个案、奖励数量、现场行为不构成业务结果。保留原分数、排序、去重与即时性要求。

## 采集与核心人物复核

读提取目录 source_review.json，逐日核对重点媒体、行业大会、开发者大会与厂商官方渠道。名单只提示已配置渠道，不能推断全覆盖。对照原日志、时间窗口和缺失来源，在选材审计及运行摘要写出失败、降级、未验证零条、已验证窗口零条和渠道空缺。重要缺口在已授权渠道交叉核实，不编造缺失内容。

全分区反查核心人物、演讲、复盘及访谈。根对象 people_review 按 source_id 建表，至少涵盖 people_sources，未命中写空对象。每项写 industry、deep 两个非空字符串，各自说明采用或排除理由。关键词仅作召回，误命中说明无关，主动补充漏检人物。实质经营或战略披露按行业独立评估，研发方法、组织机制、产品取舍、失败经验按深度 R/I/E/C 独立评估。两个通道均审阅，不保证入选或重复刊发。周四仅写候选审计，周报遵循原交接。
