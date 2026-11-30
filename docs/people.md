# 人物目录

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/?view=people#library) · [只看大模型人物](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=llm#library) · [按公司或实验室](people-by-team.md) · [领军人物与新一代](people-highlights.md) · [回到仓库首页](../README.md)

共收录 327 位，其中大模型专题 198 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。

[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)

<a id="llm"></a>

## 大模型人物

[架构与预训练](#model-architecture) · [指令微调、对齐与推理](#training-alignment) · [RAG、智能体与评测](#retrieval-agents-evaluation) · [推理系统与模型工程](#inference-systems) · [多模态与具身模型](#multimodal-models) · [中文模型与国内研发](#chinese-models)

<a id="model-architecture"></a>

### 架构与预训练

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=model-architecture#library)

- <a id="ppl001"></a>**Ashish Vaswani**。《Attention Is All You Need》的八位共同作者之一。与团队设计并实现 Transformer，以自注意力替代序列建模中的循环结构。 [学术作者页](https://dblp.uni-trier.de/pid/26/9012.html) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- <a id="ppl002"></a>**Noam Shazeer**。Transformer 共同作者。率先与合作者系统研究可训练的稀疏 MoE 层，每个样本只激活部分专家，在控制计算量的同时扩大模型容量。 [个人主页](https://www.noamshazeer.com/) · [Google Scholar](https://scholar.google.com/citations?user=wsGvgA8AAAAJ) · [稀疏门控 MoE 论文](https://arxiv.org/abs/1701.06538)
- <a id="ppl003"></a>**Niki Parmar**。Transformer 共同作者，参与模型变体的实现和评估。随后与合作者提出 Image Transformer，将局部自注意力用于自回归图像生成。 [学术作者页](https://dblp.uni-trier.de/pid/202/2051.html) · [Image Transformer](https://proceedings.mlr.press/v80/parmar18a.html)
- <a id="ppl004"></a>**Jakob Uszkoreit**。Transformer 共同作者。在早期团队中探索用自注意力建立序列模型，这条思路最初通过机器翻译实验得到验证。 [历史档案](https://research.google.com/intl/en/pubs/author37567.html) · [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- <a id="ppl005"></a>**Llion Jones**。Transformer 共同作者之一，参与早期模型的实验和实现。后来共同创立 Sakana AI，继续从事模型研究。 [机构人物页](https://sakana.ai/company-info/) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- <a id="ppl006"></a>**Aidan N. Gomez**。Transformer 共同作者之一，参与早期模型和代码。后来共同创立 Cohere，推动大模型用于企业检索与生成场景。 [个人主页](https://gom.ai/) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- <a id="ppl007"></a>**Łukasz Kaiser**。Transformer 共同作者之一。后来参与提出 Reformer，探索用局部敏感哈希注意力与可逆层降低长序列建模开销。 [学术作者页](https://dblp.uni-trier.de/pid/39/1762.html) · [Reformer](https://arxiv.org/abs/2001.04451)
- <a id="ppl008"></a>**Illia Polosukhin**。Transformer 共同作者之一，参与早期模型实现和实验。后来共同创立 NEAR。 [个人主页](https://ilblackdragon.com/) · [Google Scholar](https://scholar.google.com/citations?user=3SyxFIAAAAAJ) · [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)
- <a id="ppl009"></a>**Ilya Sutskever**。与合作者提出用编码器与解码器把一个序列映射到另一个序列。后来参与 GPT-2 等大规模语言模型工作。 [历史档案](https://www.cs.toronto.edu/~ilya/) · [Google Scholar](https://scholar.google.com/citations?user=x04W_mMAAAAJ) · [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215)
- <a id="ppl010"></a>**Alec Radford**。GPT 和 GPT-2 的第一作者。其公开作品还包括 CLIP 和 Whisper，分别把网络规模的监督信号用于图文表示和语音识别。 [个人开发主页](https://github.com/Newmu) · [GPT-2 项目](https://github.com/openai/gpt-2)
- <a id="ppl011"></a>**Jacob Devlin**。BERT 的第一作者。论文通过掩码语言建模训练双向 Transformer 编码器，并用微调把同一底座迁移到问答和文本分类。 [学术作者页](https://dblp.uni-trier.de/pid/116/0575.html) · [BERT 论文](https://aclanthology.org/N19-1423/)
- <a id="ppl012"></a>**Colin Raffel**。T5 论文第一作者。该工作把多类 NLP 任务统一成文本到文本，系统比较预训练目标、数据和迁移设置。 [个人主页](https://colinraffel.com/) · [T5 论文](https://jmlr.org/papers/v21/20-074.html)
- <a id="ppl013"></a>**Tom B. Brown**。GPT-3 论文第一作者，曾负责该模型的工程工作。论文研究如何在无需更新模型参数的情况下用提示和少量示例完成新任务。 [机构人物页](https://www.anthropic.com/company/leadership) · [GPT-3 论文](https://arxiv.org/abs/2005.14165)
- <a id="ppl014"></a>**Jared Kaplan**。与合作者实证研究了语言模型损失随模型规模、数据量和训练计算量变化的规律。 [机构人物页](https://physics-astronomy.jhu.edu/directory/jared-kaplan/) · [Google Scholar](https://scholar.google.com/citations?user=KNr3vb4AAAAJ) · [Scaling Laws for Neural Language Models](https://openai.com/index/scaling-laws-for-neural-language-models/)
- <a id="ppl015"></a>**Jordan Hoffmann**。Chinchilla 研究的第一作者。与团队比较固定训练算力下参数规模和训练数据量的分配，展示许多大型模型训练数据不足。 [个人主页](https://jhoffmann.org/) · [Google Scholar](https://scholar.google.com/citations?user=4A91qjAAAAAJ) · [Chinchilla 原始研究](https://deepmind.google/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)
- <a id="ppl016"></a>**Arthur Mensch**。参与 Chinchilla 的算力最优训练研究。后来共同创立 Mistral AI，参与推出 Mistral 系列开放权重模型。 [机构人物页](https://mistral.ai/about/) · [Mistral 7B 论文](https://arxiv.org/abs/2310.06825)
- <a id="ppl017"></a>**Hugo Touvron**。LLaMA 与 Llama 2 论文的第一作者。LLaMA 研究比较不同模型规模，并验证在较多训练数据上训练较小模型的效果。 [机构人物页](https://ai.meta.com/people/810001457639122/hugo-touvron/) · [LLaMA 论文](https://arxiv.org/abs/2302.13971)
- <a id="ppl018"></a>**Aakanksha Chowdhery**。PaLM 论文第一作者。团队使用 Pathways 训练大规模稠密模型，并系统评估其在语言、推理和代码任务上的表现。 [个人主页](https://achowdhery.github.io/achowdhery-website/) · [PaLM 论文](https://www.jmlr.org/papers/v24/22-1144.html)
- <a id="ppl019"></a>**William Fedus**。Switch Transformer 第一作者。该工作以单专家路由简化稀疏 MoE 的通信和实现，研究如何把模型扩展到万亿参数规模。 [学术作者页](https://dblp.uni-trier.de/pid/207/8423.html) · [Switch Transformer 论文](https://www.jmlr.org/papers/v23/21-0998.html)
- <a id="ppl118"></a>**刘大一恒 Dayiheng Liu**。研究多语种语言模型及大规模预训练，署名 PolyLM、Qwen2 与 Qwen3。2026 年阿里公开报道列为 Qwen 大语言模型项目负责人。 [个人主页](https://liudayiheng.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=pPLQrX4AAAAJ) · [Qwen2 技术报告](https://arxiv.org/abs/2407.10671)
- <a id="ppl123"></a>**An Yang**。参与 Qwen 基座与指令模型的研究。Qwen2 和 Qwen3 报告比较不同尺寸、架构及后训练设置下的模型表现。 [学术作者页](https://aclanthology.org/people/an-yang/) · [Qwen2 技术报告](https://arxiv.org/abs/2407.10671)
- <a id="ppl124"></a>**吴永辉 Yonghui Wu**。研究神经机器翻译与基础模型。Google 神经机器翻译系统论文介绍了使用子词建模、注意力和深层编码器解码器的部署方案。 [学术作者页](https://openalex.org/authors/A5010253402) · [Google Scholar](https://scholar.google.com/citations?user=bMWMlk4AAAAJ) · [Google's Neural Machine Translation System](https://arxiv.org/abs/1609.08144)
- <a id="ppl136"></a>**张宇 Yu Zhang**。参与 Kimi Linear。该架构让部分注意力层以门控状态更新处理长序列，并保留全注意力层，用于权衡长上下文能力和推理成本。 [个人主页](https://yzhang.site/) · [Google Scholar](https://scholar.google.com/citations?user=y3JK-1oAAAAJ) · [Kimi Linear](https://arxiv.org/abs/2510.26692)
- <a id="ppl138"></a>**Longguang Zhong**。参与 Kimi 的基座模型研究。Kimi K2 报告讨论 MoE、Muon 优化器和智能体后训练，Kimi Linear 另从注意力结构降低长上下文开销。 [个人主页](https://mrggls.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=7oUXmjYAAAAJ) · [Kimi K2 技术报告](https://arxiv.org/abs/2507.20534)
- <a id="ppl142"></a>**Aohan Zeng**。参与 ChatGLM 与 GLM-4.5、GLM-5 的模型研究。GLM-5 报告讨论稀疏注意力、训练效率以及对代码和智能体任务的评估。 [个人开发主页](https://github.com/Sengxian) · [Google Scholar](https://scholar.google.com/citations?user=STftvjoAAAAJ) · [GLM-5 技术报告](https://arxiv.org/abs/2602.15763)
- <a id="ppl147"></a>**Ziwei Chai**。研究预训练数据和模型蒸馏。个人主页记载与同事共同负责 GLM 数理数据管线，并负责 GLM-5 的同策略跨阶段蒸馏。 [个人主页](https://zwchai.com/) · [Google Scholar](https://scholar.google.com/citations?user=m9a1Uu0AAAAJ) · [GLM-5 技术报告](https://arxiv.org/abs/2602.15763)
- <a id="ppl160"></a>**吴华 Hua Wu**。长期研究自然语言处理与机器翻译。参与 ERNIE 3.0，用知识增强与多任务训练统一语言理解和生成。 [个人主页](https://wuhuanlp.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=9X2ThuAAAAAJ) · [ERNIE 3.0](https://arxiv.org/abs/2107.02137)
- <a id="ppl162"></a>**Xiaozhe Ren**。署名盘古 α。论文讨论自动并行如何支撑大规模中文自回归语言模型训练。 [学术作者页](https://dblp.org/pid/248/7679.html) · [盘古 α 技术报告](https://arxiv.org/abs/2104.12369)
- <a id="ppl167"></a>**王炳宁 Bingning Wang**。研究自然语言处理与预训练。署名 Baichuan 2 技术报告，报告介绍中文与英文语言模型的训练、对齐和评测。 [个人主页](https://www.bingning.wang/) · [Google Scholar](https://scholar.google.com/citations?user=wW00MTkAAAAJ) · [Baichuan 2 技术报告](https://arxiv.org/abs/2309.10305)
- <a id="ppl171"></a>**姜大昕 Daxin Jiang**。阶跃星辰联合创始人，署名 Step-3、Step-Audio。Step-3 用模型与推理系统协同设计控制解码成本。 [学术作者页](https://dblp.org/pid/77/5094.html) · [Step-3 技术报告](https://arxiv.org/abs/2507.19427)
- <a id="ppl172"></a>**Zili Wang**。参与阶跃星辰的基座模型训练。个人主页列出在 Step-3 负责数据和代码预训练的工作。 [个人主页](https://commencement.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=E9zWgmwAAAAJ) · [Step-3 技术报告](https://arxiv.org/abs/2507.19427)
- <a id="ppl179"></a>**Jonathan Frankle**。研究彩票假设，探索稠密神经网络中哪些稀疏子网络能够单独训练；在 MosaicML 与 Databricks 参与大语言模型研发。 [个人主页](https://jfrankle.com/) · [Google Scholar](https://scholar.google.com/citations?user=MlLJapIAAAAJ) · [The Lottery Ticket Hypothesis](https://arxiv.org/abs/1803.03635)
- <a id="ppl180"></a>**Noah A. Smith**。参与 Ai2 的 OLMo 项目，公开模型权重之外的训练代码、数据和评测流程，支持研究者复现语言模型训练。 [机构人物页](https://www.cs.washington.edu/people/faculty/noah-smith/) · [OLMo](https://arxiv.org/abs/2402.00838)
- <a id="ppl183"></a>**Yoav Shoham**。AI21 Labs 联合创始人。署名 Jamba，论文结合 Transformer 注意力、Mamba 状态空间层与混合专家，权衡长上下文与计算成本。 [个人主页](https://ai.stanford.edu/~shoham/) · [Jamba](https://arxiv.org/abs/2403.19887)
- <a id="ppl185"></a>**Guilherme Penedo**。参与 Falcon 训练并署名 RefinedWeb 数据集论文。工作关注如何清洗、过滤和去重网页数据来改善语言模型预训练。 [个人主页](https://guipenedo.com/) · [Google Scholar](https://scholar.google.com/citations?user=L-jmoJYAAAAJ) · [RefinedWeb](https://arxiv.org/abs/2306.01116)
- <a id="ppl191"></a>**罗福莉 Fuli Luo**。小米 MiMo 大模型负责人。曾署名 DeepSeek-V2 和 V3，后参与 MiMo-V2-Flash 等工作，研究混合注意力、专家模型与推理效率。2026 年小米公开发布 MiMo-V2.6 系列。 [学术作者页](https://aclanthology.org/people/fuli-luo/) · [MiMo-V2-Flash 技术报告](https://arxiv.org/abs/2601.02780)
- <a id="ppl193"></a>**Jing Chang**。署名零一万物的 Yi 技术报告。该系列是从头训练的中英双语基础模型，报告涵盖数据、预训练、长上下文和多模态延伸。 [职业主页](https://cn.linkedin.com/in/jing-chang-02250057) · [Yi 技术报告](https://arxiv.org/abs/2403.04652)
- <a id="ppl194"></a>**Yuxin Tian**。参与蚂蚁集团 inclusionAI 的模型预训练。Ling 与 Ring 2.6 报告聚焦稀疏模型的高效智能体能力和推理。 [个人主页](https://cs-yuxintian.github.io/) · [Ling and Ring 2.6 技术报告](https://arxiv.org/abs/2606.15079)
- <a id="ppl196"></a>**Yi Tay**。个人主页记载共同创立 Reka AI，并参与基础模型及 Gemini 的后训练研究。Reka 技术报告覆盖文本、图像、视频和音频输入。 [个人主页](https://www.yitay.net/about) · [Google Scholar](https://scholar.google.com/citations?user=VBclY_cAAAAJ) · [Reka Core、Flash 与 Edge](https://arxiv.org/abs/2404.12387)
- <a id="ppl197"></a>**Kang Min Yoo**。署名 HyperCLOVA X 技术报告。模型重点训练韩语及英语，报告还评估数学、代码和工具使用能力。 [学术作者页](https://aclanthology.org/people/kang-min-yoo/) · [HyperCLOVA X 技术报告](https://arxiv.org/abs/2404.01954)
- <a id="ppl198"></a>**Hyeongu Yun**。研究语言模型与指令训练，署名 LG AI Research 的 EXAONE 4.0，该报告讨论在一个模型中统一推理与非推理模式。 [学术作者页](https://dblp.org/pid/194/2671.html) · [EXAONE 4.0](https://arxiv.org/abs/2507.11407)
- <a id="ppl200"></a>**Xingwu Sun**。《Hunyuan-Large》第一作者。论文介绍混合专家路由、合成训练数据和 KV Cache 压缩，用于扩展大语言模型的训练与推理。 [学术作者页](https://aclanthology.org/people/xingwu-sun/) · [Hunyuan-Large 技术报告](https://arxiv.org/abs/2411.02265)
- <a id="ppl203"></a>**张祥雨 Xiangyu Zhang**。ShuffleNet 第一作者、ResNet 共同作者。前者用分组卷积与通道重排控制移动端视觉模型开销，后来署名阶跃星辰 Step-3 技术报告。 [学术作者页](https://dblp.org/rec/conf/cvpr/ZhangZLS18.html) · [Google Scholar](https://scholar.google.com/citations?user=yuB-cfoAAAAJ) · [ShuffleNet](https://arxiv.org/abs/1707.01083)
- <a id="ppl216"></a>**Harm de Vries**。参与 BigCode 的 StarCoder 与 StarCoder2。研究开放代码模型、训练数据集与跨编程语言评测。 [个人主页](https://www.harmdevries.com/) · [Google Scholar](https://scholar.google.com/citations?user=LWrdpCsAAAAJ) · [StarCoder2 与 The Stack v2](https://arxiv.org/abs/2402.19173)
- <a id="ppl221"></a>**Guillaume Lample**。共同创立 Mistral AI。早期共同提出跨语言语言模型预训练方法，通过翻译语言模型目标利用双语平行语料。 [个人开发主页](https://github.com/glample) · [Cross-lingual Language Model Pretraining](https://arxiv.org/abs/1901.07291)
- <a id="ppl222"></a>**代达劢 Damai Dai**。《DeepSeekMoE》第一作者。论文研究细粒度专家划分和共享专家隔离，帮助专家学习不同能力。 [学术作者页](https://aclanthology.org/people/damai-dai/) · [DeepSeekMoE](https://aclanthology.org/2024.acl-long.70/)
- <a id="ppl232"></a>**Nayeon Kim**。署名 Kakao 的 Kanana 报告，模型在韩语和英语上开展数据配比、预训练和指令微调实验。 [个人开发主页](https://github.com/ny1031) · [Google Scholar](https://scholar.google.com/citations?user=gucouBYAAAAJ) · [Kanana 技术报告](https://arxiv.org/abs/2502.18934)
- <a id="ppl233"></a>**Aaron Levine**。署名 RakutenAI-7B。报告讨论扩展日语词表和在日语语料上继续预训练，并公开模型评测结果。 [职业主页](https://www.linkedin.com/in/alevine0) · [RakutenAI-7B](https://arxiv.org/abs/2403.15484)
- <a id="ppl239"></a>**胡绳定 Shengding Hu**。《MiniCPM》第一作者，研究训练数据规模、超参数和训练策略如何影响小型语言模型。个人主页也列有在 DeepSeek 的持续学习研究。 [个人主页](https://shengdinghu.github.io/profile/index.html) · [Google Scholar](https://scholar.google.com/citations?user=ZfehPhAAAAAJ) · [MiniCPM](https://arxiv.org/abs/2404.06395)
- <a id="ppl241"></a>**郁博文 Bowen Yu**。个人主页列有通义千问团队的研究经历。参与 Qwen2.5 研发，报告介绍不同规模的基础模型、指令训练和应用评测。 [个人主页](https://yubowen-ph.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=oHoEp34AAAAJ) · [Qwen2.5 技术报告](https://arxiv.org/abs/2412.15115)
- <a id="ppl242"></a>**东昱晓 Yuxiao Dong**。署名 GLM 原始论文，研究怎样用自回归填空将语言理解和生成请求纳入同一种预训练目标。也从事图表示学习。 [个人主页](https://ericdongyx.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=dZJy8_8AAAAJ) · [GLM: General Language Model Pretraining](https://aclanthology.org/2022.acl-long.26/)
- <a id="ppl244"></a>**Loubna Ben Allal**。《SmolLM2》第一作者。研究如何为小参数语言模型选择高质量的预训练数据和训练配方，也参与开放代码模型开发。 [个人主页](https://loubnabnl.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=reU1i-sAAAAJ) · [SmolLM2](https://arxiv.org/abs/2502.02737)

<a id="training-alignment"></a>

### 指令微调、对齐与推理

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=training-alignment#library)

- <a id="ppl020"></a>**Dario Amodei**。Anthropic 共同创始人。参与早期语言模型 Scaling Laws 研究，也与合作者研究模型在训练中的风险与人类反馈。 [个人主页](https://darioamodei.com/) · [Google Scholar](https://scholar.google.com/citations?user=6-e-ZBEAAAAJ) · [Scaling Laws for Neural Language Models](https://openai.com/index/scaling-laws-for-neural-language-models/)
- <a id="ppl021"></a>**Amanda Askell**。研究怎样通过微调塑造助手的行为，并将有帮助、诚实和无害等目标转成可训练、可评估的要求。 [个人主页](https://askell.io/) · [Google Scholar](https://scholar.google.com/citations?user=NYOJzM4AAAAJ) · [A General Language Assistant as a Laboratory for Alignment](https://arxiv.org/abs/2112.00861)
- <a id="ppl022"></a>**Chris Olah**。与合作者用电路分析的方法研究神经网络。Transformer Circuits 系列尝试把注意力头、特征与模型行为联系起来。 [个人主页](https://colah.github.io/) · [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html)
- <a id="ppl023"></a>**John Schulman**。PPO 论文第一作者。PPO 的裁剪目标限制策略更新幅度，后来被一些早期的语言模型 RLHF 方案采用。 [机构人物页](https://cdss.berkeley.edu/news/chatgpt-architect-berkeley-alum-john-schulman-his-journey-ai) · [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347)
- <a id="ppl024"></a>**Jan Leike**。参与 InstructGPT 和早期人类反馈强化学习研究。后续工作关注当模型能力超过监督者时，怎样获得仍然可靠的反馈。 [个人主页](https://jan.leike.name/) · [Google Scholar](https://scholar.google.com/citations?user=beiWcokAAAAJ) · [Deep Reinforcement Learning from Human Preferences](https://arxiv.org/abs/1706.03741)
- <a id="ppl025"></a>**Paul Christiano**。与合作者研究从人类对轨迹片段的比较中学习奖励模型，再用奖励训练策略。这为后来的语言模型偏好学习提供了方法。 [个人主页](https://paulfchristiano.com/) · [Google Scholar](https://scholar.google.com/citations?user=B7oP0bIAAAAJ) · [Learning from Human Preferences](https://openai.com/index/learning-from-human-preferences/)
- <a id="ppl026"></a>**Rafael Rafailov**。与合作者提出 DPO，将成对偏好直接写成策略优化损失，省去单独拟合奖励模型和在线策略优化的步骤。 [个人主页](https://rmrafailov.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=TwABcRgAAAAJ) · [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)
- <a id="ppl027"></a>**Jason Wei**。与合作者研究通过逐步推理示例提示模型，也参与 FLAN 指令微调工作，比较模型在未见任务上的零样本表现。 [个人主页](https://www.jasonwei.net/) · [Google Scholar](https://scholar.google.com/citations?user=wA5TK_0AAAAJ) · [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)
- <a id="ppl028"></a>**Hyung Won Chung**。《Scaling Instruction-Finetuned Language Models》的第一作者。工作系统比较指令微调在模型尺寸、任务规模和推理示例变化下的效果。 [个人主页](https://hwchung2.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=1CAlXvYAAAAJ) · [Scaling Instruction-Finetuned Language Models](https://jmlr.org/papers/v25/23-0870.html)
- <a id="ppl108"></a>**Long Ouyang**。InstructGPT 论文第一作者。团队用人类示范微调语言模型，再根据人类偏好训练奖励模型并优化策略，研究如何让模型更好地遵循指令。 [学术作者页](https://dblp.uni-trier.de/pid/173/9522.html) · [InstructGPT 论文](https://arxiv.org/abs/2203.02155)
- <a id="ppl109"></a>**Edward J. Hu**。LoRA 的第一作者，与合作者提出冻结预训练权重、只训练低秩增量的适配方法。也参与 μP 参数化研究，探索怎样在不同宽度的网络间迁移训练设置。 [个人主页](https://edwardjhu.com/) · [LoRA 官方代码](https://github.com/microsoft/LoRA)
- <a id="ppl111"></a>**邵智宏 Zhihong Shao**。《DeepSeekMath》第一作者。团队在数学语料上继续预训练，并用 GRPO 研究怎样通过组内相对奖励优化解题策略。 [个人主页](https://zhihongshao.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=PZy4HEIAAAAJ) · [DeepSeekMath](https://arxiv.org/abs/2402.03300)
- <a id="ppl112"></a>**许润昕 Runxin Xu**。参与 DeepSeek 系列的基座训练与推理模型研究。R1 报告比较了直接强化学习与加入冷启动、后续对齐等阶段的训练路线。 [个人主页](https://runxinxu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=dRp21l4AAAAJ) · [DeepSeek-R1 技术报告](https://arxiv.org/abs/2501.12948)
- <a id="ppl113"></a>**朱琪豪 Qihao Zhu**。研究代码生成与可验证推理。参与 DeepSeek-Prover-V2，用子目标分解和 Lean 校验组织形式化证明的搜索与训练。 [个人主页](https://pkuzqh.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=TZUn02oAAAAJ) · [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801)
- <a id="ppl114"></a>**Huajian Xin**。研究用 Lean 检查神经模型生成的形式化证明。参与 DeepSeek-Prover 系列与 Seed-Prover 的研究。 [个人主页](https://xinhuajian.wordpress.com/) · [Google Scholar](https://scholar.google.com/citations?user=E5M9x8wAAAAJ) · [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801)
- <a id="ppl115"></a>**Peiyi Wang**。参与 DeepSeekMath 与 DeepSeek-R1。DeepSeekMath 报告给出了数学语料整理、监督训练和组相对策略优化的实验。 [个人开发主页](https://github.com/Wangpeiyi9979) · [DeepSeekMath](https://arxiv.org/abs/2402.03300)
- <a id="ppl116"></a>**Junxiao Song**。参与 DeepSeek 的数学推理与形式化证明研究。DeepSeek-Prover-V2 用非形式化推理拆解子目标，再由形式化工具检验证明。 [个人开发主页](https://github.com/junxiaosong) · [Google Scholar](https://scholar.google.com/citations?user=J95hmyQAAAAJ) · [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801)
- <a id="ppl119"></a>**郑楚杰 Chujie Zheng**。在 Qwen 研究强化学习扩展与后训练。个人主页列出负责同策略蒸馏团队的经历，以及推理和智能体方向的工作。 [个人主页](https://chujiezheng.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=55zBNgUAAAAJ) · [Qwen3 技术报告](https://arxiv.org/abs/2505.09388)
- <a id="ppl121"></a>**唐天一 Tianyi Tang**。研究大模型的人类偏好对齐，参与 Qwen2.5、QwQ 和 Qwen3。Qwen3 报告展示了将思考和直接输出两种模式放进同一模型的做法。 [个人主页](https://steventang1998.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=t1mRUvQAAAAJ) · [Qwen3 技术报告](https://arxiv.org/abs/2505.09388)
- <a id="ppl126"></a>**Mingxuan Wang**。从机器翻译和序列模型工程延伸到推理模型研究。署名 Seed1.5-Thinking，个人主页也列有 LightSeq 等训练和推理工作。 [个人主页](https://mingxuan.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=hOQ6G6EAAAAJ) · [Seed1.5-Thinking](https://arxiv.org/abs/2504.13914)
- <a id="ppl127"></a>**Xiangpeng Wei**。个人主页列有 Seed 的推理模型研发经历。Seed1.5-Thinking 报告介绍从可验证奖励到更复杂任务的强化学习训练和评测。 [个人主页](https://pemywei.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=KnLk78UAAAAJ) · [Seed1.5-Thinking](https://arxiv.org/abs/2504.13914)
- <a id="ppl137"></a>**Bowen Qu**。个人主页列有月之暗面后训练经历，研究多模态模型、工具参与的推理和智能体强化学习。 [个人主页](https://coobiw.site/) · [Google Scholar](https://scholar.google.com/citations?user=m8ttvBkAAAAJ) · [Kimi-VL 技术报告](https://arxiv.org/abs/2504.07491)
- <a id="ppl139"></a>**Chenzhuang Du**。参与 Kimi 的推理模型与视觉语言模型研究。k1.5 报告分析强化学习训练、长推理链和短推理链之间的关系。 [个人开发主页](https://github.com/duchenzhuang) · [Kimi k1.5](https://arxiv.org/abs/2501.12599)
- <a id="ppl140"></a>**Bofei Gao**。参与 Kimi k1.5 和 Kimi K2。k1.5 是月之暗面对大模型强化学习规模化和多模态推理的一次公开研究。 [个人开发主页](https://github.com/KbsdJames) · [Kimi k1.5](https://arxiv.org/abs/2501.12599)
- <a id="ppl145"></a>**Chengxing Xie**。研究大模型后训练和强化学习系统，参与 slime、SGLang 等工具。个人主页列为 GLM-4.5 与 GLM-5 的核心贡献者。 [个人主页](https://yitianlian.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=emzHNrIAAAAJ) · [GLM-5 技术报告](https://arxiv.org/abs/2602.15763)
- <a id="ppl149"></a>**Guojun Zhang**。研究大模型训练与优化。个人主页记载曾在 MiniMax 做后训练，署名 MiniMax-01，现有主页还列出后续研究经历。 [个人主页](https://gordon-guojun-zhang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=p8Y0xJEAAAAJ) · [MiniMax-01 技术报告](https://arxiv.org/abs/2501.08313)
- <a id="ppl151"></a>**Junteng Liu**。研究逻辑推理强化学习和搜索智能体。个人主页列有 MiniMax-M1 与 MiniMax-M2 的核心贡献经历。 [个人主页](https://vicent0205.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=tbK9jl4AAAAJ) · [MiniMax-M1 技术报告](https://arxiv.org/abs/2506.13585)
- <a id="ppl152"></a>**Aili Chen**。研究语言模型的逻辑推理和可验证奖励。署名 MiniMax-M1，也参与 Seed 的 Enigmata，后者以可自动验证的合成谜题训练推理模型。 [个人主页](https://sheep333c.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=FAJzMAQAAAAJ) · [MiniMax-M1 技术报告](https://arxiv.org/abs/2506.13585)
- <a id="ppl155"></a>**徐灿 Can Xu**。参与腾讯的混元语言模型研究，署名 Hunyuan-A13B。其早期 WizardLM 工作研究如何从简单指令自动构造更复杂的指令。 [个人主页](https://nlpxucan.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=5aiE_NcAAAAJ) · [Hunyuan-A13B 技术报告](https://arxiv.org/abs/2609.27284)
- <a id="ppl156"></a>**Chenjun Xiao**。研究强化学习中的探索、泛化与策略优化，参与 Kimi k1.5 和 Kimi K2 的推理模型研究。 [个人主页](https://chenjun-x.github.io/) · [Kimi k1.5](https://arxiv.org/abs/2501.12599)
- <a id="ppl177"></a>**Jimmy Ba**。与 Diederik P. Kingma 提出 Adam，用梯度一阶与二阶矩的滑动估计调整参数更新幅度。后来参与创建 xAI。 [个人主页](https://jimmylba.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=ymzxRhAAAAAJ) · [Adam](https://arxiv.org/abs/1412.6980)
- <a id="ppl190"></a>**Denny Zhou**。研究语言模型的推理能力。《Least-to-Most Prompting》通过分解复杂问题并逐步求解，分析组合泛化表现。 [个人主页](https://dennyzhou.github.io/) · [Least-to-Most Prompting](https://arxiv.org/abs/2205.10625)
- <a id="ppl243"></a>**Junxian He**。研究大模型的长程规划和推理，参与 MiniMax-M1 合作研究。技术报告探索在长推理链和工具任务上应用强化学习。 [个人主页](https://jxhe.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=BIFGeoUAAAAJ) · [MiniMax-M1 技术报告](https://arxiv.org/abs/2506.13585)
- <a id="ppl246"></a>**Yizhong Wang**。研究可复现的语言模型后训练。参与 Tülu 开放指令微调、偏好优化及强化学习配方，并在字节 Seed 研究通用智能体。 [个人主页](https://yizhongw.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=y5zpqdAAAAAJ) · [Tülu 3](https://arxiv.org/abs/2411.15124)
- <a id="ppl247"></a>**Chunting Zhou**。《LIMA》第一作者。研究在预训练后使用少量高质量指令样本，模型能否获得有用的对话行为。 [学术作者页](https://aclanthology.org/people/chunting-zhou/) · [LIMA: Less Is More for Alignment](https://arxiv.org/abs/2305.11206)
- <a id="ppl248"></a>**Yixin Nie**。参与 Llama 系列研究，并通过对抗式采集研究自然语言推断模型在难例上的泛化。 [个人主页](https://easonnie.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=g5QpITUAAAAJ) · [Adversarial NLI](https://arxiv.org/abs/1910.14599)

<a id="retrieval-agents-evaluation"></a>

### RAG、智能体与评测

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=retrieval-agents-evaluation#library)

- <a id="ppl029"></a>**Patrick Lewis**。RAG 论文第一作者。该工作把外部文档检索与序列生成结合，让模型回答知识型问题时能够使用可更新的文档索引。 [学术作者页](https://aclanthology.org/people/patrick-lewis/) · [RAG 论文](https://arxiv.org/abs/2005.11401)
- <a id="ppl030"></a>**Douwe Kiela**。参与提出 RAG，也研究如何用 Dynabench 等流程迭代构建评测数据，减少固定基准被模型逐渐过拟合的问题。 [个人主页](https://douwekiela.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=Q0piorUAAAAJ) · [Dynabench 论文](https://aclanthology.org/2021.naacl-main.324/)
- <a id="ppl031"></a>**Omar Khattab**。提出 ColBERT 的迟交互检索方法，并参与开发 DSPy，用可组合的模块和优化器搭建、调优语言模型程序。 [个人主页](https://omarkhattab.com/) · [Google Scholar](https://scholar.google.com/citations?user=Lwr5ozgAAAAJ) · [DSPy 论文](https://arxiv.org/abs/2310.03714)
- <a id="ppl032"></a>**姚顺雨 Shunyu Yao**。ReAct 与 Tree of Thoughts 论文第一作者，研究智能体如何推理、使用工具和搜索行动路径。曾在 OpenAI 参与 Operator、Deep Research，2025 年加入腾讯，2026 年起负责混元基础模型部。 [个人主页](https://ysymyth.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=qJBXk9cAAAAJ) · [ReAct 论文](https://arxiv.org/abs/2210.03629)
- <a id="ppl033"></a>**Jim Fan**。参与 Voyager 与 MineDojo。在 Minecraft 中研究智能体如何用代码执行动作、保存可复用技能并持续探索。 [个人主页](https://jimfan.me/) · [Voyager 项目](https://voyager.minedojo.org/)
- <a id="ppl034"></a>**Percy Liang**。参与发起 Stanford CRFM 的 HELM，将场景、评测指标、提示和模型输出组织在可对照的评测框架里。 [个人主页](https://cs.stanford.edu/~pliang/) · [Google Scholar](https://scholar.google.com/citations?user=pouyVyUAAAAJ) · [HELM](https://crfm.stanford.edu/helm/)
- <a id="ppl035"></a>**Tatsunori B. Hashimoto**。与合作者研究基础模型训练数据和评测，在 HELM 等工作中比较模型在准确率、校准与鲁棒性等维度的表现。 [个人主页](https://thashim.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=5ygiTwsAAAAJ) · [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110)
- <a id="ppl036"></a>**Emily M. Bender**。研究语法工程、语言多样性与模型风险。与合作者讨论了用大规模网络语料训练语言模型时的数据偏差、成本和文档问题。 [个人主页](https://faculty.washington.edu/ebender/) · [On the Dangers of Stochastic Parrots](https://faculty.washington.edu/ebender/stochasticparrots/)
- <a id="ppl037"></a>**Timnit Gebru**。《Datasheets for Datasets》第一作者。论文建议随数据集发布采集过程、组成、用途和维护说明，以便研究者评估它在新任务上的适用性。 [机构人物页](https://carnegie.org/great-immigrants/timnit-gebru/) · [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- <a id="ppl120"></a>**Kaixin Li**。个人主页记载曾在 Qwen 研究实习，参与视觉语言模型与代码模型开发，涉及 Qwen-VL、Qwen3.5 和 Qwen-Coder。 [个人主页](https://likaixin2000.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=crl_1igAAAAJ) · [Qwen3-VL 技术报告](https://arxiv.org/abs/2511.21631)
- <a id="ppl129"></a>**Zihao Wang**。研究面向通用任务的智能体，包括计算机操作与实时游戏。个人主页列有 Game-TARS 等项目，并署名 Seed1.5-VL 报告。 [个人主页](https://zhwang4ai.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=I0D-EgQAAAAJ) · [Seed1.5-VL 技术报告](https://arxiv.org/abs/2505.07062)
- <a id="ppl154"></a>**Binyuan Hui**。从事代码大模型的预训练、后训练与代码智能体研究。《Qwen2.5-Coder 技术报告》讨论代码数据训练和多语言编程能力。 [个人主页](https://huybery.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=RBb3ItMAAAAJ) · [Qwen2.5-Coder 技术报告](https://arxiv.org/abs/2409.12186)
- <a id="ppl157"></a>**Xiao Liu**。《WebGLM》第一作者。研究如何接入网页检索、筛选证据，并让语言模型生成带引用的回答。 [个人开发主页](https://github.com/xiao9905) · [Google Scholar](https://scholar.google.com/citations?user=VKI8EhUAAAAJ) · [WebGLM](https://arxiv.org/abs/2306.07906)
- <a id="ppl168"></a>**Shitao Xiao**。《C-Pack》第一作者。论文给出中文通用向量训练资源、评估基准及 Embedding 模型，支撑语义检索与 RAG。 [个人开发主页](https://github.com/staoxiao) · [C-Pack / BGE](https://arxiv.org/abs/2309.07597)
- <a id="ppl174"></a>**Sébastien Bubeck**。参与 Microsoft Research 对早期 GPT-4 的能力评估，系统考察数学、代码等任务的表现及失误。也从事优化与机器学习理论研究。 [机构人物页](https://simons.berkeley.edu/people/sebastien-bubeck) · [Google Scholar](https://scholar.google.com/citations?user=V2Y1L4sAAAAJ) · [Sparks of Artificial General Intelligence](https://arxiv.org/abs/2303.12712)
- <a id="ppl178"></a>**Aravind Srinivas**。Perplexity 联合创始人。在伯克利读博期间研究视觉强化学习，CURL 用对比学习改善从像素中学习策略的样本效率。 [机构人物页](https://engineering.berkeley.edu/news/2025/03/berkeley-alum-wants-to-make-the-planet-smarter/) · [CURL](https://arxiv.org/abs/2004.04136)
- <a id="ppl204"></a>**秦禹嘉 Yujia Qin**。《ToolLLM》第一作者。研究怎样构建工具使用训练数据、检索 API 并在多步任务中组织工具调用。 [个人主页](https://yujia-qin.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=njm-G8wAAAAJ) · [ToolLLM](https://arxiv.org/abs/2307.16789)
- <a id="ppl205"></a>**Karl Luo**。带领小红书机器学习基础设施团队，服务搜索、广告和推荐。署名 OneModel，研究在一个排序模型里服务多个平台场景。 [个人主页](https://whitelok.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=tKJPx-oAAAAJ) · [OneModel 排序模型论文](https://arxiv.org/abs/2608.18606)
- <a id="ppl210"></a>**Jure Leskovec**。参与 PinSage，为 Pinterest 的十亿级推荐图采样邻居并训练图卷积网络。研究还涉及图表示、社交网络和生物网络。 [个人主页](https://cs.stanford.edu/people/jure/) · [PinSage 论文](https://arxiv.org/abs/1806.01973)
- <a id="ppl212"></a>**Mihajlo Grbovic**。参与 Airbnb 搜索排序和相似房源推荐。KDD 论文讨论用会话和预订记录学习房源向量，并利用近期行为做个性化。 [职业主页](https://www.linkedin.com/in/mihajlo-grbovic-a531b230) · [Real-time Personalization using Embeddings for Search Ranking at Airbnb](https://www.kdd.org/kdd2018/accepted-papers/view/real-time-personalization-using-embeddings-for-search-ranking-at-airbnb)
- <a id="ppl213"></a>**Rishabh Mehrotra**。在 Spotify 研究推荐系统如何兼顾听众、创作者和内容多样性。代表研究用多目标上下文老虎机调整推荐。 [个人主页](https://rishabhmehrotra.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=X9BKWWoAAAAJ) · [Recommendations in a Marketplace](https://research.atspotify.com/publications/recommendations-in-a-marketplace)
- <a id="ppl215"></a>**Deepak Agarwal**。研究大规模推荐、探索与利用，并与 Bee-Chung Chen 合著统计推荐方法教材。曾负责 Pinterest 的 AI，2025 年 LinkedIn 公告列为首席 AI 官。 [机构人物页](https://news.linkedin.com/2025/linkedin-welcomes-deepak-agarwal-as-new-chief-ai-officer) · [Statistical Methods for Recommender Systems](https://doi.org/10.1017/CBO9781139178707)
- <a id="ppl218"></a>**Mark Chen**。《Evaluating Large Language Models Trained on Code》第一作者。论文发布 HumanEval，用可执行测试评估语言模型生成 Python 函数的质量。 [机构人物页](https://openai.com/index/leadership-updates-march-2025/) · [Codex / HumanEval 论文](https://arxiv.org/abs/2107.03374)
- <a id="ppl220"></a>**Alexandr Wang**。共同创立 Scale AI，推动训练数据标注和模型评测服务。2025 年加入 Meta，负责其超级智能实验室。 [机构人物页](https://www.meta.com/about/leadership/alexandr-wang/) · [Scale AI 模型评测与 SEAL 项目](https://scale.com/research)
- <a id="ppl225"></a>**季逸超 Yichao Ji**。Manus 联合创始团队成员。公开文章以真实系统为例，讨论上下文缓存命中、工具状态管理及将文件系统作为外部记忆。 [个人主页](https://peakji.com/) · [Context Engineering for AI Agents](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- <a id="ppl226"></a>**肖弘 Hong Xiao**。Manus 创始团队成员，先推出 AI 助手 Monica，后推动能执行多步任务的通用智能体 Manus。 [机构人物页](https://qiming.hust.edu.cn/info/1417/3016.htm) · [Manus 智能体工程案例](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- <a id="ppl227"></a>**陈宇森 Yusen Chen**。2026 年公开报道介绍其出任钉钉及千问办公负责人，工作涉及办公智能体和企业软件中的 AI 应用。 [机构人物页](https://www.youtube.com/watch?v=fR6OD3TlpOw) · [千问办公公开访谈](https://app.myzaker.com/news/article.php?pk=6a7541a48e9f0921e24f045e)
- <a id="ppl228"></a>**Xavier Amatriain**。创立并领导 Netflix 的推荐、个性化与搜索算法团队。与同事公开介绍如何结合用户行为和内容信息来组织首页推荐。 [个人主页](https://amatria.in/) · [Google Scholar](https://scholar.google.com/citations?user=YYUK51oAAAAJ) · [Netflix Recommendations: Beyond the 5 Stars](https://netflixtechblog.com/netflix-recommendations-beyond-the-5-stars-part-2-d9b96aa399f5)
- <a id="ppl230"></a>**Michael Truell**。共同创立 Anysphere，产品 Cursor 把代码生成和多步智能体引入编辑器。公司技术报告介绍 Composer 模型的强化学习训练与推理速度。 [机构人物页](https://www.forbes.com/profile/michael-truell/) · [Cursor Composer 技术报告](https://cursor.com/blog/composer)
- <a id="ppl231"></a>**Boris Cherny**。Claude Code 创建者。Anthropic 的公开技术材料介绍为代码智能体配置项目规则、按任务使用工具及验证代码改动。 [个人开发主页](https://github.com/bcherny) · [Claude Code Best Practices](https://www.anthropic.com/research/claude-code-best-practices)
- <a id="ppl249"></a>**John Yang**。《SWE-agent》共同第一作者。研究如何设计文件浏览、编辑和命令工具，让模型处理实际代码仓库中的缺陷。 [个人主页](https://john-b-yang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=71G11ksAAAAJ) · [SWE-agent](https://arxiv.org/abs/2405.15793)
- <a id="ppl250"></a>**Ofir Press**。参与 SWE-bench 和 SWE-agent，研究怎样用真实软件仓库和问题单评估模型的补丁生成能力。 [个人主页](https://ofir.io/about/) · [Google Scholar](https://scholar.google.com/citations?user=LeHa8psAAAAJ) · [SWE-bench](https://arxiv.org/abs/2310.06770)
- <a id="ppl251"></a>**Kilian Lieret**。参与 SWE-agent，并在个人项目页记录代码智能体工具和真实软件工程评测。 [个人主页](https://www.lieret.net/) · [Google Scholar](https://scholar.google.com/citations?user=byA9yI0AAAAJ) · [SWE-agent](https://arxiv.org/abs/2405.15793)
- <a id="ppl255"></a>**Peitian Zhang**。参与智源 FlagEmbedding，署名 C-Pack，研究通用中文语义向量和可复现的检索基准。 [学术作者页](https://aclanthology.org/people/peitian-zhang/) · [C-Pack / BGE](https://arxiv.org/abs/2309.07597)

<a id="inference-systems"></a>

### 推理系统与模型工程

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=inference-systems#library)

- <a id="ppl038"></a>**Tri Dao**。FlashAttention 第一作者。该方法按块计算精确注意力，减少 GPU 显存与片上存储间的读写，从而降低长序列注意力的开销。 [个人主页](https://tridao.me/) · [Google Scholar](https://scholar.google.com/citations?user=NQRw0bQAAAAJ) · [FlashAttention](https://arxiv.org/abs/2205.14135)
- <a id="ppl039"></a>**Woosuk Kwon**。与合作者创建 vLLM。PagedAttention 将 KV Cache 按块管理，减少显存碎片，并支持在不同序列间共享部分 KV 块。 [个人主页](https://woosuk.me/) · [Google Scholar](https://scholar.google.com/citations?user=_AT3eUcAAAAJ) · [vLLM 原始论文](https://arxiv.org/abs/2309.06180)
- <a id="ppl040"></a>**郑联民 Lianmin Zheng**。SGLang 论文第一作者，研究怎样执行由多次模型调用组成的程序，并通过前缀缓存复用已计算的 KV 状态。 [个人主页](https://lmzheng.net/) · [Google Scholar](https://scholar.google.com/citations?user=_7Q8uIYAAAAJ) · [SGLang 项目](https://sky.cs.berkeley.edu/project/sglang/)
- <a id="ppl041"></a>**韩松 Song Han**。与合作者研究剪枝、量化和高效部署。团队的 AWQ 工作使用激活统计识别量化时需要重点保护的权重通道。 [个人主页](https://hanlab.mit.edu/songhan) · [Google Scholar](https://scholar.google.com/citations?user=E0iCaa4AAAAJ) · [AWQ 论文](https://arxiv.org/abs/2306.00978)
- <a id="ppl042"></a>**Tim Dettmers**。QLoRA 第一作者。该方法冻结量化到 4 位的底座权重，以低秩适配器完成微调，在保持效果的同时降低显存需求。 [个人主页](https://timdettmers.com/) · [QLoRA 论文](https://arxiv.org/abs/2305.14314)
- <a id="ppl043"></a>**Ion Stoica**。参与 Ray、Spark 和 vLLM 等系统研究。Ray 为分布式机器学习提供任务与 Actor 抽象，vLLM 则面向语言模型推理服务。 [个人主页](https://people.eecs.berkeley.edu/~istoica/) · [Ray 原始论文](https://www.usenix.org/conference/osdi18/presentation/moritz)
- <a id="ppl044"></a>**Thomas Wolf**。Hugging Face 共同创始人，参与建设 Transformers 库和开放模型生态。Transformers 论文说明如何用通用 API 复用不同模型架构和预训练权重。 [个人主页](https://thomwolf.io/) · [Transformers 工具论文](https://aclanthology.org/2020.emnlp-demos.6/)
- <a id="ppl045"></a>**Andrej Karpathy**。发布 nanoGPT 与面向开发者的大模型教程。nanoGPT 提供可读的 GPT 训练与采样实现，便于对照学习模型结构和训练过程。 [个人主页](https://karpathy.ai/) · [Google Scholar](https://scholar.google.com/citations?user=l8WuQJgAAAAJ) · [nanoGPT](https://github.com/karpathy/nanoGPT)
- <a id="ppl141"></a>**Songlin Yang**。研究高效序列模型和线性注意力实现。Flash Linear Attention 项目提供可训练的 GPU 算子，Kimi Linear 报告展示了相应架构在大模型中的使用。 [个人主页](https://sustcsonglin.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=1chlis0AAAAJ) · [Kimi Linear](https://arxiv.org/abs/2510.26692)
- <a id="ppl150"></a>**Weigao Sun**。研究线性注意力算子与序列并行。Lightning Attention-2 的分块实现用于降低长序列计算开销，相关技术被 MiniMax-01 报告采用。 [个人主页](https://weigao266.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=HGQ7pdkAAAAJ) · [Lightning Attention-2](https://arxiv.org/abs/2401.04658)
- <a id="ppl173"></a>**Bryan Catanzaro**。参与 Megatron-LM，将 Transformer 层的张量计算拆到多张 GPU，以扩展训练规模。其 NVIDIA 主页还记录多项应用深度学习工作。 [机构人物页](https://research.nvidia.com/labs/lpr/author/bryan-catanzaro/) · [Megatron-LM](https://arxiv.org/abs/1909.08053)
- <a id="ppl176"></a>**李沐 Mu Li**。参与创建 MXNet 深度学习框架，合著《Dive into Deep Learning》。同时研究训练系统和模型实现。 [个人主页](https://www.cs.cmu.edu/~muli/) · [Google Scholar](https://scholar.google.com/citations?user=Z_WrhK8AAAAJ) · [MXNet 论文](https://arxiv.org/abs/1512.01274)
- <a id="ppl184"></a>**Rameswar Panda**。研究高效机器学习和模型系统。参与 Granite Code 系列研究，覆盖代码生成、补全和不同规模的模型训练。 [个人主页](https://rpand002.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=_ySuu6gAAAAJ) · [Granite Code Models](https://arxiv.org/abs/2405.04324)
- <a id="ppl192"></a>**Yuxin Wu**。参与 Kimi 基础模型研发，也从事深度学习基础设施研究。Group Normalization 将特征通道分组，使归一化不依赖批大小。 [个人主页](https://ppwwyyxx.com/) · [Google Scholar](https://scholar.google.com/citations?user=mJQI-gUAAAAJ) · [Group Normalization](https://arxiv.org/abs/1803.08494)
- <a id="ppl237"></a>**贾扬清 Yangqing Jia**。《Caffe》第一作者。Caffe 将深度网络组件与训练实现模块化。后共同创立 Lepton AI，推动 GPU 资源调度和模型推理服务。 [个人开发主页](https://github.com/jiayq) · [Caffe 论文](https://arxiv.org/abs/1408.5093)
- <a id="ppl252"></a>**蔡天乐 Tianle Cai**。《Medusa》共同第一作者。通过多个解码头提出后续 Token，再批量验证候选序列，以减少自回归推理的串行开销。 [个人主页](https://ctlllll.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=CvwLRSMAAAAJ) · [Medusa](https://arxiv.org/abs/2401.10774)
- <a id="ppl253"></a>**Yutao Sun**。《RetNet》第一作者，研究把训练时的并行计算与推理时的递归状态结合，用不同实现形式减少解码开销。 [个人主页](https://sunyt32.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=apGDooYAAAAJ) · [Retentive Network](https://arxiv.org/abs/2307.08621)

<a id="multimodal-models"></a>

### 多模态与具身模型

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=multimodal-models#library)

- <a id="ppl110"></a>**Oriol Vinyals**。与合作者开展序列到序列学习和知识蒸馏研究，参与领导早期 Gemini 的技术研发。Gemini 报告介绍了模型在语言、视觉和音频等任务上的训练与评测。 [机构人物页](https://www.upc.edu/en/press-room/news/oriol-vinyals-honorary-doctoral-degree-upc-ai-allows-us-to-focus-on-asking-the-right-questions-to-advance-science) · [Gemini 技术报告](https://arxiv.org/abs/2312.11805)
- <a id="ppl046"></a>**Haotian Liu**。LLaVA 共同第一作者。项目把视觉编码器接到语言模型上，并使用视觉指令数据训练可进行图文对话的模型。 [个人主页](https://hliu.cc/) · [Google Scholar](https://scholar.google.com/citations?user=Xo6wfnQAAAAJ) · [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485)
- <a id="ppl047"></a>**Junnan Li**。BLIP 和 BLIP-2 论文第一作者。BLIP-2 使用轻量 Q-Former 在冻结的图像编码器和语言模型之间传递视觉信息。 [个人开发主页](https://github.com/LiJunnan1992) · [BLIP-2 论文](https://proceedings.mlr.press/v202/li23q.html)
- <a id="ppl048"></a>**Moo Jin Kim**。OpenVLA 的共同第一作者。项目用机器人轨迹数据训练开放视觉语言动作模型，使模型能接收图像与语言并输出控制动作。 [个人主页](https://moojink.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=ZKRs0oEAAAAJ) · [OpenVLA](https://openvla.github.io/)
- <a id="ppl049"></a>**Kevin Black**。π0 的共同第一作者。项目将视觉语言预训练与流匹配动作生成结合，研究通用机器人策略如何跨任务迁移。 [个人主页](https://kevin.black/) · [Google Scholar](https://scholar.google.com/citations?user=axX7PCwAAAAJ) · [π0 技术报告](https://arxiv.org/abs/2410.24164)
- <a id="ppl117"></a>**白帅 Shuai Bai**。个人主页列有 Qwen-VL 与视觉智能方向负责人经历。Qwen3-VL 报告介绍图像、视频与文本交错输入下的理解和定位能力。 [个人主页](https://shuaibai623.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=ylhI1JsAAAAJ) · [Qwen3-VL 技术报告](https://arxiv.org/abs/2511.21631)
- <a id="ppl122"></a>**Jialong Tang**。研究多语种大模型与实时翻译。个人主页列有全模态模型和 Qwen 实时翻译项目，并署名 Qwen3 技术报告。 [个人主页](https://tangjialong.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=J57FNKcAAAAJ) · [Qwen3 技术报告](https://arxiv.org/abs/2505.09388)
- <a id="ppl125"></a>**冯佳时 Jiashi Feng**。研究计算机视觉与视频生成。2025 年香港理工大学讲座将其介绍为字节视觉研究负责人，他也是 Seed1.5-VL 技术报告作者。 [个人主页](https://www.jiashifeng.com/) · [Google Scholar](https://scholar.google.com/citations?user=Q8iay0gAAAAJ) · [Seed1.5-VL 技术报告](https://arxiv.org/abs/2505.07062)
- <a id="ppl128"></a>**Yiyuan Zhang**。研究视觉语言模型的预训练和建模，个人主页列有 Seed1.5-VL、Seed 1.8 和 Seed 2.0 基座模型研发经历。 [个人主页](https://invictus717.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=KuYlJCIAAAAJ) · [Seed1.5-VL 技术报告](https://arxiv.org/abs/2505.07062)
- <a id="ppl130"></a>**林靖 Jing Lin**。参与 Seed3D 研究。Seed3D 2.0 报告关注几何、材质和可交互场景生成，让三维资产能够用于后续仿真。 [个人主页](https://jinglin7.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=SvaU2GMAAAAJ) · [Seed3D 2.0 技术报告](https://arxiv.org/abs/2605.13862)
- <a id="ppl131"></a>**Zibo Zhao**。研究基础模型的三维感知，以及三维资产的几何和纹理生成。个人主页列有负责部分 Hunyuan3D 系列模型研发的经历。 [个人主页](https://maikouuu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=x3EgqesAAAAJ) · [Hunyuan3D 2.0](https://arxiv.org/abs/2501.12202)
- <a id="ppl132"></a>**Zeqiang Lai**。研究可扩展的多模态生成模型，关注高保真三维内容。Hunyuan3D 2.0 将几何生成和纹理生成分成两个阶段。 [个人主页](https://zeqiang-lai.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=WUMu1KkAAAAJ) · [Hunyuan3D 2.0](https://arxiv.org/abs/2501.12202)
- <a id="ppl133"></a>**陈卓 Zhuo Chen**。个人主页列有混元 3D 流水线模型团队负责人经历。研究范围包括网格生成、统一三维多模态、UV 展开和动画。 [个人主页](https://chenzhuooooo.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=qTIpn-8AAAAJ) · [Hunyuan3D 2.0](https://arxiv.org/abs/2501.12202)
- <a id="ppl134"></a>**Zijian Zhang**。参与混元图像与视频生成研究。HunyuanVideo 报告记录大规模视频生成的时空压缩、模型训练及数据处理。 [个人开发主页](https://github.com/ckczzj) · [HunyuanVideo 技术报告](https://arxiv.org/abs/2412.03603)
- <a id="ppl135"></a>**Xianghui Yang**。研究三维内容生成与几何建模，参与 Hunyuan3D 2.0，报告讨论高分辨率几何和纹理资产的生成。 [个人主页](https://wi-sc.github.io/xianghui-yang/) · [Hunyuan3D 2.0](https://arxiv.org/abs/2501.12202)
- <a id="ppl143"></a>**Wenyi Hong**。研究视觉语言模型和视觉推理。GLM-4.5V 与 GLM-4.1V-Thinking 的报告介绍了视觉推理数据与强化学习训练。 [个人主页](https://wenyihong.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=JSEzrlwAAAAJ) · [GLM-4.5V 与 GLM-4.1V-Thinking](https://arxiv.org/abs/2507.01006)
- <a id="ppl144"></a>**Wendi Zheng**。参与双语基座 GLM-130B 和视频生成模型 CogVideoX。CogVideoX 研究时空压缩、视频扩散与可扩展的视频训练。 [个人开发主页](https://github.com/minkowski0125) · [CogVideoX](https://arxiv.org/abs/2408.06072)
- <a id="ppl146"></a>**齐济 Ji Qi**。研究多模态推理，参与 GLM-4.5V 与 GLM-4.1V-Thinking。相关报告评估图表、GUI 和其他需要同时理解图像与文字的任务。 [个人主页](https://qijimrc.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=vv6bZjMAAAAJ) · [GLM-4.5V 与 GLM-4.1V-Thinking](https://arxiv.org/abs/2507.01006)
- <a id="ppl153"></a>**Jialong Mai**。参与 MiniMax-Speech。论文介绍可学习的说话人编码器，用于只给一段参考语音时的文本转语音。 [学术作者页](https://dblp.uni-trier.de/pid/405/2352.html) · [MiniMax-Speech](https://arxiv.org/abs/2505.07916)
- <a id="ppl158"></a>**Zhuoyi Yang**。《CogVideoX》第一作者。论文讨论用三维时空压缩、专家 Transformer 和渐进式训练生成较长的高清视频。 [个人主页](https://yzy-thu.github.io/zhuoyiyang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=tgAt-gEAAAAJ) · [CogVideoX](https://arxiv.org/abs/2408.06072)
- <a id="ppl159"></a>**Yuanxin Liu**。个人主页记录在字节 Seed 和月之暗面的实习经历，公开研究涉及视频时序理解和视觉语言推理。 [个人主页](https://llyx97.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=pLOm4rYAAAAJ) · [Kimi K2.5 技术报告](https://arxiv.org/abs/2602.02276)
- <a id="ppl163"></a>**Kai Chen**。从计算机视觉工具链扩展到视觉语言模型研究。其代表作 MMDetection 将检测器的常用模块拆分，便于复现实验并比较不同算法。 [个人主页](https://chenkai.site/) · [Google Scholar](https://scholar.google.com/citations?user=eGD0b7IAAAAJ) · [MMDetection](https://arxiv.org/abs/1906.07155)
- <a id="ppl164"></a>**Zhe Chen**。《InternVL》第一作者。个人主页记录对 InternViT 视觉编码器预训练、多模态后训练及 InternVL 系列研发的分工。 [个人主页](https://czczup.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=j1rq_lYAAAAJ) · [InternVL](https://arxiv.org/abs/2312.14238)
- <a id="ppl165"></a>**Manyuan Zhang**。参与美团 LongCat 基础模型研究。个人主页列有视觉语言动作模型及世界动作模型研究，并署名 LongCat-Flash 报告。 [个人主页](https://manyuan97.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=ZYmcm0EAAAAJ) · [LongCat-Flash 技术报告](https://arxiv.org/abs/2509.01322)
- <a id="ppl166"></a>**Yunyao Mao**。在快手参与可灵视频生成研究。Kling-Omni 报告介绍多模态条件下的视频生成和编辑。 [个人主页](https://maoyunyao.github.io/personal-homepage/) · [Google Scholar](https://scholar.google.com/citations?user=uQJ7Df0AAAAJ) · [Kling-Omni 技术报告](https://arxiv.org/abs/2512.16776)
- <a id="ppl169"></a>**朱军 Jun Zhu**。研究概率机器学习与生成模型，参与 Vidu 文生视频研究，探索视频生成中的动作连贯性和画面一致性。 [个人主页](https://ml.cs.tsinghua.edu.cn/~jun/index.shtml) · [Vidu 技术报告](https://arxiv.org/abs/2405.04233)
- <a id="ppl170"></a>**何晓冬 Xiaodong He**。研究语言与视觉交互，署名京东 JoyAI-LLM Flash。报告围绕中等规模模型的 Token 使用效率、推理及工具调用展开。 [机构人物页](https://ee.washington.edu/people/xiaodong-he/) · [JoyAI-LLM Flash](https://arxiv.org/abs/2604.03044)
- <a id="ppl175"></a>**Brandon McKinzie**。Apple 的 MM1 报告首位作者。通过消融实验比较图像编码器、连接器和训练数据配比对多模态能力的影响。 [个人开发主页](https://github.com/mckinziebrandon) · [MM1 技术报告](https://machinelearning.apple.com/research/mm1-methods-analysis-insights)
- <a id="ppl181"></a>**Robin Rombach**。《High-Resolution Image Synthesis with Latent Diffusion Models》第一作者。论文在压缩后的潜空间中进行扩散建模，以降低高分辨率图像生成的计算开销。 [个人开发主页](https://github.com/rromb) · [Latent Diffusion Models](https://arxiv.org/abs/2112.10752)
- <a id="ppl182"></a>**Patrick Esser**。研究视觉表示和图像生成。《Taming Transformers》将图像压缩成离散表示，再用 Transformer 建模。 [个人开发主页](https://github.com/pesser) · [Taming Transformers](https://arxiv.org/abs/2012.09841)
- <a id="ppl186"></a>**Deepak Pathak**。研究智能体的自监督学习。提出基于预测误差的好奇心奖励，帮助智能体在外部奖励稀疏时进行探索，并参与创立机器人研究公司 Skild AI。 [个人主页](https://www.cs.cmu.edu/~dpathak/) · [Google Scholar](https://scholar.google.com/citations?user=AEsPCAUAAAAJ) · [Curiosity-driven Exploration](https://arxiv.org/abs/1705.05363)
- <a id="ppl187"></a>**Drago Anguelov**。参与 Waymo Open Dataset，论文介绍多传感器感知数据、标注及跨区域评测，代表自动驾驶模型研究中的数据路线。 [机构人物页](https://cap.csail.mit.edu/members/people/drago-anguelov) · [Waymo Open Dataset 论文](https://arxiv.org/abs/1912.04838)
- <a id="ppl188"></a>**Tim Brooks**。参与 OpenAI 的 Sora 视频生成研究，工作探索通过时空 Patch 与扩散 Transformer 建模跨时长、分辨率的视觉数据。 [个人主页](https://timothybrooks.com/research/) · [Google Scholar](https://scholar.google.com/citations?user=l9iNFaMAAAAJ) · [Video generation models as world simulators](https://openai.com/index/video-generation-models-as-world-simulators/)
- <a id="ppl189"></a>**Yang Song**。提出基于随机微分方程的分数生成模型框架，以统一理解加噪和反向生成过程。其后参与 OpenAI 的多模态模型研究。 [个人主页](https://yang-song.net/) · [Google Scholar](https://scholar.google.com/citations?user=o_J2CroAAAAJ) · [Score-Based Generative Modeling through SDEs](https://arxiv.org/abs/2011.13456)
- <a id="ppl195"></a>**刘聪 Cong Liu**。从事语音识别与交互研究。参与端到端语音识别论文，研究在转录中引入停顿、重音等韵律特征。 [机构人物页](https://www.ccf.org.cn/c/2019-01-21/660119.shtml) · [基于韵律特征辅助的端到端语音识别方法](https://www.joca.cn/CN/abstract/abstract25434.shtml)
- <a id="ppl199"></a>**Richard Zhang**。在 Adobe Research 从事生成模型和视觉研究。LPIPS 论文借助深度网络特征衡量图像感知相似性，常用于比较生成和图像复原结果。 [个人主页](https://richzhang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=LW8ze_UAAAAJ) · [LPIPS 论文](https://arxiv.org/abs/1801.03924)
- <a id="ppl201"></a>**曾妍 Yan Zeng**。《Make Pixels Dance》第一作者。研究图文预训练与视频生成，用文本和首尾图像引导动态视频。2026 年公开报道记录其在 Seedance 2.0 预训练中的分工。 [个人开发主页](https://github.com/zengyan-97) · [Make Pixels Dance](https://openaccess.thecvf.com/content/CVPR2024/html/Zeng_Make_Pixels_Dance_High-Dynamic_Video_Generation_CVPR_2024_paper.html)
- <a id="ppl202"></a>**周畅 Chang Zhou**。从阿里 M6 多模态模型到通义千问，再参与字节 Seed 的生成式视觉研发。M6 论文讨论用文本和图像共同预训练，实现理解与生成任务。 [学术作者页](https://aclanthology.org/people/chang-zhou/) · [M6 多模态预训练论文](https://arxiv.org/abs/2103.00823)
- <a id="ppl209"></a>**梅涛 Tao Mei**。创立智象未来并研究多模态生成。HiDream-I1 项目公开文本到图像模型，讨论高分辨率图像生成。 [个人主页](https://taomei.me/) · [Google Scholar](https://scholar.google.com/citations?user=7Yq4wf4AAAAJ) · [HiDream-I1 项目](https://github.com/HiDream-ai/HiDream-I1)
- <a id="ppl214"></a>**Sergey Tulyakov**。署名 SnapFusion，为手机端文生图设计高效扩散网络，并用蒸馏缩短采样过程。个人主页列有视频生成和生成式视觉研究。 [个人主页](https://stulyakov.com/) · [Google Scholar](https://scholar.google.com/citations?user=mgzXR0sAAAAJ) · [SnapFusion](https://arxiv.org/abs/2306.00980)
- <a id="ppl223"></a>**蒋路 Lu Jiang**。研究生成式视频模型和多模态表征。署名 VideoPoet 与 Seedance 1.0，前者使用自回归语言模型处理多种视频生成和编辑任务。 [个人主页](https://www.lujiang.info/) · [Google Scholar](https://scholar.google.com/citations?user=jIKjjSYAAAAJ) · [Seedance 1.0 技术报告](https://arxiv.org/abs/2506.09113)
- <a id="ppl224"></a>**Siyi Zhou**。《IndexTTS2》第一作者。报告探索在自回归语音合成中控制输出时长和情绪，同时保留说话人音色。 [学术作者页](https://dblp.org/pid/329/1118.html) · [IndexTTS2](https://arxiv.org/abs/2506.21619)
- <a id="ppl234"></a>**彭志辉 Zhihui Peng**。智元机器人联合创始团队成员，长期公开机器人软硬件工程项目。智元的 AgiBot World 工作展示了面向机器人操作的规模化数据采集平台。 [个人开发主页](https://github.com/peng-zhihui) · [AgiBot World Colosseo](https://arxiv.org/abs/2503.06669)
- <a id="ppl235"></a>**Xudong Lu**。《BlueLM-V-3B》第一作者。把视觉语言模型与移动端运行时一起优化，以较小模型在设备上处理图像输入。 [个人主页](https://lucky-lance.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=G9jWIggAAAAJ) · [BlueLM-V-3B](https://arxiv.org/abs/2411.10640)
- <a id="ppl236"></a>**王兴兴 Xingxing Wang**。创立宇树科技，推动四足和人形机器人研发。宇树开源的 Unitree RL Gym 提供在仿真中训练机器人控制策略的工具。 [机构人物页](https://www.unitree.com/about) · [Unitree RL Gym](https://github.com/unitreerobotics/unitree_rl_gym)
- <a id="ppl240"></a>**吴昊宁 Haoning Wu**。在月之暗面的个人主页列出视觉语言模型研发，研究细粒度视觉感知、视频推理和长上下文处理。 [个人主页](https://wuhaoning.com/) · [Kimi-VL 技术报告](https://arxiv.org/abs/2504.07491)
- <a id="ppl245"></a>**Zhe Gan**。署名 Apple 的 MM1 多模态预训练研究。个人主页公开在 Apple Foundation Models 负责多模态研究与模型落地。 [个人主页](https://zhegan27.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=E64XWyMAAAAJ) · [MM1 技术报告](https://arxiv.org/abs/2403.09611)
- <a id="ppl254"></a>**Haoran Wei**。《DeepSeek-OCR》第一作者，研究把长文本渲染为图像后如何用更少的视觉 Token 编码，以比较压缩率与识别效果。 [个人开发主页](https://huggingface.co/HaoranWei) · [DeepSeek-OCR](https://arxiv.org/abs/2510.18234)

<a id="chinese-models"></a>

### 中文模型与国内研发

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=chinese-models#library)

- <a id="ppl050"></a>**唐杰 Jie Tang**。研究知识图谱与数据挖掘，参与清华团队的 GLM、GLM-130B 与 ChatGLM 工作。相关论文展示了用缺失片段填充统一语言理解和生成的思路。 [个人主页](https://keg.cs.tsinghua.edu.cn/jietang/) · [GLM 论文](https://aclanthology.org/2022.acl-long.26/)
- <a id="ppl051"></a>**杜政晓 Zhengxiao Du**。GLM 与 GLM-130B 论文第一作者。GLM 使用自回归的缺失片段填充作为预训练目标，GLM-130B 将这一框架扩展到中英文大模型。 [个人主页](https://zxdu.xyz/) · [Google Scholar](https://scholar.google.com/citations?user=A8x07E0AAAAJ) · [GLM-130B 项目](https://models.aminer.cn/glm-130b/index-cn.html)
- <a id="ppl052"></a>**刘知远 Zhiyuan Liu**。研究自然语言处理、知识图谱和基础模型，参与 OpenBMB 以及 MiniCPM 系列。MiniCPM 团队考察小语言模型的训练配方和规模规律。 [个人主页](https://nlp.csai.tsinghua.edu.cn/~lzy/) · [Google Scholar](https://scholar.google.com/citations?user=dT0v5u0AAAAJ) · [MiniCPM 论文](https://arxiv.org/abs/2404.06395)
- <a id="ppl053"></a>**杨植麟 Zhilin Yang**。参与 Transformer-XL 和 XLNet，研究怎样复用跨片段状态及通过排列目标改进语言模型预训练。后来共同创立月之暗面。 [个人主页](https://kimiyoung.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=7qXxyJkAAAAJ) · [XLNet 论文](https://arxiv.org/abs/1906.08237)
- <a id="ppl054"></a>**林俊旸 Junyang Lin**。曾负责 Qwen 系列技术研发与开放权重发布。其主页记录了相关语言与视觉语言模型研究，Qwen 技术报告给出了团队成果及署名。 [个人主页](https://justinlin610.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=qp6IwtgAAAAJ) · [Qwen 官方项目](https://github.com/QwenLM/Qwen)
- <a id="ppl055"></a>**周靖人 Jingren Zhou**。研究分布式数据处理，曾负责阿里云的技术研发。参与通义千问团队的公开研究，也在高校讲座中介绍过大规模基础模型建设。 [个人主页](https://www.cs.columbia.edu/~jrzhou/) · [Qwen3 技术报告](https://arxiv.org/abs/2505.09388)
- <a id="ppl056"></a>**郭达雅 Daya Guo**。DeepSeek-R1、DeepSeek-Coder 和 DeepSeekMath 的核心作者之一，研究如何用强化学习提高代码与多步推理能力。2026 年公开报道记载其加入字节 Seed 研究智能体。 [个人主页](https://guoday.github.io/index.html) · [Google Scholar](https://scholar.google.com/citations?user=gCG4cPYAAAAJ) · [DeepSeek-R1 论文](https://www.nature.com/articles/s41586-025-09422-z)
- <a id="ppl057"></a>**梁文锋 Liang Wenfeng**。创立 DeepSeek。团队公开 DeepSeek-V3 和 DeepSeek-R1 等模型权重及技术报告，介绍稀疏架构、训练成本和推理模型的研发。 [机构人物页](https://zdpx.zju.edu.cn/news1.aspx?fl=301&id=52646) · [DeepSeek-V3 技术报告](https://arxiv.org/abs/2412.19437)
- <a id="ppl148"></a>**闫俊杰 Junjie Yan**。MiniMax 创始人。公司投资者关系页列为 CEO 兼 CTO，职责含制定人工智能研发战略。曾从事计算机视觉研究，署名 MiniMax-01、M1 和 MiniMax-Speech。 [机构人物页](https://ir.minimax.io/corporate-information/management) · [MiniMax-01 技术报告](https://arxiv.org/abs/2501.08313)
- <a id="ppl161"></a>**王海峰 Haifeng Wang**。从机器翻译和自然语言处理研究延伸到大规模知识增强预训练，署名百度的 ERNIE 3.0。 [个人主页](https://haifengwang.net/) · [Google Scholar](https://scholar.google.com/citations?user=jgy4jCAAAAAJ) · [ERNIE 3.0](https://arxiv.org/abs/2107.02137)
- <a id="ppl206"></a>**段亦涛 Yitao Duan**。清华讲座资料列为网易有道首席科学家。曾负责神经机器翻译研发，后带队研发教育大模型「子曰」，公开讲座介绍了教育应用中的建模与评估。 [学术作者页](https://dblp.org/pid/38/4164.html) · [有道 AIGC 技术报告](https://qzc.tsinghua.edu.cn/info/1075/6833.htm)

<a id="foundations"></a>

## 计算机、人工智能与机器学习

[计算理论与算法](#theory-and-algorithms) · [系统、编程语言与体系结构](#systems-and-programming) · [人工智能、知识表示与因果](#ai-foundations) · [机器学习、深度学习与强化学习](#classic-machine-learning) · [语言、视觉与机器人](#language-vision-robotics) · [搜索与信息检索](#information-retrieval) · [计算广告](#computational-advertising) · [推荐系统](#recommender-systems) · [自然语言处理（NLP）](#natural-language-processing) · [计算机视觉](#computer-vision) · [语音与音频](#speech-and-audio) · [图学习与数据挖掘](#graph-learning-and-mining)

<a id="theory-and-algorithms"></a>

### 计算理论与算法

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=theory-and-algorithms#library)

- <a id="ppl058"></a>**艾伦·图灵 Alan Turing**。用抽象机器刻画机械计算过程，并证明某些问题不能由这样的过程判定。这为理解计算机能解决什么问题打下了基础。 [历史档案](https://turingarchive.kings.cam.ac.uk/about-alan-turing) · [On Computable Numbers](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf)
- <a id="ppl059"></a>**阿达·洛夫莱斯 Ada Lovelace**。翻译关于巴贝奇分析机的文章并撰写详细注释。附注描述了计算伯努利数的步骤，也讨论了机器处理符号的可能性。 [历史档案](https://mathshistory.st-andrews.ac.uk/Biographies/Lovelace/) · [分析机与洛夫莱斯档案](https://www.computerhistory.org/babbage/adalovelace/)
- <a id="ppl060"></a>**克劳德·香农 Claude Shannon**。用熵衡量信息的不确定性，并刻画有噪声的通信信道在何种速率下可以可靠传输。早期也研究了布尔代数与开关电路的关系。 [历史档案](https://news.mit.edu/2001/shannon) · [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)
- <a id="ppl061"></a>**艾兹赫尔·戴克斯特拉 Edsger W. Dijkstra**。提出在非负权图上求单源最短路径的经典算法。其手稿还系统讨论了结构化编程、并发和程序正确性。 [历史档案](https://www.cs.utexas.edu/~EWD/) · [最短路径论文](https://doi.org/10.1007/BF01386390)
- <a id="ppl062"></a>**高德纳 Donald E. Knuth**。在《计算机程序设计艺术》中将算法实现与数学分析相结合。也是 TeX 排版系统的开发者。 [个人主页](https://www-cs-faculty.stanford.edu/~knuth/) · [The Art of Computer Programming](https://www-cs-faculty.stanford.edu/~knuth/taocp.html)
- <a id="ppl063"></a>**罗伯特·塔扬 Robert E. Tarjan**。用深度优先搜索设计图上的线性时间算法，包括强连通分量求解。也对并查集等数据结构的复杂度分析作出贡献。 [个人主页](https://www.cs.princeton.edu/~ret/) · [Depth-First Search and Linear Graph Algorithms](https://collaborate.princeton.edu/en/publications/depth-first-search-and-linear-graph-algorithms/)
- <a id="ppl064"></a>**Leslie G. Valiant**。提出 PAC 学习框架，以样本规模、误差与置信度定义学习问题。相关工作把学习的可行性转成可证明的问题。 [个人主页](https://people.seas.harvard.edu/~valiant/bio.htm) · [哈佛大学图灵奖报道](https://news.harvard.edu/gazette/story/2011/03/leslie-valiant-wins-turing-award/)
- <a id="ppl065"></a>**姚期智 Andrew Chi-Chih Yao**。奠定通信复杂性的一些基本模型，分析参与者为求解问题最少需要交换多少信息。也对随机计算与密码协议的理论作出贡献。 [机构人物页](https://iiis.tsinghua.edu.cn/en/People/Faculty/yaoqizhi.htm) · [清华大学图灵奖介绍](https://iiis.tsinghua.edu.cn/en/info/1020/2659.htm)

<a id="systems-and-programming"></a>

### 系统、编程语言与体系结构

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=systems-and-programming#library)

- <a id="ppl066"></a>**约翰·冯·诺依曼 John von Neumann**。参与早期存储程序计算机的设计，并推动 IAS 电子计算机项目。程序与数据都存放在可寻址的存储中，这一思想影响了后继计算机。 [历史档案](https://www.ias.edu/scholars/john-von-neumann) · [IAS 电子计算机项目档案](https://www.ias.edu/ideas/electronic-computer-project)
- <a id="ppl067"></a>**格蕾丝·霍珀 Grace Hopper**。开发早期自动编程系统 A-0，推动以更接近英语的形式编写商业数据处理程序。此类工作影响了 COBOL 的设计和普及。 [历史档案](https://president.yale.edu/biography-grace-murray-hopper) · [霍珀口述历史](https://archive.computerhistory.org/resources/text/Oral_History/Hopper_Grace/102702026.05.01.pdf)
- <a id="ppl068"></a>**丹尼斯·里奇 Dennis M. Ritchie**。设计 C 语言，并和肯·汤普森等人共同开发 Unix。Unix 大量以 C 重写后，移植到不同硬件变得更容易。 [历史档案](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/index.html) · [The Development of the C Language](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html)
- <a id="ppl069"></a>**肯·汤普森 Ken Thompson**。参与创建 Unix，编写其早期实现，并设计了 B 语言。Unix 的工具组合与文件抽象深刻影响了后来的操作系统。 [机构人物页](https://computerhistory.org/profile/ken-thompson/) · [The Programming Language B](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/bintro.html)
- <a id="ppl070"></a>**芭芭拉·利斯科夫 Barbara Liskov**。通过 CLU 等研究说明如何用抽象数据类型隔离接口与实现。与 Jeannette Wing 形式化了行为子类型的可替换要求。 [机构人物页](https://www.csail.mit.edu/person/barbara-liskov) · [A Behavioral Notion of Subtyping](https://www.cs.cmu.edu/Groups/venari/subtype-toplas.html)
- <a id="ppl071"></a>**莱斯利·兰波特 Leslie Lamport**。提出描述分布式事件因果先后的逻辑时钟。也写作了 Paxos 共识算法与 TLA+ 形式化规格方面的代表性工作。 [个人主页](https://lamport.azurewebsites.net/) · [Time, Clocks, and the Ordering of Events](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)
- <a id="ppl072"></a>**弗朗西丝·艾伦 Frances E. Allen**。研究如何通过控制流与数据流分析发现优化机会，使编译器能够自动变换程序。她是首位获 ACM 图灵奖的女性。 [历史档案](https://women.acm.org/spotlight-on-frances-e-allen/) · [IBM 人物档案](https://www.ibm.com/history/frances-allen)
- <a id="ppl073"></a>**约翰·亨尼斯 John L. Hennessy**。参与推动 RISC 架构设计，并带领斯坦福 MIPS 项目。与帕特森合著的体系结构教材强调用可测量的性能讨论设计取舍。 [机构人物页](https://profiles.stanford.edu/john-hennessy) · [ACM 图灵奖获奖演讲](https://www.youtube.com/watch?v=3LVeEjsn8Ts)
- <a id="ppl074"></a>**戴维·帕特森 David A. Patterson**。参与 Berkeley RISC 与 RAID 研究。前者探索精简指令集，后者研究如何用磁盘阵列提高整体性能与可靠性。 [机构人物页](https://www2.eecs.berkeley.edu/Faculty/Homepages/patterson.html) · [ACM 图灵奖获奖演讲](https://www.youtube.com/watch?v=3LVeEjsn8Ts)
- <a id="ppl075"></a>**蒂姆·伯纳斯-李 Tim Berners-Lee**。在 CERN 提出并实现早期万维网，用网址、超文本与传输协议把不同服务器上的文档连接起来。之后创立万维网联盟 W3C。 [个人主页](https://www.w3.org/People/Berners-Lee/) · [CERN 万维网历史档案](https://home.cern/science/computing/the-birth-of-the-web)
- <a id="ppl076"></a>**林纳斯·托瓦兹 Linus Torvalds**。发起 Linux 内核项目，后来为内核协作开发 Git。Git 的分布式版本管理适合跨团队维护大型代码库。 [个人开发主页](https://github.com/torvalds) · [Linux 内核源码](https://github.com/torvalds/linux)
- <a id="ppl077"></a>**Jeff Dean**。参与开发 MapReduce。系统将大规模数据处理拆成 map 与 reduce，并由运行时负责数据分发、任务调度和故障恢复。 [机构人物页](https://cse.umn.edu/college/feature-stories/jeff-dean-googles-unsung-hero) · [MapReduce 论文](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/)
- <a id="ppl078"></a>**王选 Wang Xuan**。主持研制汉字激光照排系统，研究如何压缩存储高分辨率汉字字形并快速还原，推进了中文出版的数字化。 [历史档案](https://news.pku.edu.cn/info/7921/3164251.htm) · [北大照排成果档案](https://www.wict.pku.edu.cn/kxyj/kycg/1201844icst1222286.htm)

<a id="ai-foundations"></a>

### 人工智能、知识表示与因果

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=ai-foundations#library)

- <a id="ppl079"></a>**约翰·麦卡锡 John McCarthy**。参与发起达特茅斯人工智能研讨会，设计 Lisp，并研究怎样用逻辑表达知识、行动及其后果。 [历史档案](https://www-formal.stanford.edu/jmc/) · [Lisp 原始论文](https://www-formal.stanford.edu/jmc/recursive.html)
- <a id="ppl080"></a>**马文·明斯基 Marvin Minsky**。研究机器推理与知识表示，提出用框架表示典型情境和默认信息，也参与创办 MIT 的人工智能实验室。 [历史档案](https://www.media.mit.edu/people/minsky/overview/) · [框架理论原稿](https://dspace.mit.edu/entities/publication/0eca0164-cb5f-42de-8c86-43f54b23306d)
- <a id="ppl081"></a>**艾伦·纽厄尔 Allen Newell**。与 Herbert Simon 等人开发 Logic Theorist 与 General Problem Solver，用符号规则和启发式搜索模拟求解过程。 [历史档案](https://library.cmu.edu/about/news/2023-07/herb-simon-allen-newell-ai-cmu) · [The Logic Theory Machine](https://www.rand.org/pubs/papers/P868.html)
- <a id="ppl082"></a>**赫伯特·西蒙 Herbert A. Simon**。与合作者研究程序如何通过搜索完成证明和求解。有限理性研究探讨决策者怎样在信息和计算能力有限时作选择。 [历史档案](https://www.nobelprize.org/prizes/economic-sciences/1978/simon/biographical/) · [诺贝尔奖获奖事实](https://www.nobelprize.org/prizes/economic-sciences/1978/simon/facts/)
- <a id="ppl083"></a>**朱迪亚·珀尔 Judea Pearl**。推动以图结构表达条件独立关系，并为因果推断建立形式化方法，区分观察到的统计关系、主动干预和反事实。 [个人主页](https://bayes.cs.ucla.edu/jp_home.html) · [Causality](https://bayes.cs.ucla.edu/BOOK-2K/)
- <a id="ppl084"></a>**Stuart Russell**。研究智能体的推理、决策与学习。与 Peter Norvig 合著《Artificial Intelligence: A Modern Approach》，以智能体视角组织经典 AI 方法。 [个人主页](https://people.eecs.berkeley.edu/~russell/) · [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/)
- <a id="ppl085"></a>**Peter Norvig**。研究人工智能与自然语言处理。与 Stuart Russell 合著 AIMA，系统讲解搜索、逻辑、概率、学习和决策。 [个人主页](https://www.norvig.com/) · [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/)
- <a id="ppl086"></a>**Daphne Koller**。研究怎样用图结构表达复杂的概率关系，并高效进行推断与学习。与 Nir Friedman 合著概率图模型教材。 [个人主页](https://ai.stanford.edu/~koller/) · [Probabilistic Graphical Models](https://mitpress.mit.edu/9780262013192/probabilistic-graphical-models/)

<a id="classic-machine-learning"></a>

### 机器学习、深度学习与强化学习

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=classic-machine-learning#library)

- <a id="ppl087"></a>**杰弗里·辛顿 Geoffrey Hinton**。与合作者展示反向传播如何让多层网络学习内部表示，后来推进深度神经网络研究。2018 年与 Bengio、LeCun 共享 ACM 图灵奖。 [个人主页](https://www.cs.toronto.edu/~hinton/) · [Learning Representations by Back-Propagating Errors](https://doi.org/10.1038/323533a0)
- <a id="ppl088"></a>**约书亚·本吉奥 Yoshua Bengio**。与合作者提出神经概率语言模型，用词的分布式表示缓解离散 n-gram 的数据稀疏问题，是现代神经语言建模的重要先行工作。 [个人主页](https://yoshuabengio.org/) · [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html)
- <a id="ppl089"></a>**杨立昆 Yann LeCun**。与合作者发展用于手写字符识别的卷积网络，将局部感受野与共享权重用于端到端识别。 [机构人物页](https://engineering.nyu.edu/faculty/yann-lecun) · [Gradient-Based Learning Applied to Document Recognition](https://cs.nyu.edu/~yann/2010f-G22-2565-001/diglib/lecun-98.pdf)
- <a id="ppl090"></a>**John J. Hopfield**。提出利用神经网络状态的能量下降实现联想记忆。网络可以从不完整或含噪的输入恢复已存储的模式。 [机构人物页](https://www.nobelprize.org/prizes/physics/2024/hopfield/facts/) · [Hopfield 网络原始论文](https://authors.library.caltech.edu/records/w41x7-8bn13)
- <a id="ppl091"></a>**弗拉基米尔·万普尼克 Vladimir Vapnik**。与合作者建立统计学习的一些基本理论，并发展支持向量机，用间隔和核方法处理分类。这些研究将训练误差与泛化能力联系起来。 [机构人物页](https://www.engineering.columbia.edu/faculty-staff/directory/vladimir-vapnik) · [Support-Vector Networks](https://link.springer.com/article/10.1007/BF00994018)
- <a id="ppl092"></a>**Michael I. Jordan**。推动概率图模型与统计机器学习的发展。代表性工作总结了如何用较容易计算的分布近似复杂模型中的后验概率。 [个人主页](https://people.eecs.berkeley.edu/~jordan/) · [变分推断综述](https://doi.org/10.1023/A:1007665907178)
- <a id="ppl093"></a>**吴恩达 Andrew Ng**。研究机器学习与机器人控制，参与 Google Brain 早期大规模表示学习实验。其公开课程让广泛受众能够系统学习机器学习。 [个人主页](https://www.andrewng.org/) · [Building High-level Features Using Large Scale Unsupervised Learning](https://arxiv.org/abs/1112.6209)
- <a id="ppl094"></a>**周志华 Zhi-Hua Zhou**。系统研究集成学习中多个基学习器的组合，也关注弱监督学习。其教材介绍集成构建、差异性与组合策略。 [个人主页](https://cs.nju.edu.cn/zhouzh/) · [Ensemble Methods: Foundations and Algorithms](https://doi.org/10.1201/b12207)
- <a id="ppl095"></a>**理查德·萨顿 Richard S. Sutton**。提出时序差分学习的经典方法，通过相邻时间步的预测差更新价值估计。与 Andrew Barto 合著强化学习教材。 [机构人物页](https://www.amii.ca/people/richard-s-sutton) · [Google Scholar](https://scholar.google.com/citations?user=6m4wv6gAAAAJ) · [Reinforcement Learning: An Introduction](https://mitpress.ublish.com/book/reinforcement-learning-an-introduction-2)
- <a id="ppl096"></a>**Andrew G. Barto**。研究如何让学习系统从评价信号改进行为，参与发展 Actor-Critic 等经典思路。与 Richard Sutton 共享 2024 年 ACM 图灵奖。 [机构人物页](https://www.cics.umass.edu/about/directory/andrew-barto) · [Reinforcement Learning: An Introduction](https://mitpress.ublish.com/book/reinforcement-learning-an-introduction-2)
- <a id="ppl097"></a>**Ian Goodfellow**。与合作者提出生成对抗网络。生成器学习产生样本，判别器学习区分真实与生成样本，两者通过相互反馈共同训练。 [个人主页](https://www.iangoodfellow.com/) · [Google Scholar](https://scholar.google.com/citations?user=iYN86KEAAAAJ) · [Generative Adversarial Networks](https://arxiv.org/abs/1406.2661)
- <a id="ppl098"></a>**David Silver**。参与领导 AlphaGo 和 AlphaZero 研究，将学习得到的策略、价值估计与蒙特卡洛树搜索结合，用于围棋等决策问题。 [个人主页](https://www.davidsilver.uk/) · [AlphaGo 论文](https://doi.org/10.1038/nature16961)
- <a id="ppl099"></a>**戴密斯·哈萨比斯 Demis Hassabis**。共同创立 DeepMind，参与推进 AlphaGo 等强化学习项目和 AlphaFold 蛋白质结构预测研究。与 John Jumper 因后者获得 2024 年诺贝尔化学奖的一部分。 [机构人物页](https://www.nobelprize.org/prizes/chemistry/2024/hassabis/facts/) · [AlphaFold 结构预测论文](https://doi.org/10.1038/s41586-021-03819-2)
- <a id="ppl207"></a>**叶杰平 Jieping Ye**。研究机器学习与出行智能。参与滴滴订单派发论文，以历史订单学习匹配后的长期价值，并将预测与全局匹配结合。 [个人主页](https://www.yelabs.net/) · [Large-Scale Order Dispatch](https://www.kdd.org/kdd2018/accepted-papers/view/large-scale-order-dispatch-in-on-demand-ride-sharing-platforms-a-learning-a)
- <a id="ppl211"></a>**Zoubin Ghahramani**。研究贝叶斯推断、概率编程和机器学习。曾任 Uber 首席科学家，参与将概率机器学习用于真实业务系统。 [个人主页](https://mlg.eng.cam.ac.uk/zoubin/) · [Google Scholar](https://scholar.google.com/citations?user=0uTu7fYAAAAJ) · [Probabilistic Machine Learning and Artificial Intelligence](https://doi.org/10.1038/nature14541)
- <a id="ppl217"></a>**Min Lin**。《Network in Network》第一作者，提出用微型网络增强局部感受野内的表示。后在 Sea AI Lab 研究持续学习与机器学习系统。 [个人主页](https://linmin.me/) · [Google Scholar](https://scholar.google.com/citations?user=BGONmkIAAAAJ) · [Network in Network](https://arxiv.org/abs/1312.4400)
- <a id="ppl219"></a>**Koray Kavukcuoglu**。署名 DeepMind 的 Atari 深度强化学习研究，从图像输入学习控制策略。后来负责谷歌 AI 架构相关工作。 [机构人物页](https://blog.google/authors/koray-kavukcuoglu/) · [Human-level Control Through Deep Reinforcement Learning](https://doi.org/10.1038/nature14236)

<a id="language-vision-robotics"></a>

### 语言、视觉与机器人

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=language-vision-robotics#library)

- <a id="ppl100"></a>**李飞飞 Fei-Fei Li**。发起并领导 ImageNet 项目。大规模带标注的图像及配套评测促进了视觉算法的统一比较，也为早期深度卷积网络提供了训练数据。 [个人主页](https://cs.stanford.edu/people/feifeili/) · [ImageNet 数据集论文](https://collaborate.princeton.edu/en/publications/imagenet-a-large-scale-hierarchical-image-database/)
- <a id="ppl101"></a>**何恺明 Kaiming He**。与合作者提出 ResNet，用残差连接缓解深层网络的训练困难。也参与 Mask R-CNN 和掩码图像建模研究。 [个人主页](https://people.csail.mit.edu/kaiming/) · [Google Scholar](https://scholar.google.com/citations?user=DhtAFkwAAAAJ) · [ResNet 论文](https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html)
- <a id="ppl102"></a>**Jitendra Malik**。研究图像分组与识别。与 Jianbo Shi 提出的 Normalized Cuts 将图像分割表述为带权图上的切分问题。 [个人主页](https://people.eecs.berkeley.edu/~malik/) · [Google Scholar](https://scholar.google.com/citations?user=aOklxsQAAAAJ) · [Normalized Cuts and Image Segmentation](https://people.eecs.berkeley.edu/~malik/papers/SM-ncut.pdf)
- <a id="ppl103"></a>**Christopher D. Manning**。推进统计和神经自然语言处理，参与建设 Stanford NLP 工具，也与合作者提出基于全局共现统计的 GloVe 词向量。 [个人主页](https://www-nlp.stanford.edu/~manning/) · [GloVe 论文](https://aclanthology.org/D14-1162/)
- <a id="ppl104"></a>**Dan Jurafsky**。研究语言、语音与社会计算。与 James H. Martin 合著《Speech and Language Processing》，覆盖语言建模、语音和对话等主题。 [个人主页](https://web.stanford.edu/~jurafsky/) · [Google Scholar](https://scholar.google.com/citations?user=uZg9l58AAAAJ) · [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)
- <a id="ppl105"></a>**Yejin Choi**。研究自然语言中的常识推理，与合作者建设 ATOMIC 等数据资源，用意图、前提与后果等关系表达日常事件。 [个人主页](https://homes.cs.washington.edu/~yejin/) · [ATOMIC 论文](https://arxiv.org/abs/1811.00146)
- <a id="ppl106"></a>**Pieter Abbeel**。研究通过示范和反馈训练机器人。与 Andrew Ng 的学徒学习工作从专家演示中学习策略，并研究了奖励难以直接指定时的办法。 [个人主页](https://people.eecs.berkeley.edu/~pabbeel/) · [Apprenticeship Learning via Inverse Reinforcement Learning](https://ai.stanford.edu/~ang/papers/icml04-apprentice.pdf)
- <a id="ppl107"></a>**Chelsea Finn**。与合作者提出 MAML，学习能够用少量梯度更新适应新任务的初始化。后续研究把泛化与快速适应用于机器人学习。 [个人主页](https://ai.stanford.edu/~cbfinn/) · [Google Scholar](https://scholar.google.com/citations?user=vfPE6hgAAAAJ) · [MAML 论文](https://proceedings.mlr.press/v70/finn17a.html)
- <a id="ppl208"></a>**孙剑 Jian Sun**。ResNet 共同作者。曾在微软亚洲研究院从事计算机视觉研究，后来担任旷视首席科学家和研究院院长，带领视觉研究。 [个人主页](https://www.jiansun.org/) · [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385)
- <a id="ppl229"></a>**Karén Simonyan**。《Very Deep Convolutional Networks》第一作者，系统比较了更深的卷积结构。后在 DeepMind 参与强化学习研究并共同创立 Inflection。 [个人主页](https://www.robots.ox.ac.uk/~karen/) · [Google Scholar](https://scholar.google.com/citations?user=L7lMQkQAAAAJ) · [VGG 论文](https://arxiv.org/abs/1409.1556)
- <a id="ppl238"></a>**胡渊鸣 Yuanming Hu**。《Taichi》第一作者。论文提出面向稀疏计算的高性能编程语言，应用于图形学和物理仿真。 [个人主页](https://yuanming.taichi.graphics/) · [Google Scholar](https://scholar.google.com/citations?user=MEHV_tIAAAAJ) · [Taichi 论文](https://doi.org/10.1145/3355089.3356506)

<a id="information-retrieval"></a>

### 搜索与信息检索

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=information-retrieval#library)

- <a id="ppl256"></a>**W. Bruce Croft**。与 Jay Ponte 提出用文档语言模型估计查询出现的概率，并据此排序。这个框架推动了统计语言模型在文本检索中的使用。 [个人主页](https://people.cs.umass.edu/~croft/) · [Google Scholar](https://scholar.google.com/citations?user=ArV74ZMAAAAJ) · [A Language Modeling Approach to Information Retrieval](https://doi.org/10.1145/290941.291008)
- <a id="ppl257"></a>**Jamie Callan**。研究如何在多个文档库中选择检索目标并融合结果。其团队还长期维护 ClueWeb 系列网页语料，为检索系统提供可复现实验数据。 [个人主页](https://www.cs.cmu.edu/~callan/) · [Google Scholar](https://scholar.google.com/citations?user=Un5KXJ4AAAAJ) · [Distributed Information Retrieval](https://www.cs.cmu.edu/~callan/Papers/ciir00.pdf)
- <a id="ppl258"></a>**李航 Hang Li**。参与 ListNet，用同一查询下整个候选列表的排序分布定义训练目标，推动排序学习从成对比较扩展到列表级优化。 [个人主页](https://hangli-hl.github.io/) · [Learning to Rank: From Pairwise Approach to Listwise Approach](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-2007-40.pdf)
- <a id="ppl259"></a>**徐君 Jun Xu**。《AdaRank》第一作者。工作用 Boosting 逐轮组合弱排序器，围绕检索评估指标优化文档排序。 [机构人物页](https://ai.ruc.edu.cn/szdw/zrjs/xj/index.htm) · [Google Scholar](https://scholar.google.com/citations?user=su14mcEAAAAJ) · [AdaRank: A Boosting Algorithm for Information Retrieval](https://doi.org/10.1145/1277741.1277809)
- <a id="ppl260"></a>**刘奕群 Yiqun Liu**。研究用户在搜索结果页上的点击与浏览规律，关注位置偏差、点击信号和评估指标对搜索质量估计的影响。 [机构人物页](https://ai.thuir.cn/members/0_prof_2_liuyiqun.html) · [Google Scholar](https://scholar.google.com/citations?user=NJOnxh4AAAAJ) · [搜索引擎点击模型综述](https://tis.hrbeu.edu.cn/oa/DArticle.aspx?id=20160601&type=view)
- <a id="ppl261"></a>**Nick Craswell**。组织大规模检索评测。TREC Deep Learning Track 结合查询、候选文章和人工相关性标注，比较不同检索方案。 [机构人物页](https://www.microsoft.com/en-us/research/people/nickcr/) · [Google Scholar](https://scholar.google.com/citations?user=NXNZbEsAAAAJ) · [Overview of the TREC 2019 Deep Learning Track](https://arxiv.org/abs/2003.07820)
- <a id="ppl262"></a>**Jimmy Lin**。推动稀疏和稠密检索的可复现实验。Pyserini 给 BM25、向量检索和混合检索提供一致的 Python 入口，并附数据与基准。 [个人主页](https://cs.uwaterloo.ca/~jimmylin/) · [Pyserini](https://arxiv.org/abs/2102.10073)
- <a id="ppl263"></a>**刘铁岩 Tie-Yan Liu**。系统总结点式、对式和列表式排序学习，并参与微软 LETOR 数据与评估研究。 [机构人物页](https://www.microsoft.com/en-us/research/people/tyliu/) · [Learning to Rank for Information Retrieval](https://doi.org/10.1561/1500000016)
- <a id="ppl264"></a>**Thorsten Joachims**。研究利用点击日志训练排序模型。用展示倾向加权处理点击受排位影响的问题，将去偏后的反馈纳入训练目标。 [个人主页](https://www.cs.cornell.edu/people/tj/) · [Unbiased Learning-to-Rank with Biased Feedback](https://arxiv.org/abs/1608.04468)
- <a id="ppl315"></a>**窦志成 Zhicheng Dou**。研究如何利用历史查询与点击记录改进网页搜索，并在大规模日志上比较多种个性化策略。 [个人主页](https://playbigdata.ruc.edu.cn/dou/default.aspx) · [Google Scholar](https://scholar.google.com/citations?user=ChCjAAwAAAAJ) · [A Large-scale Evaluation and Analysis of Personalized Search Strategies](https://www.microsoft.com/en-us/research/publication/a-large-scale-evaluation-and-analysis-of-personalized-search-strategies/)
- <a id="ppl316"></a>**郭嘉丰 Jiafeng Guo**。《DRMM》第一作者。用匹配直方图描述查询词与文档词之间的相似度分布，再学习不同查询词对相关性的贡献。 [机构人物页](https://english.ict.cas.cn/people/scien/bln/202303/t20230316_328312.html) · [A Deep Relevance Matching Model for Ad-hoc Retrieval](https://doi.org/10.1145/2983323.2983769)
- <a id="ppl317"></a>**Chenyan Xiong**。《ANCE》第一作者。训练时从近邻索引中寻找模型容易混淆的负样本，让双编码器学习更有效的文档表示。 [个人主页](https://www.cs.cmu.edu/~cx/) · [Google Scholar](https://scholar.google.com/citations?user=E9BaEBYAAAAJ) · [Approximate Nearest Neighbor Negative Contrastive Learning for Dense Text Retrieval](https://arxiv.org/abs/2007.00808)
- <a id="ppl318"></a>**Maarten de Rijke**。研究搜索、推荐与用户行为。与合作者系统梳理搜索点击模型，包括排序位置、浏览过程和相关性如何影响观察到的反馈。 [机构人物页](https://www.uva.nl/en/organisation/professors-and-professorial-appointments/university-professors/maarten-de-rijke) · [Click Models for Web Search](https://link.springer.com/book/10.1007/978-3-031-02294-4)

**跨领域人物**

- [Patrick Lewis](#ppl029)
- [Douwe Kiela](#ppl030)
- [Omar Khattab](#ppl031)
- [Xiao Liu](#ppl157)
- [Shitao Xiao](#ppl168)
- [Karl Luo](#ppl205)
- [Mihajlo Grbovic](#ppl212)
- [Xavier Amatriain](#ppl228)
- [Peitian Zhang](#ppl255)
- [陈丹琦 Danqi Chen](#ppl323)

<a id="computational-advertising"></a>

### 计算广告

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computational-advertising#library)

- <a id="ppl265"></a>**H. Brendan McMahan**。《Ad Click Prediction》第一作者。论文介绍在广告点击预测中使用 FTRL-Proximal、稀疏特征和概率校准的工程经验。 [机构人物页](https://research.google/people/author35837/) · [Ad Click Prediction: A View from the Trenches](https://research.google/pubs/ad-click-prediction-a-view-from-the-trenches/)
- <a id="ppl266"></a>**Steffen Rendle**。提出因子分解机，用低维向量内积估计稀疏特征的二阶交互。这一思路被用于推荐排序和广告 CTR 预测。 [机构人物页](https://research.google/people/steffenrendle/) · [Google Scholar](https://scholar.google.com/citations?user=yR-ugIoAAAAJ) · [Factorization Machines](https://doi.org/10.1109/ICDM.2010.127)
- <a id="ppl267"></a>**张伟楠 Weinan Zhang**。研究展示广告实时竞价，参与建立 iPinYou 竞价数据集与离线基准，统一出价策略的实验条件。 [个人主页](https://wnzhang.net/) · [Google Scholar](https://scholar.google.com/citations?user=Qzss0GEAAAAJ) · [Real-Time Bidding Benchmarking with iPinYou Dataset](https://arxiv.org/abs/1407.7073)
- <a id="ppl268"></a>**Jun Wang**。研究广告竞价系统的拍卖、预算分配和用户响应，合著专著系统梳理广告交易的模型与工程。 [机构人物页](https://profiles.ucl.ac.uk/10613-jun-wang) · [Display Advertising with Real-Time Bidding](https://arxiv.org/abs/1610.03013)
- <a id="ppl269"></a>**朱杰明 Jieming Zhu**。参与维护 CTR 预测开源框架 FuxiCTR，统一数据处理、训练和测试配置，帮助比较广告与推荐中的特征交互模型。 [个人主页](https://jiemingzhu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=oNKerP8AAAAJ) · [FuxiCTR](https://github.com/reczoo/FuxiCTR)
- <a id="ppl270"></a>**Olivier Chapelle**。与合作者研究展示广告响应预测，介绍用大规模稀疏特征预测点击与转化，以及如何刻画转化延迟。 [学术作者页](https://dblp.org/pid/05/6290.html) · [Simple and Scalable Response Prediction for Display Advertising](https://doi.org/10.1145/2532128)
- <a id="ppl319"></a>**Huifeng Guo**。《DeepFM》第一作者。让因子分解机与深层网络共享特征表示，同时学习低阶和高阶的特征交互。 [学术作者页](https://ijcai.org/authors/huifeng-guo/) · [Google Scholar](https://scholar.google.com/citations?user=jlBcPn8AAAAJ) · [DeepFM](https://ijcai.org/Proceedings/2017/239)
- <a id="ppl320"></a>**Guorui Zhou**。《Deep Interest Network》第一作者。根据待排序物品或广告给历史行为加权，使一个用户在不同候选下拥有不同兴趣表示。 [学术作者页](https://dblp.org/pid/172/0837.html) · [Google Scholar](https://scholar.google.com/citations?user=n_E0Bg4AAAAJ) · [Deep Interest Network for Click-Through Rate Prediction](https://arxiv.org/abs/1706.06978)
- <a id="ppl327"></a>**Kun Gai**。参与阿里巴巴广告点击预测研究。与合作者提出分片线性模型，用可学习的软划分把样本分配给不同线性模型，兼顾非线性建模与大规模训练。 [学术作者页](https://dblp.uni-trier.de/pid/59/2902.html) · [Learning Piece-wise Linear Models from Large Scale Data for Ad Click Prediction](https://arxiv.org/abs/1704.05194)

**跨领域人物**

- [Karl Luo](#ppl205)
- [Thorsten Joachims](#ppl264)
- [Lihong Li](#ppl271)
- [Jiaqi Ma](#ppl321)

<a id="recommender-systems"></a>

### 推荐系统

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=recommender-systems#library)

- <a id="ppl271"></a>**Lihong Li**。《A Contextual-Bandit Approach》第一作者。用用户和内容特征估计点击收益，同时为模型不确定的候选保留探索机会。 [个人主页](https://lihongli.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=Rqy5KDEAAAAJ) · [A Contextual-Bandit Approach to Personalized News Article Recommendation](https://arxiv.org/abs/1003.0146)
- <a id="ppl272"></a>**何向南 Xiangnan He**。《LightGCN》第一作者。通过用户与物品二部图上的邻居聚合学习表示，研究图卷积组件对推荐质量的影响。 [个人主页](https://hexiangnan.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=X45Go24AAAAJ) · [LightGCN](https://arxiv.org/abs/2002.02126)
- <a id="ppl273"></a>**Yehuda Koren**。研究将用户与物品映射到潜在因子的评分预测方法，并通过偏置项、时间动态等成分建模交互变化。 [学术作者页](https://dblp.org/pid/k/YehudaKoren.html) · [Matrix Factorization Techniques for Recommender Systems](https://doi.org/10.1109/MC.2009.263)
- <a id="ppl274"></a>**Joseph A. Konstan**。参与 GroupLens 早期研究，用其他读者的评分为用户推荐 Usenet 新闻，验证了协同过滤在真实社区中的应用。 [个人主页](https://www-users.cse.umn.edu/~konstan/) · [GroupLens: Applying Collaborative Filtering to Usenet News](https://doi.org/10.1145/245108.245126)
- <a id="ppl275"></a>**Julian McAuley**。研究用产品图像、评论和用户历史改善推荐。VBPR 将图像表示接入个性化排序，补足交互稀疏的商品信息。 [个人主页](https://cseweb.ucsd.edu/~jmcauley/) · [VBPR: Visual Bayesian Personalized Ranking from Implicit Feedback](https://arxiv.org/abs/1510.01784)
- <a id="ppl276"></a>**Wang-Cheng Kang**。《SASRec》第一作者。用自注意力识别行为序列中与下一次交互相关的历史物品，建模用户兴趣随时间的变化。 [个人主页](https://cseweb.ucsd.edu/~wckang/) · [Google Scholar](https://scholar.google.com/citations?user=kA2I_d0AAAAJ) · [Self-Attentive Sequential Recommendation](https://arxiv.org/abs/1808.09781)
- <a id="ppl277"></a>**谢幸 Xing Xie**。参与 MIND 数据集研究，提供新闻文章和匿名点击历史以评估排序算法。其研究还涉及用户兴趣建模和推荐评估。 [机构人物页](https://www.microsoft.com/en-us/research/people/xingx/) · [MIND: A Large-scale Dataset for News Recommendation](https://aclanthology.org/2020.acl-main.331/)
- <a id="ppl278"></a>**Rex Ying**。《PinSage》第一作者。通过随机游走选取物品图上的重要邻居，再用图卷积学习可用于召回的表示。 [个人主页](https://www.cs.yale.edu/homes/ying-rex/) · [Google Scholar](https://scholar.google.com/citations?user=6fqNXooAAAAJ) · [Graph Convolutional Neural Networks for Web-Scale Recommender Systems](https://arxiv.org/abs/1806.01973)
- <a id="ppl279"></a>**Michael D. Ekstrand**。参与 LensKit 开发，研究怎样在可复用的数据与评测流程中比较推荐算法，也关注曝光、公平性和实验偏差。 [个人主页](https://md.ekstrandom.net/) · [LensKit 研究工具](https://lenskit.org/stable/research/index.html)
- <a id="ppl321"></a>**Jiaqi Ma**。《MMoE》第一作者。让多个任务共享专家网络，通过各自的门控选择适合该任务的专家，处理目标之间的关系。 [个人主页](https://jiaqima.github.io/about/) · [Modeling Task Relationships with Multi-gate Mixture-of-Experts](https://doi.org/10.1145/3219819.3220007)
- <a id="ppl322"></a>**Paul Covington**。《Deep Neural Networks for YouTube Recommendations》第一作者。将大规模视频推荐分成候选生成和排序两个阶段，分别学习候选表示与用户观看相关信号。 [学术作者页](https://dblp.org/pid/185/2901.html) · [Deep Neural Networks for YouTube Recommendations](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/)

**跨领域人物**

- [Karl Luo](#ppl205)
- [Jure Leskovec](#ppl210)
- [Mihajlo Grbovic](#ppl212)
- [Rishabh Mehrotra](#ppl213)
- [Deepak Agarwal](#ppl215)
- [Xavier Amatriain](#ppl228)
- [徐君 Jun Xu](#ppl259)
- [Thorsten Joachims](#ppl264)
- [Steffen Rendle](#ppl266)
- [张伟楠 Weinan Zhang](#ppl267)
- [Jun Wang](#ppl268)
- [朱杰明 Jieming Zhu](#ppl269)
- [Maarten de Rijke](#ppl318)
- [Huifeng Guo](#ppl319)
- [Guorui Zhou](#ppl320)

<a id="natural-language-processing"></a>

### 自然语言处理（NLP）

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=natural-language-processing#library)

- <a id="ppl280"></a>**Kyunghyun Cho**。与合作者提出 RNN 编码器—解码器，通过门控机制建模序列状态，用端到端网络学习短语表示与翻译。 [个人主页](https://kyunghyuncho.me/) · [Google Scholar](https://scholar.google.com/citations?user=0RAmmIAAAAAJ) · [Learning Phrase Representations using RNN Encoder–Decoder](https://aclanthology.org/D14-1179/)
- <a id="ppl281"></a>**Dzmitry Bahdanau**。《Neural Machine Translation by Jointly Learning to Align and Translate》第一作者。模型在生成每个目标词时对源序列做可学习的软对齐。 [学术作者页](https://aclanthology.org/people/dzmitry-bahdanau/) · [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473)
- <a id="ppl282"></a>**Richard Socher**。《Recursive Deep Models》第一作者。通过句法树组合词和短语表示，并发布带细粒度情感标注的 Stanford Sentiment Treebank。 [个人主页](https://www.socher.org/) · [Google Scholar](https://scholar.google.com/citations?user=FaOcyfMAAAAJ) · [Recursive Deep Models for Semantic Compositionality Over a Sentiment Treebank](https://aclanthology.org/D13-1170/)
- <a id="ppl283"></a>**Tomas Mikolov**。《Efficient Estimation》第一作者。通过 CBOW 和 Skip-gram 从上下文训练稠密词向量，使词表示学习可以扩展到大规模文本。 [机构人物页](https://www.ciirc.cvut.cz/en/people/people-list/?uid=mikoltom) · [Efficient Estimation of Word Representations in Vector Space](https://research.google/pubs/efficient-estimation-of-word-representations-in-vector-space/)
- <a id="ppl284"></a>**Quoc V. Le**。与合作者用两个多层 LSTM 构建通用序列到序列模型，将编码、解码和语言建模用于端到端翻译。 [个人主页](https://ai.stanford.edu/~quocle/) · [Google Scholar](https://scholar.google.com/citations?user=vfT6-XIAAAAJ) · [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215)
- <a id="ppl285"></a>**Minh-Thang Luong**。研究全局和局部注意力及点积打分，对比在不同源词范围上计算对齐时的翻译质量。 [个人主页](https://thangluong.com/) · [Effective Approaches to Attention-based Neural Machine Translation](https://arxiv.org/abs/1508.04025)
- <a id="ppl286"></a>**Alexander Rush**。参与早期端到端神经摘要。模型以注意力编码原句，并逐词生成压缩后的句子。 [个人主页](https://rush-nlp.com/) · [A Neural Attention Model for Abstractive Sentence Summarization](https://arxiv.org/abs/1509.00685)
- <a id="ppl287"></a>**Yoav Goldberg**。研究句法分析与神经网络文本建模，系统讲解词表示、卷积网络、循环网络和结构化预测在 NLP 中的应用。 [机构人物页](https://dsai.biu.ac.il/team/prof-yoav-goldberg/) · [A Primer on Neural Network Models for Natural Language Processing](https://arxiv.org/abs/1510.00726)
- <a id="ppl288"></a>**Mirella Lapata**。研究用神经模型从文档中选择信息，再组合成摘要。相关工作比较按句和按词抽取对摘要质量的影响。 [个人主页](https://homepages.inf.ed.ac.uk/mlap/) · [Google Scholar](https://scholar.google.com/citations?user=j67B9Q4AAAAJ) · [Neural Summarization by Extracting Sentences and Words](https://arxiv.org/abs/1603.07252)
- <a id="ppl289"></a>**Graham Neubig**。研究神经机器翻译与多语种自然语言处理。DyNet 通过动态计算图支持长度可变、具有结构或条件分支的模型。 [个人主页](https://www.phontron.com/) · [DyNet: The Dynamic Neural Network Toolkit](https://arxiv.org/abs/1701.03980)
- <a id="ppl290"></a>**车万翔 Wanxiang Che**。参与语言技术平台 LTP，将中文分词、词性标注、命名实体识别与句法分析集成为可复用工具。 [个人主页](https://chewanxiang.com/zh/) · [Google Scholar](https://scholar.google.com/citations?user=SVlQ6IEAAAAJ) · [N-LTP: An Open-source Neural Language Technology Platform for Chinese](https://arxiv.org/abs/2009.11616)
- <a id="ppl291"></a>**黄民烈 Minlie Huang**。参与 Emotional Chatting Machine，研究让开放域对话模型在给定情感类别时生成相应的回复，并评估文本流畅性与情感表达。 [个人主页](https://coai.cs.tsinghua.edu.cn/hml/) · [Google Scholar](https://scholar.google.com/citations?user=P1jPSzMAAAAJ) · [Emotional Chatting Machine](https://arxiv.org/abs/1704.01074)
- <a id="ppl292"></a>**邱锡鹏 Xipeng Qiu**。研究中文 NLP 和预训练方法。与合作者梳理语言模型的训练目标、迁移学习与评测，讨论如何把通用预训练模型迁移到下游任务。 [个人主页](https://xpqiu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=Pq4Yp_kAAAAJ) · [Pre-trained Models for Natural Language Processing: A Survey](https://arxiv.org/abs/2003.08271)
- <a id="ppl323"></a>**陈丹琦 Danqi Chen**。《Reading Wikipedia to Answer Open-Domain Questions》第一作者。系统先从大规模文档中检索，再用神经阅读理解模型抽取答案。 [个人主页](https://www.cs.princeton.edu/~danqic/) · [Google Scholar](https://scholar.google.com/citations?user=sVR8ktkAAAAJ) · [DrQA 论文](https://aclanthology.org/P17-1171/)
- <a id="ppl324"></a>**Sebastian Ruder**。与 Jeremy Howard 提出 ULMFiT，将通用语言模型预训练、目标数据微调和任务分类结合，推动小数据文本分类的迁移学习。 [个人主页](https://www.ruder.io/) · [Universal Language Model Fine-tuning for Text Classification](https://arxiv.org/abs/1801.06146)
- <a id="ppl325"></a>**Lifeng Shang**。《Neural Responding Machine》第一作者。研究从大规模短文本对话中训练编码器和解码器，直接根据输入生成开放域回复。 [学术作者页](https://aclanthology.org/people/lifeng-shang/) · [Neural Responding Machine for Short-Text Conversation](https://aclanthology.org/P15-1152/)

**跨领域人物**

- [Jacob Devlin](#ppl011)
- [Colin Raffel](#ppl012)
- [Percy Liang](#ppl034)
- [Tatsunori B. Hashimoto](#ppl035)
- [Emily M. Bender](#ppl036)
- [刘知远 Zhiyuan Liu](#ppl052)
- [约书亚·本吉奥 Yoshua Bengio](#ppl088)
- [Christopher D. Manning](#ppl103)
- [Dan Jurafsky](#ppl104)
- [Yejin Choi](#ppl105)
- [吴永辉 Yonghui Wu](#ppl124)
- [吴华 Hua Wu](#ppl160)
- [王海峰 Haifeng Wang](#ppl161)
- [Noah A. Smith](#ppl180)
- [段亦涛 Yitao Duan](#ppl206)
- [李航 Hang Li](#ppl258)
- [Jimmy Lin](#ppl262)
- [谢幸 Xing Xie](#ppl277)
- [Alex Graves](#ppl307)

<a id="computer-vision"></a>

### 计算机视觉

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computer-vision#library)

- <a id="ppl293"></a>**Alex Krizhevsky**。《ImageNet Classification with Deep Convolutional Neural Networks》第一作者。论文展示在 GPU 上训练大型卷积网络，并结合 ReLU、数据增强和 Dropout 做图像分类。 [个人主页](https://www.cs.toronto.edu/~kriz/) · [AlexNet 论文](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)
- <a id="ppl294"></a>**Andrew Zisserman**。研究视觉几何、图像和视频理解。与 Karén Simonyan 共同开展 VGG 研究，检验怎样通过堆叠小卷积核提高视觉网络的表达能力。 [个人主页](https://www.robots.ox.ac.uk/~az/) · [Google Scholar](https://scholar.google.com/citations?user=UZ5wscMAAAAJ) · [VGG 论文](https://arxiv.org/abs/1409.1556)
- <a id="ppl295"></a>**Ross Girshick**。《R-CNN》第一作者。先产生候选区域，再用卷积网络提取区域特征并进行分类，为后续两阶段检测器奠定方法基础。 [个人主页](https://www.rossgirshick.info/) · [Google Scholar](https://scholar.google.com/citations?user=W8VIEZgAAAAJ) · [R-CNN 论文](https://arxiv.org/abs/1311.2524)
- <a id="ppl296"></a>**任少卿 Shaoqing Ren**。《Faster R-CNN》第一作者。将区域建议网络与检测器共享卷积特征，使候选框也能从数据中学习。 [机构人物页](https://saids.ustc.edu.cn/2025/1128/c36362a713653/page.htm) · [Faster R-CNN](https://arxiv.org/abs/1506.01497)
- <a id="ppl297"></a>**Joseph Redmon**。《YOLO》第一作者。用单次网络前向计算同时预测物体位置与类别，把目标检测转成统一的回归问题。 [个人主页](https://pjreddie.com/) · [Google Scholar](https://scholar.google.com/citations?user=TDk_NfkAAAAJ) · [You Only Look Once](https://arxiv.org/abs/1506.02640)
- <a id="ppl298"></a>**Olaf Ronneberger**。《U-Net》第一作者。模型在下采样和上采样之间保留多尺度跳跃连接，兼顾语义判断与像素级定位。 [个人主页](https://lmb.informatik.uni-freiburg.de/people/ronneber/) · [Google Scholar](https://scholar.google.com/citations?user=7jrO1NwAAAAJ) · [U-Net](https://arxiv.org/abs/1505.04597)
- <a id="ppl299"></a>**Tsung-Yi Lin**。《Microsoft COCO》和《Feature Pyramid Networks》第一作者，参与建立目标检测基准，也研究如何利用多尺度特征检测不同尺寸的物体。 [个人主页](https://tsungyilin.info/) · [Google Scholar](https://scholar.google.com/citations?user=_BPdgV0AAAAJ) · [Microsoft COCO: Common Objects in Context](https://arxiv.org/abs/1405.0312)
- <a id="ppl300"></a>**Alexey Dosovitskiy**。《Vision Transformer》第一作者。将图像划分为固定大小的块，送入 Transformer 编码器，比较不同预训练规模对识别表现的影响。 [机构人物页](https://lmb.informatik.uni-freiburg.de/people/dosovits/) · [An Image Is Worth 16×16 Words](https://arxiv.org/abs/2010.11929)
- <a id="ppl301"></a>**刘泽 Ze Liu**。《Swin Transformer》第一作者。用窗口内注意力控制计算量，并通过移位窗口让相邻窗口交换信息，得到分层视觉特征。 [个人主页](https://zeliu98.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=9DbprTIAAAAJ) · [Swin Transformer](https://arxiv.org/abs/2103.14030)
- <a id="ppl302"></a>**Nicolas Carion**。《DETR》第一作者。用物体查询和二分图匹配建模目标集合，在统一损失中完成物体类别与边界框预测。 [个人主页](https://nicolascarion.com/) · [Google Scholar](https://scholar.google.com/citations?user=h8u3ll8AAAAJ) · [DETR](https://arxiv.org/abs/2005.12872)
- <a id="ppl303"></a>**Christoph Feichtenhofer**。《SlowFast Networks》第一作者。让慢速分支建模内容语义、快速分支建模运动，再融合两条路径处理视频识别。 [个人主页](https://feichtenhofer.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=UxuqG1EAAAAJ) · [SlowFast Networks for Video Recognition](https://arxiv.org/abs/1812.03982)
- <a id="ppl304"></a>**邓嘉 Jia Deng**。《ImageNet》数据集论文第一作者。利用语义层级组织大规模标注图像，为系统比较图像识别方法提供数据基础。 [个人主页](https://www.cs.princeton.edu/~jiadeng/) · [Google Scholar](https://scholar.google.com/citations?user=U3Eub-EAAAAJ) · [ImageNet: A Large-Scale Hierarchical Image Database](https://ieeexplore.ieee.org/document/5206848)
- <a id="ppl305"></a>**Hao-Shu Fang**。《RMPE》第一作者。研究如何用区域级变换和姿态级去重处理多人图像中的重叠与不精确检测框。 [个人主页](https://fang-haoshu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=OT16tRAAAAAJ) · [RMPE: Regional Multi-person Pose Estimation](https://arxiv.org/abs/1612.00137)
- <a id="ppl306"></a>**Jonathan Long**。《Fully Convolutional Networks》第一作者，将卷积分类器改造成可接受不同尺寸输入的密集预测网络，并融合深浅层特征恢复分割分辨率。 [个人主页](https://jonlong.github.io/) · [Fully Convolutional Networks for Semantic Segmentation](https://arxiv.org/abs/1411.4038)

**跨领域人物**

- [Junnan Li](#ppl047)
- [杰弗里·辛顿 Geoffrey Hinton](#ppl087)
- [杨立昆 Yann LeCun](#ppl089)
- [李飞飞 Fei-Fei Li](#ppl100)
- [何恺明 Kaiming He](#ppl101)
- [Jitendra Malik](#ppl102)
- [白帅 Shuai Bai](#ppl117)
- [冯佳时 Jiashi Feng](#ppl125)
- [Zibo Zhao](#ppl131)
- [陈卓 Zhuo Chen](#ppl133)
- [Kai Chen](#ppl163)
- [Zhe Chen](#ppl164)
- [Yunyao Mao](#ppl166)
- [朱军 Jun Zhu](#ppl169)
- [Tim Brooks](#ppl188)
- [Yuxin Wu](#ppl192)
- [Richard Zhang](#ppl199)
- [张祥雨 Xiangyu Zhang](#ppl203)
- [孙剑 Jian Sun](#ppl208)
- [梅涛 Tao Mei](#ppl209)
- [Sergey Tulyakov](#ppl214)
- [Min Lin](#ppl217)
- [Karén Simonyan](#ppl229)
- [Xudong Lu](#ppl235)
- [胡渊鸣 Yuanming Hu](#ppl238)
- [吴昊宁 Haoning Wu](#ppl240)
- [Zhe Gan](#ppl245)
- [Haoran Wei](#ppl254)
- [Julian McAuley](#ppl275)

<a id="speech-and-audio"></a>

### 语音与音频

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=speech-and-audio#library)

- <a id="ppl307"></a>**Alex Graves**。《CTC》第一作者。将不同可能的对齐路径加总，在没有逐帧标注的条件下训练模型输出标签序列。 [个人主页](https://www.cs.toronto.edu/~graves/) · [Connectionist Temporal Classification](https://doi.org/10.1145/1143844.1143891)
- <a id="ppl308"></a>**Aäron van den Oord**。《WaveNet》第一作者。用因果扩张卷积建模原始音频样本，在不同感受野尺度上学习语音与声音结构。 [个人主页](https://avdnoord.github.io/homepage/) · [Google Scholar](https://scholar.google.com/citations?user=TqUN-LwAAAAJ) · [WaveNet: A Generative Model for Raw Audio](https://arxiv.org/abs/1609.03499)
- <a id="ppl309"></a>**Alexei Baevski**。《wav2vec 2.0》第一作者。遮住部分音频表示并用对比目标预测量化特征，再用少量有标注语音进行微调。 [个人开发主页](https://github.com/abaevski) · [wav2vec 2.0](https://arxiv.org/abs/2006.11477)
- <a id="ppl310"></a>**Daniel Povey**。发起 Kaldi 语音识别工具，推动标准化声学建模、发音词典、解码图与实验配方的开源实现。 [个人主页](https://www.danielpovey.com/) · [Kaldi Speech Recognition Toolkit](https://kaldi-asr.org/doc/)
- <a id="ppl311"></a>**Shinji Watanabe**。《ESPnet》工具论文第一作者，推动端到端语音识别与语音合成的公共配方、训练流程和可复现实验。 [个人主页](https://sw005320.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=U5xRA6QAAAAJ) · [ESPnet: End-to-End Speech Processing Toolkit](https://arxiv.org/abs/1804.00015)

**跨领域人物**

- [Dan Jurafsky](#ppl104)
- [Jialong Mai](#ppl153)
- [刘聪 Cong Liu](#ppl195)
- [Siyi Zhou](#ppl224)

<a id="graph-learning-and-mining"></a>

### 图学习与数据挖掘

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=graph-learning-and-mining#library)

- <a id="ppl312"></a>**Thomas Kipf**。《Semi-Supervised Classification with Graph Convolutional Networks》第一作者。通过归一化的邻接关系传播局部特征，学习节点表示。 [个人主页](https://tkipf.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=83HL5FwAAAAJ) · [GCN](https://arxiv.org/abs/1609.02907)
- <a id="ppl313"></a>**Petar Veličković**。《Graph Attention Networks》第一作者。让图模型为不同邻居学习不同权重，按任务调整消息聚合。 [个人主页](https://petar-v.com/) · [Google Scholar](https://scholar.google.com/citations?user=kcTK_FAAAAAJ) · [Graph Attention Networks](https://arxiv.org/abs/1710.10903)
- <a id="ppl314"></a>**William L. Hamilton**。《GraphSAGE》第一作者。学习邻居采样与聚合函数，可以为训练时未出现的节点生成表示。 [个人主页](https://www.cs.mcgill.ca/~wlh/) · [Inductive Representation Learning on Large Graphs](https://arxiv.org/abs/1706.02216)
- <a id="ppl326"></a>**韩家炜 Jiawei Han**。参与提出 FP-Growth，将事务中的频繁项压缩成树结构，递归挖掘频繁模式，为大规模交易和行为分析提供基础方法。 [个人主页](https://hanj.cs.illinois.edu/) · [Google Scholar](https://scholar.google.com/citations?user=Kv9AbjMAAAAJ) · [Mining Frequent Patterns without Candidate Generation](https://doi.org/10.1145/335191.335372)

**跨领域人物**

- [Jure Leskovec](#ppl210)
- [东昱晓 Yuxiao Dong](#ppl242)
- [何向南 Xiangnan He](#ppl272)
- [Rex Ying](#ppl278)
