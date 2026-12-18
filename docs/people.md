# 人物目录

[热点人物与资料核对](people-in-the-news.md)

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/?view=people#library) · [只看大模型人物](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=llm#library) · [按公司或实验室](people-by-team.md) · [国内公司传统 AI](people-domestic-industry.md) · [领军人物与新一代](people-highlights.md) · [回到仓库首页](../README.md)

[国内高校与科研院所](people-by-team.md#teams-academic-domestic) · [在网页版按院校和方向筛选](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_focus=domestic-academia#library)

[国内领军人物详档](people-domestic-leaders.md) · [网页版查详情](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_focus=domestic-leaders#library)

[国内互联网人物](people-domestic-internet.md) · [网页版按公司和研究方向筛选](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_focus=domestic-internet#library)

[字节跳动与 Seed 人物](people-bytedance-seed.md) · [在网页版查 Seed](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_team=seed#library)

共收录 6182 位，其中大模型专题 1775 位。简介从有代表性的研究、系统或项目切入。个人维护的网站、机构档案和学术作者页各有标注。

[国内企业论文作者名录](people-publications.md) · [国内学术论文作者名录](people-academia.md) · [海外企业论文作者名录](people-overseas-industry.md) · [海外学术论文作者名录](people-overseas-academia.md)

[大模型人物](#llm) · [计算机、人工智能与机器学习](#foundations)

<a id="llm"></a>

## 大模型人物

[架构与预训练](#model-architecture) · [指令微调、对齐与推理](#training-alignment) · [RAG、智能体与评测](#retrieval-agents-evaluation) · [推理系统与模型工程](#inference-systems) · [多模态与具身模型](#multimodal-models) · [中文模型与国内研发](#chinese-models)

<a id="model-architecture"></a>

### 架构与预训练

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=model-architecture#library)

[查本方向 269 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=model-architecture&people_focus=domestic-publications#library)

[查本方向 294 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=model-architecture&people_focus=domestic-academia#library)

[查本方向 70 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=model-architecture&people_focus=international-publications#library)

[查本方向 76 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=model-architecture&people_focus=international-academia#library)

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
- <a id="ppl124"></a>**吴永辉 Yonghui Wu**。研究神经机器翻译与基础模型。Google 神经机器翻译系统论文介绍了使用子词建模、注意力和深层编码器解码器的部署方案。 [学术作者页](https://openalex.org/authors/A5010253402) · [Google Scholar](https://scholar.google.com/citations?user=NA00bOoAAAAJ) · [Google's Neural Machine Translation System](https://arxiv.org/abs/1609.08144)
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
- <a id="ppl6179"></a>**Xin Dong（Seed）**。个人主页记录其在 Seed 从事语言模型训练研究。署名 Hymba，探索在同一层融合不同类型的序列建模单元。 [个人主页](https://simonxin.com/) · [Hymba · 混合注意力头模型](https://arxiv.org/abs/2411.13676)

**跨领域人物**

- [孙天祥 Tianxiang Sun](#ppl4306)

<a id="training-alignment"></a>

### 指令微调、对齐与推理

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=training-alignment#library)

[查本方向 35 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=training-alignment&people_focus=domestic-publications#library)

[查本方向 49 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=training-alignment&people_focus=domestic-academia#library)

[查本方向 9 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=training-alignment&people_focus=international-publications#library)

[查本方向 9 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=training-alignment&people_focus=international-academia#library)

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
- <a id="ppl4306"></a>**孙天祥 Tianxiang Sun**。研究大语言模型后训练、强化学习与高效适配。曾于复旦大学主导开源对话模型 MOSS 的研发。 [个人主页](https://txsun1997.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=puHFkM0AAAAJ) · [Black-Box Tuning for Language-Model-as-a-Service](https://proceedings.mlr.press/v162/sun22e.html)
- <a id="ppl6164"></a>**朱文佳 Wenjia Zhu**。在 2026 年字节跳动奖学金公开活动发言，分享了关于语言模型训练工程、强化学习和模型架构的思考。 [公开人物资料](https://api3.cls.cn/share/article/2553933?app=&os=web&sv=698) · [每日经济新闻 · 朱文佳公开分享](https://www.nbd.com.cn/articles/2026-12-05/4669604.html)
- <a id="ppl6175"></a>**Chenggang Li**。署名 Seed-Prover。论文探索结合 Lean 形式化验证的自动定理证明。 [学术作者页](https://seed.bytedance.com/en/public_papers/seed-prover-deep-and-broad-reasoning-for-automated-theorem-proving) · [Seed-Prover 论文](https://arxiv.org/abs/2507.23726)

<a id="retrieval-agents-evaluation"></a>

### RAG、智能体与评测

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=retrieval-agents-evaluation#library)

[查本方向 26 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=retrieval-agents-evaluation&people_focus=domestic-publications#library)

[查本方向 79 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=retrieval-agents-evaluation&people_focus=domestic-academia#library)

[查本方向 26 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=retrieval-agents-evaluation&people_focus=international-publications#library)

[查本方向 8 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=retrieval-agents-evaluation&people_focus=international-academia#library)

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
- <a id="ppl204"></a>**秦禹嘉 Yujia Qin**。研究大模型工具调用和 GUI 智能体。ToolLLM 与 UI-TARS 分别研究调用真实 API 和操作用户界面。 [个人主页](https://yujia-qin.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=njm-G8wAAAAJ) · [ToolLLM](https://arxiv.org/abs/2307.16789)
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
- <a id="ppl6152"></a>**汪政**。负责企业差旅数据和 AI 技术。公开演讲议程介绍 AgentONE 如何把差旅规则、实时库存、个人偏好和审批约束注入检索与工具调用，生成可执行的行程方案。 [职业主页](https://aicon.infoq.cn/2026/beijing/speaker/10935) · [差旅 Agent 的业务语义、偏好图谱与上下文工程实践](https://aicon.infoq.cn/2026/beijing/speaker/10935)
- <a id="ppl6153"></a>**Amy Wei**。负责 TripGenie 的产品落地，将大模型对话与酒店、机票、行程推荐及可预订资源结合，公开讨论了多模态旅行助理及其搜索和预订交互。 [职业主页](https://www.webintravel.com/ai-multimodality-the-human-heart-amy-wei-on-designing-for-the-golden-age-of-travel/) · [TripGenie 旅行规划与预订助手](https://www.trip.com/newsroom/introducing-tripgenie-groundbreaking-ai-travel-assistant/)
- <a id="ppl6156"></a>**Yincen Qu**。研究旅行规划生成与可用性评测。TripScore 将人类专家对现实约束的判断纳入细粒度奖励模型，帮助评估和改进行程规划。 [学术作者页](https://aclanthology.org/people/yincen-qu/) · [TripScore: Aligning LLMs for Real-World Travel Planning via Expert-Calibrated Reward](https://aclanthology.org/2026.emnlp-industry.62/)

**跨领域人物**

- [涂兆鹏 Zhaopeng Tu](#ppl377)
- [李亚亮 Yaliang Li](people-domestic-internet.md#ppl565)

<a id="inference-systems"></a>

### 推理系统与模型工程

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=inference-systems#library)

[查本方向 36 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=inference-systems&people_focus=domestic-publications#library)

[查本方向 14 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=inference-systems&people_focus=domestic-academia#library)

[查本方向 18 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=inference-systems&people_focus=international-publications#library)

[查本方向 11 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=inference-systems&people_focus=international-academia#library)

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
- <a id="ppl6163"></a>**项亮 Liang Xiang**。《推荐系统实践》作者。北京大学 2024 年大模型系统软件学术研讨会的公开报道记载他参加了校企联合实验室启动活动。 [公开人物资料](https://news.pku.edu.cn/xwzh/90b51e7c9c6140f9b7bf2213eacae334.htm) · [《推荐系统实践》书目](https://book.douban.com/subject/10769749/)

**跨领域人物**

- [Haoyi Xiong](people-domestic-internet.md#ppl635)

<a id="multimodal-models"></a>

### 多模态与具身模型

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=multimodal-models#library)

[查本方向 239 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=multimodal-models&people_focus=domestic-publications#library)

[查本方向 154 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=multimodal-models&people_focus=domestic-academia#library)

[查本方向 48 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=multimodal-models&people_focus=international-publications#library)

[查本方向 35 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=multimodal-models&people_focus=international-academia#library)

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
- <a id="ppl170"></a>**何晓冬 Xiaodong He**。研究语言与视觉交互，署名京东 JoyAI-LLM Flash。报告围绕中等规模模型的 Token 使用效率、推理及工具调用展开。 [职业主页](https://ee.washington.edu/people/xiaodong-he/) · [JoyAI-LLM Flash](https://arxiv.org/abs/2604.03044)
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
- <a id="ppl202"></a>**周畅 Chang Zhou**。从阿里 M6 多模态模型到通义千问，再参与字节 Seed 的生成式视觉研发。M6 论文讨论用文本和图像共同预训练，实现理解与生成任务。 [学术作者页](https://aclanthology.org/people/chang-zhou/) · [Google Scholar](https://scholar.google.com/citations?user=QeSoG3sAAAAJ) · [M6 多模态预训练论文](https://arxiv.org/abs/2103.00823)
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
- <a id="ppl6144"></a>**贾磊**。百度应用模型研发部的公开项目涉及业务模型调优、长文本推理和表情驱动的视频生成。2026 年百度世界大会上，贾磊发布了文心闪电深度思考和文心一镜微表情两款应用模型。 [职业主页](https://www.ncsti.gov.cn/kjdt/kjrd/rgzn_kjrd/202611/t20261113_263210.html) · [文心闪电深度思考与文心一镜 · 千帆模型说明](https://cloud.baidu.com/article/9990664)
- <a id="ppl6147"></a>**冷大炜 Dawei Leng**。研究图文跨模态学习、开放词表视觉识别和多模态模型。FG-CLIP 面向细粒度的图文对齐和检索。 [职业主页](https://ml-summit.org/speaker/991?uid=c1047) · [FG-CLIP: Fine-Grained Visual and Textual Alignment](https://proceedings.mlr.press/v267/xie25k.html)
- <a id="ppl6158"></a>**Tianheng Cheng**。研究多模态基础模型和开放词汇感知。署名 Seed1.5-VL 技术报告，早期参与提出 YOLO-World，用图文表征支持文本指定目标类别。 [个人开发主页](https://github.com/wondervictor) · [Google Scholar](https://scholar.google.com/citations?user=PH8rJHYAAAAJ) · [Seed1.5-VL Technical Report](https://arxiv.org/abs/2505.07062)
- <a id="ppl6176"></a>**Wanquan Feng**。个人主页公开其在字节 Seed 的视频生成和世界模型工作。代表论文 HyperLoRA 研究如何从少量参考图像生成个性化人像。 [个人主页](https://wanquanf.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=na2akZYAAAAJ) · [HyperLoRA](https://arxiv.org/abs/2503.16944)
- <a id="ppl6177"></a>**Xin Yan**。个人主页列有 Seedream 图像生成项目。署名的 Presto 论文研究利用分段跨注意力和多样化数据进行长视频生成。 [个人主页](https://cakeyan.github.io/) · [Presto · 视频扩散论文](https://arxiv.org/abs/2412.01316)
- <a id="ppl6178"></a>**郑光聪 Guangcong Zheng**。从事视频生成和高效注意力研究。Compact Attention 论文利用时空稀疏结构降低视频生成的注意力开销。 [个人主页](https://zgctroy.github.io/guangcongzheng.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=i1PqK7kAAAAJ) · [Compact Attention](https://arxiv.org/abs/2508.12969)
- <a id="ppl6180"></a>**Xin Chen（视频生成）**。个人主页介绍其在字节从事视频生成，并列出 Seedance 2.0 等公开项目以及多模态研究贡献。 [个人主页](https://chenxin.tech/) · [Seedance 2.0 项目页](https://seed.bytedance.com/zh/seedance2_0)
- <a id="ppl6182"></a>**孙俊涵**。浙江大学计算机方向博士生，研究预测表征、世界模型和具身控制。第一作者预印本 SADL 研究 JEPA 编码器的表征坍塌，比较了不同随机种子下的训练稳定性。 [个人主页](https://davidsunok.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=CoqxbcUAAAAJ) · [SADL 预印本](https://arxiv.org/abs/2611.21596)

**跨领域人物**

- [Yuxuan Wang](people-domestic-internet.md#ppl1040)

<a id="chinese-models"></a>

### 中文模型与国内研发

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=chinese-models#library)

[查本方向 54 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=chinese-models&people_focus=domestic-publications#library)

[查本方向 2 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=chinese-models&people_focus=domestic-academia#library)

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

[计算理论与算法](#theory-and-algorithms) · [系统、编程语言与体系结构](#systems-and-programming) · [人工智能、知识表示与因果](#ai-foundations) · [机器学习、深度学习与强化学习](#classic-machine-learning) · [语言、视觉与机器人](#language-vision-robotics) · [搜索与信息检索](#information-retrieval) · [计算广告](#computational-advertising) · [推荐系统](#recommender-systems) · [自然语言处理（NLP）](#natural-language-processing) · [计算机视觉](#computer-vision) · [语音与音频](#speech-and-audio) · [图学习与数据挖掘](#graph-learning-and-mining) · [科技产品与技术管理](#ai-product-leadership)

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
- <a id="ppl6170"></a>**梁宇明**。InfoQ 2019 年 ArchSummit 公开讲者简介介绍了他在 Hulu 的工程经历和在字节做基础架构的工作。 [机构人物页](https://archsummit.infoq.cn/2019/beijing/speaker/3463) · [虎嗅 · 梁宇明与字节基础架构](https://www.huxiu.com/article/327954.html)
- <a id="ppl6171"></a>**洪定坤**。在 2023 年字节开源 OpenDay 参加公开交流。2026 年火山引擎 FORCE 演讲讨论怎样把 AI 编程纳入可验证的软件交付流程。 [机构人物页](https://www.bagevent.com/event/OpenDay2023) · [火山引擎 FORCE 2026 · 洪定坤 AI Coding 演讲](https://xinsanban.10jqka.com.cn/20260624/c677691295.shtml)
- <a id="ppl6173"></a>**曹建栋**。清华大学公开活动报道记录他以抖音研发负责人身份在程序设计训练活动致辞。 [机构人物页](https://thuri.tsinghua.edu.cn/xwdt/2224f70a864e4188bb7d07ebfcc59c8e.htm) · [清华大学 · 程序设计训练营公开报道](https://thuri.tsinghua.edu.cn/xwdt/2224f70a864e4188bb7d07ebfcc59c8e.htm)
- <a id="ppl6174"></a>**李瀚**。ByteCamp 2022 官方讲者名单将其介绍为字节跳动的抖音研发负责人。 [机构人物页](https://bytecamp.toutiao.com/) · [字节跳动 · ByteCamp 2022 讲者名单](https://bytecamp.toutiao.com/)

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

[查本方向 274 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=classic-machine-learning&people_focus=domestic-publications#library)

[查本方向 345 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=classic-machine-learning&people_focus=domestic-academia#library)

[查本方向 121 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=classic-machine-learning&people_focus=international-publications#library)

[查本方向 118 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=classic-machine-learning&people_focus=international-academia#library)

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
- <a id="ppl443"></a>**俞扬 Yang Yu**。南京大学人工智能学院教授，研究强化学习、演化学习和决策优化。参与构建 NeoRL，用更接近实际部署条件的离线数据集比较强化学习方法。 [职业主页](https://hub.baai.ac.cn/users/13802) · [NeoRL: A Near Real-World Benchmark for Offline Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2022/hash/9cd828eb8dc81a84fb6bf89a94263e1b-Abstract-Datasets_and_Benchmarks.html)

**跨领域人物**

- [程鸿 Hong Cheng](#ppl434)
- [林倞 Liang Lin](#ppl440)

<a id="language-vision-robotics"></a>

### 语言、视觉与机器人

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=language-vision-robotics#library)

[查本方向 1 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=language-vision-robotics&people_focus=domestic-publications#library)

[查本方向 20 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=language-vision-robotics&people_focus=international-publications#library)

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

[查本方向 48 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=information-retrieval&people_focus=domestic-publications#library)

[查本方向 31 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=information-retrieval&people_focus=domestic-academia#library)

[查本方向 16 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=information-retrieval&people_focus=international-publications#library)

[查本方向 7 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=information-retrieval&people_focus=international-academia#library)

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
- <a id="ppl328"></a>**殷大伟 Dawei Yin**。长期研究大规模搜索排序，参与把预训练语言模型用于百度搜索。主页也记录了他在京东负责推荐工程的经历。 [个人主页](https://www.yindawei.com/) · [Google Scholar](https://scholar.google.com/citations?user=GuQ9bpAAAAAJ) · [Pre-trained Language Model based Ranking in Baidu Search](https://arxiv.org/abs/2105.11108)
- <a id="ppl329"></a>**邹立新 Lixin Zou**。以第一作者记录语言模型如何适配百度网页排序。论文可以与其后续对检索和高效语言模型的工作一起读。 [个人主页](https://www.zoulixin.site/) · [Google Scholar](https://scholar.google.com/citations?user=J8tHYjIAAAAJ) · [Pre-trained Language Model based Ranking in Baidu Search](https://arxiv.org/abs/2105.11108)
- <a id="ppl330"></a>**Shengqiang Zhang**。参与百度搜索预训练排序研究，论文涵盖相关性模型的训练数据和线上部署。 [学术作者页](https://dblp.org/pid/185/7946.html) · [Pre-trained Language Model based Ranking in Baidu Search](https://arxiv.org/abs/2105.11108)
- <a id="ppl339"></a>**Daiting Shi**。参与将预训练模型引入百度搜索排序的研究，用于理解查询与网页的语义相关性。 [学术作者页](https://dblp.org/pid/293/8193.html) · [Pre-trained Language Model based Ranking in Baidu Search](https://arxiv.org/abs/2105.11108)
- <a id="ppl340"></a>**Jiongnan Liu**。以第一作者发布 JDsearch，把真实查询和不同类型的用户交互纳入个性化商品搜索评测。 [个人主页](https://rucliujn.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=9El3sbQAAAAJ) · [JDsearch: A Personalized Product Search Dataset with Real Queries and Full Interactions](https://arxiv.org/abs/2305.14810)
- <a id="ppl350"></a>**吴世康 Shikang Wu**。在抖音搜索负责搜索排序和大规模模型。与合作者提出 MSN，用外部记忆和稀疏激活扩充模型容量，控制在线推理开销。 [个人主页](https://shikangwu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=RfZaFMcAAAAJ) · [MSN：Memory-based Sparse Activation Scaling](https://arxiv.org/abs/2602.07526)
- <a id="ppl351"></a>**牟善磊 Shanlei Mu**。在抖音搜索做生成式检索和推荐大模型。与合作者用 Token 化统一多个推荐场景与目标，并参与开源推荐实验框架 RecBole。 [个人主页](https://shanleimu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=KZMCwdgAAAAJ) · [MDL：A Unified Multi-Distribution Learner](https://arxiv.org/abs/2602.07520)
- <a id="ppl356"></a>**Xiaoxue Zang**。与合作者发布 KuaiSAR，把搜索与信息流推荐的行为记录纳入同一数据集，用于研究搜索和推荐之间的切换及兴趣迁移。 [学术作者页](https://dblp.org/pid/202/7370.html) · [KuaiSAR：A Unified Search and Recommendation Dataset](https://arxiv.org/abs/2306.07705)
- <a id="ppl359"></a>**Yao Hu**。参与小红书搜索和跨场景排序研究。QP-OneModel 用一个生成式模型统一多项查询理解任务，在多任务间复用查询表示，减少独立模型的维护成本。 [学术作者页](https://dblp.org/pid/41/8206-2.html) · [QP-OneModel：Multi-Task Query Understanding in Xiaohongshu Search](https://arxiv.org/abs/2602.09901)
- <a id="ppl362"></a>**Ke Mei**。负责微信 WeMM-Embedding 项目。与合作者将文本、图像和视频映射到可比较的表示，用两阶段训练同时覆盖跨模态对齐和细粒度检索。 [个人开发主页](https://github.com/Raykoooo) · [WeMM-Embedding：WeChat Multi-Modal Embedding](https://arxiv.org/abs/2608.24053)
- <a id="ppl365"></a>**Shaosheng Cao**。参与小红书生成式查询理解和排序。与合作者用强化学习训练排序模型，直接优化排序相关性并利用搜索场景的反馈验证效果。 [学术作者页](https://dblp.org/pid/169/1773.html) · [Optimizing Generative Ranking Relevance via Reinforcement Learning in Xiaohongshu Search](https://arxiv.org/abs/2512.00968)
- <a id="ppl368"></a>**HevLfreis**。是哔哩哔哩技术团队召回系统文章的联名作者。文章介绍站内搜索和推荐的多通道召回工程，涉及文本召回、向量索引及在线更新。 [个人开发主页](https://github.com/HevLfreis) · [B 站搜推大规模召回系统工程实践](https://www.bilibili.com/opus/1019556520899117064)
- <a id="ppl414"></a>**张敏 Min Zhang**。研究用户如何使用搜索系统。这项工作将查询改写纳入网页搜索评估，帮助解释为何用户重复或调整查询。 [机构人物页](https://www.thuir.cn/group/mzhang/) · [Google Scholar](https://scholar.google.com/citations?user=0HtCYQEAAAAJ) · [Incorporating Query Reformulating Behavior into Web Search Evaluation](https://doi.org/10.1145/3459637.3482438)
- <a id="ppl419"></a>**文继荣 Ji-Rong Wen**。在搜索研究中将查询内容与点击文档结合，用于识别表达不同、意图相近的查询。 [机构人物页](https://ai.ruc.edu.cn/szdw/zrjs/wjr/index.htm) · [Google Scholar](https://scholar.google.com/citations?user=tbxCHJgAAAAJ) · [Clustering User Queries of a Search Engine](https://archives.iw3c2.org/www10/cdrom/papers/368/index.html)
- <a id="ppl421"></a>**马少平 Shaoping Ma**。长期研究信息检索和搜索行为。此项研究分析搜索过程中用户为何以及如何改写查询。 [机构人物页](https://ai.thuir.cn/members/0_prof_0_mashaoping.html) · [Towards a Better Understanding of Query Reformulation Behavior in Web Search](https://dblp.org/rec/conf/www/ChenM0Z0M21.html)
- <a id="ppl6146"></a>**Suqi Cheng**。研究学习排序与网页查询理解，也在推荐和广告场景工作过。参与基于 ERNIE 的大规模网页语义检索。 [学术作者页](https://dblp.org/pid/69/8319.html) · [Pre-trained Language Model for Web-scale Retrieval in Baidu Search](https://arxiv.org/abs/2106.03373)
- <a id="ppl6151"></a>**Junjie Zhou**。研究微信视觉多模态表征与检索。参与 WeMM-Embedding，通过多阶段训练让图像、视频和文本可以在统一表征空间中比较相关性。 [个人开发主页](https://github.com/JUNJIE99) · [WeMM-Embedding: WeChat Multi-Modal Embedding Technical Report](https://arxiv.org/abs/2608.24053)
- <a id="ppl6157"></a>**李大海 Dahai Li**。任知乎 CTO 期间推动搜索和智能社区研发，曾公开解释站内搜索如何将传统相关性与深度语义特征用于召回和排序。之后转向面壁智能的模型研发与应用管理。 [职业主页](https://www.ncsti.gov.cn/kjdt/kjrd/rgzn_kjrd/202506/t20250616_207827.html) · [知乎搜索与社区智能化技术实践](https://segmentfault.com/a/1190000046054434)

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
- [Shangyu Chen](#ppl332)
- [Sulong Xu](#ppl334)
- [Han Zhu](#ppl338)
- [Zhuoye Ding](#ppl341)
- [Xiang Li](#ppl345)
- [Chi Liu](#ppl357)
- [田奇 Qi Tian](#ppl374)
- [孙付伟](#ppl405)
- [张瑞](#ppl406)
- [赵鑫 Wayne Xin Zhao](#ppl410)
- [于旭 Jeffrey Xu Yu](#ppl435)
- [陈雷 Lei Chen](#ppl436)
- [杨震原](#ppl6169)
- [Shuaiqiang Wang](people-domestic-internet.md#ppl685)
- [刘亦丁 Yiding Liu](people-domestic-internet.md#ppl729)
- [Yanan Niu](people-domestic-internet.md#ppl4774)

<a id="computational-advertising"></a>

### 计算广告

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computational-advertising#library)

[查本方向 57 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computational-advertising&people_focus=domestic-publications#library)

[查本方向 27 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computational-advertising&people_focus=domestic-academia#library)

[查本方向 52 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computational-advertising&people_focus=international-publications#library)

- <a id="ppl265"></a>**H. Brendan McMahan**。《Ad Click Prediction》第一作者。论文介绍在广告点击预测中使用 FTRL-Proximal、稀疏特征和概率校准的工程经验。 [机构人物页](https://research.google/people/author35837/) · [Ad Click Prediction: A View from the Trenches](https://research.google/pubs/ad-click-prediction-a-view-from-the-trenches/)
- <a id="ppl266"></a>**Steffen Rendle**。提出因子分解机，用低维向量内积估计稀疏特征的二阶交互。这一思路被用于推荐排序和广告 CTR 预测。 [机构人物页](https://research.google/people/steffenrendle/) · [Google Scholar](https://scholar.google.com/citations?user=yR-ugIoAAAAJ) · [Factorization Machines](https://doi.org/10.1109/ICDM.2010.127)
- <a id="ppl267"></a>**张伟楠 Weinan Zhang**。研究展示广告实时竞价，参与建立 iPinYou 竞价数据集与离线基准，统一出价策略的实验条件。 [个人主页](https://wnzhang.net/) · [Google Scholar](https://scholar.google.com/citations?user=Qzss0GEAAAAJ) · [Real-Time Bidding Benchmarking with iPinYou Dataset](https://arxiv.org/abs/1407.7073)
- <a id="ppl268"></a>**Jun Wang**。研究广告竞价系统的拍卖、预算分配和用户响应，合著专著系统梳理广告交易的模型与工程。 [机构人物页](https://profiles.ucl.ac.uk/10613-jun-wang) · [Display Advertising with Real-Time Bidding](https://arxiv.org/abs/1610.03013)
- <a id="ppl269"></a>**朱杰明 Jieming Zhu**。参与维护 CTR 预测开源框架 FuxiCTR，统一数据处理、训练和测试配置，帮助比较广告与推荐中的特征交互模型。 [个人主页](https://jiemingzhu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=oNKerP8AAAAJ) · [FuxiCTR](https://github.com/reczoo/FuxiCTR)
- <a id="ppl270"></a>**Olivier Chapelle**。与合作者研究展示广告响应预测，介绍用大规模稀疏特征预测点击与转化，以及如何刻画转化延迟。 [学术作者页](https://dblp.org/pid/05/6290.html) · [Simple and Scalable Response Prediction for Display Advertising](https://doi.org/10.1145/2532128)
- <a id="ppl319"></a>**Huifeng Guo**。《DeepFM》第一作者。让因子分解机与深层网络共享特征表示，同时学习低阶和高阶的特征交互。 [学术作者页](https://ijcai.org/authors/huifeng-guo/) · [Google Scholar](https://scholar.google.com/citations?user=jlBcPn8AAAAJ) · [DeepFM](https://ijcai.org/Proceedings/2017/239)
- <a id="ppl320"></a>**Guorui Zhou**。《Deep Interest Network》第一作者。根据待排序物品或广告给历史行为加权，使一个用户在不同候选下拥有不同兴趣表示。 [学术作者页](https://dblp.org/pid/172/0837.html) · [Google Scholar](https://scholar.google.com/citations?user=n_E0Bg4AAAAJ) · [Deep Interest Network for Click-Through Rate Prediction](https://arxiv.org/abs/1706.06978)
- <a id="ppl327"></a>**Kun Gai**。参与阿里巴巴广告点击预测研究。与合作者提出分片线性模型，用可学习的软划分把样本分配给不同线性模型，兼顾非线性建模与大规模训练。 [学术作者页](https://dblp.uni-trier.de/pid/59/2902.html) · [Learning Piece-wise Linear Models from Large Scale Data for Ad Click Prediction](https://arxiv.org/abs/1704.05194)
- <a id="ppl337"></a>**Xiao Ma**。以第一作者提出 ESMM，把点击和点击后转化联合起来建模，讨论点击样本选择偏差和转化样本稀疏。 [学术作者页](https://dblp.org/pid/35/573-28.html) · [Entire Space Multi-Task Model](https://arxiv.org/abs/1804.07931)
- <a id="ppl342"></a>**Qi Pi**。作为第一作者研究如何从很长的历史行为序列中建模用户兴趣，可与后续的 SIM 一起看。 [学术作者页](https://dblp.org/pid/167/0263.html) · [Practice on Long Sequential User Behavior Modeling for Click-Through Rate Prediction](https://arxiv.org/abs/1905.09248)
- <a id="ppl343"></a>**Xiaoqiang Zhu**。参与阿里展示广告的 DIN 和 SIM，SIM 先从历史行为里筛选与候选广告相关的记录，再估计点击率。 [学术作者页](https://dblp.org/pid/118/5116.html) · [Search-based User Interest Modeling with Lifelong Sequential Behavior Data for Click-Through Rate Prediction](https://arxiv.org/abs/2006.05639)
- <a id="ppl355"></a>**Junwei Pan**。研究大规模广告排序和推荐。与合作者分析共享特征嵌入造成的表征坍缩和任务耦合，并用能保留更多特征信息的模型做工业广告实验。 [个人主页](https://junwei-pan.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=sUaBkFkAAAAJ) · [Ads Recommendation in a Collapsed and Entangled World](https://arxiv.org/abs/2403.00793)
- <a id="ppl361"></a>**Jie Jiang**。参与腾讯广告大模型 LFM4Ads。把预训练得到的用户、广告及两者交互表征迁移到下游模型，在朋友圈和视频号等场景部署。 [学术作者页](https://dblp.org/pid/32/7018-15.html) · [LFM4Ads：Large Foundation Model for Ads Recommendation](https://arxiv.org/abs/2508.14948)
- <a id="ppl413"></a>**郑嘉琦 Jiaqi Zheng**。参与提出 STATE，应对互联网平台在线实验里支付金额等指标的长尾分布，以更稳定地估计平均处理效应。 [机构人物页](https://cs.nju.edu.cn/cs_en/98/a3/c55071a628899/page.htm) · [STATE: A Robust ATE Estimator of Heavy-Tailed Metrics for Variance Reduction in Online Controlled Experiments](https://arxiv.org/abs/2407.16337)

**跨领域人物**

- [Karl Luo](#ppl205)
- [Thorsten Joachims](#ppl264)
- [Lihong Li](#ppl271)
- [Jiaqi Ma](#ppl321)
- [Yulong Gu](#ppl333)
- [胡斌斌 Binbin Hu](#ppl335)
- [牟善磊 Shanlei Mu](#ppl351)
- [Yinqi Zhang](#ppl358)
- [Yao Hu](#ppl359)
- [Ruiming Tang](#ppl364)
- [杨震原](#ppl6169)

<a id="recommender-systems"></a>

### 推荐系统

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=recommender-systems#library)

[查本方向 320 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=recommender-systems&people_focus=domestic-publications#library)

[查本方向 272 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=recommender-systems&people_focus=domestic-academia#library)

[查本方向 17 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=recommender-systems&people_focus=international-publications#library)

[查本方向 32 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=recommender-systems&people_focus=international-academia#library)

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
- <a id="ppl331"></a>**Ruidong Han**。作为 MTGR 第一作者，介绍生成式推荐在美团外卖首页的排序建模和工业落地。 [职业主页](https://dblp1.uni-trier.de/pid/225/2691.html) · [MTGR: Industrial-Scale Generative Recommendation Framework in Meituan](https://arxiv.org/abs/2505.18654)
- <a id="ppl332"></a>**Shangyu Chen**。参与美团外卖首页的 MTGR 研究，个人主页还记录了在淘宝搜索排序团队的经历。 [个人主页](https://csyhhu.github.io/) · [MTGR: Industrial-Scale Generative Recommendation Framework in Meituan](https://arxiv.org/abs/2505.18654)
- <a id="ppl333"></a>**Yulong Gu**。参与京东大规模电商推荐中的多目标 Transformer 排序研究，可结合论文看如何共享行为序列信息。 [个人主页](https://guyulongcs.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=_p_9y7wAAAAJ) · [Deep Multifaceted Transformers for Multi-objective Ranking in Large-Scale E-commerce Recommender Systems](https://doi.org/10.1145/3340531.3412697)
- <a id="ppl334"></a>**Sulong Xu**。参与京东电商惊喜推荐框架的研究，从业务实践看用户熟悉的商品兴趣如何与推荐探索结合。 [学术作者页](https://dblp.org/pid/267/9561.html) · [An Industrial Framework for Personalized Serendipitous Recommendation in E-commerce](https://dblp.org/rec/conf/recsys/WangZDHQZMDX23.html)
- <a id="ppl338"></a>**Han Zhu**。作为 TDM 第一作者研究树结构如何缩小候选集合，使深度兴趣模型能用于大规模召回。 [学术作者页](https://dblp.org/pid/02/1555-1.html) · [Google Scholar](https://scholar.google.com/citations?user=kAT8BcIAAAAJ) · [Learning Tree-based Deep Model for Recommender Systems](https://arxiv.org/abs/1801.02294)
- <a id="ppl341"></a>**Zhuoye Ding**。参与京东面向多个目标的 Transformer 排序建模，亦发表过电商商品文案和推荐探索的研究。 [学术作者页](https://dblp.org/pid/14/7676.html) · [Deep Multifaceted Transformers for Multi-objective Ranking in Large-Scale E-commerce Recommender Systems](https://doi.org/10.1145/3340531.3412697)
- <a id="ppl345"></a>**Xiang Li**。参与美团搜索与推荐的联合建模，也参与外卖首页的生成式推荐框架研究。 [学术作者页](https://dblp.org/pid/40/1491-67.html) · [Unified Dual-Intent Translation for Joint Modeling of Search and Recommendation](https://arxiv.org/abs/2407.00912)
- <a id="ppl347"></a>**Bin Yin**。参与美团 MTGR，研究将外卖推荐行为序列和排序目标放进一套生成式框架。 [学术作者页](https://dblp.org/pid/00/9196-4.html) · [MTGR: Industrial-Scale Generative Recommendation Framework in Meituan](https://arxiv.org/abs/2505.18654)
- <a id="ppl352"></a>**Zhuoran Liu**。担任 Monolith 论文第一作者。系统用支持淘汰的无冲突嵌入表存储动态稀疏特征，并持续把在线用户行为用于模型训练。 [学术作者页](https://dblp.org/pid/137/6081-4.html) · [Monolith：Real Time Recommendation System](https://arxiv.org/abs/2209.07663)
- <a id="ppl353"></a>**Zhifang Fan**。与合作者把工业推荐中的异构特征组织为 Token，通过混合和逐 Token 变换提高排序模型容量，并评估线上推理成本。 [学术作者页](https://dblp.org/pid/125/6586.html) · [RankMixer：Scaling Up Ranking Models in Industrial Recommenders](https://arxiv.org/abs/2507.15551)
- <a id="ppl354"></a>**Hongyan Tang**。担任 PLE 论文第一作者。模型把任务专用专家和共享专家分层组织，缓解内容推荐中播放次数、观看时长等目标相互牵制的问题。 [学术作者页](https://dblp.org/pid/72/6851.html) · [PLE：Progressive Layered Extraction](https://doi.org/10.1145/3383313.3412236)
- <a id="ppl357"></a>**Chi Liu**。担任 KuaiFormer 论文第一作者。模型用 Transformer 预测用户下一步行为，把近期兴趣和多种长期兴趣用于短视频候选召回。 [学术作者页](https://dblp.org/pid/36/1312-3.html) · [KuaiFormer：Transformer-Based Retrieval at Kuaishou](https://arxiv.org/abs/2411.10057)
- <a id="ppl358"></a>**Yinqi Zhang**。担任 OneModel 论文第一作者。该模型联合使用小红书内容推荐、广告和商家服务的用户行为，在共享的跨场景模型上做多目标排序。 [学术作者页](https://dblp.org/pid/74/2371.html) · [OneModel：A Unified Foundation for Platform-Scale Multi-Scenario Ranking](https://arxiv.org/abs/2608.18606)
- <a id="ppl360"></a>**Chuanjiang Luo**。参与网易云音乐的音乐推荐研究。与合作者用渐进式残差量化为音乐建立语义编码，并结合多模态信号建模听歌偏好。 [学术作者页](https://dblp.org/pid/64/1835.html) · [Progressive Semantic Residual Quantization for Multimodal-Joint Interest Modeling in Music Recommendation](https://arxiv.org/abs/2508.20359)
- <a id="ppl363"></a>**刘展宇 Zhanyu Liu**。在快手 OneRec 团队实习期间参与生成式推荐研究。OneRec-Think 把推荐和可读的文本推理放进同一个模型，并用提前推理方案支持线上服务。 [个人主页](https://zhyliu00.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=VAnWz0IAAAAJ) · [OneRec-Think：In-Text Reasoning for Generative Recommendation](https://aclanthology.org/2026.acl-long.123/)
- <a id="ppl364"></a>**Ruiming Tang**。参与快手推荐系统研究。OneRec-V2 将推荐作为端到端生成任务，研究如何扩展模型并用强化学习进行偏好对齐。 [学术作者页](https://dblp.org/pid/24/10003.html) · [Google Scholar](https://scholar.google.com/citations?user=vXbEJfQAAAAJ) · [OneRec-V2 Technical Report](https://arxiv.org/abs/2508.20900)
- <a id="ppl366"></a>**梁家浩 Jiahao Liang**。在小红书推荐算法团队实习期间参与 OneModel，也研究推荐图谱分布变化下的表征泛化。 [个人主页](https://jh-aliang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=0jPs70wAAAAJ) · [C-HyPOD：Causal Hyperbolic Representation Learning for Graph Out-of-Distribution Recommendation](https://doi.org/10.1145/3774904.3792553)
- <a id="ppl367"></a>**Da Guo**。参与网易云音乐推荐代理 Melo 的研究。系统组合音乐目录、检索和用户偏好工具，在工具链失效时根据具体错误放宽或修改请求后重试。 [学术作者页](https://dblp.org/pid/08/4955.html) · [Melo：A Production LLM-Powered Music Recommendation Agent](https://arxiv.org/abs/2607.23718)
- <a id="ppl405"></a>**孙付伟**。曾负责知乎推荐技术团队，公开介绍将相对独立的推荐场景接入通用架构的过程，包括召回、两级排序和多路结果融合。 [职业主页](https://time.geekbang.org/dailylesson/detail/100022913) · [知乎推荐系统的 Go 重构实践](https://developer.cloud.tencent.com/article/1421007)
- <a id="ppl406"></a>**张瑞**。曾在知乎负责首页信息流产品的技术研发。公开分享了知乎首页从按时间展示逐步转向机器学习排序的过程，涉及内容质量、互动目标与长期体验。 [职业主页](https://ai2018.csdn.net/m/topic/ai_nextcon2018/guest?id=6950&language=ch&mid=1664) · [知乎首页信息流系统与推荐策略（2018 AI 开发者大会）](https://cloud.tencent.com/developer/article/1373398)
- <a id="ppl410"></a>**赵鑫 Wayne Xin Zhao**。参与建设 RecBole，将推荐数据、模型训练和评估流程统一起来，便于在同一实验条件下比较模型。 [机构人物页](https://ai.ruc.edu.cn/GSAI_HOME/FACULTYn/XinZhao/index.htm) · [Google Scholar](https://scholar.google.com/citations?user=JNhNacoAAAAJ) · [RecBole: Towards a Unified, Comprehensive and Efficient Framework for Recommendation Algorithms](https://arxiv.org/abs/2011.01731)
- <a id="ppl411"></a>**吴书 Shu Wu**。提出 SR-GNN，将当前会话中的点击及转移关系组织成图，在长历史不可用时预测下一项。 [机构人物页](https://people.ucas.edu.cn/~shuwu) · [Session-Based Recommendation with Graph Neural Networks](https://arxiv.org/abs/1811.00855)
- <a id="ppl416"></a>**庄福振 Fuzhen Zhuang**。研究跨场景迁移与用户表示；这项工作通过低维表示对齐，把源域信息用于目标域的推荐。 [个人主页](https://fuzhenzhuang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=klJBYrAAAAAJ) · [Low-dimensional Alignment for Cross-Domain Recommendation](https://doi.org/10.1145/3459637.3482137)
- <a id="ppl418"></a>**刘宏志 Hongzhi Liu**。研究如何用集成学习结合多类序列信号，预测用户下一步会交互的物品。 [机构人物页](https://ss.pku.edu.cn/sztd/gcglsssz/3797396d7e7e4ece91563bcc2cac7291.htm) · [Sequential ensemble learning for next item recommendation](https://ir.pku.edu.cn/handle/20.500.11897/690840)
- <a id="ppl420"></a>**王灿 Can Wang**。参与研究怎么将用户之间的协同行为编码进图表示，并将信号引入语言模型进行下一项推荐。 [机构人物页](https://person.zju.edu.cn/en/wangcan) · [Google Scholar](https://scholar.google.com/citations?user=C63q3HoAAAAJ) · [Making Collaborative Signals Count: Graph-Aware Large Language Models for Sequential Recommendation](https://arxiv.org/abs/2608.12184)
- <a id="ppl6150"></a>**王树森 Shusen Wang**。研究机器学习、强化学习和推荐系统。2022 年在中国人民大学报告小红书搜索引擎中的机器学习经验，报告讨论检索与排序等环节。 [个人主页](https://wangshusen.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=HAf4pEoAAAAJ) · [小红书搜索引擎（中国人民大学高瓴人工智能学院学术讲座）](https://ai.ruc.edu.cn/xsjz/20220426003.html)
- <a id="ppl6155"></a>**Shijia Wang**。研究在线音乐推荐和基于大模型的选曲。作为 Melo 第一作者，介绍如何结合音乐检索、工具编排和故障重试，把抽象的听歌偏好转成可执行的歌单建议。 [职业主页](https://orcid.org/0000-0001-9170-1889) · [Melo: A Production LLM-Powered Music Recommendation Agent](https://arxiv.org/abs/2607.23718)
- <a id="ppl6169"></a>**杨震原**。在 2021 年火山引擎品牌发布会公开介绍做推荐、搜索、广告系统及数据基础设施的经历，并讨论了个性化推荐的产品应用。 [公开人物资料](https://docs.volcengine.com/docs/technical-analysis/byte-dance-yang-zhen-yuan-byte-dances-growth-has-no-secrets?lang=en) · [砍柴网 · 2021 年火山引擎公开发布会](https://m.ikanchai.com/pcarticle/426917)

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
- [殷大伟 Dawei Yin](#ppl328)
- [邹立新 Lixin Zou](#ppl329)
- [胡斌斌 Binbin Hu](#ppl335)
- [Xiao Ma](#ppl337)
- [Jiongnan Liu](#ppl340)
- [Qi Pi](#ppl342)
- [Xiaoqiang Zhu](#ppl343)
- [陈超超 Chaochao Chen](#ppl344)
- [邹燕燕 Yanyan Zou](#ppl349)
- [吴世康 Shikang Wu](#ppl350)
- [牟善磊 Shanlei Mu](#ppl351)
- [Junwei Pan](#ppl355)
- [Xiaoxue Zang](#ppl356)
- [Yao Hu](#ppl359)
- [Jie Jiang](#ppl361)
- [HevLfreis](#ppl368)
- [石川 Chuan Shi](#ppl412)
- [郑嘉琦 Jiaqi Zheng](#ppl413)
- [张敏 Min Zhang](#ppl414)
- [张铭 Ming Zhang](#ppl415)
- [刘淇 Qi Liu](#ppl417)
- [文继荣 Ji-Rong Wen](#ppl419)
- [项亮 Liang Xiang](#ppl6163)
- [Jiangxia Cao](people-domestic-internet.md#ppl1337)

<a id="natural-language-processing"></a>

### 自然语言处理（NLP）

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=natural-language-processing#library)

[查本方向 86 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=natural-language-processing&people_focus=domestic-publications#library)

[查本方向 119 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=natural-language-processing&people_focus=domestic-academia#library)

[查本方向 15 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=natural-language-processing&people_focus=international-publications#library)

[查本方向 26 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=natural-language-processing&people_focus=international-academia#library)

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
- <a id="ppl349"></a>**邹燕燕 Yanyan Zou**。参与京东商品文案生成系统，论文同时记录了推荐文案和直播写作辅助两类应用。 [个人主页](https://yanyan.page/) · [Automatic product copywriting for e-commerce](https://onlinelibrary.wiley.com/doi/full/10.1002/aaai.12084)
- <a id="ppl376"></a>**孟凡东 Fandong Meng**。微信机器翻译研究者。WMT21 的系统论文披露了微信翻译参加多语言方向评测的系统设计与实验设置。 [个人主页](https://fandongmeng.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=sA8U4S0AAAAJ) · [WeChat Neural Machine Translation Systems for WMT21](https://aclanthology.org/2021.wmt-1.23/)
- <a id="ppl377"></a>**涂兆鹏 Zhaopeng Tu**。早期机器翻译工作用覆盖向量记录已处理的源词，帮助减轻漏译和重复翻译。其主页也列出在腾讯混元负责数字人算法的经历。 [个人主页](https://tuzhaopeng.github.io/) · [Modeling Coverage for Neural Machine Translation](https://aclanthology.org/P16-1008/)
- <a id="ppl400"></a>**鲍宇 Yu Bao**。在字节 Seed 研究多语言模型。其 NAACL 工作先学习目标端的离散类别，再利用这些类别约束并行解码，以处理一种源文存在多种译法的问题。 [个人主页](https://baoy-nlp.github.io/) · [Non-Autoregressive Translation by Learning Target Categorical Codes](https://aclanthology.org/2021.naacl-main.458/)
- <a id="ppl401"></a>**Shanbo Cheng**。曾负责字节的跨语言应用团队，参与火山翻译。AR 研究如何自动修复回译得到的合成双语数据，减少低质量配对对训练的影响。 [个人主页](https://sites.google.com/view/chengshanbo/home) · [AR: Auto-Repair the Synthetic Data for Neural Machine Translation](https://arxiv.org/abs/2004.02196)
- <a id="ppl404"></a>**Renjie Zheng**。曾在百度研究院从事机器翻译。其自适应同声传译研究讨论依据已读源文决定何时输出译文，从而衡量翻译质量与时延。 [个人主页](https://www.renj.me/) · [Google Scholar](https://scholar.google.com/citations?user=W0ZMlqwAAAAJ) · [Data-Driven Adaptive Simultaneous Machine Translation](https://arxiv.org/abs/2204.12672)
- <a id="ppl422"></a>**刘挺 Ting Liu**。参与建设哈工大语言技术平台 LTP，将分词、词性标注和句法分析等中文处理环节接入同一套工具。 [机构人物页](https://homepage.hit.edu.cn/liuting) · [LTP: A Chinese Language Technology Platform](https://aclanthology.org/C10-3004/)
- <a id="ppl423"></a>**黄书剑 Shujian Huang**。研究机器翻译中的生成与解码。合作论文学习目标端离散类别，用它约束并行翻译时的输出选择。 [机构人物页](https://cs.nju.edu.cn/cs_en/97/2f/c55070a628527/page.htm) · [Non-Autoregressive Translation by Learning Target Categorical Codes](https://aclanthology.org/2021.naacl-main.458/)
- <a id="ppl428"></a>**黄萱菁 Xuanjing Huang**。长期研究中文自然语言处理。参与对抗式多标准中文分词，训练模型共享不同标注标准的信息，同时保留各标准的边界规则。 [个人主页](https://xuanjing-huang.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=RGsMgZA4H78C) · [Adversarial Multi-Criteria Learning for Chinese Word Segmentation](https://aclanthology.org/P17-1110/)
- <a id="ppl431"></a>**赵海 Hai Zhao**。研究中文分词及结构预测。早期代表工作把分词建模为字符级标注任务，便于理解统计 NLP 的特征模板与解码。 [机构人物页](https://www.cs.sjtu.edu.cn/jiaoshiml/zhaohai.html) · [An Improved Chinese Word Segmentation System with Conditional Random Field](https://aclanthology.org/W06-0127/)
- <a id="ppl432"></a>**刘洋 Yang Liu**。研究统计及神经机器翻译。早期工作用源语言语法树与目标串组成对齐模版，解决跨度较长的重排序问题。 [机构人物页](https://www.cs.tsinghua.edu.cn/csen/info/1312/4390.htm) · [Tree-to-String Alignment Template for Statistical Machine Translation](https://aclanthology.org/P06-1077/)
- <a id="ppl6145"></a>**彭敏龙 Minlong Peng**。研究稳健自然语言处理、实体识别和文本表示。NormNet 用名词短语归一化研究模型面对同义表述时的稳健性。 [个人主页](https://v-mipeng.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=ugZ0lVQAAAAJ) · [NormNet: Normalize Noun Phrases for More Robust NLP](https://aclanthology.org/2023.findings-acl.136/)
- <a id="ppl6149"></a>**罗智凌 Zhiling Luo**。曾在阿里云做代码与推理模型及智能体研究。作为析言 XiYan-SQL 论文通信作者之一，研究怎样生成多个候选 SQL 并作校验与选择。 [职业主页](https://www.bruceluo.net/) · [A Preview of XiYan-SQL: A Multi-Generator Ensemble Framework for Text-to-SQL](https://arxiv.org/abs/2411.08599)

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
- [殷大伟 Dawei Yin](#ppl328)
- [邹立新 Lixin Zou](#ppl329)
- [Shengqiang Zhang](#ppl330)
- [Daiting Shi](#ppl339)
- [Shaosheng Cao](#ppl365)
- [程展展 Zhanzhan Cheng](#ppl397)
- [赵鑫 Wayne Xin Zhao](#ppl410)
- [文继荣 Ji-Rong Wen](#ppl419)
- [俞凯 Kai Yu](#ppl433)
- [肖仰华 Yanghua Xiao](#ppl437)
- [孙天祥 Tianxiang Sun](#ppl4306)
- [黄非 Fei Huang](people-domestic-internet.md#ppl462)
- [Jing Liu](people-domestic-internet.md#ppl649)
- [王仲远 Zhongyuan Wang](people-domestic-internet.md#ppl1369)

<a id="computer-vision"></a>

### 计算机视觉

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computer-vision#library)

[查本方向 529 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computer-vision&people_focus=domestic-publications#library)

[查本方向 639 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computer-vision&people_focus=domestic-academia#library)

[查本方向 67 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computer-vision&people_focus=international-publications#library)

[查本方向 139 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=computer-vision&people_focus=international-academia#library)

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
- <a id="ppl370"></a>**Zeming Li**。曾负责旷视基础检测团队。Light-Head R-CNN 减少了两阶段检测器在逐候选区域处理上的开销，可和 Faster R-CNN 一起对照。 [个人主页](https://www.zemingli.com/) · [Light-Head R-CNN](https://arxiv.org/abs/1711.07264)
- <a id="ppl371"></a>**Zheng Ge**。YOLOX 第一作者。论文把无锚框检测、解耦检测头和 SimOTA 标签分配放到同一条工程可复现的基线上。 [个人主页](https://joker316701882.github.io/) · [YOLOX](https://arxiv.org/abs/2107.08430)
- <a id="ppl372"></a>**王云鹤 Yunhe Wang**。研究手机等端侧环境下的视觉模型效率。AdderNet 用 L1 距离替换传统卷积中的乘加相关运算，比较这类算子对训练和推理的影响。 [个人主页](https://www.wangyunhe.site/) · [Google Scholar](https://scholar.google.com/citations?user=isizOkYAAAAJ) · [AdderNet](https://arxiv.org/abs/1912.13200)
- <a id="ppl373"></a>**Kai Han**。GhostNet 第一作者。适合从特征图之间的冗余出发，理解轻量网络结构设计与延迟、算力之间的关系。 [个人主页](https://iamhankai.github.io/) · [GhostNet](https://arxiv.org/abs/1911.11907)
- <a id="ppl374"></a>**田奇 Qi Tian**。长期研究图像检索和计算机视觉。参与 GhostNet，可从特征构造与重复计算的角度理解轻量网络。 [个人主页](https://www.qitian1987.com/index.html) · [Google Scholar](https://scholar.google.com/citations?user=61b6eYkAAAAJ) · [GhostNet](https://arxiv.org/abs/1911.11907)
- <a id="ppl375"></a>**王井东 Jingdong Wang**。曾任百度计算机视觉首席科学家。HRNet 通过并行的多分辨率分支和反复融合保留高分辨率特征，可用于姿态估计和语义分割。 [个人主页](https://jingdongwang2017.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=z5SPCmgAAAAJ) · [Deep High-Resolution Representation Learning for Visual Recognition](https://arxiv.org/abs/1908.07919)
- <a id="ppl381"></a>**Bo Li**。负责 vivo 蓝图影像实验室研究。参与构建 EditHF-1M，为图像编辑结果提供细粒度的人类偏好反馈。 [个人主页](https://libraboli.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=NVzQ87sAAAAJ) · [EditHF-1M](https://arxiv.org/abs/2603.14916)
- <a id="ppl382"></a>**Shanyan Guan**。在 vivo 从事 AI 影像研发。参与 BluePixel，研究 4K 图像编辑时如何平衡细节保真和编辑指令遵循。 [个人主页](https://syguan96.github.io/) · [BluePixel](https://arxiv.org/abs/2610.19882)
- <a id="ppl383"></a>**Qingan Yan**。曾在 OPPO 美国研究中心带队做三维空间理解。参与 ActiveGAMER，可用于学习主动探索与 3D 高斯建图的结合。 [个人主页](https://yanqingan.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=EBQuyRAAAAAJ) · [ActiveGAMER](https://github.com/oppo-us-research/ActiveGAMER)
- <a id="ppl384"></a>**高继扬 Jiyang Gao**。参与 Momenta 的感知、规划与定位研发。其在 Waymo 时期发表的 VectorNet 使用向量化地图和交通参与者轨迹做运动预测。 [个人主页](https://jiyanggao.github.io/) · [VectorNet](https://openaccess.thecvf.com/content_CVPR_2020/html/Gao_VectorNet_Encoding_HD_Maps_and_Agent_Dynamics_From_Vectorized_Representation_CVPR_2020_paper.html)
- <a id="ppl385"></a>**张啸宇 Xiaoyu Zhang**。从事自动驾驶和机器人视觉研究。代表论文利用二维和三维网格筛选地图点，在定位可用性和地图存储之间做权衡。 [个人主页](https://fishmarch.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=GUbdeFsAAAAJ) · [Efficient Map Sparsification Based on 2D and 3D Discretized Grids](https://arxiv.org/abs/2303.10882)
- <a id="ppl386"></a>**Weihua Chen**。研究行人重识别和人物视觉预训练。SOLIDER 用语义引导的人体表征支持姿态估计、行人重识别等下游任务。 [个人主页](https://cwhgn.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=KWVlYaMAAAAJ) · [SOLIDER](https://openaccess.thecvf.com/content/CVPR2023/html/Chen_Beyond_Appearance_A_Semantic_Controllable_Self-Supervised_Learning_Framework_for_Human-Centric_CVPR_2023_paper.html)
- <a id="ppl387"></a>**王晓刚 Xiaogang Wang**。商汤联合创始人，其研究包括视觉识别和目标检测。参与 Deformable DETR，以稀疏采样减轻原始 DETR 的训练收敛与多尺度特征处理难题。 [机构人物页](https://www.ee.cuhk.edu.hk/en-gb/people/academic-staff/professors/prof-xiaogang-wang.asp) · [Deformable DETR](https://arxiv.org/abs/2010.04159)
- <a id="ppl388"></a>**代季峰 Jifeng Dai**。曾领导商汤研究院视觉表征和自动驾驶相关团队。Deformable DETR 在参考点附近学习有限采样位置，可用来理解检测模型中的稀疏注意力。 [个人主页](https://jifengdai.org/) · [Google Scholar](https://scholar.google.com/citations?user=SH_-B_AAAAAJ) · [Deformable DETR](https://arxiv.org/abs/2010.04159)
- <a id="ppl389"></a>**Xuewu Lin**。Sparse4D 第一作者。该系列工作采用稀疏实例和跨帧特征融合，从车载多视角图像中直接进行三维目标检测。 [个人开发主页](https://github.com/linxuewu) · [Sparse4D](https://arxiv.org/abs/2211.10581)
- <a id="ppl392"></a>**林达华 Dahua Lin**。参与 MMDetection，把常见检测器拆成可复用组件，方便对照骨干网络、特征融合及训练方案。 [机构人物页](https://www.ie.cuhk.edu.hk/faculty/LIN-Dahua/) · [MMDetection](https://arxiv.org/abs/1906.07155)
- <a id="ppl393"></a>**余刚 Gang Yu**。曾在旷视及腾讯从事视觉研究。参与 Light-Head R-CNN，适合阅读轻量两阶段目标检测的特征设计。 [个人主页](https://www.skicyyu.org/) · [Google Scholar](https://scholar.google.com/citations?user=BJdigYsAAAAJ) · [Light-Head R-CNN](https://arxiv.org/abs/1711.07264)
- <a id="ppl394"></a>**Tianwei Lin**。参与 Sparse4D，研究如何把多相机观测与历史帧结合，随后转向机器人操作研究。 [个人主页](https://wzmsltw.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=9oQiDgsAAAAJ) · [Sparse4D](https://arxiv.org/abs/2211.10581)
- <a id="ppl396"></a>**Jiacheng Wei**。小鹏机器人研究者。参与 XPACE，用来源不同的轨迹建模环境动态与动作，用于机器人学习。 [个人主页](https://plusmultiply.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=Dnp03EEAAAAJ) · [XPACE](https://arxiv.org/abs/2609.17372)
- <a id="ppl397"></a>**程展展 Zhanzhan Cheng**。研究自然场景中的文字识别。Focusing Attention 直接约束序列识别模型的注意力位置，以减少复杂图像里的字符错配。 [个人主页](https://chengzhanzhan.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=YrafmOUAAAAJ) · [Focusing Attention: Towards Accurate Text Recognition in Natural Images](https://arxiv.org/abs/1709.02054)
- <a id="ppl399"></a>**Chao Peng**。Global Convolutional Network 第一作者。该工作用可分解的大卷积核扩大感受野，讨论分割中的类别识别与边界定位。 [学术作者页](https://dblp.org/pid/85/6436-1.html) · [Large Kernel Matters](https://arxiv.org/abs/1703.02719)
- <a id="ppl402"></a>**Lin Huang**。在网易游戏从事 AI 工程。Neural Voting Field 让图像特征对相机坐标系中的关节位置投票，用于三维手部姿态估计。 [个人主页](https://linhuang17.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=Kwhor_EAAAAJ) · [Neural Voting Field for Camera-Space 3D Hand Pose Estimation](https://arxiv.org/abs/2305.04328)
- <a id="ppl403"></a>**Wei Jing**。曾负责网易伏羲家庭机器人研发。参与 EA-RAS，研究端到端恢复人体解剖骨架，可对照普通图像关键点估计和三维骨骼重建的差别。 [个人主页](https://weijing.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=12L_IZMAAAAJ) · [EA-RAS: Towards Efficient and Accurate End-to-End Reconstruction of Anatomical Skeleton](https://arxiv.org/abs/2409.01555)
- <a id="ppl424"></a>**程明明 Ming-Ming Cheng**。研究显著目标检测。Global Contrast Based Salient Region Detection 用全局颜色差异和空间位置估计哪些区域最容易吸引注意。 [个人主页](https://mmcheng.net/cmm/) · [Google Scholar](https://scholar.google.com/citations?user=huWpVyEAAAAJ) · [Global Contrast Based Salient Region Detection](https://mmcheng.net/salobj/)
- <a id="ppl425"></a>**林宙辰 Zhouchen Lin**。从优化角度研究视觉数据中的低秩结构。代表论文用增广拉格朗日法分离低秩矩阵与稀疏误差，可用于理解遮挡和背景建模。 [个人主页](https://zhouchenlin.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=TanjFwoAAAAJ) · [The Augmented Lagrange Multiplier Method for Exact Recovery of Corrupted Low-Rank Matrices](https://arxiv.org/abs/1009.5055)
- <a id="ppl429"></a>**左旺孟 Wangmeng Zuo**。参与 FFDNet，用噪声水平图作为额外输入，同一模型可适配不同强度和空间分布的噪声。 [机构人物页](https://homepage.hit.edu.cn/wangmengzuo?lang=en) · [FFDNet](https://arxiv.org/abs/1710.04026)
- <a id="ppl430"></a>**姜育刚 Yu-Gang Jiang**。参与 THUMOS 视频动作识别基准建设。该挑战把现实视频中的动作分类和时间区间定位放进同一评测。 [机构人物页](https://software.fudan.edu.cn/b5/d5/c29336a308693/page.htm) · [The THUMOS Challenge on Action Recognition for Videos “in the Wild”](https://www.sciencedirect.com/science/article/pii/S1077314216301710)
- <a id="ppl438"></a>**王利民 Limin Wang**。南京大学教授，研究视频表示和动作识别。与合作者提出 Temporal Segment Networks，将视频按时间划分并聚合不同片段的预测，让模型覆盖更长的动作过程。 [个人主页](https://wanglimin.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=HEuN8PcAAAAJ) · [Temporal Segment Networks for Action Recognition in Videos](https://arxiv.org/abs/1705.02953)
- <a id="ppl439"></a>**王兴刚 Xinggang Wang**。华中科技大学教授，研究目标检测、多目标跟踪和视觉表征。参与 YOLO-World，将图文对齐训练引入实时检测器，支持通过文本指定检测类别。 [个人主页](https://xwcv.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=qNCTLV0AAAAJ) · [YOLO-World: Real-Time Open-Vocabulary Object Detection](https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_YOLO-World_Real-Time_Open-Vocabulary_Object_Detection_CVPR_2024_paper.pdf)
- <a id="ppl440"></a>**林倞 Liang Lin**。中山大学教授，长期研究计算机视觉。与合作者利用上下文建模改进人体解析，将人体结构和相邻区域的信息用于细粒度像素分割。 [机构人物页](https://cse.sysu.edu.cn/teacher/LinLiang) · [Google Scholar](https://scholar.google.com/citations?user=Nav8m8gAAAAJ) · [Human Parsing with Contextualized Convolutional Neural Network](https://pubmed.ncbi.nlm.nih.gov/26955019/)
- <a id="ppl441"></a>**李厚强 Houqiang Li**。中国科学技术大学教授，研究视频编码与理解。参与 SignBERT+，用手部结构先验做自监督预训练，再迁移到手语识别任务。 [机构人物页](https://ustc-slr.github.io/author/houqiang-li/) · [Google Scholar](https://scholar.google.com/citations?user=7sFMIKoAAAAJ) · [SignBERT+: Hand-Model-Aware Self-Supervised Pre-Training for Sign Language Understanding](https://arxiv.org/abs/2305.04868)
- <a id="ppl442"></a>**卢湖川 Huchuan Lu**。大连理工大学教授，研究视觉跟踪和图像理解。与合作者将可适应目标和场景的空间约束引入相关滤波器，用于连续帧中的目标定位。 [机构人物页](https://faculty.dlut.edu.cn/Huchuan_Lu/zh_CN/index.htm) · [Google Scholar](https://scholar.google.com/citations?user=D3nE0agAAAAJ) · [Visual Tracking via Adaptive Spatially-Regularized Correlation Filters](https://faculty.dlut.edu.cn/Huchuan_Lu/zh_CN/lwcg/749978/content/267999.htm)
- <a id="ppl6143"></a>**汤晓鸥 Xiaoou Tang**。香港中文大学多媒体实验室创办人。研究计算机视觉、人脸识别和图像理解，署名 DeepID 系列研究。 [机构人物页](https://research.cuhk.edu.hk/en/persons/xiaoou-tang/) · [DeepID 人脸表示论文](https://openaccess.thecvf.com/content_cvpr_2014/html/Sun_Deep_Learning_Face_2014_CVPR_paper.html)
- <a id="ppl6148"></a>**程博 Bo Cheng**。研究可控图像与视频生成编辑。RevealLayer 针对遮挡关系恢复图像的可见和隐藏图层，支持分层编辑。 [学术作者页](https://dblp.org/pid/05/2700-16.html) · [RevealLayer: Disentangling Hidden and Visible Layers via Occlusion-Aware Image Decomposition](https://proceedings.mlr.press/v306/wang26lc.html)
- <a id="ppl6159"></a>**张正友 Zhengyou Zhang**。研究相机标定、三维视觉和机器人。其相机标定论文利用不同视角拍摄的平面图案估计相机参数，这项工作发表于其微软研究院阶段。 [职业主页](https://phys.swjtu.edu.cn/info/1038/47101.htm) · [A Flexible New Technique for Camera Calibration](https://www.microsoft.com/en-us/research/publication/a-flexible-new-technique-for-camera-calibration/)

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
- [Ke Mei](#ppl362)

<a id="speech-and-audio"></a>

### 语音与音频

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=speech-and-audio#library)

[查本方向 203 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=speech-and-audio&people_focus=domestic-publications#library)

[查本方向 98 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=speech-and-audio&people_focus=domestic-academia#library)

[查本方向 14 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=speech-and-audio&people_focus=international-publications#library)

[查本方向 13 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=speech-and-audio&people_focus=international-academia#library)

- <a id="ppl307"></a>**Alex Graves**。《CTC》第一作者。将不同可能的对齐路径加总，在没有逐帧标注的条件下训练模型输出标签序列。 [个人主页](https://www.cs.toronto.edu/~graves/) · [Connectionist Temporal Classification](https://doi.org/10.1145/1143844.1143891)
- <a id="ppl308"></a>**Aäron van den Oord**。《WaveNet》第一作者。用因果扩张卷积建模原始音频样本，在不同感受野尺度上学习语音与声音结构。 [个人主页](https://avdnoord.github.io/homepage/) · [Google Scholar](https://scholar.google.com/citations?user=TqUN-LwAAAAJ) · [WaveNet: A Generative Model for Raw Audio](https://arxiv.org/abs/1609.03499)
- <a id="ppl309"></a>**Alexei Baevski**。《wav2vec 2.0》第一作者。遮住部分音频表示并用对比目标预测量化特征，再用少量有标注语音进行微调。 [个人开发主页](https://github.com/abaevski) · [wav2vec 2.0](https://arxiv.org/abs/2006.11477)
- <a id="ppl310"></a>**Daniel Povey**。发起 Kaldi 语音识别工具，推动标准化声学建模、发音词典、解码图与实验配方的开源实现。 [个人主页](https://www.danielpovey.com/) · [Kaldi Speech Recognition Toolkit](https://kaldi-asr.org/doc/)
- <a id="ppl311"></a>**Shinji Watanabe**。《ESPnet》工具论文第一作者，推动端到端语音识别与语音合成的公共配方、训练流程和可复现实验。 [个人主页](https://sw005320.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=U5xRA6QAAAAJ) · [ESPnet: End-to-End Speech Processing Toolkit](https://arxiv.org/abs/1804.00015)
- <a id="ppl378"></a>**俞栋 Dong Yu**。研究多人混叠语音识别。排列不变训练在损失计算中处理说话人输出顺序，适合入门单通道语音分离。 [个人主页](https://dongyu888.github.io/) · [Recognizing Multi-Talker Speech With Permutation Invariant Training](https://arxiv.org/abs/1704.01985)
- <a id="ppl379"></a>**Zhifu Gao**。FunASR 第一作者。该工具把识别、语音活动检测及文本后处理纳入可运行的流程，便于复现实验和部署。 [个人开发主页](https://github.com/LauraGPT) · [FunASR](https://arxiv.org/abs/2305.11013)
- <a id="ppl380"></a>**杜俊 Jun Du**。与科大讯飞团队参与 CHiME-5 远场语音挑战，适合了解真实家庭噪声下的多麦克风语音识别。 [机构人物页](https://faculty.ustc.edu.cn/dujun/zh_CN/index.htm) · [The USTC-iFlytek Systems for CHiME-5 Challenge](https://www.isca-archive.org/chime_2018/du18_chime.html)
- <a id="ppl390"></a>**姚增伟 Zengwei Yao**。Zipformer 第一作者。其结构用不同时间分辨率的编码器堆栈降低长语音建模的计算和显存成本。 [个人开发主页](https://github.com/yaozengwei) · [Zipformer](https://arxiv.org/abs/2310.11230)
- <a id="ppl391"></a>**Fangjun Kuang**。参与 Zipformer 和开源 ASR 工具，适合结合训练配方和解码代码理解从语音模型到应用的流程。 [个人开发主页](https://github.com/csukuangfj) · [Zipformer](https://arxiv.org/abs/2310.11230)
- <a id="ppl395"></a>**康魏 Wei Kang**。曾参与小米开源语音工具。Zipformer 展示了多时间尺度编码和语音识别工程的结合。 [个人主页](https://pkufool.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=dyIpw7kAAAAJ) · [Zipformer](https://arxiv.org/abs/2310.11230)
- <a id="ppl398"></a>**张仕良 Shiliang Zhang**。研究面向大词汇连续语音识别的声学模型。Deep-FSMN 使用前馈记忆块表示历史与未来帧的上下文。 [机构人物页](https://www.ncmmsc.org.cn/2023/qylt/) · [Deep-FSMN for Large Vocabulary Continuous Speech Recognition](https://arxiv.org/abs/1803.05030)
- <a id="ppl426"></a>**钱彦旻 Yanmin Qian**。研究噪声环境下的语音识别和分析。多人语音实验用排列不变训练处理输出说话人次序的歧义。 [机构人物页](https://audiocc.sjtu.edu.cn/zh/members/yanmin.qian) · [Google Scholar](https://scholar.google.com/citations?user=guG9lxgAAAAJ) · [Single-Channel Multi-talker Speech Recognition with Permutation Invariant Training](https://arxiv.org/abs/1707.06527)
- <a id="ppl427"></a>**谢磊 Lei Xie**。从事语音识别与合成。参与 WeNet，工具支持流式和非流式识别，可结合代码阅读训练、解码和部署如何衔接。 [个人主页](https://lxie.npu-aslp.org/) · [Google Scholar](https://scholar.google.com/citations?user=Qddov9wAAAAJ) · [WeNet](https://www.isca-archive.org/interspeech_2021/yao21_interspeech.html)
- <a id="ppl433"></a>**俞凯 Kai Yu**。主持上海交大 X-LANCE 实验室，研究语音交互和任务型对话。OPAL 把领域本体纳入预训练，支持对话状态跟踪与回复生成。 [个人主页](https://x-lance.sjtu.edu.cn/~kaiyu/) · [Google Scholar](https://scholar.google.com/citations?user=APssqUMAAAAJ) · [OPAL: Ontology-Aware Pretrained Language Model for End-to-End Task-Oriented Dialogue](https://aclanthology.org/2023.tacl-1.5/)
- <a id="ppl6154"></a>**Jingchen Shu**。参与哔哩哔哩 IndexTTS 系列。IndexTTS2 在自回归合成中控制音频时长，并把情绪表达与说话人表征分别建模。 [职业主页](https://cn.linkedin.com/in/jingchen-shu-aa1785107) · [IndexTTS2: A Breakthrough in Emotionally Expressive and Duration-Controlled Auto-Regressive Zero-Shot Text-to-Speech](https://arxiv.org/abs/2506.21619)
- <a id="ppl6181"></a>**Philip Anastassiou**。从事语音生成和语音交互研究。署名字节 Seed 团队的 Seed-TTS 技术报告，个人主页列有公开论文。 [个人主页](https://philipanastassiou.com/) · [Seed-TTS](https://arxiv.org/abs/2406.02430)

**跨领域人物**

- [Dan Jurafsky](#ppl104)
- [Jialong Mai](#ppl153)
- [刘聪 Cong Liu](#ppl195)
- [Siyi Zhou](#ppl224)
- [Renjie Zheng](#ppl404)
- [Yuxuan Wang](people-domestic-internet.md#ppl1040)
- [Jian Luan](people-domestic-internet.md#ppl1519)
- [马艳军 Yanjun Ma](people-domestic-internet.md#ppl4493)

<a id="graph-learning-and-mining"></a>

### 图学习与数据挖掘

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=graph-learning-and-mining#library)

[查本方向 123 位国内企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=graph-learning-and-mining&people_focus=domestic-publications#library)

[查本方向 275 位国内学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=graph-learning-and-mining&people_focus=domestic-academia#library)

[查本方向 7 位海外企业论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=graph-learning-and-mining&people_focus=international-publications#library)

[查本方向 26 位海外学术论文作者](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=graph-learning-and-mining&people_focus=international-academia#library)

- <a id="ppl312"></a>**Thomas Kipf**。《Semi-Supervised Classification with Graph Convolutional Networks》第一作者。通过归一化的邻接关系传播局部特征，学习节点表示。 [个人主页](https://tkipf.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=83HL5FwAAAAJ) · [GCN](https://arxiv.org/abs/1609.02907)
- <a id="ppl313"></a>**Petar Veličković**。《Graph Attention Networks》第一作者。让图模型为不同邻居学习不同权重，按任务调整消息聚合。 [个人主页](https://petar-v.com/) · [Google Scholar](https://scholar.google.com/citations?user=kcTK_FAAAAAJ) · [Graph Attention Networks](https://arxiv.org/abs/1710.10903)
- <a id="ppl314"></a>**William L. Hamilton**。《GraphSAGE》第一作者。学习邻居采样与聚合函数，可以为训练时未出现的节点生成表示。 [个人主页](https://www.cs.mcgill.ca/~wlh/) · [Inductive Representation Learning on Large Graphs](https://arxiv.org/abs/1706.02216)
- <a id="ppl326"></a>**韩家炜 Jiawei Han**。参与提出 FP-Growth，将事务中的频繁项压缩成树结构，递归挖掘频繁模式，为大规模交易和行为分析提供基础方法。 [个人主页](https://hanj.cs.illinois.edu/) · [Google Scholar](https://scholar.google.com/citations?user=Kv9AbjMAAAAJ) · [Mining Frequent Patterns without Candidate Generation](https://doi.org/10.1145/335191.335372)
- <a id="ppl335"></a>**胡斌斌 Binbin Hu**。研究图机器学习在大规模风控中的用法，这篇论文从带属性的动态图中识别异常交易。 [个人主页](https://librahu.github.io/) · [Google Scholar](https://scholar.google.com/citations?user=a70Jt9oAAAAJ) · [Unsupervised Fraud Transaction Detection on Dynamic Attributed Networks](https://librahu.github.io/data/dasfaa2023_ufdt_paper.pdf)
- <a id="ppl336"></a>**Ziqi Liu**。以第一作者研究如何用异构关系建模支付宝恶意账号，还参与了工业图学习和分布式机器学习工作。 [个人主页](https://sites.google.com/site/ziqilau/ziqi-liu) · [Google Scholar](https://scholar.google.com/citations?user=4NYzqlcAAAAJ) · [Heterogeneous Graph Neural Networks for Malicious Account Detection](https://arxiv.org/abs/2002.12307)
- <a id="ppl344"></a>**陈超超 Chaochao Chen**。参与设计用于支付宝恶意账号检测的异构图模型，把设备、账号等多种关系纳入风险表示。 [职业主页](https://sites.google.com/site/ccchomepage/) · [Google Scholar](https://scholar.google.com/citations?user=qZTMyzwAAAAJ) · [Heterogeneous Graph Neural Networks for Malicious Account Detection](https://arxiv.org/abs/2002.12307)
- <a id="ppl346"></a>**Wei Lin**。参与美团推荐与营销研究，覆盖工业生成式排序和把因果建模用于营销决策的两类工作。 [学术作者页](https://dblp.org/pid/99/2649-22.html) · [Decision Focused Causal Learning for Direct Counterfactual Marketing Optimization](https://arxiv.org/abs/2407.13664)
- <a id="ppl348"></a>**Hao Zhou**。研究如何让用户触达或补贴的效果模型直接服务于预算分配，也发表过在线实验的方差缩减方法。 [学术作者页](https://dblp.org/pid/63/778-16.html) · [STATE: A Robust ATE Estimator of Heavy-Tailed Metrics for Variance Reduction in Online Controlled Experiments](https://arxiv.org/abs/2407.16337)
- <a id="ppl369"></a>**秦志伟 Zhiwei (Tony) Qin**。研究供需平台上的强化学习和资源分配。领衔发表滴滴派单研究，用历史订单估计状态价值，在司机与乘客匹配时兼顾当前收益和后续接单机会。 [个人主页](https://tonyzqin.wordpress.com/research/) · [Google Scholar](https://scholar.google.com/citations?user=ihrsE0sAAAAJ) · [Ride-Hailing Order Dispatching at DiDi via Reinforcement Learning](https://doi.org/10.1287/inte.2020.1047)
- <a id="ppl407"></a>**杨强 Qiang Yang**。研究跨机构联合建模。与合作者梳理横向、纵向和迁移式联邦学习，并讨论各类数据划分下的训练方法。 [个人主页](https://home.cse.ust.hk/~qyang/) · [Google Scholar](https://scholar.google.com/citations?user=1LxWZLQAAAAJ) · [Federated Machine Learning: Concept and Applications](https://arxiv.org/abs/1902.04885)
- <a id="ppl408"></a>**刘洋 Yang (Veronica) Liu**。与合作者研究不同机构在训练样本或特征交叠下的联合建模，参与工业联邦学习项目 FATE。 [个人主页](https://sites.google.com/site/yangliuveronica/home) · [Google Scholar](https://scholar.google.com/citations?user=JEieoFsAAAAJ) · [Federated Machine Learning: Concept and Applications](https://arxiv.org/abs/1902.04885)
- <a id="ppl409"></a>**陈天健 Tianjian Chen**。参与 FATE 联邦学习项目及其视觉应用。联邦学习综述讨论企业间数据划分、协同训练与部署。 [学术作者页](https://dblp.org/pid/32/6550.html) · [Federated Machine Learning: Concept and Applications](https://arxiv.org/abs/1902.04885)
- <a id="ppl412"></a>**石川 Chuan Shi**。与合作者提出异质图注意力网络，分别学习邻居节点和不同语义关系的重要性。 [个人主页](https://shichuan.org/) · [Google Scholar](https://scholar.google.com/citations?user=tUq_v90AAAAJ) · [Heterogeneous Graph Attention Network](https://arxiv.org/abs/1903.07293)
- <a id="ppl415"></a>**张铭 Ming Zhang**。参与 LINE，将大规模网络嵌入到低维向量空间，分别保留直接连接与邻接结构信息。 [个人主页](https://pkudlib.github.io/mzhang/) · [Google Scholar](https://scholar.google.com/citations?user=LbzoQBsAAAAJ) · [LINE: Large-scale Information Network Embedding](https://arxiv.org/abs/1503.03578)
- <a id="ppl417"></a>**刘淇 Qi Liu**。结合学习者答题历史与题目表示预测后续答题表现，是个性化题目推荐的上游建模问题。 [机构人物页](https://cs.ustc.edu.cn/2020/0828/c23235a460099/page.htm) · [EKT: Exercise-aware Knowledge Tracing for Student Performance Prediction](https://dm.ustc.edu.cn/paper_pdf/2021/Qi%20Liu-TKDE.pdf)
- <a id="ppl434"></a>**程鸿 Hong Cheng**。香港中文大学教授，长期研究数据挖掘和信息系统。与合作者研究如何从事务和序列中选择有判别力的频繁模式，再把这些模式用作分类特征。 [个人主页](https://www1.se.cuhk.edu.hk/~hcheng/) · [Google Scholar](https://scholar.google.com/citations?user=s3lQL7YAAAAJ) · [Discriminative Frequent Pattern Analysis for Effective Classification](https://doi.org/10.1109/ICDE.2007.367917)
- <a id="ppl435"></a>**于旭 Jeffrey Xu Yu**。香港中文大学荣休教授，研究大图查询和数据库检索。与合作者提出面向图可达性查询的双标签方法，用索引减少在线遍历开销。 [机构人物页](https://www.se.cuhk.edu.hk/people/academic-staff/prof-yu-xu-jeffrey/) · [Google Scholar](https://scholar.google.com/citations?user=iHevumsAAAAJ) · [Dual Labeling: Answering Graph Reachability Queries in Constant Time](https://research.ibm.com/publications/dual-labeling-answering-graph-reachability-queries-in-constant-time)
- <a id="ppl436"></a>**陈雷 Lei Chen**。香港科技大学（广州）讲席教授，研究数据库和图数据管理。与合作者将图上的对象关系用于集合相似性检索，研究如何在大规模图中高效执行查询。 [个人主页](https://personal.hkust-gz.edu.cn/Chenlei/) · [Google Scholar](https://scholar.google.com/citations?user=gtglwgYAAAAJ) · [Efficient Similarity Search for Sets over Graphs](https://researchportal.hkust.edu.hk/en/publications/efficient-similarity-search-for-sets-over-graphs/)
- <a id="ppl437"></a>**肖仰华 Yanghua Xiao**。复旦大学教授、知识工场实验室负责人。参与建设中文百科知识图谱 CN-DBpedia，研究从中文百科自动抽取、校验和持续更新结构化知识。 [机构人物页](https://kw.fudan.edu.cn/people/xiaoyanghua/) · [CN-DBpedia：中文百科知识图谱](https://kw.fudan.edu.cn/cndbpedia/download/)

**跨领域人物**

- [叶杰平 Jieping Ye](#ppl207)
- [Jure Leskovec](#ppl210)
- [东昱晓 Yuxiao Dong](#ppl242)
- [何向南 Xiangnan He](#ppl272)
- [Rex Ying](#ppl278)
- [梁家浩 Jiahao Liang](#ppl366)
- [吴书 Shu Wu](#ppl411)
- [庄福振 Fuzhen Zhuang](#ppl416)
- [刘宏志 Hongzhi Liu](#ppl418)
- [王灿 Can Wang](#ppl420)
- [周俊 Jun Zhou](people-domestic-internet.md#ppl1175)
- [张钧波 Junbo Zhang](people-domestic-internet.md#ppl1234)
- [郑宇 Yu Zheng](people-domestic-internet.md#ppl1258)
- [孙明明 Mingming Sun](people-domestic-internet.md#ppl4462)

<a id="ai-product-leadership"></a>

### 科技产品与技术管理

[在网页筛选此方向](https://pyramiding.github.io/llm-interview-warehouse/?view=people&people_area=ai-product-leadership#library)

- <a id="ppl6160"></a>**梁汝波 Rubo Liang**。字节跳动联合创始人。字节官网记录他与张一鸣于 2012 年创办公司，并于 2021 年接任首席执行官。 [机构人物页](https://www.bytedance.com/corporate-governance/rubo-liang) · [字节跳动 · 发展历程](https://www.bytedance.com/about?locale=zh)
- <a id="ppl6161"></a>**张利东 Lidong Zhang**。字节跳动企业治理页列为字节跳动中国董事长。官网个人简介介绍了他的中国业务和商业化经历。 [机构人物页](https://www.bytedance.com/corporate-governance/lidong-zhang) · [字节跳动企业治理](https://www.bytedance.com/corporate-governance?locale=en)
- <a id="ppl6162"></a>**周受资 Shou Chew**。字节跳动人物页介绍其为 TikTok 首席执行官。公开个人材料包括 TikTok 任命公告和 TED 讲者简介。 [机构人物页](https://www.bytedance.com/corporate-governance/shou-chew) · [TED · Shou Chew](https://www.ted.com/speakers/shou_chew)
- <a id="ppl6165"></a>**支颖**。在 2022 年抖音创作者大会公开讨论图文等新内容形态，以及平台如何服务内容创作者。 [公开人物资料](https://www.douyin.com/video/7145342029390744869) · [凤凰网 · 2022 年抖音创作者大会](https://i.ifeng.com/c/8JT9qfBFJ6b)
- <a id="ppl6166"></a>**韩尚佑**。在 2023 年抖音创作者大会发言，公开讨论短视频内容供给、优质创作和平台生态。 [公开人物资料](https://company.cnstock.com/company/scp_gsxw/202309/5121678.htm) · [鞭牛士 · 2023 年抖音创作者大会](https://www.bianews.com/news/details?id=165057)
- <a id="ppl6167"></a>**张楠 Kelly Zhang**。Fortune 2023 年人物档案介绍了张楠早期参与抖音产品建设的经历。2024 年的公开报道记录她在视频编辑和 AI 创作工具方面的工作。 [公开人物资料](https://fortune.com/ranking/most-powerful-women/2023/kelly-zhang/) · [中国经营报 · 2024 年剪映与即梦报道](https://finance.sina.com.cn/roll/2024-05-21/doc-inavycyr5653325.shtml)
- <a id="ppl6168"></a>**张超**。在 2022 年今日头条生机大会公开发言，介绍平台围绕图文投稿、内容分发和创作者支持的产品实践。 [公开人物资料](https://www.toutiao.com/article/7181785175343350304/) · [新京报 · 2022 年今日头条生机大会](https://m.bjnews.com.cn/detail/1672147076169355.html)
- <a id="ppl6172"></a>**谭待 Tan Dai**。QCon 讲者简介和火山引擎发布会公开记录其云服务工作。新京报公开访谈讨论了模型服务及企业应用。 [机构人物页](https://qcon.infoq.cn/2022/shanghai/speaker/7439) · [新京报 · 谭待谈云服务与豆包](https://m.bjnews.com.cn/detail/1734936694129853.html)
