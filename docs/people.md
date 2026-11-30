# 人物目录

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/?view=people#library) · [只看大模型人物](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=llm#library) · [回到仓库首页](../README.md)

共收录 110 位，其中大模型专题 60 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。

[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)

<a id="llm"></a>

## 大模型人物

[架构与预训练](#model-architecture) · [指令微调、对齐与推理](#training-alignment) · [RAG、智能体与评测](#retrieval-agents-evaluation) · [推理系统与模型工程](#inference-systems) · [多模态与具身模型](#multimodal-models) · [中文模型与国内研发](#chinese-models)

<a id="model-architecture"></a>

### 架构与预训练

- **Ashish Vaswani**。《Attention Is All You Need》的八位共同作者之一。与团队设计并实现 Transformer，以自注意力替代序列建模中的循环结构。 [学术作者页](https://dblp.uni-trier.de/pid/26/9012.html) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- **Noam Shazeer**。Transformer 共同作者。率先与合作者系统研究可训练的稀疏 MoE 层，每个样本只激活部分专家，在控制计算量的同时扩大模型容量。 [个人主页](https://www.noamshazeer.com/) · [稀疏门控 MoE 论文](https://arxiv.org/abs/1701.06538)
- **Niki Parmar**。Transformer 共同作者，参与模型变体的实现和评估。随后与合作者提出 Image Transformer，将局部自注意力用于自回归图像生成。 [学术作者页](https://dblp.uni-trier.de/pid/202/2051.html) · [Image Transformer](https://proceedings.mlr.press/v80/parmar18a.html)
- **Jakob Uszkoreit**。Transformer 共同作者。在早期团队中探索用自注意力建立序列模型，这条思路最初通过机器翻译实验得到验证。 [历史档案](https://research.google.com/intl/en/pubs/author37567.html) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- **Llion Jones**。Transformer 共同作者之一，参与早期模型的实验和实现。后来共同创立 Sakana AI，继续从事模型研究。 [机构人物页](https://sakana.ai/company-info/) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- **Aidan N. Gomez**。Transformer 共同作者之一，参与早期模型和代码。后来共同创立 Cohere，推动大模型用于企业检索与生成场景。 [个人主页](https://gom.ai/) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- **Łukasz Kaiser**。Transformer 共同作者之一。后来参与提出 Reformer，探索用局部敏感哈希注意力与可逆层降低长序列建模开销。 [学术作者页](https://dblp.uni-trier.de/pid/39/1762.html) · [Reformer](https://arxiv.org/abs/2001.04451)
- **Illia Polosukhin**。Transformer 共同作者之一，参与早期模型实现和实验。后来共同创立 NEAR。 [个人主页](https://ilblackdragon.com/) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- **Ilya Sutskever**。与合作者提出用编码器与解码器把一个序列映射到另一个序列。后来参与 GPT-2 等大规模语言模型工作。 [历史档案](https://www.cs.toronto.edu/~ilya/) · [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215)
- **Alec Radford**。GPT 和 GPT-2 的第一作者。其公开作品还包括 CLIP 和 Whisper，分别把网络规模的监督信号用于图文表示和语音识别。 [个人开发主页](https://github.com/Newmu) · [GPT-2 项目](https://github.com/openai/gpt-2)
- **Jacob Devlin**。BERT 的第一作者。论文通过掩码语言建模训练双向 Transformer 编码器，并用微调把同一底座迁移到问答和文本分类。 [学术作者页](https://dblp.uni-trier.de/pid/116/0575.html) · [BERT 论文](https://aclanthology.org/N19-1423/)
- **Colin Raffel**。T5 论文第一作者。该工作把多类 NLP 任务统一成文本到文本，系统比较预训练目标、数据和迁移设置。 [个人主页](https://colinraffel.com/) · [T5 论文](https://jmlr.org/papers/v21/20-074.html)
- **Tom B. Brown**。GPT-3 论文第一作者，曾负责该模型的工程工作。论文研究如何在无需更新模型参数的情况下用提示和少量示例完成新任务。 [机构人物页](https://www.anthropic.com/company/leadership) · [GPT-3 论文](https://arxiv.org/abs/2005.14165)
- **Jared Kaplan**。与合作者实证研究了语言模型损失随模型规模、数据量和训练计算量变化的规律。 [机构人物页](https://physics-astronomy.jhu.edu/directory/jared-kaplan/) · [Scaling Laws for Neural Language Models](https://openai.com/index/scaling-laws-for-neural-language-models/)
- **Jordan Hoffmann**。Chinchilla 研究的第一作者。与团队比较固定训练算力下参数规模和训练数据量的分配，展示许多大型模型训练数据不足。 [个人主页](https://jhoffmann.org/) · [Chinchilla 原始研究](https://deepmind.google/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)
- **Arthur Mensch**。参与 Chinchilla 的算力最优训练研究。后来共同创立 Mistral AI，参与推出 Mistral 系列开放权重模型。 [机构人物页](https://mistral.ai/about/) · [Mistral 7B 论文](https://arxiv.org/abs/2310.06825)
- **Hugo Touvron**。LLaMA 与 Llama 2 论文的第一作者。LLaMA 研究比较不同模型规模，并验证在较多训练数据上训练较小模型的效果。 [机构人物页](https://ai.meta.com/people/810001457639122/hugo-touvron/) · [LLaMA 论文](https://arxiv.org/abs/2302.13971)
- **Aakanksha Chowdhery**。PaLM 论文第一作者。团队使用 Pathways 训练大规模稠密模型，并系统评估其在语言、推理和代码任务上的表现。 [个人主页](https://achowdhery.github.io/achowdhery-website/) · [PaLM 论文](https://www.jmlr.org/papers/v24/22-1144.html)
- **William Fedus**。Switch Transformer 第一作者。该工作以单专家路由简化稀疏 MoE 的通信和实现，研究如何把模型扩展到万亿参数规模。 [学术作者页](https://dblp.uni-trier.de/pid/207/8423.html) · [Switch Transformer 论文](https://www.jmlr.org/papers/v23/21-0998.html)

<a id="training-alignment"></a>

### 指令微调、对齐与推理

- **Dario Amodei**。Anthropic 共同创始人。参与早期语言模型 Scaling Laws 研究，也与合作者研究模型在训练中的风险与人类反馈。 [个人主页](https://darioamodei.com/) · [Scaling Laws for Neural Language Models](https://openai.com/index/scaling-laws-for-neural-language-models/)
- **Amanda Askell**。研究怎样通过微调塑造助手的行为，并将有帮助、诚实和无害等目标转成可训练、可评估的要求。 [个人主页](https://askell.io/) · [A General Language Assistant as a Laboratory for Alignment](https://arxiv.org/abs/2112.00861)
- **Chris Olah**。与合作者用电路分析的方法研究神经网络。Transformer Circuits 系列尝试把注意力头、特征与模型行为联系起来。 [个人主页](https://colah.github.io/) · [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html)
- **John Schulman**。PPO 论文第一作者。PPO 的裁剪目标限制策略更新幅度，后来被一些早期的语言模型 RLHF 方案采用。 [机构人物页](https://cdss.berkeley.edu/news/chatgpt-architect-berkeley-alum-john-schulman-his-journey-ai) · [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347)
- **Jan Leike**。参与 InstructGPT 和早期人类反馈强化学习研究。后续工作关注当模型能力超过监督者时，怎样获得仍然可靠的反馈。 [个人主页](https://jan.leike.name/) · [Deep Reinforcement Learning from Human Preferences](https://arxiv.org/abs/1706.03741)
- **Paul Christiano**。与合作者研究从人类对轨迹片段的比较中学习奖励模型，再用奖励训练策略。这为后来的语言模型偏好学习提供了方法。 [个人主页](https://paulfchristiano.com/) · [Learning from Human Preferences](https://openai.com/index/learning-from-human-preferences/)
- **Rafael Rafailov**。与合作者提出 DPO，将成对偏好直接写成策略优化损失，省去单独拟合奖励模型和在线策略优化的步骤。 [个人主页](https://rmrafailov.github.io/) · [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)
- **Jason Wei**。与合作者研究通过逐步推理示例提示模型，也参与 FLAN 指令微调工作，比较模型在未见任务上的零样本表现。 [个人主页](https://www.jasonwei.net/) · [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)
- **Hyung Won Chung**。《Scaling Instruction-Finetuned Language Models》的第一作者。工作系统比较指令微调在模型尺寸、任务规模和推理示例变化下的效果。 [个人主页](https://hwchung2.github.io/) · [Scaling Instruction-Finetuned Language Models](https://jmlr.org/papers/v25/23-0870.html)
- **Long Ouyang**。InstructGPT 论文第一作者。团队用人类示范微调语言模型，再根据人类偏好训练奖励模型并优化策略，研究如何让模型更好地遵循指令。 [学术作者页](https://dblp.uni-trier.de/pid/173/9522.html) · [InstructGPT 论文](https://arxiv.org/abs/2203.02155)
- **Edward J. Hu**。LoRA 的第一作者，与合作者提出冻结预训练权重、只训练低秩增量的适配方法。也参与 μP 参数化研究，探索怎样在不同宽度的网络间迁移训练设置。 [个人主页](https://edwardjhu.com/) · [LoRA 官方代码](https://github.com/microsoft/LoRA)

<a id="retrieval-agents-evaluation"></a>

### RAG、智能体与评测

- **Patrick Lewis**。RAG 论文第一作者。该工作把外部文档检索与序列生成结合，让模型回答知识型问题时能够使用可更新的文档索引。 [学术作者页](https://aclanthology.org/people/patrick-lewis/) · [RAG 论文](https://arxiv.org/abs/2005.11401)
- **Douwe Kiela**。参与提出 RAG，也研究如何用 Dynabench 等流程迭代构建评测数据，减少固定基准被模型逐渐过拟合的问题。 [个人主页](https://douwekiela.github.io/) · [Dynabench 论文](https://aclanthology.org/2021.naacl-main.324/)
- **Omar Khattab**。提出 ColBERT 的迟交互检索方法，并参与开发 DSPy，用可组合的模块和优化器搭建、调优语言模型程序。 [个人主页](https://omarkhattab.com/) · [DSPy 论文](https://arxiv.org/abs/2310.03714)
- **姚顺雨 Shunyu Yao**。ReAct 和 Tree of Thoughts 论文第一作者。前者交替生成推理与行动，后者让模型对多个中间思路进行搜索和评估。 [个人主页](https://ysymyth.github.io/) · [ReAct 项目](https://react-lm.github.io/)
- **Jim Fan**。参与 Voyager 与 MineDojo。在 Minecraft 中研究智能体如何用代码执行动作、保存可复用技能并持续探索。 [个人主页](https://jimfan.me/) · [Voyager 项目](https://voyager.minedojo.org/)
- **Percy Liang**。参与发起 Stanford CRFM 的 HELM，将场景、评测指标、提示和模型输出组织在可对照的评测框架里。 [个人主页](https://cs.stanford.edu/~pliang/) · [HELM](https://crfm.stanford.edu/helm/)
- **Tatsunori B. Hashimoto**。与合作者研究基础模型训练数据和评测，在 HELM 等工作中比较模型在准确率、校准与鲁棒性等维度的表现。 [个人主页](https://thashim.github.io/) · [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110)
- **Emily M. Bender**。研究语法工程、语言多样性与模型风险。与合作者讨论了用大规模网络语料训练语言模型时的数据偏差、成本和文档问题。 [个人主页](https://faculty.washington.edu/ebender/) · [On the Dangers of Stochastic Parrots](https://faculty.washington.edu/ebender/stochasticparrots/)
- **Timnit Gebru**。《Datasheets for Datasets》第一作者。论文建议随数据集发布采集过程、组成、用途和维护说明，以便研究者评估它在新任务上的适用性。 [机构人物页](https://carnegie.org/great-immigrants/timnit-gebru/) · [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)

<a id="inference-systems"></a>

### 推理系统与模型工程

- **Tri Dao**。FlashAttention 第一作者。该方法按块计算精确注意力，减少 GPU 显存与片上存储间的读写，从而降低长序列注意力的开销。 [个人主页](https://tridao.me/) · [FlashAttention](https://arxiv.org/abs/2205.14135)
- **Woosuk Kwon**。与合作者创建 vLLM。PagedAttention 将 KV Cache 按块管理，减少显存碎片，并支持在不同序列间共享部分 KV 块。 [个人主页](https://woosuk.me/) · [vLLM 原始论文](https://arxiv.org/abs/2309.06180)
- **郑联民 Lianmin Zheng**。SGLang 论文第一作者，研究怎样执行由多次模型调用组成的程序，并通过前缀缓存复用已计算的 KV 状态。 [个人主页](https://lmzheng.net/) · [SGLang 项目](https://sky.cs.berkeley.edu/project/sglang/)
- **韩松 Song Han**。与合作者研究剪枝、量化和高效部署。团队的 AWQ 工作使用激活统计识别量化时需要重点保护的权重通道。 [个人主页](https://hanlab.mit.edu/songhan) · [AWQ 论文](https://arxiv.org/abs/2306.00978)
- **Tim Dettmers**。QLoRA 第一作者。该方法冻结量化到 4 位的底座权重，以低秩适配器完成微调，在保持效果的同时降低显存需求。 [个人主页](https://timdettmers.com/) · [QLoRA 论文](https://arxiv.org/abs/2305.14314)
- **Ion Stoica**。参与 Ray、Spark 和 vLLM 等系统研究。Ray 为分布式机器学习提供任务与 Actor 抽象，vLLM 则面向语言模型推理服务。 [个人主页](https://people.eecs.berkeley.edu/~istoica/) · [Ray 原始论文](https://www.usenix.org/conference/osdi18/presentation/moritz)
- **Thomas Wolf**。Hugging Face 共同创始人，参与建设 Transformers 库和开放模型生态。Transformers 论文说明如何用通用 API 复用不同模型架构和预训练权重。 [个人主页](https://thomwolf.io/) · [Transformers 工具论文](https://aclanthology.org/2020.emnlp-demos.6/)
- **Andrej Karpathy**。发布 nanoGPT 与面向开发者的大模型教程。nanoGPT 提供可读的 GPT 训练与采样实现，便于对照学习模型结构和训练过程。 [个人主页](https://karpathy.ai/) · [nanoGPT](https://github.com/karpathy/nanoGPT)

<a id="multimodal-models"></a>

### 多模态与具身模型

- **Oriol Vinyals**。与合作者开展序列到序列学习和知识蒸馏研究，参与领导早期 Gemini 的技术研发。Gemini 报告介绍了模型在语言、视觉和音频等任务上的训练与评测。 [机构人物页](https://www.upc.edu/en/press-room/news/oriol-vinyals-honorary-doctoral-degree-upc-ai-allows-us-to-focus-on-asking-the-right-questions-to-advance-science) · [Gemini 技术报告](https://arxiv.org/abs/2312.11805)
- **Haotian Liu**。LLaVA 共同第一作者。项目把视觉编码器接到语言模型上，并使用视觉指令数据训练可进行图文对话的模型。 [个人主页](https://hliu.cc/) · [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485)
- **Junnan Li**。BLIP 和 BLIP-2 论文第一作者。BLIP-2 使用轻量 Q-Former 在冻结的图像编码器和语言模型之间传递视觉信息。 [个人开发主页](https://github.com/LiJunnan1992) · [BLIP-2 论文](https://proceedings.mlr.press/v202/li23q.html)
- **Moo Jin Kim**。OpenVLA 的共同第一作者。项目用机器人轨迹数据训练开放视觉语言动作模型，使模型能接收图像与语言并输出控制动作。 [个人主页](https://moojink.github.io/) · [OpenVLA](https://openvla.github.io/)
- **Kevin Black**。π0 的共同第一作者。项目将视觉语言预训练与流匹配动作生成结合，研究通用机器人策略如何跨任务迁移。 [个人主页](https://kevin.black/) · [π0 技术报告](https://arxiv.org/abs/2410.24164)

<a id="chinese-models"></a>

### 中文模型与国内研发

- **唐杰 Jie Tang**。研究知识图谱与数据挖掘，参与清华团队的 GLM、GLM-130B 与 ChatGLM 工作。相关论文展示了用缺失片段填充统一语言理解和生成的思路。 [个人主页](https://keg.cs.tsinghua.edu.cn/jietang/) · [GLM 论文](https://aclanthology.org/2022.acl-long.26/)
- **杜政晓 Zhengxiao Du**。GLM 与 GLM-130B 论文第一作者。GLM 使用自回归的缺失片段填充作为预训练目标，GLM-130B 将这一框架扩展到中英文大模型。 [个人主页](https://zxdu.xyz/) · [GLM-130B 项目](https://models.aminer.cn/glm-130b/index-cn.html)
- **刘知远 Zhiyuan Liu**。研究自然语言处理、知识图谱和基础模型，参与 OpenBMB 以及 MiniCPM 系列。MiniCPM 团队考察小语言模型的训练配方和规模规律。 [个人主页](https://nlp.csai.tsinghua.edu.cn/~lzy/) · [MiniCPM 论文](https://arxiv.org/abs/2404.06395)
- **杨植麟 Zhilin Yang**。参与 Transformer-XL 和 XLNet，研究怎样复用跨片段状态及通过排列目标改进语言模型预训练。后来共同创立月之暗面。 [个人主页](https://kimiyoung.github.io/) · [XLNet 论文](https://arxiv.org/abs/1906.08237)
- **林俊旸 Junyang Lin**。曾负责 Qwen 系列技术研发与开放权重发布。其主页记录了相关语言与视觉语言模型研究，Qwen 技术报告给出了团队成果及署名。 [个人主页](https://justinlin610.github.io/) · [Qwen 官方项目](https://github.com/QwenLM/Qwen)
- **周靖人 Jingren Zhou**。研究分布式数据处理，曾负责阿里云的技术研发。参与通义千问团队的公开研究，也在高校讲座中介绍过大规模基础模型建设。 [个人主页](https://www.cs.columbia.edu/~jrzhou/) · [Qwen3 技术报告](https://arxiv.org/abs/2505.09388)
- **郭达雅 Daya Guo**。DeepSeek-R1 署名第一作者。也参与 DeepSeek-Coder、DeepSeekMath 等项目。R1 论文研究如何使用强化学习训练语言模型的推理能力。 [个人主页](https://guoday.github.io/index.html) · [DeepSeek-R1 论文](https://www.nature.com/articles/s41586-025-09422-z)
- **梁文锋 Liang Wenfeng**。创立 DeepSeek。团队公开 DeepSeek-V3 和 DeepSeek-R1 等模型权重及技术报告，介绍稀疏架构、训练成本和推理模型的研发。 [机构人物页](https://zdpx.zju.edu.cn/news1.aspx?fl=301&id=52646) · [DeepSeek-V3 技术报告](https://arxiv.org/abs/2412.19437)

<a id="foundations"></a>

## 计算机、人工智能与机器学习

[计算理论与算法](#theory-and-algorithms) · [系统、编程语言与体系结构](#systems-and-programming) · [人工智能、知识表示与因果](#ai-foundations) · [机器学习、深度学习与强化学习](#classic-machine-learning) · [语言、视觉与机器人](#language-vision-robotics)

<a id="theory-and-algorithms"></a>

### 计算理论与算法

- **艾伦·图灵 Alan Turing**。用抽象机器刻画机械计算过程，并证明某些问题不能由这样的过程判定。这为理解计算机能解决什么问题打下了基础。 [历史档案](https://turingarchive.kings.cam.ac.uk/about-alan-turing) · [On Computable Numbers](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf)
- **阿达·洛夫莱斯 Ada Lovelace**。翻译关于巴贝奇分析机的文章并撰写详细注释。附注描述了计算伯努利数的步骤，也讨论了机器处理符号的可能性。 [历史档案](https://mathshistory.st-andrews.ac.uk/Biographies/Lovelace/) · [分析机与洛夫莱斯档案](https://www.computerhistory.org/babbage/adalovelace/)
- **克劳德·香农 Claude Shannon**。用熵衡量信息的不确定性，并刻画有噪声的通信信道在何种速率下可以可靠传输。早期也研究了布尔代数与开关电路的关系。 [历史档案](https://news.mit.edu/2001/shannon) · [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)
- **艾兹赫尔·戴克斯特拉 Edsger W. Dijkstra**。提出在非负权图上求单源最短路径的经典算法。其手稿还系统讨论了结构化编程、并发和程序正确性。 [历史档案](https://www.cs.utexas.edu/~EWD/) · [最短路径论文](https://doi.org/10.1007/BF01386390)
- **高德纳 Donald E. Knuth**。在《计算机程序设计艺术》中将算法实现与数学分析相结合。也是 TeX 排版系统的开发者。 [个人主页](https://www-cs-faculty.stanford.edu/~knuth/) · [The Art of Computer Programming](https://www-cs-faculty.stanford.edu/~knuth/taocp.html)
- **罗伯特·塔扬 Robert E. Tarjan**。用深度优先搜索设计图上的线性时间算法，包括强连通分量求解。也对并查集等数据结构的复杂度分析作出贡献。 [个人主页](https://www.cs.princeton.edu/~ret/) · [Depth-First Search and Linear Graph Algorithms](https://collaborate.princeton.edu/en/publications/depth-first-search-and-linear-graph-algorithms/)
- **Leslie G. Valiant**。提出 PAC 学习框架，以样本规模、误差与置信度定义学习问题。相关工作把学习的可行性转成可证明的问题。 [个人主页](https://people.seas.harvard.edu/~valiant/bio.htm) · [哈佛大学图灵奖报道](https://news.harvard.edu/gazette/story/2011/03/leslie-valiant-wins-turing-award/)
- **姚期智 Andrew Chi-Chih Yao**。奠定通信复杂性的一些基本模型，分析参与者为求解问题最少需要交换多少信息。也对随机计算与密码协议的理论作出贡献。 [机构人物页](https://iiis.tsinghua.edu.cn/en/People/Faculty/yaoqizhi.htm) · [清华大学图灵奖介绍](https://iiis.tsinghua.edu.cn/en/info/1020/2659.htm)

<a id="systems-and-programming"></a>

### 系统、编程语言与体系结构

- **约翰·冯·诺依曼 John von Neumann**。参与早期存储程序计算机的设计，并推动 IAS 电子计算机项目。程序与数据都存放在可寻址的存储中，这一思想影响了后继计算机。 [历史档案](https://www.ias.edu/scholars/john-von-neumann) · [IAS 电子计算机项目档案](https://www.ias.edu/ideas/electronic-computer-project)
- **格蕾丝·霍珀 Grace Hopper**。开发早期自动编程系统 A-0，推动以更接近英语的形式编写商业数据处理程序。此类工作影响了 COBOL 的设计和普及。 [历史档案](https://president.yale.edu/biography-grace-murray-hopper) · [霍珀口述历史](https://archive.computerhistory.org/resources/text/Oral_History/Hopper_Grace/102702026.05.01.pdf)
- **丹尼斯·里奇 Dennis M. Ritchie**。设计 C 语言，并和肯·汤普森等人共同开发 Unix。Unix 大量以 C 重写后，移植到不同硬件变得更容易。 [历史档案](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/index.html) · [The Development of the C Language](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html)
- **肯·汤普森 Ken Thompson**。参与创建 Unix，编写其早期实现，并设计了 B 语言。Unix 的工具组合与文件抽象深刻影响了后来的操作系统。 [机构人物页](https://computerhistory.org/profile/ken-thompson/) · [The Programming Language B](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/bintro.html)
- **芭芭拉·利斯科夫 Barbara Liskov**。通过 CLU 等研究说明如何用抽象数据类型隔离接口与实现。与 Jeannette Wing 形式化了行为子类型的可替换要求。 [机构人物页](https://www.csail.mit.edu/person/barbara-liskov) · [A Behavioral Notion of Subtyping](https://www.cs.cmu.edu/Groups/venari/subtype-toplas.html)
- **莱斯利·兰波特 Leslie Lamport**。提出描述分布式事件因果先后的逻辑时钟。也写作了 Paxos 共识算法与 TLA+ 形式化规格方面的代表性工作。 [个人主页](https://lamport.azurewebsites.net/) · [Time, Clocks, and the Ordering of Events](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)
- **弗朗西丝·艾伦 Frances E. Allen**。研究如何通过控制流与数据流分析发现优化机会，使编译器能够自动变换程序。她是首位获 ACM 图灵奖的女性。 [历史档案](https://women.acm.org/spotlight-on-frances-e-allen/) · [IBM 人物档案](https://www.ibm.com/history/frances-allen)
- **约翰·亨尼斯 John L. Hennessy**。参与推动 RISC 架构设计，并带领斯坦福 MIPS 项目。与帕特森合著的体系结构教材强调用可测量的性能讨论设计取舍。 [机构人物页](https://profiles.stanford.edu/john-hennessy) · [ACM 图灵奖获奖演讲](https://www.youtube.com/watch?v=3LVeEjsn8Ts)
- **戴维·帕特森 David A. Patterson**。参与 Berkeley RISC 与 RAID 研究。前者探索精简指令集，后者研究如何用磁盘阵列提高整体性能与可靠性。 [机构人物页](https://www2.eecs.berkeley.edu/Faculty/Homepages/patterson.html) · [ACM 图灵奖获奖演讲](https://www.youtube.com/watch?v=3LVeEjsn8Ts)
- **蒂姆·伯纳斯-李 Tim Berners-Lee**。在 CERN 提出并实现早期万维网，用网址、超文本与传输协议把不同服务器上的文档连接起来。之后创立万维网联盟 W3C。 [个人主页](https://www.w3.org/People/Berners-Lee/) · [CERN 万维网历史档案](https://home.cern/science/computing/the-birth-of-the-web)
- **林纳斯·托瓦兹 Linus Torvalds**。发起 Linux 内核项目，后来为内核协作开发 Git。Git 的分布式版本管理适合跨团队维护大型代码库。 [个人开发主页](https://github.com/torvalds) · [Linux 内核源码](https://github.com/torvalds/linux)
- **Jeff Dean**。参与开发 MapReduce。系统将大规模数据处理拆成 map 与 reduce，并由运行时负责数据分发、任务调度和故障恢复。 [机构人物页](https://cse.umn.edu/college/feature-stories/jeff-dean-googles-unsung-hero) · [MapReduce 论文](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/)
- **王选 Wang Xuan**。主持研制汉字激光照排系统，研究如何压缩存储高分辨率汉字字形并快速还原，推进了中文出版的数字化。 [历史档案](https://news.pku.edu.cn/info/7921/3164251.htm) · [北大照排成果档案](https://www.wict.pku.edu.cn/kxyj/kycg/1201844icst1222286.htm)

<a id="ai-foundations"></a>

### 人工智能、知识表示与因果

- **约翰·麦卡锡 John McCarthy**。参与发起达特茅斯人工智能研讨会，设计 Lisp，并研究怎样用逻辑表达知识、行动及其后果。 [历史档案](https://www-formal.stanford.edu/jmc/) · [Lisp 原始论文](https://www-formal.stanford.edu/jmc/recursive.html)
- **马文·明斯基 Marvin Minsky**。研究机器推理与知识表示，提出用框架表示典型情境和默认信息，也参与创办 MIT 的人工智能实验室。 [历史档案](https://www.media.mit.edu/people/minsky/overview/) · [框架理论原稿](https://dspace.mit.edu/entities/publication/0eca0164-cb5f-42de-8c86-43f54b23306d)
- **艾伦·纽厄尔 Allen Newell**。与 Herbert Simon 等人开发 Logic Theorist 与 General Problem Solver，用符号规则和启发式搜索模拟求解过程。 [历史档案](https://library.cmu.edu/about/news/2023-07/herb-simon-allen-newell-ai-cmu) · [The Logic Theory Machine](https://www.rand.org/pubs/papers/P868.html)
- **赫伯特·西蒙 Herbert A. Simon**。与合作者研究程序如何通过搜索完成证明和求解。有限理性研究探讨决策者怎样在信息和计算能力有限时作选择。 [历史档案](https://www.nobelprize.org/prizes/economic-sciences/1978/simon/biographical/) · [诺贝尔奖获奖事实](https://www.nobelprize.org/prizes/economic-sciences/1978/simon/facts/)
- **朱迪亚·珀尔 Judea Pearl**。推动以图结构表达条件独立关系，并为因果推断建立形式化方法，区分观察到的统计关系、主动干预和反事实。 [个人主页](https://bayes.cs.ucla.edu/jp_home.html) · [Causality](https://bayes.cs.ucla.edu/BOOK-2K/)
- **Stuart Russell**。研究智能体的推理、决策与学习。与 Peter Norvig 合著《Artificial Intelligence: A Modern Approach》，以智能体视角组织经典 AI 方法。 [个人主页](https://people.eecs.berkeley.edu/~russell/) · [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/)
- **Peter Norvig**。研究人工智能与自然语言处理。与 Stuart Russell 合著 AIMA，系统讲解搜索、逻辑、概率、学习和决策。 [个人主页](https://www.norvig.com/) · [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/)
- **Daphne Koller**。研究怎样用图结构表达复杂的概率关系，并高效进行推断与学习。与 Nir Friedman 合著概率图模型教材。 [个人主页](https://ai.stanford.edu/~koller/) · [Probabilistic Graphical Models](https://mitpress.mit.edu/9780262013192/probabilistic-graphical-models/)

<a id="classic-machine-learning"></a>

### 机器学习、深度学习与强化学习

- **杰弗里·辛顿 Geoffrey Hinton**。与合作者展示反向传播如何让多层网络学习内部表示，后来推进深度神经网络研究。2018 年与 Bengio、LeCun 共享 ACM 图灵奖。 [个人主页](https://www.cs.toronto.edu/~hinton/) · [Learning Representations by Back-Propagating Errors](https://doi.org/10.1038/323533a0)
- **约书亚·本吉奥 Yoshua Bengio**。与合作者提出神经概率语言模型，用词的分布式表示缓解离散 n-gram 的数据稀疏问题，是现代神经语言建模的重要先行工作。 [个人主页](https://yoshuabengio.org/) · [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html)
- **杨立昆 Yann LeCun**。与合作者发展用于手写字符识别的卷积网络，将局部感受野与共享权重用于端到端识别。 [机构人物页](https://engineering.nyu.edu/faculty/yann-lecun) · [Gradient-Based Learning Applied to Document Recognition](https://cs.nyu.edu/~yann/2010f-G22-2565-001/diglib/lecun-98.pdf)
- **John J. Hopfield**。提出利用神经网络状态的能量下降实现联想记忆。网络可以从不完整或含噪的输入恢复已存储的模式。 [机构人物页](https://www.nobelprize.org/prizes/physics/2024/hopfield/facts/) · [Hopfield 网络原始论文](https://authors.library.caltech.edu/records/w41x7-8bn13)
- **弗拉基米尔·万普尼克 Vladimir Vapnik**。与合作者建立统计学习的一些基本理论，并发展支持向量机，用间隔和核方法处理分类。这些研究将训练误差与泛化能力联系起来。 [机构人物页](https://www.engineering.columbia.edu/faculty-staff/directory/vladimir-vapnik) · [Support-Vector Networks](https://link.springer.com/article/10.1007/BF00994018)
- **Michael I. Jordan**。推动概率图模型与统计机器学习的发展。代表性工作总结了如何用较容易计算的分布近似复杂模型中的后验概率。 [个人主页](https://people.eecs.berkeley.edu/~jordan/) · [变分推断综述](https://doi.org/10.1023/A:1007665907178)
- **吴恩达 Andrew Ng**。研究机器学习与机器人控制，参与 Google Brain 早期大规模表示学习实验。其公开课程让广泛受众能够系统学习机器学习。 [个人主页](https://www.andrewng.org/) · [Building High-level Features Using Large Scale Unsupervised Learning](https://arxiv.org/abs/1112.6209)
- **周志华 Zhi-Hua Zhou**。系统研究集成学习中多个基学习器的组合，也关注弱监督学习。其教材介绍集成构建、差异性与组合策略。 [个人主页](https://cs.nju.edu.cn/zhouzh/) · [Ensemble Methods: Foundations and Algorithms](https://doi.org/10.1201/b12207)
- **理查德·萨顿 Richard S. Sutton**。提出时序差分学习的经典方法，通过相邻时间步的预测差更新价值估计。与 Andrew Barto 合著强化学习教材。 [机构人物页](https://www.amii.ca/people/richard-s-sutton) · [Reinforcement Learning: An Introduction](https://mitpress.ublish.com/book/reinforcement-learning-an-introduction-2)
- **Andrew G. Barto**。研究如何让学习系统从评价信号改进行为，参与发展 Actor-Critic 等经典思路。与 Richard Sutton 共享 2024 年 ACM 图灵奖。 [机构人物页](https://www.cics.umass.edu/about/directory/andrew-barto) · [Reinforcement Learning: An Introduction](https://mitpress.ublish.com/book/reinforcement-learning-an-introduction-2)
- **Ian Goodfellow**。与合作者提出生成对抗网络。生成器学习产生样本，判别器学习区分真实与生成样本，两者通过相互反馈共同训练。 [个人主页](https://www.iangoodfellow.com/) · [Generative Adversarial Networks](https://arxiv.org/abs/1406.2661)
- **David Silver**。参与领导 AlphaGo 和 AlphaZero 研究，将学习得到的策略、价值估计与蒙特卡洛树搜索结合，用于围棋等决策问题。 [个人主页](https://www.davidsilver.uk/) · [AlphaGo 论文](https://doi.org/10.1038/nature16961)
- **戴密斯·哈萨比斯 Demis Hassabis**。共同创立 DeepMind，参与推进 AlphaGo 等强化学习项目和 AlphaFold 蛋白质结构预测研究。与 John Jumper 因后者获得 2024 年诺贝尔化学奖的一部分。 [机构人物页](https://www.nobelprize.org/prizes/chemistry/2024/hassabis/facts/) · [AlphaFold 结构预测论文](https://doi.org/10.1038/s41586-021-03819-2)

<a id="language-vision-robotics"></a>

### 语言、视觉与机器人

- **李飞飞 Fei-Fei Li**。发起并领导 ImageNet 项目。大规模带标注的图像及配套评测促进了视觉算法的统一比较，也为早期深度卷积网络提供了训练数据。 [个人主页](https://cs.stanford.edu/people/feifeili/) · [ImageNet 数据集论文](https://collaborate.princeton.edu/en/publications/imagenet-a-large-scale-hierarchical-image-database/)
- **何恺明 Kaiming He**。与合作者提出 ResNet，用残差连接缓解深层网络的训练困难。也参与 Mask R-CNN 和掩码图像建模研究。 [个人主页](https://people.csail.mit.edu/kaiming/) · [ResNet 论文](https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html)
- **Jitendra Malik**。研究图像分组与识别。与 Jianbo Shi 提出的 Normalized Cuts 将图像分割表述为带权图上的切分问题。 [个人主页](https://people.eecs.berkeley.edu/~malik/) · [Normalized Cuts and Image Segmentation](https://people.eecs.berkeley.edu/~malik/papers/SM-ncut.pdf)
- **Christopher D. Manning**。推进统计和神经自然语言处理，参与建设 Stanford NLP 工具，也与合作者提出基于全局共现统计的 GloVe 词向量。 [个人主页](https://www-nlp.stanford.edu/~manning/) · [GloVe 论文](https://aclanthology.org/D14-1162/)
- **Dan Jurafsky**。研究语言、语音与社会计算。与 James H. Martin 合著《Speech and Language Processing》，覆盖语言建模、语音和对话等主题。 [个人主页](https://web.stanford.edu/~jurafsky/) · [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)
- **Yejin Choi**。研究自然语言中的常识推理，与合作者建设 ATOMIC 等数据资源，用意图、前提与后果等关系表达日常事件。 [个人主页](https://homes.cs.washington.edu/~yejin/) · [ATOMIC 论文](https://arxiv.org/abs/1811.00146)
- **Pieter Abbeel**。研究通过示范和反馈训练机器人。与 Andrew Ng 的学徒学习工作从专家演示中学习策略，并研究了奖励难以直接指定时的办法。 [个人主页](https://people.eecs.berkeley.edu/~pabbeel/) · [Apprenticeship Learning via Inverse Reinforcement Learning](https://ai.stanford.edu/~ang/papers/icml04-apprentice.pdf)
- **Chelsea Finn**。与合作者提出 MAML，学习能够用少量梯度更新适应新任务的初始化。后续研究把泛化与快速适应用于机器人学习。 [个人主页](https://ai.stanford.edu/~cbfinn/) · [MAML 论文](https://proceedings.mlr.press/v70/finn17a.html)
