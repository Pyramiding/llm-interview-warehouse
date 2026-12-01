# 算法竞赛清单

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/career.html?module=competitions) · [返回首页](../../README.md)

[模拟面试与评分](mock-interviews.md) · [技术选型与实测](benchmarks.md) · [27 届校招与招聘趋势](campus-2027.md) · [项目作品集与面试复盘](portfolio.md) · [算法竞赛清单](competitions.md)

收录 105 条有公开出处的赛事或赛题，年份按届次或开赛年份。同届有独立任务的赛道分别列出。联办赛事归入一个主分组，网页版也可检索关联平台。清单可用于找题或复盘，参赛和数据使用条件以原页为准。评测栏中的「见赛题页」表示此处未收录确切指标。

[KDD Cup（32）](#series-kdd) · [Kaggle（41）](#series-kaggle) · [阿里云天池（14）](#series-tianchi) · [腾讯大数据竞赛（3）](#series-tencent-bigdata) · [腾讯广告大赛（8）](#series-tencent-ads) · [ACM RecSys Challenge（7）](#series-recsys)

<a id="series-kdd"></a>

## KDD Cup

| 年份 | 赛事或赛题 | 方向 | 任务 | 评测 | 原始来源 |
| --- | --- | --- | --- | --- | --- |
| 2026 | KDD Cup 2026 · Data Agents Creative Track | 大模型 | 围绕数据分析或决策支持构建完整智能体方案，通过系统提交与展示说明问题、方法及价值。 | 见赛题页 | [Creative Track 官方规则](https://dataagent.top/rules/phase-2/creative) |
| 2026 | KDD Cup 2026 · Data Agents Leaderboard Track | 大模型 | 构建数据分析智能体，读取相互关联的表格、文档与图表，根据自然语言分析问题提交结果。 | Overall Score（A/B 榜综合） | [Data Agents 官方榜单](https://dataagent.top/leaderboard) |
| 2025 | KDD Cup 2025 · CRAG-MM 单源增强 | 计算机视觉 | 输入图像和单轮问题，从图像知识图谱取回信息并生成事实性答案。 | Truthfulness Score | [CRAG-MM 官方赛制与评分](https://kddcup25.github.io/) |
| 2025 | KDD Cup 2025 · CRAG-MM 多源增强 | 计算机视觉 | 在图像知识图谱外加入网页搜索来源，按图像和问题筛选证据并回答。 | Truthfulness Score | [CRAG-MM 主办方竞赛页](https://www.aicrowd.com/challenges/meta-crag-mm-challenge-2025) |
| 2025 | KDD Cup 2025 · CRAG-MM 多轮视觉问答 | 计算机视觉 | 根据图片和此前问答完成多轮对话，处理后续问题对视觉信息和对话历史的依赖。 | 多轮对话 Truthfulness Score | [Meta CRAG-MM 官方项目](https://github.com/facebookresearch/CRAG-MM) |
| 2024 | KDD Cup 2024 · Amazon 多任务购物大模型 | 大模型 | 使用 Shopping MMLU 衡量模型处理购物概念、知识推理、用户行为对齐和多语言场景的能力。 | 见赛题页 | [Amazon KDD Cup 官方赛题](https://www.aicrowd.com/challenges/amazon-kdd-cup-2024-multi-task-online-shopping-challenge-for-llms) |
| 2024 | KDD Cup 2024 · CRAG 知识图谱与网页增强 | 大模型 | 利用模拟知识图谱 API 查找结构化事实，将查询结果与网页证据整合成答案。 | 按领域宏平均的答案质量得分 | [CRAG 知识图谱赛道官方规则](https://www.aicrowd.com/challenges/meta-kdd-cup-24-crag-knowledge-graph-and-web-retrieval/challenge_rules) |
| 2024 | KDD Cup 2024 · CRAG 端到端 RAG | 大模型 | 在每个问题给出的五十份网页和模拟知识图谱中筛选证据，再完成端到端问答。 | 按领域宏平均的答案质量得分 | [CRAG 端到端官方赛题](https://www.aicrowd.com/challenges/meta-comprehensive-rag-benchmark-kdd-cup-2024/problems/meta-kdd-cup-24-crag-end-to-end-retrieval-augmented-generation) |
| 2024 | KDD Cup 2024 · CRAG 网页检索与摘要 | 大模型 | 对于每道问题，从五份候选网页中抽取有用证据并生成答案。 | 按领域宏平均的答案质量得分 | [CRAG 官方任务与评分](https://kddcup24.github.io/) |
| 2023 | KDD Cup 2023 · 下一商品推荐 | 推荐系统 | 根据英语、德语和日语购物会话预测下一件会互动的商品。 | MRR | [下一商品推荐官方任务页](https://www.aicrowd.com/challenges/amazon-kdd-cup-23-multilingual-recommendation-challenge/problems/task-1-next-product-recommendation) |
| 2023 | KDD Cup 2023 · 下一商品标题生成 | NLP | 根据多语言购物会话生成下一件商品的文本标题。 | BLEU | [主办方赛题与评测公告](https://discourse.aicrowd.com/t/welcome-to-amazon-kdd-cup-challenge-2023/8615) |
| 2023 | KDD Cup 2023 · 低资源语言下一商品推荐 | 推荐系统 | 在法语、意大利语和西班牙语的会话样本较少时，预测下一件会互动的商品。 | MRR | [多语言推荐主办方竞赛页](https://www.aicrowd.com/challenges/amazon-kdd-cup-23-multilingual-recommendation-challenge) |
| 2022 | KDD Cup 2022 · ESCI 商品替代识别 | 搜索与检索 | 判断搜索结果中的候选商品是否能够替代用户查询所指的商品。 | 见赛题页 | [Amazon Science 主办方回顾](https://www.amazon.science/blog/amazon-product-query-competition-draws-more-than-9-200-submissions) |
| 2022 | KDD Cup 2022 · ESCI 商品相关性四分类 | 搜索与检索 | 区分查询与商品之间的精确匹配、替代、互补和不相关。 | micro-F1 | [ESCI 主办方任务说明](https://amazonkddcup.github.io/) |
| 2022 | KDD Cup 2022 · ESCI 查询与商品排序 | 搜索与检索 | 给定购物查询和候选商品，提高高度相关结果的排序位置。 | nDCG | [ESCI 官方任务与评测](https://www.aicrowd.com/challenges/esci-challenge-for-improving-product-search) |
| 2021 | KDD Cup 2021 · OGB-LSC MAG240M | 图学习 | 在包含论文、作者和机构的异构学术图中预测目标论文的学科类别。 | Accuracy | [OGB-LSC 官方赛道](https://ogb.stanford.edu/kddcup2021/mag240m/) |
| 2021 | KDD Cup 2021 · OGB-LSC PCQM4M | 科学计算 | 从分子图回归量子化学性质 HOMO–LUMO 能隙。 | MAE | [OGB-LSC 官方赛道](https://ogb.stanford.edu/kddcup2021/pcqm4m/) |
| 2021 | KDD Cup 2021 · OGB-LSC WikiKG90M | 图学习 | 补全大型知识图谱三元组，为已知头实体和关系预测尾实体。 | MRR | [OGB-LSC 官方赛道](https://ogb.stanford.edu/kddcup2021/wikikg90m/) |
| 2020 | KDD Cup 2020 · AutoGraph | 图学习 | 构建自动化节点分类流程，验证图学习方法对多个图数据任务的适应能力。 | 见赛题页 | [SIGKDD 2020 官方颁奖议程](https://www.kdd.org/kdd2020/files/KDD_Cup_Day_Program.pdf#page=4) |
| 2020 | KDD Cup 2020 · 电商多模态召回 | 搜索与检索 | 输入描述商品属性的文本查询，从候选商品图像中召回语义匹配的结果。 同时可从 阿里云天池 筛选。 | 见赛题页 | [天池 KDD Cup 官方赛题](https://tianchi.aliyun.com/competition/entrance/231786/introduction) |
| 2020 | KDD Cup 2020 · 电商推荐去偏 | 推荐系统 | 从历史行为学习推荐，在保持相关性的同时关注曝光较少的商品。 同时可从 阿里云天池 筛选。 | 见赛题页 | [天池 KDD Cup 官方赛题](https://tianchi.aliyun.com/competition/entrance/231785/introduction) |
| 2019 | KDD Cup 2019 · 上下文感知出行方式推荐 | 推荐系统 | 根据用户、出发点、目的地和上下文信息选择适合的出行方式。 | 见赛题页 | [SIGKDD 2019 主办方报告](https://www.kdd.org/exploration_files/3._CR.28._kdd_cup_2019_review-final.pdf) |
| 2019 | KDD Cup 2019 · 时间关系数据 AutoML | 表格机器学习 | 在带时间戳的多张关联表上完成自动二分类，以未见数据集衡量泛化能力。 | 见赛题页 | [SIGKDD 2019 官方赛事页](https://www.kdd.org/kdd2019/kdd-cup) |
| 2018 | KDD Cup 2018 · Fresh Air 空气质量预测 | 时间序列与预测 | 基于历史空气质量和气象信息，预测未来四十八小时的空气质量。 | SMAPE | [Biendata 官方评估规则](https://www.biendata.net/competition/kdd_2018/evaluation/) |
| 2017 | KDD Cup 2017 · 高速收费站行程时间预测 | 时间序列与预测 | 预测指定道路路径在目标时间段的平均行程时间。 同时可从 阿里云天池 筛选。 | MAPE | [SIGKDD 2017 赛道与结果](https://www.kdd.org/kdd2017/announcements/view/announcing-kdd-cup-2017-highway-tollgates-traffic-flow-prediction) |
| 2017 | KDD Cup 2017 · 高速收费站车流量预测 | 时间序列与预测 | 预测指定收费站在目标时间段和方向上的车流量。 同时可从 阿里云天池 筛选。 | MAPE | [天池官方赛制](https://tianchi.aliyun.com/competition/entrance/231597/information) |
| 2015 | KDD Cup 2015 · MOOC 辍学预测 | 表格机器学习 | 根据学堂在线的课程学习记录预测学习者是否会退出课程。 | AUC | [Biendata 官方赛事档案](https://www.biendata.net/competition/kddcup2015/) |
| 2013 | KDD Cup 2013 · 作者消歧 | 图学习 | 从书目记录中识别哪些作者条目指向同一个真实作者。 | 见赛题页 | [SIGKDD Track 2 档案](https://kdd.org/kdd-cup/view/kdd-cup-2013-track-2) |
| 2013 | KDD Cup 2013 · 论文作者识别 | 图学习 | 给定学术作者和候选论文，判断候选论文是否确由该作者撰写。 | 见赛题页 | [SIGKDD Track 1 档案](https://kdd.org/kdd-cup/view/kdd-cup-2013-track-1) |
| 2012 | KDD Cup 2012 · 搜索广告点击率预测 | 计算广告 | 依据搜索查询、广告和用户相关特征预测曝光后的点击概率。 | 见赛题页 | [SIGKDD Track 2 档案](https://kdd.org/kdd-cup/view/kdd-cup-2012-track-2) |
| 2012 | KDD Cup 2012 · 腾讯微博关注对象推荐 | 推荐系统 | 使用微博行为和社交关系推荐用户可能关注的信息源。 同时可从 Kaggle 筛选。 | MAP@3 | [Kaggle KDD Cup Track 1 官方页](https://www.kaggle.com/competitions/kddcup2012-track1) |
| 2009 | KDD Cup 2009 · 客户关系预测 | 表格机器学习 | 对流失、产品接受倾向和升级购买倾向分别建立预测模型。 | 三项任务 AUC 的算术平均 | [SIGKDD 2009 官方评分说明](https://www.kdd.org/kdd-cup/view/kdd-cup-2009/Tasks) |

<a id="series-kaggle"></a>

## Kaggle

| 年份 | 赛事或赛题 | 方向 | 任务 | 评测 | 原始来源 |
| --- | --- | --- | --- | --- | --- |
| 2026 | 2026 IEEE Big Data-Traffic Flow Bench | 时间序列与预测 | 补全高速公路交通状态的缺测值，预测排队演化，并在物理约束下估计交通需求。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/2026-ieee-big-data-traffic-flow-bench) |
| 2026 | ARC Prize 2026 - ARC-AGI-3 | 大模型 | 设计能够在陌生交互环境中探索规则和达成目标的智能体，评估有限交互下的推理与泛化。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3) |
| 2026 | Google Quantum AI - Verifiable Quantum Circuit Compilation | 优化与强化学习 | 在验证约束下改写量子电路，降低所需资源，同时满足基准误差要求。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation) |
| 2025 | AI Mathematical Olympiad - Progress Prize 3 | 大模型 | 提交能够求解竞赛数学题的模型，在规定的运算环境内输出整数答案。 | 两次评测运行的平均准确率 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/ai-mathematical-olympiad-progress-prize-3/overview) |
| 2025 | BirdCLEF+ 2025 | 语音与音频 | 从自然保护区的原野录音检测可听到的物种，给多个类别分别输出分数。 | 改进的宏平均 ROC-AUC | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/birdclef-2025/overview) |
| 2025 | Drawing with LLMs | 大模型 | 提交可由文本提示生成 SVG 图像的 Kaggle Package，在代码和图像规则约束下完成绘图。 | VQA 与美学分的加权调和平均 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/drawing-with-llms/overview/evaluation) |
| 2025 | Google Tunix Hack - Train a model to show its work | 大模型 | 用 JAX 的 Tunix 库后训练小型语言模型，让模型给出解题过程并输出答案。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/google-tunix-hackathon/overview/tracks-and-awards) |
| 2025 | NeurIPS - Ariel Data Challenge 2025 | 科学计算 | 从模拟的 Ariel 太空望远镜观测提取系外行星大气光谱。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/ariel-data-challenge-2025) |
| 2024 | AI Mathematical Olympiad - Progress Prize 2 | 大模型 | 用模型解答竞赛级数学题，在代码提交规则下为每道题产生整数答案。 | 准确率 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/ai-mathematical-olympiad-progress-prize-2/) |
| 2024 | BirdCLEF 2024 | 语音与音频 | 从印度西高止山脉现场录音检测并识别发出声音的鸟种。 | 跳过无正例类别的宏平均 ROC-AUC | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/birdclef-2024/overview/evaluation) |
| 2024 | Learning Agency Lab - Automated Essay Scoring 2.0 | NLP | 依据文章文本预测写作评分，适合练习序数分类与评分校准。 | 二次加权 Kappa | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/learning-agency-lab-automated-essay-scoring-2/overview) |
| 2024 | LMSYS - Chatbot Arena Human Preference Predictions | 大模型 | 根据同一提示下两段聊天回答预测人类更偏好 A、偏好 B 或判平的概率。 | 多分类 Log Loss | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/lmsys-chatbot-arena) |
| 2024 | Rohlik Sales Forecasting Challenge (w/o prizes) | 时间序列与预测 | 根据历史需求和日历等特征预测在线杂货商品的未来销量。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/rohlik-sales-forecasting-challenge) |
| 2023 | Kaggle - LLM Science Exam | 大模型 | 用语言模型为科学多选题进行候选答案排序，在计算资源约束下完成推理。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/kaggle-llm-science-exam/overview/evaluation) |
| 2023 | LLM - Detect AI Generated Text | 大模型 | 为文章判别是否由大语言模型生成，提交用于分类的概率。 | ROC-AUC | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/llm-detect-ai-generated-text/overview) |
| 2023 | Lux AI Season 2 | 优化与强化学习 | 为回合制多智能体模拟游戏编写智能体，在资源采集、单位控制和对抗中争取较高排名。 | 见赛题页 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/lux-ai-season-2) |
| 2023 | Santa 2023 - The Polytope Permutation Puzzle | 优化与强化学习 | 在允许的置换动作下寻找从初始状态到目标状态的短操作序列。 | 各谜题解法的总动作数 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/santa-2023/overview/timeline) |
| 2023 | Vesuvius Challenge - Ink Detection | 计算机视觉 | 从三维 X 射线扫描中定位古代纸草碎片上的墨迹，输出墨迹分割结果。 | F0.5 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection) |
| 2022 | H&M Personalized Fashion Recommendations | 推荐系统 | 向每位用户推荐未来最可能购买的服饰商品，按候选排序得分考查个性化推荐效果。 | MAP@12 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations) |
| 2022 | OTTO – Multi-Objective Recommender System | 推荐系统 | 根据会话中的商品浏览历史，分别排序未来点击、加购和购买的商品。 | 三类行为加权 Recall@20 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/otto-recommender-system) |
| 2021 | Google Landmark Retrieval 2021 | 搜索与检索 | 给定查询图像，从候选图像库检索描绘同一地标的图片。 | mAP@100 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/landmark-retrieval-2021/overview) |
| 2020 | Jane Street Market Prediction | 表格机器学习 | 根据匿名化的市场特征决定是否接受交易，按成组决策的效用评分。 | 赛事效用分（Utility Score） | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/jane-street-market-prediction/overview/evaluation) |
| 2020 | M5 Forecasting - Accuracy | 时间序列与预测 | 对零售商品未来日销量做预测，在商品、门店等多个层级汇总评估。 | WRMSSE | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/m5-forecasting-accuracy/overview) |
| 2019 | Google QUEST Q&A Labeling | NLP | 为问答内容的多个质量维度预测分数，考查多目标文本回归。 | 各目标的 Spearman 秩相关系数取平均 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/google-quest-challenge) |
| 2019 | IEEE-CIS Fraud Detection | 表格机器学习 | 针对在线交易输出欺诈概率，适合练习低基率分类与时间切分验证。 | ROC-AUC | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/ieee-fraud-detection/overview/evaluation) |
| 2019 | TensorFlow 2.0 Question Answering | NLP | 从资料页面中找到问题的长答案和短答案，并区分没有可回答片段的情况。 | 长短答案合并计算 Micro F1 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/tensorflow2-question-answering) |
| 2018 | Airbus Ship Detection Challenge | 计算机视觉 | 在卫星图像中定位并分割船只，预测每艘船对应的掩膜。 | 多 IoU 阈值 F2 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/airbus-ship-detection) |
| 2018 | Home Credit Default Risk | 表格机器学习 | 根据申请特征预测贷款违约风险，比较不同表格建模与验证方法。 | ROC-AUC | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/home-credit-default-risk) |
| 2018 | RSNA Pneumonia Detection Challenge | 计算机视觉 | 在胸部 X 光片中预测符合赛事标注定义的影像异常区域，提交检测框。 | 多 IoU 阈值平均精度（赛事定义） | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/rsna-pneumonia-detection-challenge/overview/evaluation) |
| 2018 | TalkingData AdTracking Fraud Detection Challenge | 计算广告 | 预测用户点击移动广告后是否会下载应用，练习由低频转化标签构建概率预估。 | ROC-AUC | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/talkingdata-adtracking-fraud-detection) |
| 2017 | Corporación Favorita Grocery Sales Forecasting | 时间序列与预测 | 给定历史销售和相关特征，预测门店中各商品的未来销量。 | NWRMSLE | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/favorita-grocery-sales-forecasting/overview/evaluation) |
| 2017 | Market Basket Analysis（Instacart） | 推荐系统 | 根据历史篮子预测用户下单时将再次购买哪些商品。 | 平均 F1 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/basket-analysis) |
| 2017 | Quora Question Pairs | NLP | 判断两个问题是否表达相同意图，输出语义重复的概率。 | Log Loss | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/quora-question-pairs) |
| 2017 | TensorFlow Speech Recognition Challenge | 语音与音频 | 从短音频识别语音指令，在指令关键词、未知词和静音类别间分类。 | 分类准确率 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/tensorflow-speech-recognition-challenge) |
| 2017 | Web Traffic Time Series Forecasting | 时间序列与预测 | 预测维基百科页面未来一段时间的每日访问量。 | SMAPE | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/web-traffic-time-series-forecasting) |
| 2016 | Expedia Hotel Recommendations | 推荐系统 | 根据酒店搜索和预订上下文，排序用户最可能预订的酒店类别。 | MAP@5 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/expedia-hotel-recommendations) |
| 2016 | Home Depot Product Search Relevance | 搜索与检索 | 根据搜索词与商品信息预测查询和商品之间的人工相关性分数。 | RMSE | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/home-depot-product-search-relevance/overview/evaluation) |
| 2016 | Outbrain Click Prediction | 计算广告 | 对同一展示中的多个推荐内容排序，预测最可能被点击的候选。 | MAP@12 | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/outbrain-click-prediction) |
| 2015 | Crowdflower Search Results Relevance | 搜索与检索 | 预测搜索查询对候选结果的离散相关性分级。 | 二次加权 Kappa | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/crowdflower-search-relevance/overview) |
| 2014 | Click-Through Rate Prediction（Avazu） | 计算广告 | 预测移动广告曝光被点击的概率，适合比较线性、交互特征与在线学习方法。 | Log Loss | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/avazu-ctr-prediction) |
| 2014 | Display Advertising Challenge（Criteo） | 计算广告 | 根据展示广告的特征预测点击概率，适合练习稀疏类别编码和概率校准。 | Log Loss | [Kaggle 官方竞赛页](https://www.kaggle.com/competitions/criteo-display-ad-challenge) |

<a id="series-tianchi"></a>

## 阿里云天池

| 年份 | 赛事或赛题 | 方向 | 任务 | 评测 | 原始来源 |
| --- | --- | --- | --- | --- | --- |
| 2026 | 第七届 CSIG 图像图形技术挑战赛 · 复杂工业场景异常检测 | 计算机视觉 | 在背景复杂且缺陷形态变化的工业图像中识别异常样本并定位缺陷。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/532482) |
| 2024 | Better Synth · 多模态大模型数据合成挑战赛 | 大模型 | 设计视觉与语言的合成训练样例，并以微调后模型的任务表现检查合成质量。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/532251) |
| 2024 | BetterMixture · 大模型微调数据混合挑战 | 大模型 | 在约束训练资源的条件下研究多类训练样例的选择和配比，改善模型微调效果。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/532174) |
| 2024 | SMP 2024 大模型图分析挑战赛 | 图学习 | 将图结构与文本任务结合，考察大模型对关系和结构信息的分析能力。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/532253) |
| 2024 | 第三届琶洲算法大赛 · GLM 法律行业大模型挑战 | 大模型 | 围绕法律领域设计问答和信息推理方案，并以赛方题目检验回答质量。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/532221) |
| 2024 | 阿里云天池大学生竞赛 · AI 赛道 | 其他 | 以赛题考察人工智能理论、建模基础与生成式模型应用，包括视觉、自然语言和推荐等方向。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/specials/university/student_competition_2024) |
| 2023 | FT-Data Ranker · 首届 Data-Juicer 大模型微调数据竞赛 | 大模型 | 为指定基座模型选择、清洗和组合微调样例，以模型在指定任务上的表现排名。赛事提供 1B 和 7B 两类模型赛道。 | 见赛题页 | [阿里云联合赛事公告](https://developer.aliyun.com/article/1353022) |
| 2022 | 2022 WAIC 黑客松 · 博世赛道 | 计算机视觉 | 训练一个能同时识别车道线和检测驾驶场景目标的视觉模型。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/532006/introduction) |
| 2021 | PAKDD 2021 第二届阿里云智能运维算法大赛 | 表格机器学习 | 根据机器监控记录预测大规模系统中的内存故障，考察预警模型的有效性与稳定性。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/531874/) |
| 2021 | 首届全球人工智能技术创新大赛 · PANDA 大场景多对象检测跟踪 | 计算机视觉 | 在大幅面场景视频中检测多对象，并跨帧维持对象轨迹。 | 见赛题页 | [大赛官网赛道二](https://gaiic.tianchi.aliyun.com/) |
| 2021 | 首届全球人工智能技术创新大赛 · 小布助手对话短文本语义匹配 | NLP | 给定两句简短对话查询，判断两者是否表达相同的语义。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/competition/entrance/531851/introduction) |
| 2020 | 零基础入门 NLP · 新闻文本分类 | NLP | 根据新闻文本预测所属主题，比较词表示和文档分类模型。 | Macro F1 | [天池学习赛赛题](https://tianchi.aliyun.com/competition/entrance/531810/introduction) |
| 2020 | 零基础入门数据挖掘 · 二手车交易价格预测 | 表格机器学习 | 利用车况、使用历史和其他结构化特征预测二手车交易价格。 | MAE | [天池学习赛赛题](https://tianchi.aliyun.com/competition/entrance/231784/introduction) |
| 2018 | IJCAI-18 阿里妈妈国际广告算法大赛 · 搜索广告转化率预估 | 计算广告 | 依据搜索词及广告上下文，预测一次搜索广告点击之后产生购买的概率。 | 见赛题页 | [官方赛题](https://tianchi.aliyun.com/markets/tianchi/ijcai2018) |

<a id="series-tencent-bigdata"></a>

## 腾讯大数据竞赛

| 年份 | 赛事或赛题 | 方向 | 任务 | 评测 | 原始来源 |
| --- | --- | --- | --- | --- | --- |
| 2022 | 中国高校计算机大赛 · 微信大数据挑战赛 | 计算机视觉 | 清华大学与腾讯微信事业群联合举办。利用视频画面、音频及文本信息预测短视频所属类别。 | 见赛题页 | [清华大学赛事公告](https://bigdata.tsinghua.edu.cn/Content/2022/04-22/1725121385.html) |
| 2021 | 中国高校计算机大赛 · 微信大数据挑战赛 | 推荐系统 | 清华大学与腾讯微信事业群联合举办。根据视频观看与交互历史预测点赞、收藏和转发等多种行为。 | 加权 uAUC | [官方赛题](https://developer.cloud.tencent.cn/competition/introduction/10010) |
| 2017 | 中国高校计算机大赛 · 轨迹模式识别大数据挑战赛 | 风控与安全 | 清华大学承办、腾讯安全平台部支持。根据鼠标轨迹判断互动来自正常操作还是异常脚本。 | 见赛题页 | [腾讯方舟计划赛事公告](https://developer.cloud.tencent.com/article/1067923) |

<a id="series-tencent-ads"></a>

## 腾讯广告大赛

| 年份 | 赛事或赛题 | 方向 | 任务 | 评测 | 原始来源 |
| --- | --- | --- | --- | --- | --- |
| 2026 | 腾讯广告算法大赛（KDD Cup 官方赛道） · 推荐系统统一建模 | 推荐系统 | 在统一推荐架构中联合利用行为序列和静态特征，验证模型的排序能力。 同时可从 KDD Cup 筛选。 | 见赛题页 | [腾讯赛事公告](https://cloud.tencent.com/developer/news/3700707) |
| 2025 | 腾讯广告算法大赛 · 全模态生成式推荐 | 推荐系统 | 将用户交互序列和候选内容的多模态特征结合，用生成式推荐模型预测后续互动对象。 | 见赛题页 | [赛事方论文](https://arxiv.org/abs/2604.04976) |
| 2021 | 腾讯广告算法大赛 · 多模态视频广告标签 | 计算机视觉 | 根据画面、声音和文字等线索为整段广告视频预测多个标签。 | 见赛题页 | [联合学术会议官方赛程](https://2021.acmmm.org/documents/ACMMM21_Full_Technical_Program_15_2.pdf#page=75) |
| 2021 | 腾讯广告算法大赛 · 视频广告秒级语义解析 | 计算机视觉 | 识别广告视频中语义段落的时间边界，并为各段分配多个内容标签。 | 见赛题页 | [官方赛题](https://developer.cloud.tencent.cn/competition/introduction/10006) |
| 2020 | 腾讯广告算法大赛 · 广告受众基础属性预估 | 计算广告 | 将稀疏的广告交互序列作为输入，完成受众基础属性的分类预测。 | 见赛题页 | [CCF 多媒体专委会赛事公告](https://tc.ccf.org.cn/tcmt/cyhz/zjqy/2023-11-09/797881.shtml) |
| 2019 | 腾讯广告算法大赛 · 广告曝光预估 | 计算广告 | 预测指定投放条件下次日的曝光量，同时检查预估结果随出价变化的单调性。 | SMAPE 与出价单调性加权得分 | [组委会参赛手册](https://appmedia.gtimg.com/media/algo.qq.com/2019/guide/guide_book_zh.pdf) |
| 2018 | 第二届腾讯广告算法大赛 · Lookalike 相似人群拓展 | 计算广告 | 从已知种子人群提取共有特征，对候选样本进行相似性排序。 | 见赛题页 | [高校发布的赛事通知](https://www.suibe.edu.cn/sdblab/2018/0616/c7047a60069/page.htm) |
| 2017 | 首届腾讯社交广告高校算法大赛 · 移动 App 广告转化率预估 | 计算广告 | 给定移动应用广告的历史交互，预测点击后发生转化的概率。 | 见赛题页 | [参赛高校赛事报道](https://www.nju.edu.cn/info/3191/188751.htm) |

<a id="series-recsys"></a>

## ACM RecSys Challenge

| 年份 | 赛事或赛题 | 方向 | 任务 | 评测 | 原始来源 |
| --- | --- | --- | --- | --- | --- |
| 2026 | RecSys Challenge 2026 · Music-CRS 对话式音乐推荐 | 推荐系统 | 根据多轮对话和用户上下文输出排序后的歌曲推荐，同时生成自然语言回复。 | 见赛题页 | [ACM RecSys 2026 官方赛题](https://recsys.acm.org/recsys26/challenge/) |
| 2025 | RecSys Challenge 2025 · 通用用户表征 | 推荐系统 | 为用户提交可复用的向量表征，由评测系统在多个下游任务上训练和评估。 | 多个下游任务的汇总得分 | [ACM RecSys 2025 官方赛题](https://recsys.acm.org/recsys25/challenge/) |
| 2024 | RecSys Challenge 2024 · Ekstra Bladet 新闻推荐 | 推荐系统 | 用新闻行为和文章信息做个性化新闻排序，了解新闻时效性与推荐评估的关系。 | 见赛题页 | [ACM RecSys 2024 官方赛题](https://recsys.acm.org/recsys24/challenge/) |
| 2023 | RecSys Challenge 2023 · ShareChat 广告深层转化 | 计算广告 | 在隐私约束下对广告漏斗后段的行为建模，关注从曝光到点击以及更深层转化的预测问题。 | 见赛题页 | [ACM RecSys 2023 官方赛题](https://recsys.acm.org/recsys23/challenge/) |
| 2022 | RecSys Challenge 2022 · Dressipi 时尚商品会话推荐 | 推荐系统 | 利用一个会话内的商品浏览序列和商品属性，从候选商品中预测最终购买的商品。 | 见赛题页 | [ACM RecSys 2022 官方赛题](https://recsys.acm.org/recsys22/challenge/) |
| 2019 | RecSys Challenge 2019 · trivago 酒店推荐 | 推荐系统 | 根据旅游搜索会话及其上下文，对展示的住宿候选排序，预测用户接下来会点出到预订网站的住宿。 | 见赛题页 | [ACM RecSys 2019 官方赛题](https://recsys.acm.org/recsys19/challenge/) |
| 2018 | RecSys Challenge 2018 · Spotify 歌单续写 | 推荐系统 | 给出歌单标题和部分歌曲，预测应补入同一歌单的曲目并排序。 | 见赛题页 | [ACM RecSys 2018 官方赛题](https://recsys.acm.org/recsys18/challenge/) |
