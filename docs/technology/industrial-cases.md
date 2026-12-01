# 工业技术案例库

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/technology.html?module=cases) · [返回仓库首页](../../README.md)

[公司与团队技术地图](team-map.md) · [工业技术案例库](industrial-cases.md) · [JD 技能图谱](jd-skills.md) · [开源实战与复现](open-source-labs.md) · [复现记录](reproduction.md)

共 124 个案例，按公开论文、技术报告和工程文章整理。每个案例记录设计、评价方式与落地约束。公开数值沿用来源中的模型、数据和实验口径。

## 按方向

[搜索与检索（16）](#direction-search) · [广告（12）](#direction-ads) · [推荐（24）](#direction-recsys) · [RAG 与知识库（3）](#direction-rag) · [智能体与客服（17）](#direction-agents) · [AI Infra（12）](#direction-infra) · [机器学习（5）](#direction-ml) · [风控（7）](#direction-risk) · [视觉与多模态（4）](#direction-vision) · [语音与音频（6）](#direction-speech) · [基础模型（7）](#direction-foundation) · [机器人与自动驾驶（1）](#direction-robotics) · [增长与营销（10）](#direction-growth)

<a id="direction-search"></a>

## 搜索与检索

<a id="commerce-case-websearch"></a>

### 预训练语义模型在网页搜索的召回与排序

[百度 · 百度搜索科学团队](team-map.md#commerce-baidu-search)

百度公开了大规模网页搜索的语义召回和排序方法。两篇论文分别讨论候选覆盖和更细粒度的查询网页相关性。

- **方案** · 召回阶段用预训练语义编码器解决查询与文档表面的词汇差异。排序论文再调整预训练和在线排序设计，以适应长网页和低时延要求。
- **评价** · 两篇论文均记录离线或线上评估。复盘可把召回 Recall@K 和精排 NDCG@K 分开计算，同时查看长尾查询和延迟分位数。
- **落地约束** · 网页库规模大，双侧编码、索引更新和长文档处理都有开销。召回与排序需要各自权衡成本，分阶段定位效果回退。

[百度网页搜索召回原论文](https://arxiv.org/abs/2106.03373) · [百度网页搜索排序原论文](https://arxiv.org/abs/2105.11108)

<a id="bilibili-multichannel-recall"></a>

### B 站的搜索推荐多通道召回怎样统一编排

[哔哩哔哩 · B 站搜索推荐召回系统](team-map.md#bilibili-search-recall)

搜索与信息流推荐共用可编排的召回基础设施，在文本、向量和关联系统之间分配时延预算。

- **方案** · 由合并服务以轻量 DAG 编排查询、分片结果合并、过滤及多路融合。索引层使用天级或小时级基准和实时增量，并定期对增量做快照以减少重启回放。
- **评价** · 官方工程分享给出服务分层与索引更新方案。可按文档设计验收：对比多路召回的请求耗时、索引新鲜度及重启回放时长，并在同一流量条件下观察候选召回率。文章无这些指标统一线上结果。
- **落地约束** · 索引增量越积越长会拉长重启，影响扩容。提高快照频率会消耗计算与存储，将新鲜度、扩容时间和维护成本一起评估。

[哔哩哔哩技术：多通道召回、索引构建与更新](https://www.bilibili.com/opus/1019556520899117064)

<a id="cn-case-rocketqa-train"></a>

### 密集检索如何减少训练时假负例

[百度 · 百度 RocketQA 密集检索](team-map.md#commerce-baidu-rocketqa)

双塔召回把文档和查询分开编码，训练信号中的假负例会直接损害首段召回。

- **方案** · RocketQA 扩大跨批负样本池，用交叉编码器过滤疑似正例，并以额外训练数据补充检索监督。
- **评价** · 原论文评估 MS MARCO 和 Natural Questions 的召回及首个相关结果排名。联调时可按负样本来源统计误伤率。
- **落地约束** · 强教师提高数据准备成本。近邻文档里有大量同义或可替代答案，不能把难度与错误标签混为一谈。

[作者原文](https://arxiv.org/abs/2010.08191)

<a id="cn-case-baidu-click-bias"></a>

### 用真实点击日志研究搜索排序的曝光偏差

[百度 · 百度 ULTR 无偏学习排序数据集](team-map.md#commerce-baidu-ultr)

百度 ULTR 提供真实工业搜索日志，用于比较从有偏用户反馈中学习排序的算法。

- **方案** · 保留原始展示顺序、点击反馈和独立人工标注的评测部分。学习排序时可建模曝光倾向，回查高位点击对目标的影响。
- **评价** · 原论文比较若干无偏排序方案。复测可用人工相关性标注算 NDCG，按展示位置拆分点击与人工标签的差异。
- **落地约束** · 日志只记录已展示结果。估计倾向概率需要额外假设，新策略还要验证分布转移。

[作者原文](https://arxiv.org/abs/2207.03051)

<a id="cn-case-taobao-generative-search"></a>

### 电商生成式召回如何返回合法商品候选

[阿里巴巴 · 淘宝搜索 TSGR 生成式召回](team-map.md#commerce-ali-tsgr)

生成式商品检索把召回目标改写为生成语义 ID，需要同时处理语义相关性和商品价值。

- **方案** · TSGR 把业务价值信息融入语义 ID 构建与排序，并利用商品侧结构化信息区分同一语义下不同价值的候选。
- **评价** · 建议在同一商品候选目录下比较关键词、向量与生成式召回的 Recall@K、无效标识率及尾延迟，并保留独立的相关性守护指标。
- **落地约束** · 每天有新增和下架商品，离线词表与线上状态需要一致。用商业价值调整检索时还要保留低价、长尾和新商品的覆盖。

[TSGR 论文](https://arxiv.org/abs/2607.18796)

<a id="cn-case-jd-query-dataset"></a>

### 商品搜索怎样切出个性化评测集

[京东 · JDsearch 个性化商品搜索数据集](team-map.md#commerce-jd-query)

只看关键词匹配会把同一查询下不同用户的偏好压成同一种排序。JDsearch 记录工业商品搜索中的查询和用户交互。

- **方案** · 构造按用户、查询、商品行为连起来的检索样本，并在模型训练与评测里保留时间顺序。
- **评价** · 论文提供真实商品搜索数据与个性化基线。建议用同候选集对比不使用用户历史的轻量基线，监测 Recall@K 和 NDCG。
- **落地约束** · 公开数据改变了线上日志覆盖。注意去重同一用户相近时间的查询，避免用户行为在训练与测试间泄漏。

[JDsearch 论文](https://arxiv.org/abs/2305.14810) · [作者维护的数据说明和发布页](https://github.com/rucliujn/JDsearch)

<a id="cn-case-meituan-coarse-search"></a>

### 美团搜索粗排如何在候选数和延迟间取舍

[美团 · 美团搜索粗排实践](team-map.md#commerce-mei-coarse)

搜索粗排站在召回和精排之间，控制下游计算量，同时要避免提前丢掉潜在高质量候选。

- **方案** · 美团公开实践从粗排模型、特征和排序优化入手。研发时可以把对精排结果的保留能力与端到端优化目标一起看。
- **评价** · 工程文章给出实践方式。建议固定精排长度，按查全率、候选多样性、端到端 p95 和人工相关性评估。
- **落地约束** · 只蒸馏精排可能放大原排序缺陷。热门与长尾查询的候选规模不同，阈值需要分桶。

[美团搜索粗排官方技术文](https://tech.meituan.com/2022/08/11/Coarse-Ranking-Exploration-Practice.html)

<a id="cn-case-qilin-multimodal-search"></a>

### 怎样评测图文笔记的多模态检索

[小红书 · Qilin 多模态搜索数据](team-map.md#rednote-qilin)

小红书搜索有图文内容和不同查询意图，单纯文本相关性标签难复现真实候选结构。

- **方案** · Qilin 提供从小红书场景收集的多模态检索资料，保留查询与笔记图像、文本之间的检索配对与评测设置。
- **评价** · 原论文提供检索基线。建议分查询类型比较文本单塔、视觉特征和图文融合的 Recall@K、MRR。
- **落地约束** · 数据里的交互正例受平台展示影响。图像质量、OCR 质量和正负例构成需要按样本分布说明。

[Qilin 原论文及作者单位](https://arxiv.org/html/2503.00501)

<a id="cn-case-rednote-query-tasks"></a>

### 内容社区如何把多项查询理解任务放进一套模型

[小红书 · QP-OneModel 查询理解](team-map.md#rednote-qp-onemodel)

一个查询在搜索入口通常要触发类目、意图、实体等多项预测。单独维护每个小模型会增加迭代与部署工作量。

- **方案** · QP-OneModel 公开资料讨论小红书查询理解的统一训练实践。部署评估应分开看核心任务与长尾任务的共享效果。
- **评价** · 建议对比独立模型与共享模型的任务准确率、增量训练耗时、搜索端到端延迟及稳定性。
- **落地约束** · 共用底座的版本变化可能同时影响所有下游。上线需要任务维度的变更回归与回滚设计。

[QP-OneModel 原论文](https://arxiv.org/abs/2602.09901)

<a id="cn-case-kuaisar-cross-behavior"></a>

### 搜索和推荐数据怎样串起会话行为

[快手 · KuaiSAR 搜索与推荐数据](team-map.md#kuaishou-kuaisar)

搜索与推荐同在一个视频应用中，显式查询和隐式浏览相互补充，公开数据往往只保留其中一段。

- **方案** · KuaiSAR 公开搜索和推荐的真实交互记录，可按用户、会话和行为时间构造多场景任务。
- **评价** · 建议建立单域基线，比较跨域特征对新用户、搜索多的用户和推荐多的用户的不同影响。
- **落地约束** · 按时间切分时避免测试之后产生的数据进入训练特征。公开版未必涵盖生产日志真实的请求组成。

[KuaiSAR 作者项目主页](https://kuaisar.github.io/) · [KuaiSAR 论文](https://arxiv.org/abs/2306.07705)

<a id="cn-case-taobao-moppr-multiobjective"></a>

### 商品召回如何把相关性和成交信号一起训练

[阿里巴巴 · 淘宝搜索 MOPPR](team-map.md#scale-taobao-moppr)

候选阶段仅优化点击，容易放进曝光偏好强但与查询匹配弱的商品。MOPPR 将相关性和后链路行为都变成召回监督。

- **方案** · 多目标训练覆盖相关性、曝光、点击与购买，并用多个相关目标构造正样本，从而改善向量召回。
- **评价** · 作者 28 天 A/B 相对 MGDSPR 报告交易量提升 0.96%、GMV 提升 1.29%。可另查高相关和偏个性化查询切片。
- **落地约束** · 各目标取样窗口不同。GMV 受价格和促销影响，留出相关性守护指标能避免用成交替代搜索质量。

[作者原文](https://arxiv.org/abs/2210.04170)

<a id="cn-case-pailitao-multimodal-generative"></a>

### 拍照购如何兼容裁图、文本和混合查询

[阿里巴巴 · 拍立淘多模态生成式搜索](team-map.md#scale-taobao-pailitao)

拍立淘搜索请求可能来自裁剪后的商品图、文本或两者组合，用户也可能想找同款或相似商品。

- **方案** · PailitaoMMSearch2.0 用统一的生成式召回模型支持不同输入和目标。在偏好优化中让采样和 Beam 解码使用的训练轨迹贴近多候选在线服务。
- **评价** · 作者报告线上 A/B 的商品详情页浏览、交易及 GMV。建议额外按输入模态和目标意图分桶，并同时监控首屏延迟。
- **落地约束** · 多模态召回需要对高峰请求限制图片大小和推理预算。背后的商品目录、素材质量和可售状态也会改变结果。

[作者原文](https://arxiv.org/abs/2610.36958)

<a id="cn-case-meituan-llm-ranker"></a>

### 大模型产生的语义表征怎样送入本地生活搜索排序

[美团 · 美团搜索 3.0](team-map.md#scale-mei-search-3)

本地生活查询经常是短词或口语表达，查询实体、店铺特征和空间约束都可能影响相关性。

- **方案** · 工程文章介绍 LLM 语义表征在排序中的应用。复盘时把表示生成与在线排序分开，检查语义信号对已有相关性特征的增量价值。
- **评价** · 按照文章业务口径看实验，同时可用多义短词、地域约束和长尾请求三组人工相关性对照，用线上守护指标控制延迟。
- **落地约束** · 高语义分不代表门店可售或距离合适。缓存新鲜度、线上特征回滚和实时业务约束要保留独立控制。

[作者原文](https://tech.meituan.com/2026/08/20/01-meituan-Query-3.0.html)

<a id="scale-linkedin-job-search"></a>

### LinkedIn 怎样把自然语言求职意图接入检索和排序

[LinkedIn · LinkedIn AI-Powered Job Search](team-map.md#scale-linkedin-job-search-tech)

把求职者的自由描述与职业、地点等结构化条件一同纳入检索系统。

- **方案** · 用较强 LLM 作为相关性教师，将信号蒸馏到候选召回和排序模型。用向量先召回，后续模型再细判相关性。
- **评价** · 公开文章介绍相关性和系统延迟目标。建议分别看召回覆盖、不合格职位误入及低频意图的排序结果。
- **落地约束** · 职位变动频繁，索引更新要有上界。语义得分不能覆盖地点、工签等硬约束。

[LinkedIn 岗位检索工程文章](https://www.linkedin.com/blog/engineering/ai/building-the-next-generation-of-job-search-at-linkedin)

<a id="scale-linkedin-teacher-distillation"></a>

### 多个教师模型如何并行产生岗位排序训练数据

[LinkedIn · LinkedIn AI-Powered Job Search](team-map.md#scale-linkedin-job-search-tech)

同一排序学生需要来自相关性、偏好和向量表征等不同教师的信号。

- **方案** · 用分布式推理协调异构 GPU 上的各教师，缓存可复用结果，再连续给学生训练提供数据。
- **评价** · 工程文章披露该流水线运行时间由原先单节点超过两天降至五小时内。这个数字对应其岗位排序训练流程。
- **落地约束** · 教师快慢不一致会产生背压。缓存键要含提示词、模型和数据版本，蒸馏标签要检查新鲜度。

[LinkedIn 多教师蒸馏训练](https://www.linkedin.com/blog/engineering/infrastructure/the-training-infrastructure-behind-ai-powered-job-search-eight-x-faster-multi-teacher-distillation)

<a id="scale-airbnb-map-ranking"></a>

### 地图搜索为什么需要不同的排名目标

[Airbnb · Airbnb Search](team-map.md#scale-airbnb-search)

Airbnb 的地图界面同时展示多个图钉，线性列表的注意力位置规律无法直接照搬。

- **方案** · 按照预订概率限制选中图钉的区间，后续实验用两档图钉显著性调节注意力分配，并比较集中展示的位置。
- **评价** · 工程文章在一档概率区间在线实验中报告未取消预订增加 1.7%。该数值来自指定地图策略与实验组。
- **落地约束** · 要一起检查五分评价和发现房源所需的点击。限制展示也可能减少价格带或地理范围的覆盖。

[Airbnb 地图搜索排序](https://airbnb.tech/ai-ml/improving-search-ranking-for-maps/)

<a id="direction-ads"></a>

## 广告

<a id="commerce-case-din"></a>

### 展示广告如何匹配用户兴趣

[阿里巴巴 · 阿里展示广告 DIN 兴趣建模](team-map.md#commerce-ali-din)

阿里展示广告系统希望从同一用户的多类历史行为中提取与当前候选广告相关的信号。

- **方案** · 对每个候选广告单独给历史行为加权，再聚合成兴趣表示，与其他离散或连续特征一起用于点击率预测。
- **评价** · 按相同曝光样本比较 AUC 和概率校准。进入线上实验后，分别观察点击率、曝光质量及服务时延。
- **落地约束** · 候选变多会增加逐候选兴趣计算开销。需要限定历史长度、保证训练与线上特征一致，并观察长尾广告的校准表现。

[DIN 原论文与工业应用](https://arxiv.org/abs/1706.06978)

<a id="commerce-case-sim"></a>

### 长期行为序列中的广告点击预测

[阿里巴巴 · 阿里展示广告 SIM 长序列兴趣](team-map.md#commerce-ali-sim)

用户积累的历史行为很长。最近几次行为覆盖即时兴趣，却可能遗漏更早发生的相关行为。

- **方案** · 先按候选广告相关性从长期历史检索小集合，再在保留的行为上训练更细的点击率兴趣模型。
- **评价** · 复盘时把候选相关性、保留条数、端到端 AUC 和服务时延放到同一张结果表。单独检查稀疏历史用户和长序列用户。
- **落地约束** · 两阶段需要额外读取或维护历史索引。动态热点和候选表征变化会带来更新成本，粗筛错误也会传到精排。

[SIM 原论文](https://arxiv.org/abs/2006.05639)

<a id="commerce-case-mobius"></a>

### 搜索广告召回怎样结合相关性和点击信号

[百度 · 百度凤巢 MOBIUS 搜索广告召回](team-map.md#commerce-baidu-mobius)

百度搜索广告采用逐层筛选。MOBIUS 讨论在候选匹配阶段引入点击信号，以改善只按语义相关性产生的候选集。

- **方案** · 论文用主动学习缓解匹配层点击历史不足，并用近似近邻搜索提高广告候选检索效率。候选进入后续相关性和业务排序。
- **评价** · 对照候选覆盖、语义相关性、点击率、CPM 和 ROI。按查询流量档位观察相关性护栏及近似检索延迟。
- **落地约束** · 召回层受计算和响应时限限制。点击数据来自历史展示，存在选择偏差，收益指标需与相关性约束一起评估。

[MOBIUS 原论文](https://arxiv.org/abs/2409.03449)

<a id="tencent-lfm-cross-surface"></a>

### 腾讯广告怎样跨场景迁移预训练表征

[腾讯 · LFM4Ads 广告基础模型](team-map.md#tencent-lfm4ads)

朋友圈、视频号和其他广告场景需要复用大规模预训练中的知识，同时保持独立的线上排序服务。

- **方案** · 从上游模型提取用户、广告和二者的交互表征。下游按场景选择将表征作为特征、组件或模型初始化的一部分，减少排序服务对上游实时推理的依赖。
- **评价** · 最新版报告称自 2024 年第四季度部署以来已支持十余次生产上线，报告的平台整体 GMV 提升为 2.45%。同时提供在 KuaiRand-1K 上的离线实验。
- **落地约束** · 共享预训练信号需应对场景目标差异、表征更新与过期。公开 GMV 为论文所述上线汇总，离线数据验证与单场景因果增益需分开解读。

[LFM4Ads 最新论文及部署摘要](https://arxiv.org/abs/2508.14948) · [LFM4Ads 方法与评测设置](https://arxiv.org/html/2508.14948)

<a id="cn-case-esmm-joint"></a>

### 让低频转化学习覆盖整个曝光空间

[阿里巴巴 · ESMM 点击后转化率建模](team-map.md#commerce-ali-esmm)

购物广告的转化标签只在点击后观察到，曝光集与点击集在兴趣和排序位置上有分布差异。

- **方案** · ESMM 共享表征，同时拟合点击概率和点击后转化的联合概率，后者由点击概率与条件转化概率相乘得到。
- **评价** · 论文用工业数据比较 CTR 与条件 CVR 效果。可核对条件 CVR、联合事件和预测校准三张切片。
- **落地约束** · 曝光之外的反事实仍不可直接观测。延迟成交和跨场景漏记会影响条件概率的解释。

[ESMM 论文](https://arxiv.org/abs/1804.07931)

<a id="cn-case-cold-preranking"></a>

### 展示广告粗排怎样做实时训练与服务

[阿里巴巴 · 展示广告 COLD 粗排](team-map.md#scale-alibaba-cold)

粗排要在更大候选集上决策，模型既要保留商业目标也要服从时延和算力边界。

- **方案** · COLD 从供粗排使用的特征组与特征交互入手，使用可在线训练和更新的服务，支持随数据变化快速迭代。
- **评价** · 论文比较系统上线方案和广告表现。建议固定候选集，评估精排优质候选保留率、每查询计算量及端到端收益。
- **落地约束** · 更高候选查全率可能拖慢端到端链路。在线学习还要应对反馈延迟、重复消费和错误特征回滚。

[作者原文](https://arxiv.org/abs/2007.16122)

<a id="cn-case-visual-ad-position-debias"></a>

### 图搜广告如何减少素材编码的曝光偏差

[阿里巴巴 · 图搜广告视觉编码去偏](team-map.md#scale-alibaba-visual-ctr)

图搜广告依赖素材视觉特征，泛用编码器看不出细部，历史展示产生的反馈也会偏向已有排序策略。

- **方案** · 作者结合 CTR 视觉编码和去偏学习，用广告任务监督训练表征，再按工业服务约束部署特征。
- **评价** · 原文用真实广告日志检验视觉编码。建议分位置、广告新旧与素材质量看校准、AUC 与冷启动 CTR。
- **落地约束** · 位置、高质量素材和广告出价互相关联，校正曝光后还需检查其他可能混淆因素。

[作者原文](https://arxiv.org/abs/2205.04168)

<a id="scale-amazon-ads-streaming"></a>

### 站内广告如何同时使用离线商品向量和实时趋势

[Amazon · Amazon Ads](team-map.md#scale-amazon-ads-tech)

Amazon Ads 希望保持相对稳定的商品语义表示，同时赶上随时间变化的购物兴趣。

- **方案** · 对热商品保留本地缓存、长尾使用远程缓存，使用 Kinesis 处理实时行为。用队列优先保障近实时特征发布。
- **评价** · 公开材料说明在多市场的部署规模，并把 P99 毫秒级读取作为系统约束。可自行验证特征延迟和缓存命中。
- **落地约束** · 高峰突发会放大热点。不同时间窗口的趋势特征需要一致语义并考虑自动流量噪声。

[AWS Amazon Ads 技术案例](https://aws.amazon.com/solutions/case-studies/amazon-ads/)

<a id="scale-amazon-ads-full-funnel"></a>

### 多广告渠道怎样在共享预算下联动投放

[Amazon · Amazon Ads](team-map.md#scale-amazon-ads-tech)

Amazon Ads 的 Full-Funnel Campaigns 把品牌触达和购买转化放在同一个投放入口。

- **方案** · 共享一份预算和产品配置，组合赞助、展示和视频版位。在学习期内试不同素材与版位，并保留商家审阅。
- **评价** · AWS 客户案例称 beta 中相对同品牌独立配置的活动，长期 ROAS 高 67%，品牌新客购买成本低 29%。
- **落地约束** · 是供应商披露的 beta 比较。长期销售有估计成分，复盘要区分新客定义、观察窗和增量验证。

[AWS Full-Funnel Campaigns 案例](https://aws.amazon.com/solutions/case-studies/amazon-ads-bedrock/)

<a id="scale-linkedin-ads-calibration"></a>

### 深度广告 CTR 预估如何处理展示导致的概率偏差

[LinkedIn · LinkedIn Ads CTR](team-map.md#scale-linkedin-ads-tech)

LinkedIn 记录了把浅层方案迁移到深层 CTR 预估后出现的过预测问题。

- **方案** · 将位置等适合快速校准的信号放在浅塔，深塔学习复杂交互。逐步放量采集新模型决策生成的曝光数据来更新校准。
- **评价** · 原文报告迁移早期的过预测与逐步修正过程。重复试验应按设备、版位和新旧分布分别计算预测实际比。
- **落地约束** · 旧策略的日志无法完整描述新策略的曝光分布。校准上线前应在小流量按统一观察窗复核并准备回退。

[LinkedIn Ads CTR 校准文章](https://www.linkedin.com/blog/engineering/machine-learning/challenges-and-practical-lessons-from-building-a-deep-learning-b)

<a id="scale-google-attribution-sets"></a>

### 点击与转化无法逐条配对时怎么训练预测模型

[Google · Google Research 广告隐私建模](team-map.md#scale-google-ad-privacy)

在隐私约束下，模型只看到某次转化的候选点击集合。

- **方案** · 按候选归因集合及先验构建总体损失估计量，以此训练转化预测，并分析先验估错对学习的影响。
- **评价** · 论文在公开实验设定比较启发式归因，特别考察候选集合变大或相互重叠时的误差。
- **落地约束** · 效果依赖集合生成机制与先验的信息量。统计训练结果不直接提供某个用户的归因结论。

[Google Learning from Attribution Sets](https://research.google/pubs/learning-from-attribution-sets/)

<a id="scale-google-ad-dp"></a>

### 广告点击样本稀疏时怎样评估差分隐私训练

[Google · Google Research 广告隐私建模](team-map.md#scale-google-ad-privacy)

Google Research 把 DP-SGD 应用于 CTR、CVR 与转化次数等不同广告目标。

- **方案** · 按隐私训练流程裁剪样本梯度、加入噪声并计算隐私预算，在同一任务上考察预测效用下降。
- **评价** · 论文在广告数据集比较隐私与效用的权衡。复盘要分开列目标、采样率、隐私预算和指标。
- **落地约束** · 广告标签不平衡，强裁剪和噪声可能集中影响低频人群与特征。对结算或投放需独立做可用性验证。

[Google Private Ad Modeling with DP-SGD](https://research.google/pubs/private-ad-modeling-with-dp-sgd/)

<a id="direction-recsys"></a>

## 推荐

<a id="commerce-case-jd-ranking"></a>

### 电商推荐如何同时训练多个排序目标

[京东 · 京东电商推荐多目标排序](team-map.md#commerce-jd-ranking)

京东论文展示了将多方面用户行为纳入电商推荐多目标排序的框架。适合复盘目标之间怎样共享信息。

- **方案** · 将多方面历史行为编码为可交互的表示，用 Transformer 建模行为与候选的联系，并在共享网络上学习多个任务。
- **评价** · 对每个目标单独列出离线 AUC、校准和线上变化。以简化基线重测共享模块收益，并观察某个目标改善时另一个目标是否下降。
- **落地约束** · 点击和购买的标签到达时间不同，共享特征也可能造成目标冲突。长序列的在线读取和推理开销需要分别检查。

[Deep Multifaceted Transformers 出版记录](https://doi.org/10.1145/3340531.3412697) · [作者论文列表](https://guyulongcs.github.io/publications/)

<a id="commerce-case-mtgr"></a>

### 外卖首页从深度排序转到生成式推荐

[美团 · 美团外卖 MTGR 生成式推荐](team-map.md#commerce-mei-mtgr)

美团将更强的行为序列建模引入外卖首页排序，公开记录了模型扩展和线上资源之间的取舍。

- **方案** · 在 HSTU 思路上改造生成式排序，按交易相关目标训练。工程侧分别优化训练与在线推理，再在外卖核心入口分阶段放量。
- **评价** · 美团技术团队报告在其外卖首页、相对该文基准模型的结果中，离线 CTCVR GAUC 增加 2.88 个百分点，线上首页列表订单量增加 1.22%。
- **落地约束** · 模型前向 FLOPs 与线上实际资源不是同一指标。评估部署成本时应分别记录候选规模、硬件利用率、缓存和端到端时延。

[美团官方落地、指标与基线说明](https://tech.meituan.com/2025/05/19/Meituan-Generative-Recommendation.html) · [CIKM 论文](https://arxiv.org/abs/2505.18654)

<a id="douyin-long-sequence-cost"></a>

### 抖音推荐怎样让万级行为历史进入排序

[字节跳动 · 抖音万级行为序列建模（10K）](team-map.md#bytedance-douyin-sequence)

为短视频完播预测扩展行为序列，避免训练和在线计算成本都随历史长度增长。

- **方案** · 训练阶段随机采样序列长度并保留相应的最近行为，按批控制总 Token 数。推理读取 10K 长度，使用针对候选的注意力将历史压缩成排序模型可用的表征。
- **评价** · 论文以固定 2K Token 为基准。10K 推理方案的离线完播 AUC 提升为 +0.23%，约获得完整 10K 训练增益的八成，训练计算约为后者的三分之一。线上实验报告完播 AUC 提升 +0.17%。
- **落地约束** · 保留近邻行为有利于捕获时效性，但可能降低对久远兴趣的覆盖。做消融时同时记录离线完播 AUC、线上延时、历史覆盖率和训练成本。

[抖音长序列技术报告 §4.3–§4.5](https://arxiv.org/html/2511.06077)

<a id="tencent-ple-task-conflict"></a>

### 腾讯内容推荐中怎样缓解观看次数和时长的目标冲突

[腾讯 · 腾讯 PCG 多任务推荐 PLE](team-map.md#tencent-pcg-ple)

在一套排序模型里同时优化多个目标时，针对某个任务的改进可能损害其他任务表现。

- **方案** · 将任务专用专家和共享专家分层，各任务通过门控分配信息，逐层学习任务之间如何共享特征。离线分别比较任务强负相关、一般相关及不同任务数量的组合。
- **评价** · ACM RecSys 2020 议程披露，相对于当时先进多任务模型，腾讯内容推荐线上观看次数增加 2.23%，观看时长增加 1.84%。论文也使用约 10 亿样本的数据做离线对比。
- **落地约束** · 分层专家与门控增加模型复杂度。判断是否采用时分别复核每个任务、长尾用户和推理成本，避免由聚合指标掩盖局部退化。

[ACM RecSys 2020 PLE 技术与上线结果](https://recsys.acm.org/recsys20/session-4/) · [原始 PLE 论文](https://doi.org/10.1145/3383313.3412236)

<a id="kuaishou-kuaiformer-retrieval"></a>

### 快手短视频用下一步行为预测做多兴趣召回

[快手 · KuaiFormer 多兴趣召回](team-map.md#kuaishou-kuaiformer)

需要从海量视频候选中挑出一小批供精排使用，同时兼顾用户最近和长期的多种兴趣。

- **方案** · 用 Transformer 学习用户行为序列并预测下一步动作，得到多个兴趣向量，从索引中并行召回不同兴趣下的候选。线上链路还需要维护兴趣信号的实时性。
- **评价** · 技术报告公开了离线召回对比和线上落地评估。论文记录该模型自 2024 年 5 月用于快手短视频推荐，并报告平均每日使用时长提高。阅读时同时看召回表现和在线结果。
- **落地约束** · 增加兴趣向量数量可覆盖更多候选，也会放大多路检索、排序和去重开销。关注各兴趣分支的新增命中量及端到端耗时。

[KuaiFormer 论文中的工业部署与评测](https://arxiv.org/html/2411.10057v1)

<a id="rednote-onemodel-streams"></a>

### 小红书如何在一个排序模型中处理内容、广告和商家服务

[小红书 · OneModel 多场景统一精排](team-map.md#rednote-onemodel)

用户在内容推荐、广告和商家服务中产生的交互可以相互补充，三个场景的优化目标和服务时延要求各不相同。

- **方案** · 在共享模型中编码多个场景的行为序列，保留分场景目标并在训练早期隔离梯度。在线通过预取用户特征和复用用户侧计算控制开销。
- **评价** · 公开报告使用随机分流的线上 A/B 与离线 AUC 对比。在商家推荐场景，曝光 PV 下降 0.9513%，DGMV 提升 1.1867%。论文另外报告点击 AUC 较在线基线提升 +0.3%。
- **落地约束** · 共享模型的场景损失可能发生梯度干扰。曝光减少时须结合订单、成交额和分场景转化率理解结果，避免把单一指标当成跨场景结论。

[OneModel 技术报告与线上 A/B 表格](https://arxiv.org/html/2608.18606v1)

<a id="cn-case-mind-multi-interest"></a>

### 用多个向量呈现一个人的不同购物兴趣

[阿里巴巴 · 天猫 MIND 多兴趣召回](team-map.md#commerce-ali-mind)

单一用户向量容易把搜家电、买童装等独立兴趣混在一起，召回的候选覆盖不足。

- **方案** · MIND 从用户行为序列动态路由出若干兴趣向量。训练用商品目标选相关兴趣，在线分别进行向量检索后合并候选。
- **评价** · 论文以淘宝数据和线上实验比较点击表现。新增兴趣向量时可额外看候选重复率和每个兴趣的覆盖。
- **落地约束** · 向量数量会线性扩大查询和合并成本，需要给冷用户留出热榜、类目或其他轻量路由。

[MIND 论文](https://arxiv.org/abs/1904.08030)

<a id="cn-case-bst-attention"></a>

### 商品排序怎么用注意力读用户行为序列

[阿里巴巴 · 阿里电商推荐 BST 序列排序](team-map.md#commerce-ali-bst)

淘宝推荐把近期行为当成精排输入，需要找出与候选商品最相关的交互。

- **方案** · BST 将历史和候选商品嵌入组成序列，引入位置或时间特征，再接 Transformer 和点击预测网络。
- **评价** · 原论文比较离线指标与线上点击。复测可固定候选集比较序列长度、候选参与注意力与传统池化。
- **落地约束** · 排序阶段每个候选都要参与计算。序列越长、候选越多，实时延迟和显存占用越明显。

[BST 论文](https://arxiv.org/abs/1905.06874)

<a id="cn-case-meituan-search-recommendation-transfer"></a>

### 搜索和推荐共用交互数据时怎样降低场景干扰

[美团 · 美团 UDITSR 搜索推荐联合建模](team-map.md#commerce-mei-uditsr)

用户在明确查询和被动浏览下体现不同意图，完全独立的模型会损失互补信息。

- **方案** · 美团 KDD 文章介绍 UDITSR，通过搜索与推荐两个场景间的联合建模，挖掘交互数据的可迁移信号。
- **评价** · 原文覆盖两类任务。建议额外分开记录各域指标，再加仅使用单域数据和联合训练的对照。
- **落地约束** · 两域标签与反馈回路不同。统一特征体系时要避免使用在线服务时尚未知的跨域行为。

[美团 KDD 2024 技术解读](https://tech.meituan.com/2024/07/26/KDD-2024.html) · [UDITSR 论文](https://arxiv.org/abs/2407.00912)

<a id="cn-case-meituan-foundation-recommendation"></a>

### 外卖推荐怎样共享基础表征给多个场景

[美团 · 美团外卖 MTFM 推荐基座](team-map.md#commerce-mei-mtfm)

多场景推荐需要利用订单、曝光等共用信号，也要保留首页、频道等场景的不同目标。

- **方案** · 美团公开 MTFM 推荐基座。工程接入时可把基础表征、具体任务头与线上模型部署拆成三层核验。
- **评价** · 建议按场景与人群分别记录离线排序、线上订单及高峰延迟，并保留各场景独立模型作对照。
- **落地约束** · 联合训练可能让主流量压过低流量场景。迁移后的校准与版本回滚需要场景级约束。

[美团 MTFM 落地实践](https://tech.meituan.com/2026/09/22/Meituan-Foundation-Model-for-Recommendation.html) · [MTFM 论文](https://arxiv.org/abs/2602.11235)

<a id="cn-case-note-semantic-id"></a>

### 用大模型文本表示召回小红书相似笔记

[小红书 · NoteLLM 笔记召回](team-map.md#rednote-notellm)

相似笔记召回需要文本语义向量能够识别内容主题与使用场景，普通词面匹配容易漏掉同类笔记。

- **方案** · NoteLLM 研究用对比学习适配笔记向量，通过笔记文本和关联笔记训练表示，结合辅助任务增强内容表征。
- **评价** · 原论文在笔记召回数据和线上场景测试。对照时可加关键词检索、常规模型 embedding 和去除辅助任务三档。
- **落地约束** · 口语、图片内文字和笔记图文不一致都会影响表征。大模型表征编码成本需要和离线批量更新共同估算。

[ACM Web Conference NoteLLM 论文](https://doi.org/10.1145/3589335.3648314) · [NoteLLM 作者与技术原文](https://arxiv.org/html/2403.01744)

<a id="cn-case-onerec-session"></a>

### 短视频推荐为什么用生成式模型合并多个阶段

[快手 · OneRec 生成式推荐](team-map.md#kuaishou-onerec)

多阶段推荐链路计算和维护成本高。OneRec 探索以生成式目标统一召回与排序。

- **方案** · 离线将视频映射到可学习的语义标识，编码用户历史，再生成个性化视频标识序列并用偏好信号优化。
- **评价** · 论文给出作者的工业实验。建议同时看推荐分发的用户时长、候选覆盖、生成失败和实际算力消耗。
- **落地约束** · 视频语义标识目录需要支持高频物料变更。生成解码策略会影响去重和多样性。

[快手 OneRec 技术报告](https://arxiv.org/abs/2506.13695) · [OpenOneRec 官方开源项目](https://github.com/Kuaishou-OneRec/OpenOneRec)

<a id="cn-case-recflow-phase-data"></a>

### 用推荐全链路候选观察召回与曝光差异

[快手 · RecFlow 推荐全链路数据](team-map.md#kuaishou-recflow)

只拿曝光数据做离线训练，会漏掉被召回和排序阶段淘汰的候选。

- **方案** · RecFlow 研究发布推荐链路数据，帮助按多个候选阶段拆解曝光偏差，检验辅助样本的作用。
- **评价** · 论文提供基线结果。建议记录每阶段保留率，并在共同曝光集评估排序，在不同来源集看候选覆盖。
- **落地约束** · 不同阶段数据有各自产生规则。对未曝光候选不能直接当作用户不喜欢的强负例。

[RecFlow 原论文](https://arxiv.org/abs/2410.20868)

<a id="cn-case-oneloc-location"></a>

### 本地生活推荐如何接入位置和兴趣

[快手 · OneLoc 本地生活推荐](team-map.md#kuaishou-oneloc)

短视频和消费服务的地理范围不同。距离、城市供给和实时可售状态都会改变本地内容有效性。

- **方案** · OneLoc 公开论文给出本地生活建模方法。复盘时可将地理候选约束、用户历史表示和后续排序目标分开。
- **评价** · 建议按城市和地理半径比较地点召回、多样性、有效消费行为与城市供给覆盖。
- **落地约束** · GPS 可能不精确，浏览与购买发生在不同地理范围。小城市样本不能简单用大城市权重做全量推断。

[OneLoc 原论文](https://arxiv.org/abs/2508.14646)

<a id="cn-case-rankmixer-hardware"></a>

### 工业精排扩大容量后怎样保住算力效率

[字节跳动 · RankMixer 工业精排](team-map.md#bytedance-rankmixer)

推荐精排的输入含许多结构化特征，需要让大模型式扩展在业务吞吐约束下可用。

- **方案** · RankMixer 将异构特征组织成 token，用适合硬件执行的交互与混合操作提高计算利用率。
- **评价** · 原文报告 10 亿稠密参数版本的线上全量结果。作者报告保持服务成本时，总应用使用时长提升 1.08%。复测可分开看候选吞吐与尾延迟。
- **落地约束** · 参数量增长不一定代表有效吞吐降低同等幅度。要固定硬件、批大小和实际特征宽度。

[RankMixer 原论文](https://arxiv.org/abs/2507.15551)

<a id="cn-case-lemur-multimodal-retrieval"></a>

### 如何把视频内容表征接入推荐链路

[字节跳动 · LEMUR 多模态推荐](team-map.md#bytedance-lemur)

用户交互稀疏时，短视频内容语义能辅助冷启动，但多模态表征训练和在线召回需要协调。

- **方案** · LEMUR 的公开作者稿讨论短视频推荐如何接入多模态建模。工程上可将编码、向量索引和后续排序作为独立阶段测量。
- **评价** · 建议设热门和新物料切片，比较行为特征、内容特征及二者融合的召回效果、冷启动覆盖和成本。
- **落地约束** · 多模态模型可能学到素材模板与流量之间的偶然相关。内容适配评测要按时间并控制视频重复。

[LEMUR 原论文](https://arxiv.org/abs/2511.10962)

<a id="cn-case-wechat-related-content"></a>

### 文章的实时相关推荐怎样用当前阅读内容

[腾讯 · 微信看一看实时相关推荐](team-map.md#scale-tencent-wechat-related)

与只靠长期兴趣的首页推荐不同，文章阅读后的推荐需要理解当前文章与即时意图。

- **方案** · 微信工程文章介绍实时相关推荐。候选可通过内容理解和相关召回得到，再结合阅读反馈排序并定期更新。
- **评价** · 建议按主题、发布时间以及低反馈文章分桶，观察相关文章点击、覆盖与首屏加载，并人工查重复与无关素材。
- **落地约束** · 短期行为有噪声，单次误点不应永久改写长期画像。图文质量、重复内容及标题党需要独立监控。

[作者原文](https://developer.cloud.tencent.com/article/1810879)

<a id="cn-case-autofis-appstore"></a>

### 华为应用市场如何让模型自动筛选特征交叉

[华为 · AutoFIS 特征交互选择](team-map.md#scale-huawei-autofis)

所有离散特征两两交互会扩大模型和计算成本，低价值交互也会引入噪声。

- **方案** · AutoFIS 先学习各交叉项的门控并进行稀疏选择，再用选出的交互重新训练预测网络。
- **评价** · 原论文在华为应用市场报告与 DeepFM 的 10 天线上 A/B。建议补看新增交叉数量、训练时长、服务吞吐和分人群校准。
- **落地约束** · 进场特征可能随市场和应用变化而漂移，选中特征需要按版本治理。线上 A/B 对照只代表该业务流量。

[作者原文](https://arxiv.org/abs/2003.11235)

<a id="scale-linkedin-follow-rec"></a>

### LinkedIn 怎样从职业摘要找到值得关注的创作者

[LinkedIn · LinkedIn Follows 推荐](team-map.md#scale-linkedin-follows)

关注推荐从专业档案抽取成员和创作者表征，以补足显式兴趣和互动数据。

- **方案** · 将半结构化档案转成叙述式提示，用 LLM 生成表征。用 FAISS 找候选，再将高维表征经监督投影送入排序模型。
- **评价** · 原文交代召回索引选择和各阶段推理设计。复盘可按有无历史互动比较候选覆盖、关注率与延迟。
- **落地约束** · 用户档案缺失和过时会造成误配。对照要固定可推荐创作者集合及近邻索引精度。

[LinkedIn Follows 语义召回](https://www.linkedin.com/blog/engineering/ai/rebuilding-linkedins-follows-recommendations-with-llm-based-semantic-retrieval-and-ranking)

<a id="scale-netflix-foundation-scale"></a>

### Netflix 如何用长互动序列训练共享推荐模型

[Netflix · Netflix 推荐基础模型](team-map.md#scale-netflix-rec)

推荐基础模型用来自多场景的互动，比只用于单一入口的短窗口包含更多用户行为。

- **方案** · 将播放、浏览等互动组织为序列，学习可供多个推荐任务使用的用户与条目表示，支持用任务数据微调。
- **评价** · 源文展示扩大参数和数据量时的相对效果趋势，并介绍直接预测、嵌入和微调的使用方式。
- **落地约束** · 历史曝光是被已有推荐系统塑造的。训练要辨别未曝光条目与曝光后不喜欢的条目。

[Netflix 推荐基础模型](https://netflixtechblog.com/foundation-model-for-personalized-recommendation-1a0bd8e02d39)

<a id="scale-netflix-genrec-catalog"></a>

### LLM 推荐怎样约束输出为真实片库条目

[Netflix · Netflix GenRec](team-map.md#scale-netflix-genrec)

Netflix 的 GenRec 公开讨论通用大模型推荐时的片库外输出、热度倾向及个性化不足。

- **方案** · 将真实片库与用户偏好引入生成流程，在适合的任务上比较生成与传统排序，校验输出条目是否在可用候选集合。
- **评价** · 工程文章的实验按推荐设置讨论基线和效果。复盘可单列片库外率、覆盖率及用户维度的准确性。
- **落地约束** · 版权、地区和内容上下架会改变候选空间。回放应锁定请求当时的片库快照。

[Netflix GenRec 工程文章](https://netflixtechblog.com/genrec-towards-llm-native-recommendation-at-netflix-f20be6f643e3)

<a id="scale-pinterest-pinsage"></a>

### 在十亿级图上构建 Pin 推荐召回

[Pinterest · PinSage](team-map.md#scale-pinterest-pinsage-tech)

把用户收藏形成的图结构用于发现内容关系，并为线上召回复用图嵌入。

- **方案** · 随机游走提取局部邻域并为邻居重要性加权，在抽样邻域上训练图卷积网络，再批量计算条目向量。
- **评价** · 作者用离线推荐、人类评估和线上实验比较，公开论文说明规模条件与基线设计。
- **落地约束** · 热门节点容易支配随机游走。实际验收应拆开看冷门内容与成熟内容，同时记录向量刷新频率。

[PinSage 原论文](https://arxiv.org/abs/1806.01973)

<a id="scale-pinterest-pinnerformer"></a>

### 用未来一段时间的行为训练用户表征

[Pinterest · PinnerFormer](team-map.md#scale-pinterest-pinnerformer-tech)

PinnerFormer 用最近的 Pin 互动序列学习服务于多个未来动作的用户表示。

- **方案** · 对交互历史做 Transformer 编码，训练目标预测一段未来窗口中的多项互动，而不是只预测紧接的一次。
- **评价** · 公开论文对比不同训练目标，并报告离线与线上指标。保存日级表征时需检查表征更新间隔对短期兴趣的影响。
- **落地约束** · 时间窗口越长，反馈结算越慢，也容易给高活动用户更大权重。训练集与测试集要按时间隔离。

[PinnerFormer 原论文](https://arxiv.org/abs/2205.04507)

<a id="scale-pinterest-transact"></a>

### 实时推荐排序如何接入刚发生的行为

[Pinterest · TransAct](team-map.md#scale-pinterest-transact-tech)

TransAct 将会话内的新用户动作接入 Pinterest 首页排序。

- **方案** · 从最近行为序列预测会驱动排序的特征，与离线用户表征及其他排序特征结合。
- **评价** · 原论文区分离线排序指标和线上实验，并比较序列长度、动作和模型结构。
- **落地约束** · 交互动作突发且噪声不同。记录事件到排序特征的延迟，监控近实时数据不可用时的回退。

[Pinterest TransAct 原论文](https://arxiv.org/abs/2306.00248)

<a id="direction-rag"></a>

## RAG 与知识库

<a id="case-graph-rag-global"></a>

### 企业知识库怎么回答需要读完整个语料的问题

[Microsoft · GraphRAG](team-map.md#microsoft-graphrag)

GraphRAG 研究把传统检索擅长的局部事实问答，扩展到需要跨文档归纳主题的全局问题。

- **方案** · 先抽取实体和关系并划分社区，为每个社区生成摘要。查询时从社区摘要分别形成中间答案，再对中间答案做归并和汇总。
- **评价** · 原论文把 GraphRAG 与朴素向量检索基线在全局问题上比较，报告答案覆盖度与多样性的相对表现。实测时可以用同一批局部问题和全局问题分别评价。
- **落地约束** · 索引需要模型调用，增加更新成本。实体抽取容易合并同名对象，摘要会压缩细节。复盘时记录索引和查询开销，逐条回查答案引证。

[原论文与实验设置](https://www.microsoft.com/en-us/research/publication/from-local-to-global-a-graph-rag-approach-to-query-focused-summarization/) · [研究团队工程介绍](https://www.microsoft.com/en-us/research/blog/graphrag-new-tool-for-complex-data-discovery-now-on-github/)

<a id="cn-case-openspg-kag-logic"></a>

### 结构化业务知识怎样和生成式问答结合

[蚂蚁集团 · OpenSPG 与 KAG 知识增强](team-map.md#commerce-ant-openspg)

金融或企业流程问答要遵守生效时间、分支规则和权限，纯相似度检索难覆盖多跳关系。

- **方案** · OpenSPG KAG 结合结构化知识表示、候选证据检索及逻辑推理，再用语言模型把结论组织成可读答案。
- **评价** · 建议用单跳、时效、多跳与无答案问题各设评测，比较普通向量检索和结构化混合方案的正确率及路径可核验度。
- **落地约束** · 图谱实体命名不统一、业务流程变更、模型错误抽取都会引入误差。索引版本与证据时间需要随答案返回。

[OpenSPG 官方仓库](https://github.com/OpenSPG/openspg) · [KAG 官方仓库](https://github.com/OpenSPG/KAG)

<a id="scale-anthropic-context-retrieval"></a>

### 切块丢上下文时怎样让 RAG 找对文档

[Anthropic · Contextual Retrieval](team-map.md#scale-anthropic-contextual)

Anthropic 用片段解释补上被切走的背景，再对检索组合做消融。

- **方案** · 对每个片段生成它在原文中的简短上下文，将其一起写入 BM25 和向量索引，召回后再重排。
- **评价** · 原文 top-20 片段的检索失败率由 5.7% 降至 1.9%，对应上下文化加双路检索和重排的组合。指标只衡量召回。
- **落地约束** · 片段上下文生成主要增加索引阶段消耗，重排增加查询耗时。文档更新需重新生成受影响的片段。

[Anthropic Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)

<a id="direction-agents"></a>

## 智能体与客服

<a id="netease-melo-tool-recovery"></a>

### 网易云音乐如何给音乐推荐智能体增加故障恢复

[网易 · 网易云音乐 Melo](team-map.md#netease-melo)

音乐推荐的用户请求可能含有歧义实体、模糊偏好或多个相互冲突的要求，工具链失败会影响整份歌单。

- **方案** · 用状态图组织搜索、目录查询、偏好和候选筛选。检索或工具失败时，把具体失败原因交还规划步骤，放宽或调整约束后重试。
- **评价** · 公开一轮约一个月的随机线上 A/B。新增 Muse Mix 的实验组，相对原有歌单入口组合，主要歌单留存指标提升超过 2 个百分点，核心互动指标提升超过 1 分钟。口径汇总多个歌单入口。
- **落地约束** · 多步骤检索和重试会增加时延。应区分工具错误恢复、歌曲实体识别和总耗时，分别记录重试触发次数及收敛情况。

[Melo 技术报告的线上试验和故障恢复消融](https://arxiv.org/html/2607.23718v1)

<a id="didi-profillm-reward-validation"></a>

### 滴滴如何用下游实验验证用户画像对派单的价值

[滴滴 · ProfiLLM 出行画像](team-map.md#didi-profillm)

把难以直接用于派单的出行轨迹归纳成候选画像，并用可观测的调度目标验证画像质量。

- **方案** · 生成多个候选画像后，以轻量下游代理估计调度价值，根据评价迭代画像，并构造偏好对用于模型学习。
- **评价** · 项目报告将模拟与生产数据分开发布。14 天交叉时段线上 A/B 报告 GMV +0.47%、完成率 +0.33%。模拟 GMV 的变化另按实验城市报告。
- **落地约束** · 同一城市的供需与时段会相互影响。交叉时段实验需要匹配时段，线上结果只能对应实验所覆盖的分流方式和城市。

[滴滴与港科大（广州）项目页及实验结果](https://profillm.github.io/)

<a id="case-kimi-parallel-research"></a>

### Kimi K2.5 的并行研究任务调度

[月之暗面 · Kimi K2.5](team-map.md#moonshot-kimi-k25)

报告用多源研究任务检验并行智能体是否能在保持完成度的同时缩短任务关键路径。

- **方案** · 主智能体动态拆分可独立完成的子任务，给各工作单元分配上下文，再合并结果供主智能体验证。
- **评价** · 技术报告同时给出关键步骤、任务表现和实测时间。在 WideSearch 达到目标表现的特定对照中，报告称所需时间约为单智能体的 1/3 至 1/4.5。
- **落地约束** · 结论依赖可并行任务比例、工具限流和延迟。评估时固定任务、工具和预算，并记录总调用量及返工。

[Kimi K2.5 技术报告](https://arxiv.org/html/2602.02276) · [官方模型与发布说明](https://github.com/MoonshotAI/Kimi-K2.5)

<a id="case-evergent-connect"></a>

### 订阅客服如何接入账单、订单与人工坐席

[Amazon · Amazon Connect Customer](team-map.md#aws-amazon-connect)

Evergent 把订阅生命周期数据接入联络中心，在客服工作流中展示订单、付款和历史互动。

- **方案** · Amazon Connect 统一受理。系统从订阅记录取上下文，由 Lex 识别意图，再由 Bedrock 生成与问题相关的回复。AWS 的参考架构另展示了携带上下文的人工接管流程。
- **评价** · 供应商客户案例援引 Evergent 的结果，平均处理时长约降 40%，解决时长最高降 50%。两个指标分别衡量一次受理工作量和完整问题解决周期。
- **落地约束** · 数字覆盖工作台合并和引入生成式能力的整体改造。公开材料未给出独立的模型对照组。实际设计还要校验订阅者身份、账单权限与人工接管条件。

[Evergent 客户案例](https://aws.amazon.com/solutions/case-studies/evergent-case-study/) · [联络中心参考架构](https://docs.aws.amazon.com/solutions/ai-enhanced-amazon-connect-customer-experience/)

<a id="cn-case-xiyan-candidates"></a>

### 企业语义表多时如何提高 SQL 生成覆盖

[阿里巴巴 · 阿里析言 XiYan-SQL](team-map.md#commerce-ali-xiyan)

企业数据里同义字段多，业务问法和真实表结构之间经常隔着一层。

- **方案** · XiYan-SQL 构建多生成器候选集合，结合表结构表征、执行反馈与候选选择得到最终 SQL。
- **评价** · 项目在多套 Text-to-SQL 数据集报告执行准确率。实际部署可按多表连接、聚合和歧义口径分别评测。
- **落地约束** · 执行成功不等于指标定义正确。将候选限定在只读评测环境并为高风险歧义保留人工复核。

[开源实现](https://github.com/XGenerationLab/XiYan-SQL) · [XiYan-SQL 论文](https://arxiv.org/abs/2411.08599)

<a id="cn-case-longcat-research"></a>

### 深度搜索智能体怎样拆分检索与写报告的预算

[美团 · LongCat-DeepResearch 深度搜索](team-map.md#commerce-mei-deepresearch)

LongCat-DeepResearch 面向需要多步搜索与证据归纳的问题，工具执行、上下文与答案组织共同决定效果。

- **方案** · 项目提供对搜索和推理链路的公开实现或模型说明。将检索调用记录、证据段落和最终回答联存，再按任务配置预算。
- **评价** · 建议比较命中证据条数、引用有效率、回答正确率，以及成功任务平均搜索次数。
- **落地约束** · 实时网页会变化，站点可访问性不同。复测时冻结网页快照或者记录请求日期。

[LongCat-DeepResearch 项目站](https://meituan-longcat.github.io/LongCat-DeepResearch/) · [LongCat-DeepResearch 技术报告](https://arxiv.org/abs/2609.36071)

<a id="cn-case-alime-service-intent"></a>

### 电商自助服务怎样把咨询和动作路由到一起

[阿里巴巴 · AliMe 电商客服](team-map.md#scale-alibaba-alime)

AliMe 助手处理购物流程中的信息查询、产品建议和操作意图，线上流量需要自动分配到合适的模块。

- **方案** · 项目将领域识别、意图分类、检索问答和对话组合，按不同需求调到知识问答或具体服务。
- **评价** · 论文介绍实际业务部署。建议同时监控意图准确率、自动解决率、重复咨询率及转人工等待时长。
- **落地约束** · 用户的一句话可涉及多个订单、商品和诉求，权限和账户上下文需单独确认。规则与知识变更需要回归。

[作者原文](https://arxiv.org/abs/1801.05032)

<a id="cn-case-ant-prophet-service-journey"></a>

### 支付宝客服怎样根据入口轨迹猜测下一问

[蚂蚁集团 · 支付宝 AntProphet 客服意图预测](team-map.md#scale-ant-antprophet)

用户进入服务之前已经做过操作和页面跳转。利用这段上下文可以把可能的问题放到问答入口前面。

- **方案** · AntProphet 建模历史行为和当前上下文，用意图预测支持提前生成服务入口。将可用行为特征与结果反馈一起写入训练样本。
- **评价** · 原文介绍支付宝线上部署。建议分新用户、近期操作和多意图会话观察 Top-K 命中、误触和实际解决率。
- **落地约束** · 支付相关页面含敏感信息，应限制上下文和日志范围。预测结果用于降低操作成本，保留用户显式选择。

[作者原文](https://www.ijcai.org/proceedings/2019/935)

<a id="cn-case-asearcher-tool-trace"></a>

### 浏览器型搜索智能体如何用多步工具调用获得证据

[蚂蚁集团 · ASearcher 搜索智能体](team-map.md#commerce-ant-asearcher)

单次搜索很难完成需要跨多个网页推理的问题。ASearcher 提供可查看的搜索工具与训练方案。

- **方案** · 把搜索、浏览和答案整理纳入可重复的轨迹，按下一步证据需要生成工具请求，记录每步已有事实和缺口。
- **评价** · 建议测试一次查询、固定流程与智能体三档，记录事实正确率、引用可追溯率、搜索轮数和请求总成本。
- **落地约束** · 网页存在重复和失效，模型可能走向无关分支。工具调用需要限制深度和超时，真实网页结果按日期留档。

[ASearcher 官方仓库](https://github.com/inclusionAI/ASearcher) · [ASearcher 论文](https://arxiv.org/abs/2508.07976)

<a id="cn-case-keeta-rsi-first-failure"></a>

### 客服 Agent 怎么只修正会话里最早的错误

[美团 · Keeta 客服模型 RSI](team-map.md#scale-mei-keeta-rsi)

一次失败可能先出在工具、规则版本或上下文框架，之后的模型答复也可能受错误状态污染。

- **方案** · Keeta 的流程从生产日志巡检、归因到最小反事实修复，只用当时可见信息替换首次错误决策，再通过在策略自蒸馏训练。
- **评价** · 工程原文提供 SFT、DPO 与在策略自蒸馏的对照。建议监测策略遵循、工具正确性、误转人工与证据不足样本。
- **落地约束** · 使用原事件时的 SOP 和权限，不把后来才获得的事实交给学生模型。工具和上游问题应进入对应的修复流程。

[作者原文](https://tech.meituan.com/2026/11/26/Agent-RSI-practice-in-meituan.html)

<a id="cn-case-wowservice-multi-agent"></a>

### 客服多场景的主子智能体如何协作

[美团 · LongCat Interaction WOWService](team-map.md#scale-mei-wowservice)

外卖售前、配送和售后遵循不同知识和权限，独立流程会增加长对话的切换成本。

- **方案** · 美团 WOWService 将客服域持续预训练、微调、偏好优化和强化学习组织成流程，再用主智能体与专用子智能体分工。
- **评价** · 工程报告记录业务评估。建议按入口、场景切换和异常订单做对照，分别测方案合规、正确转接和尾延迟。
- **落地约束** · 主智能体分类失误会影响后续动作。交接时应带上必要的对话状态、工具结果和入口限制。

[作者原文](https://tech.meituan.com/2025/11/21/LongCat-Interaction-WOWService.html)

<a id="cn-case-jd-service-intent-routing"></a>

### 把用户可能的售后意图放到咨询入口有何收益

[京东 · 京东智能客服意图预测](team-map.md#scale-jd-service-intent)

京东智能客服用意图预测帮助用户少走操作步骤，案例适合分析主动引导与正常对话之间的偏差。

- **方案** · 企业公开文章描述预测用户意图以改善自助客服体验。核对时把访问入口、当前用户业务状态、预测和最终选择按时间串联。
- **评价** · 建议测前几项意图命中、平均解决步骤、误导后用户改选及转人工。按用户首次访问和历史订单状态分组对比。
- **落地约束** · 近期订单通常提供上下文，但切换账号、代购或跨订单请求会让预测失准，需要明确用户的最终确认。

[作者原文](https://jdcorporateblog.com/jds-smart-customer-service-can-predict-consumers-intentions/)

<a id="scale-anthropic-multiagents"></a>

### 到底哪些研究任务适合拆给并行子 Agent

[Anthropic · Claude 多智能体研究系统](team-map.md#scale-anthropic-research-agent)

Anthropic 公开了 Claude Research 的多智能体协作设计和内部对照。

- **方案** · 主 Agent 列出研究计划，把相互独立的信息搜集任务交给子 Agent，再汇集各分支证据并整理答案。
- **评价** · 原文称 Opus 4 主控和 Sonnet 4 子 Agent 在内部研究评测上相对单 Opus 4 得分提升 90.2%。同时报告较高的 Token 用量。
- **落地约束** · 任务分解收益与目标能否并行有关。共享上下文很多或高度串行的任务，要额外评估沟通和等待成本。

[Anthropic 研究系统文章](https://www.anthropic.com/research/multi-agent-research-system)

<a id="scale-anthropic-harness"></a>

### 跨多个上下文窗口的 Agent 如何交接工程状态

[Anthropic · Claude Agent 工程实践](team-map.md#scale-anthropic-code)

长任务需要保存可由新会话复核的外部状态。Anthropic 给出了用于编码任务的引导与后续执行方案。

- **方案** · 初始化阶段创建进度和测试入口。后续 Agent 读进度、挑选小范围工作、验证后记录变更，便于下个上下文续接。
- **评价** · 工程文章以长时间运行的应用开发任务说明效果。接入时可增加任务成功率、回归通过率和断点恢复成功率。
- **落地约束** · 交接记录如果失真会累积错误。机器可核对的测试和版本历史应先于文本状态摘要。

[Anthropic 长时 Agent Harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

<a id="scale-airbnb-ivr"></a>

### Airbnb 电话客服如何推荐准确的帮助文章

[Airbnb · Airbnb Voice Support](team-map.md#scale-airbnb-support)

在电话语音入口把用户诉求定位到自助帮助文章，必要时接入人工。

- **方案** · 将问题识别、改写和语义召回串联，由语言模型重排帮助文章。对常见问题还可先播报经策划的意图复述。
- **评价** · 原文称向量召回最多 30 篇帮助文章，通常在 60 毫秒内完成，并采用 Precision@N 等指标。该时延只覆盖检索阶段。
- **落地约束** · 电话识别误差会级联。低置信度时应设置澄清、直接转人工或保留原始输入的路径。

[Airbnb 语音客服工程文章](https://airbnb.tech/ai-ml/listening-learning-and-helping-at-scale-how-machine-learning-transforms-airbnbs-voice-support-experience/)

<a id="scale-shopify-flow"></a>

### Shopify 怎样让自然语言生成可验证的商家工作流

[Shopify · Shopify Sidekick](team-map.md#scale-shopify-sidekick)

Sidekick 将商家的任务意图转成 Shopify Flow 自动化。

- **方案** · 从已有可运行的工作流逆向构造意图作为监督数据，改进供模型生成的 DSL，并用工具进行语法检查。
- **评价** · 工程文章在自己的 Flow 评测中报告相对原方案响应约 2.2 倍快、成本降低 68%，并检查语义正确性。
- **落地约束** · 规范通过不代表流程副作用符合意图。接入应保留可见的审批、权限和运行前预览。

[Shopify Flow 工程文章](https://shopify.engineering/fine-tuning-agent-shopify-flow)

<a id="scale-shopify-graphql"></a>

### 把高 Token 商家查询交给专门训练的 GraphQL 子 Agent

[Shopify · Shopify Sidekick](team-map.md#scale-shopify-sidekick)

Shopify 将读大量 schema、文档并生成 API 查询的子任务独立出来。

- **方案** · 主模型理解商家请求并调用专项子 Agent。小模型完成查询，按人工评分规则与回放数据继续训练和评估。
- **评价** · 工程文章针对该任务公开生产流量回放的中位响应时间，专项模型 0.87 秒，对照前沿模型 API 6.50 秒。
- **落地约束** · 端到端收益受 schema 变动、工具权限和主模型编排影响。验收需要真实执行正确性和隔离测试。

[Shopify 专项开放模型](https://shopify.engineering/open-model-task-experts)

<a id="direction-infra"></a>

## AI Infra

<a id="case-vllm-paged-attention"></a>

### vLLM 怎样管理在线生成中的 KV Cache

[vLLM 社区 · vLLM](team-map.md#global-vllm)

不同请求的输入和输出长度不一致。持续生成时，按最大长度预留连续 KV 空间会压低可并发批大小。

- **方案** · PagedAttention 把 KV Cache 按块管理，借助块表把逻辑位置映射到非连续物理块；可共享的前缀复用已有块。
- **评价** · 论文在报告指定模型和工作负载的条件下比较吞吐与延迟。服务回归时固定输入输出长度，另测首 Token 延迟和稳态生成延迟。
- **落地约束** · 排队、长尾与请求峰值要单独测。实际吞吐会随 GPU、并发、请求长度和软件版本变化。

[PagedAttention 原论文](https://arxiv.org/abs/2309.06180) · [在线基准文档](https://docs.vllm.ai/en/latest/benchmarking/cli/)

<a id="cn-case-monolith-real-time"></a>

### 推荐的实时反馈怎样更新大规模稀疏特征

[字节跳动 · Monolith 实时推荐框架](team-map.md#bytedance-monolith)

线上热门视频变化快，离线批量部署来不及学习新交互。Monolith 支持实时更新推荐模型的嵌入。

- **方案** · 在工业推荐场景使用可清退、可扩张的无哈希冲突嵌入表，并打通训练和服务的及时同步。
- **评价** · 论文报告系统设计与在线实验。建议测事件进入日志到新权重可读的时延、表增长与模型可回退性。
- **落地约束** · 训练完整性受乱序、迟到事件和特征热键影响。实时同步越频繁，带宽和故障排查成本越高。

[作者原文](https://arxiv.org/abs/2209.07663)

<a id="cn-case-cloudmatrix-ep320"></a>

### 大规模专家并行如何跨算力节点调度

[华为 · CloudMatrix-Infer 大模型推理](team-map.md#scale-huawei-cloudmatrix-infer)

大规模专家模型的路由通信、各阶段算力利用率和缓存共享会同时限制延迟。

- **方案** · CloudMatrix-Infer 把预填充、生成和缓存独立扩缩，利用统一互连支持更大规模的专家并行，结合量化和微批流水。
- **评价** · 论文在 CloudMatrix384 和指定模型上测延迟与吞吐。建议补看热点专家、集群拥塞以及高峰 KV 搬运的分位数。
- **落地约束** · 结果依赖互连拓扑、专用算子和模型配置。拆分阶段需要额外关注失败恢复与节点流量不均。

[作者原文](https://arxiv.org/abs/2506.12708)

<a id="cn-case-epd-multimodal-stages"></a>

### 多模态请求为什么要把编码、预填充和生成分别部署

[华为 · EPD-Serve 多模态推理](team-map.md#scale-huawei-epd-serve)

视觉编码、长文本 Prefill 与逐 Token Decode 的算力形态不同，共享一组实例容易因长图文请求阻塞文本请求。

- **方案** · EPD-Serve 在昇腾上解耦三个阶段，通过分布式服务通信和请求调度组织不同队列和资源配比。
- **评价** · 论文按不同模态配置及负载做对照。复测可比较首 Token P95、每模态吞吐、GPU 或 NPU 利用率和阶段间复制耗时。
- **落地约束** · 模态转换和缓存搬运带来额外队列，低并发时可能不划算。多阶段故障需要隔离和端到端超时处理。

[作者原文](https://arxiv.org/abs/2601.11590)

<a id="scale-fsdp-shards"></a>

### PyTorch FSDP 怎样切分训练态

[Meta · PyTorch FSDP](team-map.md#scale-meta-fsdp)

Meta 团队的论文介绍了 PyTorch FSDP 在大模型数据并行中的实现。

- **方案** · 把参数、梯度和优化器状态分片。前反向按需 all-gather 参数并在适当时释放，梯度使用 reduce-scatter 归并。
- **评价** · 论文比较模型规模、吞吐与 GPU 配置。迁移时可用固定全局 batch 对比 DDP 和记显存峰值。
- **落地约束** · 分片单元太细增加通信频次，太大则可能抬高峰值。保存与恢复时要明确 checkpoint 的分片格式。

[PyTorch FSDP 原论文](https://arxiv.org/abs/2304.11277)

<a id="scale-zero-memory"></a>

### ZeRO 三个阶段分别省哪部分显存

[Microsoft · DeepSpeed ZeRO](team-map.md#scale-ms-deepspeed)

Microsoft Research 将数据并行下重复保存的训练状态作为优化目标。

- **方案** · 三个阶段依次切分优化器状态、梯度与参数。这样能把节省显存的收益推到更多训练状态上。
- **评价** · 论文和工程文章以可训练模型规模、通信代价和运行速度评估。比较阶段时固定硬件、全局 batch 和精度。
- **落地约束** · 更深的分片需要更频繁通信。离线文件大小不能替代运行时峰值显存，优化器步也可能出现短时峰值。

[Microsoft Research 工程介绍](https://www.microsoft.com/en-us/research/blog/zero-deepspeed-new-system-optimizations-enable-training-models-with-over-100-billion-parameters/)

<a id="scale-megatron-dynamic-cp"></a>

### 变长样本如何避免 Context Parallel 中的长尾

[NVIDIA · Megatron Core](team-map.md#scale-nvidia-megatron)

NVIDIA 公开了 Megatron Core 的动态上下文并行调度，用于长短样本混合的训练。

- **方案** · 在组内按序列长度构建不同大小的上下文并行组，尽量让需要协作的 GPU 数与样本长度匹配。
- **评价** · 工程文章比较固定与动态配置，观察模型训练吞吐。迁移时应同时测总 tokens/s 与 rank 等待的分布。
- **落地约束** · 动态分组复杂度会提高。排查需要区分数据排列、负载不均和集合通信的耗时。

[NVIDIA 动态上下文并行文章](https://developer.nvidia.com/blog/speeding-up-variable-length-training-with-dynamic-context-parallelism-and-nvidia-megatron-core/)

<a id="scale-megatron-determinism"></a>

### 让分布式预训练的结果可重复

[NVIDIA · Megatron Core](team-map.md#scale-nvidia-megatron)

NVIDIA 在 Megatron Core 中记录了位级确定性训练需要控制的数值和系统差异。

- **方案** · 把随机状态、算子实现和归约次序作为约束，逐段定位相同输入在训练运行之间的数值分叉。
- **评价** · 工程文章用位级一致性与训练效率评估。实操可用固定小批次比较 checkpoint 哈希并记录吞吐变化。
- **落地约束** · 强确定性可能限制某些优化路径。变更集群配置或软件版本后，原先结果应重新验收。

[NVIDIA 位级确定性预训练](https://developer.nvidia.com/blog/scale-bitwise-deterministic-pretraining-with-nvidia-megatron-core/)

<a id="scale-airbnb-chronon"></a>

### 如何让最新交互即时刷新房源搜索里的用户序列表征

[Airbnb · Chronon](team-map.md#scale-airbnb-chronon-tech)

Airbnb 将批处理序列编码扩展到近实时路径，以减少当前会话事件的等待。

- **方案** · Chronon 写入流式特征后发送轻量通知，近实时转换用同一个 Transformer 编码器计算新表征，并写回可供召回使用的特征。
- **评价** · 工程文章对比实时路径与批处理架构。建议用同一事件流检查特征新鲜度和线上、回填离线结果之差。
- **落地约束** · 迟到事件、通知重复和批流切换会造成不一致。应记录事件时间、写入时间和模型版本。

[Airbnb Chronon 近实时特征](https://airbnb.tech/ai-ml/the-guest-journey-updated-in-real-time-extending-airbnbs-sequence-recommender-with-chronon/)

<a id="scale-spotify-genrec-inference"></a>

### 生成式音乐推荐怎样缩短用户历史提示

[Spotify · Spotify 生成式推荐推理](team-map.md#scale-spotify-genrec)

Spotify 工程团队比较了文本化长历史与更紧凑的线上推荐表示。

- **方案** · 先用兼容性较强的 vLLM 支撑初版，再与 NVIDIA 合作探索 TensorRT-LLM，结合更紧凑的历史表示降低推理开销。
- **评价** · 原文讨论端到端生成推理。对照时要分开记 prompt 长度、首 Token 延迟、生成时间和质量。
- **落地约束** · 短表示可能丢失对推荐有帮助的事件。换引擎还要做输出一致性和冷模型加载回归。

[Spotify 生成式推荐推理工程文章](https://engineering.atspotify.com/2026/10/advancing-generative-recommendation-inference-our-collaboration-with-nvidia-on-tensorrt-llm)

<a id="scale-uber-feature-platform"></a>

### 如何给训练和线上预测提供一致的特征定义

[Uber · Michelangelo](team-map.md#scale-uber-michelangelo)

Uber 的平台工程文章追踪 Michelangelo 从预测式模型到生成式场景的工具演进。

- **方案** · 用 Palette 定义和共享特征计算，分离训练样本读取与在线低延迟特征服务，并对模型生命周期形成统一入口。
- **评价** · 工程材料介绍共享、部署和治理流程。落地建议验证开窗和回填的 point-in-time 一致性，追踪特征服务尾延迟。
- **落地约束** · 在线和离线值一致并不能替代时间对齐。历史训练样本不可引用后来才生成的特征。

[Uber Michelangelo 演进](https://www.uber.com/us/en/blog/from-predictive-to-generative-ai/)

<a id="scale-linkedin-incremental-train"></a>

### 怎么把日批量训练改成持续更新并验证收益

[LinkedIn · LinkedIn 增量与在线训练平台](team-map.md#scale-linkedin-train-platform)

LinkedIn 在 Feed、职位和广告场景中验证增量训练与在线训练基础设施。

- **方案** · 基于最近窗口继续训练现有模型，记录实际在线使用的特征，并引入标准执行环境、监控和自动评估。
- **评价** · 文章披露各自场景的指标提升，包括广告 CTR 增加超过 4%。这一数值对应其在线模型更新场景。
- **落地约束** · 更新频率提高会增加短期噪声与回退压力。应把模型版本和流量窗口纳入追踪。

[LinkedIn 在线训练平台](https://www.linkedin.com/blog/engineering/infrastructure/incremental-and-online-training-platform-at-linkedin)

<a id="direction-ml"></a>

## 机器学习

<a id="cn-case-jd-product-copy"></a>

### 批量生成商品文案如何控制事实漂移

[京东 · 京东商品文案生成系统](team-map.md#commerce-jd-copy)

京东商品文案系统用商品信息辅助生成销售描述，电商上线场景需要同时考虑效率、覆盖率和文案事实性。

- **方案** · 将结构化产品特征和历史描述做成训练信号。产品实际部署时可在生成后增加约束校验与人工抽检。
- **评价** · 论文报告实用系统与评估。建议做盲审并分开记录可采纳率、属性错误率和每品类人工编辑时间。
- **落地约束** · 素材结构化程度因类目而异，模特展示、品牌词和效果承诺需要不同审核口径。

[AI Magazine 论文与京东团队作者简介](https://onlinelibrary.wiley.com/doi/full/10.1002/aaai.12084)

<a id="cn-case-meituan-delivery-eta"></a>

### 为什么外卖 ETA 不能只预测骑手行驶时间

[美团 · 美团外卖预估送达时间](team-map.md#scale-mei-eta)

送达时间同时受店家出餐、取餐、骑手手上其他单和道路状况影响。平台公开了 ETA 相关输入和展示规则。

- **方案** · 把起点到终点拆为出餐、取餐和交付等阶段，依据实时状态更新预估，并处理多单配送和特殊场景。
- **评价** · 建议按距离、天气、取餐等待和配送时段看中位绝对误差、晚送率、过早承诺及用户展示区间覆盖。
- **落地约束** · 高峰和极端天气同时影响多个阶段，历史日志会受派单策略影响。单点误差不能替代骑手安全和用户承诺评估。

[作者原文](https://www.meituan.com/news/NN250825131002446)

<a id="cn-case-didi-reinforcement-dispatch"></a>

### 派单如何兼顾眼前匹配与未来运力

[滴滴 · 网约车派单强化学习](team-map.md#didi-dispatch)

单次最大化正在等待的交易可能让某些区域后续没有车，供需匹配要考虑下一时间段。

- **方案** · 滴滴论文在候选司机与订单匹配的基础上引入强化学习估计未来状态价值，综合当前收益和长时段供需。
- **评价** · 作者报告真实市场实验与规模化部署。建议按地区、时段和特殊天气观察应答、接驾、取消与运力公平。
- **落地约束** · 司机和乘客在同一市场内相互影响。使用普通用户级随机拆分可能有明显干扰，需要市场视角的实验设计。

[作者原文](https://pubsonline.informs.org/doi/full/10.1287/inte.2020.1047)

<a id="scale-anthropic-sae"></a>

### 用稀疏自编码器拆解 Claude 中间表示

[Anthropic · Anthropic Interpretability](team-map.md#global-anthropic-interpretability)

Anthropic 在 Claude 3 Sonnet 上研究如何从密集激活中识别可解释的特征。

- **方案** · 训练稀疏自编码器分解残差流表示，从高激活样本归纳特征含义，再通过干预特征激活观察输出变化。
- **评价** · 作者报告重构和稀疏性，并用样本解释及激活干预验证部分特征。
- **落地约束** · 可解释特征覆盖程度受采样、层位置和训练预算影响。解释局部特征仍要检查跨语境干预的副作用。

[Anthropic Scaling Monosemanticity](https://transformer-circuits.pub/2024/scaling-monosemanticity/)

<a id="scale-uber-eta"></a>

### DeepETA 如何纠正路线引擎给出的到达时间

[Uber · DeepETA](team-map.md#scale-uber-deepeta)

路线系统先给出物理可解释的基础 ETA，神经模型再校正误差。

- **方案** · 把距离、基础时间、地区、时间等特征送入神经网络，预测相对于路线系统的残差并处理不同业务段的偏差。
- **评价** · 文章讨论误差改善和低时延目标。应按地点、路程和高峰期拆开记录误差与延迟。
- **落地约束** · 新下单场景和事故天气容易引起分布偏移。输出值还应符合基本路线约束。

[Uber DeepETA 技术说明](https://www.uber.com/us/en/blog/deepeta-how-uber-predicts-arrival-times/)

<a id="direction-risk"></a>

## 风控

<a id="commerce-case-gem"></a>

### 用账号和设备关系识别恶意账号

[蚂蚁集团 · 支付宝 GEM 异质图风控](team-map.md#commerce-ant-gem)

支付宝研究将账号和设备联系起来，在逐账号属性以外加入关系信号，用于恶意账号识别。

- **方案** · GEM 用异质图表示账号与设备，分别聚合同类节点的关系，再以注意力学习不同类型节点对分类的贡献。
- **评价** · 可按时间切分数据，在固定人工复核预算下比较召回率和误报率。保留跨时段结果，并检查哪些关系类型产生收益。
- **落地约束** · 设备共享可能出现在正常家庭、客服或线下业务，关系不能直接等同于欺诈标签。线上还需处理数据延迟和不断变化的图结构。

[GEM 原论文](https://arxiv.org/abs/2002.12307)

<a id="cn-case-ant-graph-feature-selection"></a>

### 交易图风控如何在大规模候选特征里自动筛选

[蚂蚁集团 · GraphFAS 交易图特征工程](team-map.md#scale-ant-graphfas)

交易图的邻居统计和路径模式能提供单笔流水里没有的信号。手写组合难以覆盖多跳模式，也难定期评估成本。

- **方案** · GraphFAS 将图特征的生成和筛选放到分布式系统，自动评估来自不同结构和聚合方式的候选。
- **评价** · 论文给出工业交易网络的系统实验。建议以相同时间切分比较模型指标、特征运行成本和在阈值处触发的人工核查量。
- **落地约束** · 图特征要以判定时可见网络计算。历史未来边混入会泄漏结果，衍生统计的更新频率和存储需单独预算。

[作者原文](https://arxiv.org/abs/2609.08970)

<a id="cn-case-zeus-feature-rule-boundary"></a>

### 模型评分和业务规则如何一起做风控决策

[美团 · 风控规则引擎 Zeus](team-map.md#scale-mei-zeus)

风控系统常同时读模型分数、名单、活动条件和人工决策，需要快速更新并保持可回查。

- **方案** · 美团 Zeus 文章公开风控规则编排与运行设计。连接评分模型时可将取数、规则执行、冲突处理和审计输出分别归档。
- **评价** · 建议离线回放历史策略，比较审批结果、误伤率、人工复核率、单请求耗时，并对每条覆盖规则输出命中解释。
- **落地约束** · 多条策略同时命中时要有稳定优先级和回滚目标。线上审计应只保留必要字段，并避免无法解释的评分触发。

[作者原文](https://tech.meituan.com/2020/05/14/Meituan-Security-Zeus.html)

<a id="scale-stripe-fraud"></a>

### 支付反欺诈如何在极不平衡标签下校验拦截

[Stripe · Stripe Radar](team-map.md#scale-stripe-radar)

Radar 利用支付网络信号对交易风险评分，并为商家提供风险决策和操作入口。

- **方案** · 使用行为与支付特征学习风险，结合规则及人工复核，让商家按不同风险承受度选择操作。
- **评价** · 源文介绍模型和解释能力。复盘应在时间隔离的验证集报告不同阈值下的欺诈损失、误拦和审核成本。
- **落地约束** · 拒付标签的确认有滞后。交易分布和对抗行为在变，早期评估不能把未结算样本全当负例。

[Stripe Radar 工程文章](https://stripe.com/blog/how-we-built-it-stripe-radar)

<a id="scale-aws-gnn-risk"></a>

### 如何在交易进来时查询关系图并打风险分

[Amazon · Amazon Neptune ML](team-map.md#scale-aws-neptune-risk)

AWS 的架构指南将交易表扩展成能表达账户和交易关系的异构图。

- **方案** · 用 DGL 构建与训练图模型，将 Neptune 中可用关系作为推理信号，给新交易或新节点生成风险结果。
- **评价** · 指南给出架构和示例流程。上线验收应对比表格模型与图模型的 PR-AUC、固定误拦率下召回和打分时延。
- **落地约束** · 示例使用的数据和运行规模有限。事件时间切分要防止未来交易边进入过去样本的推理图。

[AWS 近实时图风控架构](https://docs.aws.amazon.com/solutions/near-real-time-fraud-detection-with-graph-neural-network-on-aws/)

<a id="scale-whatsapp-local-alert"></a>

### 加密聊天的诈骗提示如何在端侧运行

[Meta · WhatsApp Scam Alert](team-map.md#scale-meta-whatsapp-alert)

Meta 公开的是 WhatsApp 可选诈骗提醒的早期设计。

- **方案** · 模型随端侧功能处理本地可见的对话线索，检测到风险后向接收者提示，同时设计可验证的模型分发流程。
- **评价** · 文章是设计披露。验收宜按语言分别测试误报和漏报，额外记录设备性能及隐私边界。
- **落地约束** · 端侧资源和可用上下文受限。聊天内容高度敏感，模型更新架构及用户控制需单独审查。

[Meta WhatsApp Scam Alert 工程文章](https://engineering.fb.com/2026/08/12/security/how-were-building-scam-alert-whatsapp/)

<a id="scale-visa-fraud-score"></a>

### 支付授权节点怎样使用异常交易风险分

[Visa · Visa Account Attack Intelligence Score](team-map.md#scale-visa-account-score)

Visa 的 VAAI Score 提供针对账户枚举异常的风险信号，供发卡方决策。

- **方案** · 从网络侧的历史和实时交易模式学习异常风险，将风险分带入授权决策路径，便于发卡方结合自身规则判断。
- **评价** · 产品披露说明了分数范围和应用位置。接入后应分离异常拦截、正常交易批准率和误拦率，按渠道检查。
- **落地约束** · 披露属于供应商材料。不同发卡方的客群、标签延迟和工作流会改变最佳阈值。

[Visa 官方风控披露](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.20661.html)

<a id="direction-vision"></a>

## 视觉与多模态

<a id="case-zhipu-cogvideox-video"></a>

### CogVideoX 的文本到视频生成

[智谱 · CogVideoX](team-map.md#zhipu-cogvideox)

公开模型展示如何把长视频压缩为可训练的时空表征，并保持结果和提示语一致。

- **方案** · 使用三维 VAE 压缩视频时空维度，在压缩空间中用专家 Transformer 做扩散建模。训练流程包含随分辨率变化的配置。
- **评价** · 原报告给出 VBench 的动作、场景、动态程度、多个对象与外观风格等维度。复核时固定分辨率、帧数、随机种子和采样步数后比较。
- **落地约束** · 自动打分覆盖有限。物体长期一致性、人像动作及视觉伪影仍需单独查看，显存和时延随视频长度变化。

[CogVideoX 原论文及评测](https://arxiv.org/html/2408.06072) · [智谱项目代码](https://github.com/zai-org/CogVideo)

<a id="cn-case-paddle-layout-parsing"></a>

### 文档 OCR 怎样同时处理版面、表格和阅读顺序

[百度 · 百度飞桨 PaddleOCR](team-map.md#commerce-baidu-ocr)

电子发票、报告或扫描表单常混有表格、图片、印章和文本。只保存识别字符会丢掉结构。

- **方案** · PP-StructureV3 分步做版面区域定位、文本识别、表格或公式解析、阅读顺序恢复，再按页面输出结构化结果。
- **评价** · 论文介绍多任务评测。接业务可分别看 OCR 字错率、表格结构相似度、阅读顺序和 CPU/GPU 处理耗时。
- **落地约束** · 复杂表格合并单元格、跨页表头和低分辨率印章属于不同错误类型。下游自动填表应保留可回看原件的定位。

[作者原文](https://www.paddleocr.ai/latest/en/version3.x/algorithm/PP-StructureV3/PP-StructureV3.html)

<a id="cn-case-hunyuan-ocr-vlm"></a>

### 轻量 OCR 专用视觉模型怎样兼顾任务覆盖

[腾讯 · HunyuanOCR](team-map.md#tencent-hunyuan-ocr)

OCR 产品常需要从同一张图完成文字提取、版面解析和字段抽取，单用大模型会增加部署成本。

- **方案** · HunyuanOCR-1.5 提供针对 OCR 任务的轻量视觉语言模型和基准。使用任务指令区分场景文本、页面转写和结构输出。
- **评价** · 官方报告可用来定位 OCR 基准与推理速度。建议另测旋转、手写、低清、跨语言与复杂表格的数据切片。
- **落地约束** · 表现受缩放、图像压缩和输出格式影响。发票或身份证件仍要做字段合法性校验与关键值人工复核。

[HunyuanOCR 官方仓库](https://github.com/Tencent-Hunyuan/HunyuanOCR) · [HunyuanOCR 技术报告](https://arxiv.org/abs/2511.19575)

<a id="scale-openai-4o-audio"></a>

### GPT-4o 原生音频模型的端到端评测

[OpenAI · GPT-4o](team-map.md#scale-openai-4o)

System Card 同时说明原生多模态能力和音频输出安全评测。

- **方案** · 在统一模型处理文本、视觉和音频的前提下，按语音输入、输出和连续交互分别评估。使用预选声音约束输出。
- **评价** · 系统卡报告语音响应时间与对多种风险的测评。产品接入时还应单独记录客户端采集和回放延迟。
- **落地约束** · 模型响应时间与端到端交互时延的测量边界不同。录音权限、音色与真实语料必须分开检查。

[GPT-4o System Card](https://openai.com/index/gpt-4o-system-card/)

<a id="direction-speech"></a>

## 语音与音频

<a id="case-xiaomi-zipformer-asr"></a>

### Zipformer 的语音识别效率

[小米 · Zipformer](team-map.md#xiaomi-zipformer)

从语音编码器切入，展示长音频识别如何在字词错误率、模型大小和计算开销之间取舍。

- **方案** · 多尺度编码器堆栈在不同帧率处理特征，减少在长序列上持续维持高时间分辨率的计算。
- **评价** · ICLR 论文比较 LibriSpeech、AISHELL-1 与 WenetSpeech 上的 WER 或 CER，并报告参数量和计算量。部署时可在同一音频集上同时记录实时率。
- **落地约束** · 训练集、解码策略和硬件会改变对比。离线识别的吞吐与流式首字时延是两项独立指标。

[ICLR 论文与实验表](https://arxiv.org/html/2310.11230) · [Icefall 官方配方](https://github.com/k2-fsa/icefall/tree/master/egs/librispeech/ASR/zipformer)

<a id="case-minimax-speech-quality"></a>

### MiniMax-Speech 的多语言语音生成评测

[MiniMax · MiniMax-Speech](team-map.md#minimax-speech)

公开报告用多语言语音合成说明如何同时评估文本准确性、说话人一致性与听感。

- **方案** · 在语音生成模型中引入可学习的说话人编码器，用条件表征明确区分声音风格和文本信息。
- **评价** · 以报告指定语种和测试集对齐比较字词识别错误率、说话人相似度及主观听测。分开记录长文本中漏字、重复及中断。
- **落地约束** · 主观评测依赖听测样本和环境，跨模型对比需控制版本、音频采样和提示文本。只能按报告所示语种和样本解释结果。

[MiniMax-Speech 技术报告](https://arxiv.org/abs/2505.07916) · [官方报告页面及试听样例](https://minimax-ai.github.io/tts_tech_report/)

<a id="cn-case-jd-continuous-speech"></a>

### 连续语音合成如何同时建模语义和声学

[京东 · 京东 JoyAI-Voice 2.0](team-map.md#commerce-jd-voice)

JoyAI-Voice 2.0 使用连续表示做自回归语音生成，目标是保留高层内容和声音质量。

- **方案** · 双编码器把语音片段分成语义和声学表示，再融合输入自回归 Transformer。连续潜变量保留声学细节，并避免引入离散语音词表。
- **评价** · 技术报告比较语音生成质量。建议另按句长、语言、说话人及背景条件记录内容准确率、自然度和实时率。
- **落地约束** · 离线音质会受参考音频和采样设置影响。集成语音助手时，实时流式和用户打断还要另测。

[JoyAI-Voice 2.0 技术报告](https://arxiv.org/abs/2610.08834) · [京东探索研究院](https://research.joyai.com/)

<a id="cn-case-seed-asr-context"></a>

### 有产品名和方言时怎样评测语音识别

[字节跳动 · Seed-ASR 语音识别](team-map.md#bytedance-seed-asr)

客服和内容产品语音输入常含品牌名、地点、外语词和口音，均匀平均的 WER 容易掩盖关键字错误。

- **方案** · Seed-ASR 公开技术报告展示多语言语音识别与上下文利用。接入产品时可分别对词表先验、背景噪声与语言切换建立评测集。
- **评价** · 原文报告识别指标。建议增加品牌实体命中率、相似字混淆率与流式响应时间。
- **落地约束** · 词表提示过强会引入无中生有的专有名词。线上还需要对录音权限和数据保留做管理。

[Seed-ASR 官方项目](https://bytedancespeech.github.io/seedasr_tech_report/)

<a id="cn-case-indextts-duration-emotion"></a>

### 语音合成如何把内容、音色、时长和情绪拆开

[哔哩哔哩 · IndexTTS 语音合成](team-map.md#bilibili-indextts)

配音和视频补录要求同一句话可以换音色和情绪，也需要和现有画面时间对齐。

- **方案** · IndexTTS2 将参考音色与情绪控制解耦，并提供面向生成时长的模型控制，用在需要配音长度约束的场景。
- **评价** · 论文按音色相似度、语义识别和情绪序列评测。建议固定原句对比指定时长前后的偏差与听感。
- **落地约束** · 方言、超短参考音频和背景噪声影响音色。使用受许可的参考音频并为同意、标识和后续撤销留记录。

[作者原文](https://arxiv.org/abs/2506.21619)

<a id="scale-openai-whisper-weak"></a>

### Whisper 跨数据集语音识别如何做弱监督

[OpenAI · Whisper](team-map.md#global-openai-whisper)

用大规模成对音频与文本训练，以覆盖现实录音中的口音、背景声和语言差异。

- **方案** · 将语言识别、转写和翻译组织成序列到序列任务。使用多来源语音文本对训练，并在未针对性微调的公开集合上评估。
- **评价** · 公开论文报告不同数据集和不同语言的 WER，并比较噪声下鲁棒性。生产回归可按语言和音频条件分组。
- **落地约束** · 静音、音乐及多人重叠可能触发幻觉或漏转。清晰语音的平均 WER 容易掩盖少数语言问题。

[Whisper 原论文](https://arxiv.org/abs/2212.04356)

<a id="direction-foundation"></a>

## 基础模型

<a id="case-deepseek-v3-training"></a>

### DeepSeek-V3 的低精度分布式训练

[DeepSeek · DeepSeek-V3](team-map.md#deepseek-v3)

公开技术报告展示为什么大规模 MoE 训练需要同时处理专家路由、矩阵乘法和跨节点通信。

- **方案** · 报告使用 FP8 混合精度训练，并以专家并行和流水线调度将部分通信与计算重叠。不同算子仍按数值稳定性要求选用精度。
- **评价** · 报告给出的正式训练消耗为 278.8 万 H800 GPU 小时，覆盖预训练、上下文扩展和后训练。横向评估应统一 GPU 型号，以及训练数据规模和所含阶段。
- **落地约束** · 这一核算口径排除了此前的架构、算法与数据探索成本。硬件采购、集群利用率与后续服务开销是独立变量。

[DeepSeek-V3 原始报告](https://arxiv.org/abs/2412.19437) · [官方仓库中的训练数据和核算说明](https://github.com/deepseek-ai/DeepSeek-V3)

<a id="case-huawei-pangu-forecast"></a>

### 盘古气象的中期全球天气预报

[华为 · 盘古气象 Pangu-Weather](team-map.md#huawei-pangu-weather)

用再分析数据训练预测模型，展示如何把大规模时空数据用于业务相关的科学预测。

- **方案** · 使用三维地球特定 Transformer 建模气压层和地表变量，按目标时效逐步组合不同时间跨度的预测模型。
- **评价** · 在固定初始场和预报时效下比较全球气象变量的误差与相关系数，台风路径用位置误差独立评估。论文给出与 ECMWF IFS 的确定性对比。
- **落地约束** · 再分析数据上的对比依赖初始场、网格、变量及评测时间段。实际气象服务还需要数据同化、实时观测和不确定性管理。

[Nature 原文](https://doi.org/10.1038/s41586-023-06185-3) · [作者的推理代码](https://github.com/198808xc/Pangu-Weather)

<a id="cn-case-ernie-heterogeneous-moe"></a>

### 文本和图像共享专家时怎样支撑多模态基础模型

[百度 · 百度 ERNIE 大模型研发](team-map.md#commerce-baidu-ernie)

ERNIE 4.5 公布文本与视觉语言系列模型，不同模态和任务的专家利用率影响模型效率。

- **方案** · 技术报告介绍异构 MoE 策略和跨模态联合训练，分别观察共享专家和模态相关设计对表示与计算的影响。
- **评价** · 报告列出文本、视觉与跨模态基准。二次评测可固定上下文预算、输入分辨率及采样方法，按语言和任务分别比较。
- **落地约束** · 大尺寸权重和动态路由的实际部署成本不能只从激活参数推导。长文和图像并发还要测缓存压力。

[作者原文](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)

<a id="scale-openai-instruct"></a>

### InstructGPT 如何用人工偏好调整回答行为

[OpenAI · OpenAI Research](team-map.md#global-openai-research)

从真实提示和人工示范出发，把模型的目标扩展到是否遵循用户指令。

- **方案** · 先用人工示范做监督训练，再用成对比较拟合奖励模型，最后通过强化学习优化生成策略。
- **评价** · 公开论文对保留提示做人工偏好比较，并检查传统任务能力。其偏好结论来自特定模型和标注方案。
- **落地约束** · 标注指南会影响行为目标。训练人群和线上用户的分布变化后，需要重新做偏好抽检和安全回归。

[OpenAI 原论文](https://arxiv.org/abs/2203.02155)

<a id="scale-openai-process-supervision"></a>

### 数学推理怎样比较逐步反馈与结果反馈

[OpenAI · OpenAI Research](team-map.md#global-openai-research)

OpenAI 的数学推理研究检验了过程奖励能否更好地筛选候选解答。

- **方案** · 用人工逐步标注训练过程奖励模型，对同一道题采样多条候选解答并重排。与只看最终结果的奖励方式进行比较。
- **评价** · 原论文以 MATH 代表性子集的解题率比较，并公开 PRM800K 标注数据。复盘时同时记录采样预算。
- **落地约束** · 生成候选的分布、题目难度与标注一致性会影响观察结果。训练和评估要隔离相同或近似题目。

[OpenAI 论文和数据](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision/)

<a id="scale-gemini-long-context"></a>

### Gemini 1.5 如何验证不同模态的长上下文

[Google · Gemini](team-map.md#global-deepmind-gemini)

报告展示文本、视频和音频的跨长序列能力评估。

- **方案** · 将不同模态统一输入模型，以长文定位、长视频问题和语言学习等任务分开测试。
- **评价** · 报告同时列检索式针测和下游任务结果，可用于对照输入长度上升时表现如何变化。
- **落地约束** · 把信息放进上下文只说明可访问范围。真实任务要按位置、证据数和需要跨段整合的难度分组。

[Gemini 1.5 技术报告](https://arxiv.org/abs/2403.05530)

<a id="scale-deepmind-funsearch"></a>

### FunSearch 怎样用外部判题筛选程序候选

[Google · FunSearch](team-map.md#scale-google-funsearch)

DeepMind 将生成式模型和可执行的目标函数结合，用于优化数学与算法问题。

- **方案** · 对保留的高分程序做提示采样，在隔离执行环境内计算题目分数，更新程序池，重复搜索。
- **评价** · 作者在 cap set 和在线装箱等任务展示新解或改进启发式，并给出独立可验证的判分口径。
- **落地约束** · 需要可执行且稳定的判题器。换任务时应记录探索预算，并用未参与搜索的数据评估泛化。

[Google DeepMind FunSearch](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)

<a id="direction-robotics"></a>

## 机器人与自动驾驶

<a id="case-agibot-data-policies"></a>

### AgiBot World 真实操作数据如何支撑策略学习

[智元机器人 · AgiBot World](team-map.md#agibot-world)

公开数据与论文展示具身操作任务从实机采集、标准化存储到策略评估的环节。

- **方案** · 统一多路观测、动作和任务说明，构建涵盖不同操作条件的演示片段，再以任务和场景切分检查策略迁移。
- **评价** · 按任务统计成功次数和总试次数，使用固定成功判据。评测基线时记录每个数据子集与策略的对应关系，论文提供任务及基线说明。
- **落地约束** · 任务成功率取决于机械臂、工具和环境设置。离线数据回放可验证格式和时序，新的真实硬件需另做部署评估。

[AgiBot World Colosseo 技术报告](https://arxiv.org/abs/2503.06669) · [智元研究入口](https://www.agibot.com/research)

<a id="direction-growth"></a>

## 增长与营销

<a id="commerce-case-state"></a>

### 重尾指标下的增长实验和方差缩减

[美团 · 美团 STATE 在线实验估计](team-map.md#commerce-mei-state)

订单金额等业务指标可能受少数极端样本影响。STATE 处理这种重尾分布下的平均处理效应估计。

- **方案** · 用 Student t 分布拟合重尾指标，将稳健分布假设与机器学习结合，并通过变分 EM 估计处理效应。
- **评价** · 使用 A/A 检查误报率和区间覆盖，再对同样样本规模的 A/B 对比估计方差、功效及耗时。分别记录大额交易与常规用户的结果。
- **落地约束** · 离群点可能是真实交易，不宜仅为得到显著结果而移除。需要保留业务解释、随机分流口径与原始总体指标。

[STATE 论文](https://arxiv.org/abs/2407.16337) · [美团 KDD 2024 论文解读](https://tech.meituan.com/2024/07/26/KDD-2024.html)

<a id="cn-case-meituan-coupon-budget"></a>

### 单车会员券怎样在预算约束下实时分配

[美团 · 美团单车在线发券](team-map.md#scale-mei-online-coupons)

按天离线发券需要预估全天进站用户，在人流或转化意愿变化时容易出现预算执行偏差。

- **方案** · 系统先预测用户对不同券面额的转化，再按拉格朗日对偶变量为到达用户选券，用 PID 控制根据消耗进度修正预算压力。
- **评价** · 作者报告截至 2024 年 5 月覆盖超过 1 亿用户和 110 多座城市，估算增加约 800 万元年利润。复盘可看每日预算偏差和分城市增量。
- **落地约束** · 结果对应美团单车月卡和论文描述时间段。跨产品、跨季节时需重测转化分布和活动预算。

[作者原文](https://arxiv.org/abs/2406.05987)

<a id="cn-case-mt-lift-uplift-benchmark"></a>

### 效果营销为什么要以增量而非转化概率评估

[美团 · MT-LIFT 增量营销数据](team-map.md#scale-mei-mt-lift)

高购买概率用户可能无需补贴。MT-LIFT 给了可观察干预和结果的美团增长数据，用来比较不同增量估计模型。

- **方案** · 以分配干预和未干预人群为参照学习响应差异，分别构建 T-Learner 等基线。模型分数用于决定哪些用户值得触达。
- **评价** · 项目给出数据及基线。建议记录 AUUC、Qini 和不同预算 Top-K 的净增量，保留不打券、随机打券对照。
- **落地约束** · 离线 Uplift 不代表新活动一定有效。策略会随着券供给、人群构成和触达规则改变，大促还会发生干扰。

[作者原文](https://mtdjdsp.github.io/MT-LIFT/)

<a id="cn-case-bytedance-metrics-latency"></a>

### 大规模在线实验平台怎样把计算口径和实验结论连起来

[字节跳动 · 抖音集团在线实验平台](team-map.md#scale-bytedance-ab)

在线实验越多，重复扫日志和不一致的指标口径越容易拖慢产品迭代。

- **方案** · 抖音集团分享实验平台扩展到多个业务环节。搭建同类组件时应先定义实验单元、曝光、事件拼接和指标版本，再优化批量计算。
- **评价** · 建议用既有结果校验重算误差、查询延迟和增量数据延迟，另外以 A/A 观察错误报警率。
- **落地约束** · 服务端分流、端上曝光和订单回传不在同一时间，常见风险有样本比例异常、跨实验干扰和迟到事件。

[作者原文](https://developer.volcengine.com/articles/7430708452902567945)

<a id="cn-case-canniuplift-interference"></a>

### 补贴把订单从一个商家移到另一个时怎么计算增量

[阿里巴巴 · 淘宝天猫 CanniUplift](team-map.md#scale-alibaba-canniuplift)

某商家的订单提升可能只是抢占同平台其他商家的流量。多个券同时使用也会让单一活动效果估得偏高。

- **方案** · CanniUplift 在模型里引入跨商家和跨优惠干扰相关的目标，从单用户、单商家的响应扩展到平台增量口径。
- **评价** · 作者报告相对生产基线，线上平台增量 GMV 上升 4.08%。离线另报告加权 AUUC 和 Qini，用于拆解增量估计。
- **落地约束** · 指标的分母为论文中生产基线的增量 GMV。商家供给和券策略变化后需要重新验证替代与重复触达。

[作者原文](https://arxiv.org/abs/2607.05242)

<a id="scale-spotify-inapp"></a>

### Spotify 如何评估哪些用户值得收到站内消息

[Spotify · Spotify 个性化与实验平台](team-map.md#scale-spotify-experiments)

增长团队试图区分本来就会行动的用户和收到消息后才可能改变行为的用户。

- **方案** · 利用随机实验构造训练数据，估计群体的干预增量，为是否推消息的策略设置阈值。
- **评价** · 原文先做离线策略评估，再在实验中检查处理效果。重做时可同时记录增量转化、触达量和负反馈。
- **落地约束** · 只预测转化概率会把资源分给自然转化者。评估需记录展现概率，并验证未见人群和频控策略。

[Spotify 站内消息增量实验](https://engineering.atspotify.com/2023/6/experimenting-with-machine-learning-to-target-in-app-messaging)

<a id="scale-spotify-bandits"></a>

### 上下文 Bandit 如何在独立 A/B 中检验

[Spotify · Spotify 个性化与实验平台](team-map.md#scale-spotify-experiments)

Spotify 公开区分出了个性化的分流逻辑和衡量产品改动效果的实验基础设施。

- **方案** · 推荐内层可按上下文动态分配动作。外层使用稳定随机分组比较完整策略，锁定目标及样本分析口径。
- **评价** · 文章解释这些系统分别解决的问题。落地可记录内层累积奖励和外层长期留存、消费时长及置信区间。
- **落地约束** · 自适应流量改变了观察数据分布。直接按每个臂的均值比较会混入分流与时间变化。

[Spotify 个性化与实验平台](https://engineering.atspotify.com/2026/01/why-we-use-separate-tech-stacks-for-personalization-and-experimentation)

<a id="scale-uber-causal-uplift"></a>

### 随机实验之外怎样找出受营销干预影响的人群

[Uber · Uber 因果推断](team-map.md#scale-uber-causal)

Uber 介绍用因果推断和统计工具支持产品实验及异质性分析。

- **方案** · 用处理和对照各自的反事实预测估计增量，按预估效果分层，再用实验数据复核分配策略。
- **评价** · 原文介绍 uplift 等方法和应用。效果验收可在保留随机流量上比较政策增量和预算利用。
- **落地约束** · 历史上有选择性的触达会带来混杂。建模前需检查处理重叠和干预是否跨组溢出。

[Uber 因果推断工程文章](https://www.uber.com/ug/en/blog/causal-inference-at-uber/)

<a id="scale-appsflyer-predict-sk"></a>

### 移动广告早期信号怎样预测长周期效果

[AppsFlyer · PredictSK](team-map.md#scale-appsflyer-predictsk)

AppsFlyer 在移动营销测量中用早期信号预测短观察窗口外的结果。

- **方案** · 通过 PredictSK 建模，在广告标识符受限的环境下从早期活动信息形成后续价值预测，并把训练与服务放到托管平台。
- **评价** · 供应商案例说明预测测量的工作场景和扩展方式。复测宜按安装 cohort 对比预测与最终结算，并记录数据可用延迟。
- **落地约束** · 延迟安装、隐私规则和渠道变化会移动标签分布。长周期预测需按 cohort 定期重校准。

[AWS AppsFlyer 案例](https://aws.amazon.com/solutions/case-studies/appsflyer-sagemaker/)

<a id="scale-spotify-eval-funnel"></a>

### 生成式功能为什么要先做离线验收再上用户实验

[Spotify · Spotify 个性化与实验平台](team-map.md#scale-spotify-experiments)

Spotify 工程团队公开讨论如何让 LLM 评测和产品实验共同支持迭代。

- **方案** · 离线先用可复现用例淘汰明显表现差的变体，以更少的候选进入线上实验，继续比较真实用户指标。
- **评价** · 文章把两种评估放在同一流程。项目验收可记录离线筛选成本、通过比例，以及进入 A/B 后的误判率。
- **落地约束** · 离线用例可能与真实请求分布不同。人工标注、裁判一致度和线上长期指标要在数轮迭代中复核。

[Spotify LLM 评测与线上实验](https://engineering.atspotify.com/2026/5/better-experiments-with-llm-evals-a-funnel-not-a-fork)
